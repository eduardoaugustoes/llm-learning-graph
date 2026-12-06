"""Graph stats: levels, shared nodes, in/out degree, contested points, sources. Usage: python3 stats.py"""
import json, collections
from pathlib import Path

g = json.loads((Path(__file__).parent / "graph.json").read_text())
nodes = {n["id"]: n for n in g["nodes"]}
children, parents = collections.defaultdict(list), collections.defaultdict(list)
for pre, dep in g["edges"]:
    children[pre].append(dep); parents[dep].append(pre)

level, queue = {g["goal"]: 0}, collections.deque([g["goal"]])
while queue:
    x = queue.popleft()
    for p in parents[x]:
        if p not in level:
            level[p] = level[x] + 1; queue.append(p)

print(f"Nodes: {len(nodes)}  Edges: {len(g['edges'])}  Iteration: {g['iterations'][-1]['n']}")
for lv in sorted(set(level.values())):
    ids = [i for i in level if level[i] == lv]
    print(f"Level {lv}: {len(ids)}  {', '.join(ids)}")
if set(nodes) - set(level): print("Not connected to goal:", sorted(set(nodes) - set(level)))

goal = g["goal"]
print("\nBranch      feeds (besides root)   needs")
for i in sorted((i for i in nodes if i != goal), key=lambda i: -len(children[i])):
    out = [c for c in children[i] if c != goal]
    print(f"  {i:<4} {nodes[i]['name'][:36]:<36} out {len(out)} {','.join(out):<14} in {len(parents[i])} {','.join(parents[i])}")
roots = [i for i in nodes if i != goal and not parents[i]]
print("\nNo prerequisite at this level (entry points):", ", ".join(roots))

sub = sum(len(n.get("level2_candidates", [])) for n in nodes.values())
con = [(i, c) for i, n in nodes.items() for c in n.get("contested", [])]
src = sum(len(n.get("key_sources", [])) for n in nodes.values())
print(f"\nLevel-2 candidates: {sub}   Contested points: {len(con)}   Key sources linked: {src}")
for i, c in con: print(f"  [{i}] {c}")
print("\nShared level-2 nodes:", "; ".join(g.get("shared_level2", [])))
print("Open decisions:"); [print("  -", d) for d in g.get("open_decisions", [])]
