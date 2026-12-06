#!/usr/bin/env python3
"""Construct/replay the proposed arbitrary-width sweep using local BFS paths."""
import json,random,sys,time
from collections import deque
from pathlib import Path
from triangular_search import graph
from route_demo import sample,route as strip_route
ROOT=Path(__file__).resolve().parents[1]

def patch_route(matching,x0,y0,w,initial_columns,target_columns):
 h=6;vs,es,cs,_=graph(w,h);idx={v:i for i,v in enumerate(vs)};eid={e:i for i,e in enumerate(es)}
 mask=0;removed=set()
 for i,(x,y) in enumerate(vs):
  v=(x+x0,y+y0);u=matching[v]
  if not (x0<=u[0]<x0+w and y0<=u[1]<y0+h):removed.add(i);continue
  j=idx[u[0]-x0,u[1]-y0]
  if i<j:mask|=1<<eid[i,j]
 target=0
 for x in range(0,target_columns,2):
  for y in range(2):target|=1<<eid[idx[x,y],idx[x+1,y]]
 for x in range(0,initial_columns,2):
  for y in range(2):assert matching[x+x0,y+y0]==(x+1+x0,y+y0)
 moves=[sum(1<<i for i in c) for c in cs if all(v not in removed for i in c for v in es[i])]
 parent={mask:None};todo=deque([mask]);found=None
 while todo:
  a=todo.popleft()
  if a&target==target:found=a;break
  for q in moves:
   if (a&q).bit_count()!=2:continue
   b=a^q
   if b not in parent:parent[b]=a;todo.append(b)
 if found is None:raise RuntimeError('Counterexample to sweep patch')
 states=[found]
 while parent[states[-1]] is not None:states.append(parent[states[-1]])
 states.reverse();steps=[]
 for a,b in zip(states,states[1:]):
  removed_edges=[];added_edges=[]
  for i,(u,v) in enumerate(es):
   if not((a^b)>>i&1):continue
   uv=tuple((vs[j][0]+x0,vs[j][1]+y0) for j in [u,v])
   (removed_edges if a>>i&1 else added_edges).append(uv)
  for u,v in removed_edges:assert matching[u]==v;del matching[u];del matching[v]
  for u,v in added_edges:assert u not in matching and v not in matching;matching[u]=v;matching[v]=u
  steps.append({'removed':removed_edges,'added':added_edges})
 return steps,len(parent)

def route(m,n,matching,cases):
 assert m%2==0 and m>=6 and n>=6
 allsteps=[];patches=[];y=0
 while n-y>=6:
  steps,visited=patch_route(matching,0,y,6,0,4);allsteps+=steps;patches.append(['start',0,y,len(steps),visited]);p=4
  while p<=m-4:
   steps,visited=patch_route(matching,p-4,y,8,4,6);allsteps+=steps;patches.append(['middle',p-4,y,len(steps),visited]);p+=2
  assert p==m-2
  steps,visited=patch_route(matching,m-6,y,6,4,6);allsteps+=steps;patches.append(['end',m-6,y,len(steps),visited])
  for xx in range(0,m,2):
   for yy in range(y,y+2):assert matching[xx,yy]==(xx+1,yy)
  y+=2
 assert n-y in [4,5]
 transposed={(b-y,a):(v-y,u) for (a,b),(u,v) in matching.items() if b>=y}
 tailsteps=strip_route(n-y,m,transposed,cases)
 for step in tailsteps:
  converted={key:[((a[1],a[0]+y),(b[1],b[0]+y)) for a,b in value] for key,value in step.items()}
  allsteps.append(converted)
  for a,b in converted['removed']:assert matching[a]==b;del matching[a];del matching[b]
  for a,b in converted['added']:assert a not in matching and b not in matching;matching[a]=b;matching[b]=a
 assert all(matching[x,yy]==(x^1,yy) for x in range(m) for yy in range(n))
 return allsteps,patches

def independent_replay(m,n,initial,steps):
 edges={tuple(sorted(map(tuple,e))) for e in initial}
 def valid():
  assert sorted(v for e in edges for v in e)==sorted((x,y) for x in range(m) for y in range(n))
 valid()
 for step in steps:
  a={tuple(sorted(map(tuple,e))) for e in step['removed']};b={tuple(sorted(map(tuple,e))) for e in step['added']}
  assert len(a)==len(b)==2 and a<=edges and a.isdisjoint(b)
  assert {v for e in a for v in e}=={v for e in b for v in e}
  assert len({v for e in a for v in e})==4
  for (x,y),(xx,yy) in b:assert (xx-x,yy-y) in [(1,0),(0,1),(1,-1)]
  edges=(edges-a)|b;valid()
 assert edges=={((x,y),(x+1,y)) for x in range(0,m,2) for y in range(n)}

if __name__=='__main__':
 certificate=json.loads((ROOT/'results/strip_certificate.json').read_text())
 cases={(c['kind'],c['width'],c['length'],tuple(c['removed_rows'])):c for c in certificate['cases']}
 rng=random.Random(6117);results=[]
 for m,n in [(6,6),(8,8),(8,13),(10,8),(14,8),(8,20)]:
  for repeat in range(3):
   if m<=n:matching,_=sample(m,n,rng)
   else:
    temp,_=sample(n,m,rng);matching={(y,x):(v,u) for (x,y),(u,v) in temp.items()}
   initial=sorted((a,b) for a,b in matching.items() if a<b)
   steps,patches=route(m,n,matching,cases);independent_replay(m,n,initial,steps)
   record={'m':m,'n':n,'repeat':repeat,'flips':len(steps),'replay_verified':True,'initial':initial,'steps':steps,'patches':patches};results.append(record)
   print(json.dumps({k:v for k,v in record.items() if k not in ['initial','steps','patches']}),flush=True)
   (ROOT/'results/general_route_examples.json').write_text(json.dumps(results,separators=(',',':'))+'\n')
