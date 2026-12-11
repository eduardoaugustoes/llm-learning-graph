import re
"""Build compact payloads for the live viewer from graph.json and the branch subgraphs.
Usage: python3 viewer/payload.py level1          -> JSON for doc graph/level1
       python3 viewer/payload.py branch B6 STATE -> JSON for doc branches/B6 (STATE: running|done|verified|flagged)
       python3 viewer/payload.py status          -> one line per branch: node count, file mtime
"""
import json, sys, os, time
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
DIR = HERE / "research_notes" / "Recursive expansion"
g = json.loads((HERE / "graph.json").read_text())
cmd = sys.argv[1]
if cmd == "level1":
    L = [n for n in g["nodes"] if n["id"] == "ROOT" or (n["id"].startswith("B") and n["id"][1:].isdigit())]
    ids = {n["id"] for n in L}
    print(json.dumps({"nodes": [{"id": n["id"], "name": n["name"]} for n in L],
                      "edges": [e[:2] for e in g["edges"] if e[0] in ids and e[1] in ids]}, ensure_ascii=False))
elif cmd == "branch":
    b, state = sys.argv[2], sys.argv[3]
    f = DIR / f"subgraph_{b}.json"
    sg = json.loads(f.read_text()) if f.exists() else {"nodes": [], "edges": []}
    full = state in ("done", "verified")
    K = {"foundation": "f", "topic": "t"}; S = {"current": "c", "stable-foundation": "s", "contested": "x", "declining": "d"}
    nodes = [[n["id"], n.get("name", n["id"])[:60], K.get(n.get("kind"), "t"), S.get(n.get("status"), "c")]
             + ([(n.get("competence_check") or "")[:160]] if full else [])
             for n in sg.get("nodes", []) if n.get("id") != b]
    print(json.dumps({"state": state, "nodes": nodes, "edges": [e[:2] for e in sg.get("edges", [])],
                      "updated": int(time.time() * 1000)}, ensure_ascii=False, separators=(",", ":")))
