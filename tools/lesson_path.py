"""Where a course stands on the graph, and what it should teach next. Deterministic; the lesson workflow calls it.

Usage: python3 tools/lesson_path.py status [--json]
       python3 tools/lesson_path.py audit <weekend file name, e.g. 02-weekend2.html> [--json]
       python3 tools/lesson_path.py next [--json] [--top N]
       python3 tools/lesson_path.py sized <id>... [--json]   (in the graph, child-sized, on the path: for nodes chosen outside the candidates)
       python3 tools/lesson_path.py ranges <weekend file> --json   (block ranges in book.blocks.html, for the prefix audit)
       --course lessons/next-word-machine   (default; its stamps.json names the target and the snapshots)

Taught nodes come from two places: the taught_in field of nodes in graph.json ("<path>/<file>:<line>"), and the
"teaches" list of each snapshot in <course>/stamps.json ([{"node": id, "line": n}]), for weekends written after the
Kid floor round, whose subgraph files are records and are not edited.

Next: untaught nodes on the path with at least one taught parent, fewest missing non-hub parents first, then
child-sized first. A hub parent is listed as missing but does not block: the atoms the step needs come from it.

On the path: a node is on the path when it reaches the course target (stamps.json "target") through nodes that are
not hubs. Hubs are the coarse elem.* nodes (one dot) plus stamps.json "hubs": every elem.* node reaches nearly
everything, so a route through one proves nothing.
"""
import json, sys, collections, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
args = sys.argv[1:]
course = ROOT / (args[args.index("--course") + 1] if "--course" in args else "lessons/next-word-machine")
as_json = "--json" in args
top = int(args[args.index("--top") + 1]) if "--top" in args else 15
for flag in ("--course", "--top"):  # leave only the positionals: mode, then the file for audit
    if flag in args: i = args.index(flag); del args[i:i + 2]
args = [a for a in args if a != "--json"]

g = json.loads((ROOT / "graph.json").read_text())
N = {n["id"]: n for n in g["nodes"]}
ch, pa = collections.defaultdict(set), collections.defaultdict(set)
for e in g["edges"]:
    ch[e[0]].add(e[1]); pa[e[1]].add(e[0])
S = json.loads((course / "stamps.json").read_text())
TARGET = S.get("target", "arch.objective.autoregressive-next-token")
HUBS = {x for x in N if re.fullmatch(r"elem\.[^.]+", x)} | set(S.get("hubs", []))
snap = {s["file"]: s for s in S["snapshots"]}
# progress is private and optional: <course>/progress.json {"done": {"<weekend>": "YYYY-MM-DD"}}; the public copy has none
P = json.loads((course / "progress.json").read_text()) if (course / "progress.json").exists() else {}
done = {s["file"] for s in S["snapshots"] if str(s.get("weekend")) in P.get("done", {})}

taught = {}  # node -> (file, line)
for x, n in N.items():
    t = n.get("taught_in") or ""
    if t:
        f, _, line = t.split("/")[-1].partition(":")
        taught[x] = (f, int(line) if line.isdigit() else None)
for s in S["snapshots"]:
    if "teaches" in s:  # a weekend's own list overrides the taught_in records that point at the same file
        for x in [x for x, (f, _) in taught.items() if f == s["file"]]: del taught[x]
for s in S["snapshots"]:
    for t in s.get("teaches", []):
        taught[t["node"]] = (s["file"], t.get("line"))


def reaches_target(x):
    seen, st = set(), [x]
    while st:
        y = st.pop()
        for c in ch[y]:
            if c == TARGET: return True
            if c in HUBS or c in seen: continue
            seen.add(c); st.append(c)
    return False


def ancestors(x):
    seen, st = set(), [x]
    while st:
        for p in pa[st.pop()]:
            if p not in seen: seen.add(p); st.append(p)
    return seen


def state(f):
    s = snap.get(f, {})
    return "done" if f in done else "stamped" if s.get("stamped") else "draft"


