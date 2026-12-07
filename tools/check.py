import json,glob,collections,sys,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"  # the checkout this file is in
D=ROOT+"research_notes/Recursive expansion/"
H=ROOT
al={k:v["canonical"] for k,v in json.load(open(D+"aliases.json")).items()}
A=lambda i: al.get(i,i)
base=json.load(open(H+"graph.json"))
lvl={n["id"] for n in base["nodes"] if n["id"]=="ROOT" or n["id"].startswith("B")}
src=collections.defaultdict(list)
for e in base["edges"]:
    if e[0] in lvl and e[1] in lvl: src[(e[0],e[1])].append("graph.json")
for f in sorted(glob.glob(D+"subgraph_B*.json")):
    d=json.load(open(f))
    for e in d["edges"]: src[(A(e[0]),A(e[1]))].append(f"{d['branch']}:{e[0]}->{e[1]}")
try: rem={(a,b) for a,b,*_ in json.load(open(D+"edge_removals.json"))}
except FileNotFoundError: rem=set()
# A removal whose edge a later verification already dropped stays as the record of the ruling; list it, do not fail.
for r in sorted(rem - set(src)): print("removal already gone from every subgraph (kept as record):", r)
E=[k for k in src if k not in rem]
self_loops=[k for k in E if k[0]==k[1]]
S=set(E)
conf=[k for k in E if (k[1],k[0]) in S and k[0]<k[1]]
ch=collections.defaultdict(list)
for a,b in E: ch[a].append(b)
# tarjan
idx={};low={};st=[];on=set();sccs=[];c=[0]
sys.setrecursionlimit(10000)
def sc(v):
    idx[v]=low[v]=c[0];c[0]+=1;st.append(v);on.add(v)
    for w in ch[v]:
        if w not in idx: sc(w);low[v]=min(low[v],low[w])
        elif w in on: low[v]=min(low[v],idx[w])
    if low[v]==idx[v]:
        comp=[]
        while True:
            w=st.pop();on.discard(w);comp.append(w)
            if w==v: break
        if len(comp)>1: sccs.append(comp)
nodes={x for e in E for x in e}
for v in sorted(nodes):
    if v not in idx: sc(v)
print("edges",len(E),"removed",len(rem))
print("self-loops:",[(k,src[k]) for k in self_loops])
print("2-way conflicts:");[print("  ",k,src[k],"|",src[(k[1],k[0])]) for k in conf]
print("SCCs:",len(sccs))
for comp in sccs:
    cs=set(comp); print("  SCC",sorted(comp))
    for a,b in E:
        if a in cs and b in cs: print("     ",a,"->",b,src[(a,b)])
