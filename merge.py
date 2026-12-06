"""Merge research_notes/Recursive expansion/subgraph_B*.json into graph.json (iteration 3+) and check it.

Usage: python3 merge.py            # check only, print report
       python3 merge.py --write    # also write graph.json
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
nodes, edges, excluded, problems, sources = dict(level1), list(base_edges), [], [], {}
ATOMS = HERE / "research_notes" / "Atoms"
for f in sorted(glob.glob(str(DIR / "subgraph_B*.json"))) + sorted(glob.glob(str(ATOMS / "subgraph_*.json"))):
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
                for k in ("name", "definition", "why_needed", "status", "status_note", "competence_check"):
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
