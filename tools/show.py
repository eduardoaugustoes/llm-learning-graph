import json,glob,sys,collections,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"  # the checkout this file is in
D=ROOT+"research_notes/Recursive expansion/"
nodes=collections.defaultdict(list); par=collections.defaultdict(set); ch=collections.defaultdict(set)
for f in sorted(glob.glob(D+"subgraph_B*.json")):
    d=json.load(open(f))
    for n in d['nodes']: nodes[n['id']].append((d['branch'],n))
    for e in d['edges']: par[e[1]].add(e[0]); ch[e[0]].add(e[1])
for grp in sys.argv[1:]:
    print("#"*20)
    for i in grp.split(","):
        for b,n in nodes.get(i,[])[:1]:
            print(f"[{i}] ({','.join(x for x,_ in nodes[i])}) {n['name']} | kind={n.get('kind')}")
            print("   DEF:",n.get('definition','')[:500])
            print("   PRE:",sorted(par[i])); print("   DEP:",sorted(ch[i]))
        if i not in nodes: print("MISSING",i)
