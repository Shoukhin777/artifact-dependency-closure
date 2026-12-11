# Created and owned by Shoukhin.
"""Inspect a declared artifact dependency closure without package access."""
import argparse,json,heapq
from collections import defaultdict

def ident(x):
    if not isinstance(x,str) or not x.strip() or len(x)>200:raise ValueError("invalid component identifier")
    return x
def names(x):
    if not isinstance(x,list) or len(x)>10000:raise ValueError("invalid identifier list")
    a=[ident(v) for v in x]
    if len(set(a))!=len(a):raise ValueError("duplicate identifier")
    return a
def audit(d):
    if not isinstance(d,dict):raise ValueError("object required")
    components=d.get("components");roots=names(d.get("roots"))
    if not roots or not isinstance(components,list) or len(components)>10000:raise ValueError("invalid inventory")
    graph={};edge_count=0
    for x in components:
        if not isinstance(x,dict):raise ValueError("invalid component")
        i=ident(x.get("id"));deps=names(x.get("depends"));edge_count+=len(deps)
        if i in graph or edge_count>100000:raise ValueError("duplicate component or too many edges")
        graph[i]=deps
    reachable=set();missing_roots=sorted(set(roots)-set(graph));missing=set();stack=[x for x in roots if x in graph]
    while stack:
        i=stack.pop()
        if i in reachable:continue
        reachable.add(i)
        for dep in graph[i]:
            if dep not in graph:missing.add((i,dep))
            elif dep not in reachable:stack.append(dep)
    indegree={i:sum(dep in reachable for dep in graph[i]) for i in reachable}
    followers=defaultdict(list)
    for i in reachable:
        for dep in graph[i]:
            if dep in reachable:followers[dep].append(i)
    ready=[i for i,n in indegree.items() if n==0];heapq.heapify(ready);order=[]
    while ready:
        i=heapq.heappop(ready);order.append(i)
        for f in followers[i]:
            indegree[f]-=1
            if indegree[f]==0:heapq.heappush(ready,f)
    blocked=sorted(set(reachable)-set(order))
    return {"reachable":sorted(reachable),"missing_roots":missing_roots,
            "missing_dependencies":[{"component":i,"dependency":j} for i,j in sorted(missing)],
            "cycle_blocked":blocked,"known_edge_order":order,"unused":sorted(set(graph)-reachable),
            "passed":not missing_roots and not missing and not blocked}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=audit(json.load(f))
        print(json.dumps(r,indent=2));return 0 if r["passed"] else 1
    except (OSError,ValueError):p.error("invalid dependency inventory")
if __name__=="__main__":raise SystemExit(main())