elif cmd == "bundle":
    # writes viewer/data/live.json: level-1, every branch subgraph (compact), states and log
    import subprocess
    D = HERE / "viewer" / "data"; D.mkdir(exist_ok=True)
    st = json.loads((D / "states.json").read_text()) if (D / "states.json").exists() else {}
    log = json.loads((D / "log.json").read_text()) if (D / "log.json").exists() else []
    L = [n for n in g["nodes"] if n["id"] == "ROOT" or (n["id"].startswith("B") and n["id"][1:].isdigit())]
    ids = {n["id"] for n in L}
    out = {"level1": {"nodes": [{"id": n["id"], "name": n["name"]} for n in L],
                      "edges": [e[:2] for e in g["edges"] if e[0] in ids and e[1] in ids]},
           "branches": {}, "log": log, "built": int(time.time() * 1000)}
    for i in range(1, 12):
        b = f"B{i}"; state = st.get(b, "running")
        r = subprocess.run([sys.executable, __file__, "branch", b, state], capture_output=True, text=True)
        try: out["branches"][b] = json.loads(r.stdout)
        except Exception: out["branches"][b] = {"state": state, "nodes": [], "edges": []}
    # merged graph (aliases applied) for the drawing, with a heat score = how many nodes rest on each node
    import importlib.util, io, contextlib
    spec = importlib.util.spec_from_file_location("m", HERE / "merge.py"); m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
    def down(x):
        seen, st = set(), [x]
        while st:
            y = st.pop()
            for c in m.children[y]:
                if c not in seen: seen.add(c); st.append(c)
        return len(seen)
    # longest-path layer from the goal: every prerequisite sits strictly below everything that needs it
    import functools
    sys.setrecursionlimit(10000)
    @functools.lru_cache(None)
    def layer(x):
        if x == "ROOT": return 0
        if re.match(r"^B\d+$", x): return 1   # branches stay on one row; everything below falls by its longest path
        return 1 + max((layer(c) for c in m.children[x]), default=0)
    # first time each node appeared, kept across rebuilds so "new" survives a page reload
    fs_f = D / "firstseen.json"; fs = json.loads(fs_f.read_text()) if fs_f.exists() else {}
    now = int(time.time() * 1000)
    for x in m.nodes: fs.setdefault(x, now)
    fs_f.write_text(json.dumps(fs))
    # lessons: "w<N>" = taught in stamped weekend N of the book (public). Which weekends a learner has done is private:
    # it goes to data/progress.json (git-ignored, never published), which the viewer reads only if it is there.
    st_f = HERE / "lessons" / "next-word-machine" / "stamps.json"
    pr_f = HERE / "lessons" / "next-word-machine" / "progress.json"
    done_w = set(json.loads(pr_f.read_text()).get("done", {})) if pr_f.exists() else set()
    snaps = json.loads(st_f.read_text())["snapshots"] if st_f.exists() else []
    stamps = {x["file"]: x for x in snaps if x.get("stamped")}
    teaches = {t["node"]: x["file"] for x in snaps for t in x.get("teaches", [])}  # weekends written by the lesson workflow
    def lesson(n):
        f = teaches.get(n.get("id")) or (n.get("taught_in") or "").split("/")[-1].split(":")[0]
        if n.get("id") not in teaches and any(x["file"] == f and "teaches" in x for x in snaps): f = ""  # list overrides record
        w = stamps.get(f)
        return f"w{w['weekend']}" if w else ""
    K = {"foundation": "f", "topic": "t", "atom": "a", "elementary": "e"}; S = {"current": "c", "stable-foundation": "s", "contested": "x", "declining": "d"}
    out["merged"] = {"nodes": [[x, (n.get("name") or x)[:60], K.get(n.get("kind"), "t"), S.get(n.get("status"), "c"),
                                (n.get("competence_check") or "")[:160], down(x), (n.get("branches") or [""])[0], layer(x), fs[x], lesson(n)]
                               for x, n in m.nodes.items() if not (x == "ROOT" or (x.startswith("B") and x[1:].isdigit()))],
                     "edges": [e[:2] for e in m.edges]}
    done_nodes = sorted(r[0] for r in out["merged"]["nodes"] if r[9] and r[9][1:] in done_w)
    (D / "progress.json").write_text(json.dumps({"done": done_nodes}))
    for f in sorted((HERE / "research_notes" / "Atoms").glob("subgraph_*.json")):
        try: a = json.loads(f.read_text()); out["branches"][a.get("area", f.stem)] = {"state": st.get(a.get("area"), "running"), "nodes": [0]*len(a.get("nodes", [])), "edges": [], "area": True}
        except Exception: pass
    (D / "live.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    print("live.json", len((D / "live.json").read_text()), "bytes;", ", ".join(f"{b}:{len(v['nodes'])}/{v['state']}" for b, v in out["branches"].items()))
elif cmd == "state":  # payload.py state B9 done "log text"
    D = HERE / "viewer" / "data"; D.mkdir(exist_ok=True)
    f = D / "states.json"; st = json.loads(f.read_text()) if f.exists() else {}
    st[sys.argv[2]] = sys.argv[3]; f.write_text(json.dumps(st, indent=1))
    if len(sys.argv) > 4:
        lf = D / "log.json"; log = json.loads(lf.read_text()) if lf.exists() else []
        log.append({"t": int(time.time() * 1000), "text": sys.argv[4]}); lf.write_text(json.dumps(log, indent=1, ensure_ascii=False))
elif cmd == "status":
    for i in range(1, 12):
        f = DIR / f"subgraph_B{i}.json"
        if f.exists():
            try: k = len(json.loads(f.read_text()).get("nodes", [])); ok = "ok"
            except Exception: k, ok = "?", "invalid-json"
            print(f"B{i} {k} {ok} {int(f.stat().st_mtime)}")
        else:
            print(f"B{i} - none")
