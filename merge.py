"""Merge research_notes/Recursive expansion/subgraph_B*.json into graph.json (iteration 3+) and check it.

Usage: python3 merge.py            # check only, print report
       python3 merge.py --write    # also write graph.json
       python3 merge.py --extra DIR [--extra DIR2]   # check only, also reading DIR/subgraph_*.json (a new round)
Checks: valid JSON, edges reference known nodes, no cycles, every node reaches ROOT, every leaf is a
foundation, required fields present (in_the_world, competence_check, learn_from, status).
"""
import json, sys, collections, glob
from pathlib import Path

HERE = Path(__file__).parent
DIR = HERE / "research_notes" / "Recursive expansion"
REQUIRED = ["competence_check", "learn_from", "status"]

base = json.loads((HERE / "graph.json").read_text())
level1 = {n["id"]: n for n in base["nodes"] if n["id"] == "ROOT" or n["id"].startswith("B")}
base_edges = [e for e in base["edges"] if e[0] in level1 and e[1] in level1]

AL = DIR / "aliases.json"
aliases = {k: v["canonical"] for k, v in json.loads(AL.read_text()).items()} if AL.exists() else {}
A = lambda i: aliases.get(i, i)
# Field names: briefs before research-runner wrote why_needed, edge "reason", excluded "reason" and verdict "reason";
# current briefs write needed_by, edge "link", excluded "replaced_by_or_status" and verdict "evidence".
# Both are read, so the historical files merge unchanged. Edges are read by position, so "link" needs nothing here.
EXCL_KEY = lambda x: "reason" if "reason" in x and "replaced_by_or_status" not in x else "replaced_by_or_status"
nodes, edges, excluded, problems, sources = dict(level1), list(base_edges), [], [], {}
ATOMS = HERE / "research_notes" / "Atoms"
KID = HERE / "research_notes" / "Kid floor"
KID3 = HERE / "research_notes" / "Kid floor 3"
# A round not yet merged is checked with --extra; it never writes, so graph.json only grows from folders listed here.
EXTRA = [Path(sys.argv[k + 1]) for k, a in enumerate(sys.argv[:-1]) if a == "--extra"]
if EXTRA and "--write" in sys.argv: sys.exit("--extra is check-only: add the round's folder to merge.py, then --write")
extra_files = [f for d in EXTRA for f in sorted(glob.glob(str(d / "subgraph_*.json")))]
for f in sorted(glob.glob(str(DIR / "subgraph_B*.json"))) + sorted(glob.glob(str(ATOMS / "subgraph_*.json"))) + sorted(glob.glob(str(KID / "subgraph_*.json"))) + sorted(glob.glob(str(KID3 / "subgraph_*.json"))) + extra_files:
    try:
        sg = json.loads(Path(f).read_text())
    except Exception as e:
        problems.append(f"{Path(f).name}: invalid JSON ({e})"); continue
    b = sg.get("branch") or sg.get("area")
    sources[b] = len(sg.get("nodes", []))
    for n in sg.get("nodes", []):
        orig = n.get("id"); i = A(orig)
        if not i or i in level1: continue
        n = dict(n, id=i, canonical_text=(orig == i))
        if i in nodes:  # shared node: merge provenance, keep richer evidence
            old = nodes[i]
            old.setdefault("branches", []).append(b)
            if n["canonical_text"] and not old.get("canonical_text"):  # the owner's own text wins
                for k in ("name", "definition", "needed_by", "why_needed", "status", "status_note", "competence_check"):
                    if n.get(k): old[k] = n[k]
                old["canonical_text"] = True
            for k in ("in_the_world", "learn_from"):
                seen = {x.get("url") for x in old.get(k, [])}
                old[k] = old.get(k, []) + [x for x in n.get(k, []) if x.get("url") not in seen]

        else:
            n = dict(n); n["branches"] = [b]; n.pop("depth", None); nodes[i] = n
    for e in sg.get("edges", []):
        edges.append([A(e[0]), A(e[1])] + ([e[2]] if len(e) > 2 else []))
    excluded += [dict(x, branch=b) for x in sg.get("excluded", [])]

# verified currency-audit verdicts (research_notes/Lab currency audit/verdicts_*.json) applied as an overlay
AUD = HERE / "research_notes" / "Lab currency audit"
for f in sorted(glob.glob(str(AUD / "verdicts_*.json"))):
    vs = [v for v in json.loads(Path(f).read_text())["verdicts"] if v.get("verdict") in ("accept", "accept-modified")]
    for v in sorted(vs, key=lambda v: 0 if v.get("merged_into") else 1):   # primaries applied last, so they win
        a, i = v.get("apply") or {}, A(v["node"])
        nn = a.get("new_node")
        if nn and i not in nodes:
            nodes[i] = {"id": i, "name": nn["name"], "definition": nn.get("definition", ""), "competence_check": nn.get("competence_check", ""),
                        "learn_from": nn.get("learn_from", []), "in_the_world": [], "status": "current", "kind": "topic", "branches": ["audit"]}
            edges.append([i, A(nn["parent"])]); edges += [[A(x), i] for x in nn.get("prerequisites", [])]
        if i not in nodes: problems.append(f"audit verdict {v['lab']}#{v['index']}: unknown node {i}"); continue
        n = nodes[i]; n.setdefault("audit", []).append(f"{v['lab']}#{v['index']}")
        if a.get("set_status"): n["status"] = a["set_status"]
        if a.get("status_note"): n["status_note"] = a["status_note"]
        if a.get("definition"): n["definition"] = a["definition"]
        if a.get("remove_sources_tagged_snippet"): n["in_the_world"] = [x for x in n.get("in_the_world", []) if x.get("tag") != "snippet"]
        for k, src in (("in_the_world", "add_sources"), ("learn_from", "add_learn_from")):
            seen = {x.get("url") for x in n.get(k, [])}
            n[k] = n.get(k, []) + [x for x in a.get(src, []) if x.get("url") not in seen]
        edges += [[A(e[0]), A(e[1])] for e in a.get("add_edges", [])]
        rm = {(A(e[0]), A(e[1])) for e in a.get("remove_edges", [])}
        edges = [e for e in edges if (e[0], e[1]) not in rm]
        gone = {x["name"] for x in a.get("remove_excluded", [])}
        rev = {x["name"]: x.get("new_replaced_by_or_status", x.get("new_reason")) for x in a.get("revise_excluded", [])}
        excluded = [x for x in excluded if x.get("name") not in gone]
        for x in excluded:
            if x.get("name") in rev: x[EXCL_KEY(x)] = rev[x["name"]]; x["audit"] = True

