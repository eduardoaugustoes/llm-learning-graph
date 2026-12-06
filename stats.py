"""Graph stats: levels, branching, shared nodes, chapter coverage, gaps. Usage: python3 stats.py"""
import json, collections
from pathlib import Path

g = json.loads((Path(__file__).parent / "graph.json").read_text())
nodes = {n["id"]: n for n in g["nodes"]}
children = collections.defaultdict(list)  # dependents of a node
parents = collections.defaultdict(list)   # prerequisites of a node
for pre, dep in g["edges"]:
    children[pre].append(dep); parents[dep].append(pre)

# level = shortest prerequisite distance to the goal
level, queue = {g["goal"]: 0}, collections.deque([g["goal"]])
while queue:
    n = queue.popleft()
    for p in parents[n]:
        if p not in level:
            level[p] = level[n] + 1; queue.append(p)

print(f"Nodes: {len(nodes)}  Edges: {len(g['edges'])}  Iterations: {len(g['iterations'])}")
for lv in sorted(set(level.values())):
    ids = [i for i in level if level[i] == lv]
    print(f"Level {lv}: {len(ids)}  {', '.join(ids)}")
unreached = set(nodes) - set(level)
if unreached: print("Not connected to goal:", sorted(unreached))

print("\nShared nodes (feed more than one node):")
for i in sorted(nodes, key=lambda i: -len(children[i])):
    if len(children[i]) > 1:
        print(f"  {i} {nodes[i]['name']}: feeds {len(children[i])} -> {', '.join(children[i])}")

print("\nCoverage by the book:")
cov = collections.defaultdict(list)
for i, n in nodes.items():
    if "coverage" in n: cov[n["coverage"]].append(i)
for k, v in cov.items(): print(f"  {k}: {', '.join(v)}")

use = collections.Counter(c for n in nodes.values() for c in n.get("chapters", []))
print("\nChapters by how many nodes they feed:")
for c, k in use.most_common():
    print(f"  ch {c:>2} {g['chapters'][str(c)]:<26} {k}")
unused = [c for c in g["chapters"] if int(c) not in use]
print("  unused so far:", ", ".join(f"{c} {g['chapters'][c]}" for c in unused) or "none")

gaps = sum(len(n.get("gaps", [])) for n in nodes.values())
print(f"\nGaps outside the book: {gaps} items across {sum(1 for n in nodes.values() if n.get('gaps'))} nodes")