def node_row(x):
    n = N[x]
    return {"id": x, "name": n.get("name"), "kind": n.get("kind"), "status": n.get("status"), "hours": n.get("hours"),
            "competence_check": n.get("competence_check")}


mode = args[0] if args else "status"
def sized(x):  # one sitting of 45 minutes or less: an atom, and an elem.* one or one of 0.75 hours or less
    return N[x].get("kind") in ("atom", "elementary") and (x.startswith("elem.") or (N[x].get("hours") or 99) <= 0.75)


if mode == "status":
    out = {"target": TARGET, "snapshots": [{"file": s["file"], "weekend": s.get("weekend"), "state": state(s["file"]),
            "nodes": sorted(x for x, (f, _) in taught.items() if f == s["file"])} for s in S["snapshots"]],
           "taught_not_in_a_snapshot": sorted(x for x, (f, _) in taught.items() if f not in snap)}
elif mode == "audit":
    f = args[1]
    rows = [dict(node_row(x), line=l, on_path=(x == TARGET or reaches_target(x))) for x, (ff, l) in sorted(taught.items()) if ff == f]
    out = {"file": f, "target": TARGET, "state": state(f), "nodes": rows,
           "off_path": [r["id"] for r in rows if not r["on_path"]],
           "not_current": [r["id"] for r in rows if r["status"] not in ("current", "stable-foundation")]}
elif mode == "next":
    pool = (ancestors(TARGET) | {TARGET}) - set(taught)
    cands = []
    for x in pool:
        if x in HUBS or not (x == TARGET or reaches_target(x)): continue
        grows_from = sorted(p for p in pa[x] if p in taught)
        if not grows_from: continue  # a next step builds on something already taught
        missing = sorted(p for p in pa[x] if p not in taught)
        untaught_below = len([a for a in ancestors(x) if a not in taught and a not in HUBS])
        child_sized = sized(x)
        cands.append(dict(node_row(x), grows_from=grows_from, missing_parents=missing, untaught_below=untaught_below, child_sized=child_sized,
                          feeds_on_path=sorted(c for c in ch[x] if c == TARGET or (c not in HUBS and reaches_target(c)))))
    cands.sort(key=lambda r: (len([m for m in r["missing_parents"] if m not in HUBS]), not r["child_sized"], r["untaught_below"], r["id"]))
    out = {"target": TARGET, "taught": len(taught), "candidates": cands[:top], "dropped": max(0, len(cands) - top)}
elif mode == "sized":  # sized <id>...: child-sized, in the graph, on the path, for nodes chosen outside the candidates
    out = {x: {"in_graph": x in N, "child_sized": x in N and sized(x), "on_path": x in N and (x == TARGET or reaches_target(x))} for x in args[1:]}
elif mode == "ranges":  # block ranges of one weekend in book.blocks.html, for the prefix audit's readers
    f, size = args[1], 19
    blocks = (course / "book" / "book.blocks.html").read_text().split("<!-- ¶ -->")
    heads = [i + 1 for i, b in enumerate(blocks) if "<h2>" in b]
    files = sorted((course / "book" / "src").glob("*.html"))
    k = [x.name for x in files].index(f)
    first, last = heads[k], (heads[k + 1] - 1 if k + 1 < len(heads) else len(blocks))
    out = {"file": f, "first": first, "last": last,
           "ranges": [[a, min(a + size - 1, last)] for a in range(first, last + 1, size)]}
else:
    sys.exit(__doc__)

if as_json:
    print(json.dumps(out, indent=1, ensure_ascii=False))
elif mode == "next":
    print(f"target {TARGET}; {out['taught']} nodes taught; next candidates (ready first):")
    for r in out["candidates"]:
        print(f"  {'READY' if not r['missing_parents'] else 'needs'} {r['id']}  child_sized={r['child_sized']}  below={r['untaught_below']}  from={r['grows_from']}  missing={r['missing_parents']}")
else:
    print(json.dumps(out, indent=1, ensure_ascii=False))