RM = DIR / "edge_removals.json"
removed = {(A(r[0]), A(r[1])) for r in json.loads(RM.read_text())} if RM.exists() else set()
edges = [e for e in edges if (e[0], e[1]) not in removed]
# dedupe edges
seen, uniq = set(), []
for e in edges:
    if (e[0], e[1]) not in seen: seen.add((e[0], e[1])); uniq.append(e)
edges = uniq
for e in edges:
    for x in e[:2]:
        if x not in nodes: problems.append(f"edge {e[0]} -> {e[1]}: unknown node {x}")
parents, children = collections.defaultdict(list), collections.defaultdict(list)
for e in edges:
    if e[0] in nodes and e[1] in nodes: parents[e[1]].append(e[0]); children[e[0]].append(e[1])

# cycles
state = {}
def visit(x, path):
    if state.get(x) == 1: problems.append("cycle: " + " -> ".join(path + [x])); return
    if state.get(x) == 2: return
    state[x] = 1
    for c in children[x]: visit(c, path + [x])
    state[x] = 2
for x in nodes: visit(x, [])

for x, n in nodes.items():
    if x == "ROOT" or x.startswith("B") and x[1:].isdigit(): continue
    if n.get("kind") not in ("atom", "elementary") or not parents[x]:
        n["kind"] = ("topic" if n.get("kind") not in ("atom", "elementary") else "atom") if parents[x] else ("elementary" if n.get("kind") in ("atom", "elementary") or x.startswith("elem.") else "foundation")
edges = [e for e in edges if e[0] != e[1]]

# depth from ROOT (shortest), reachability, foundations
depth, q = {"ROOT": 0}, collections.deque(["ROOT"])
while q:
    x = q.popleft()
    for p in parents[x]:
        if p not in depth: depth[p] = depth[x] + 1; q.append(p)
for x in nodes:
    if x not in depth: problems.append(f"{x}: does not reach ROOT")
leaves = [x for x in nodes if x != "ROOT" and not parents[x]]
for x in leaves:
    if not (x.startswith("B") and x[1:].isdigit()) and nodes[x].get("kind") not in ("foundation", "elementary"):
        problems.append(f"{x}: leaf but kind={nodes[x].get('kind')}")
for x, n in nodes.items():
    if x == "ROOT" or x.startswith("B"): continue
    miss = [k for k in REQUIRED if not n.get(k)]
    if miss: problems.append(f"{x}: missing {', '.join(miss)}")

# report
print("Subgraphs:", ", ".join(f"{b}:{k}" for b, k in sources.items()) or "none yet")
print(f"Nodes {len(nodes)}  Edges {len(edges)}  Excluded {len(excluded)}  Max depth {max(depth.values())}")
for d in sorted(set(depth.values())):
    print(f"  depth {d}: {sum(1 for v in depth.values() if v == d)}")
found = [x for x in nodes if nodes[x].get("kind") == "foundation"]
print(f"Foundations: {len(found)}")
def reach_branches(x):  # which level-1 branches a node ultimately feeds
    out, st, seen = set(), [x], set()
    while st:
        y = st.pop()
        for c in children[y]:
            if c in seen: continue
            seen.add(c)
            if c.startswith("B"): out.add(c)
            else: st.append(c)
    return out
ranked = sorted(found, key=lambda x: -len(reach_branches(x)))
print("Most load-bearing foundations (branches fed):")
for x in ranked[:15]:
    print(f"  {len(reach_branches(x)):>2}  {x}")
st = collections.Counter(n.get("status") for x, n in nodes.items() if not (x == "ROOT" or x.startswith("B")))
print("Status:", dict(st))
tags = collections.Counter(w.get("tag") for n in nodes.values() for w in n.get("in_the_world", []))
print("Evidence tags:", dict(tags))
print(f"Problems: {len(problems)}")
for p in problems[:40]: print("  -", p)

if "--write" in sys.argv:
    for x in nodes: 
        if x != "ROOT": nodes[x]["depth"] = depth.get(x)
    base["nodes"] = list(nodes.values()); base["edges"] = edges; base["excluded"] = excluded
    (HERE / "graph.json").write_text(json.dumps(base, indent=2, ensure_ascii=False) + "\n")
    print("graph.json written")
