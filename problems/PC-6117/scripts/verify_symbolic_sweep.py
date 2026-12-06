#!/usr/bin/env python3
"""Standard-library ROBDD replay of the local sweep certificate.
No CUDD/dd dependency and no imports from the generator. Uses exact integers.
"""
import json,sys,time
from functools import lru_cache
from pathlib import Path

class BDD:
 def __init__(self,n):
  self.n=n;self.nodes=[None,None];self.unique={};self.cache={}
 def level(self,a):return self.n if abs(a)==1 else self.nodes[abs(a)][0]
 def make(self,v,lo,hi):
  if lo==hi:return lo
  sign=1
  if hi<0:lo=-lo;hi=-hi;sign=-1
  key=(v,lo,hi)
  if key not in self.unique:self.unique[key]=len(self.nodes);self.nodes.append(key)
  return sign*self.unique[key]
 def child(self,a,v):
  if self.level(a)!=v:return a,a
  _,lo,hi=self.nodes[abs(a)]
  return (lo,hi) if a>0 else (-lo,-hi)
 def conjunction(self,a,b):
  if a==-1 or b==-1:return -1
  if a==1:return b
  if b==1 or a==b:return a
  if a==-b:return -1
  if a>b:a,b=b,a
  key=(a,b)
  if key in self.cache:return self.cache[key]
  v=min(self.level(a),self.level(b));al,ah=self.child(a,v);bl,bh=self.child(b,v)
  q=self.make(v,self.conjunction(al,bl),self.conjunction(ah,bh));self.cache[key]=q;return q
 def union(self,a,b):return -self.conjunction(-a,-b)
 def var(self,v):return self.make(v,-1,1)
 def toggle(self,a,variables):
  memo={}
  def rec(a):
   if abs(a)==1:return a
   sign=1 if a>0 else -1;a=abs(a)
   if a not in memo:
    v,lo,hi=self.nodes[a];lo=rec(lo);hi=rec(hi)
    if v in variables:lo,hi=hi,lo
    memo[a]=self.make(v,lo,hi)
   return sign*memo[a]
  return rec(a)
 def count(self,a):
  @lru_cache(None)
  def rec(a,level):
   if a==1:return 1<<(self.n-level)
   if a==-1:return 0
   v=self.level(a);lo,hi=self.child(a,v)
   return (1<<(v-level))*(rec(lo,v+1)+rec(hi,v+1))
  return rec(a,0)

def verify(path):
 data=json.loads(path.read_text());mode=data['mode'];w=8 if mode=='middle' else 6;h=6
 prep=0 if mode=='start' else 4;finish=4 if mode=='start' else 6
 coords=[(x,y) for x in range(w) for y in range(h)]
 edges=[(a,b) for a in coords for b in coords if a<b and (b[0]-a[0],b[1]-a[1]) in [(1,0),(0,1),(1,-1)]]
 assert data['edge_order']==[[list(a),list(b)] for a,b in edges]
 assert data['variable_count']==len(edges)
 mgr=BDD(len(edges));pointers={1:1,-1:-1}
 for i,(v,lo,hi) in enumerate(data['nodes'],2):
  assert 0<=v<len(edges) and 0<abs(lo)<i and 0<abs(hi)<i
  l=pointers[lo];r=pointers[hi]
  assert mgr.level(l)>v and mgr.level(r)>v
  q=mgr.make(v,l,r);pointers[i]=q;pointers[-i]=-q
 roots={k:pointers[v] for k,v in data['roots'].items()}
 # Rebuild matching constraints directly from the geometry.
 valid=1
 for a in coords:
  x,y=a;boundary=(y==5 or (x==0 and mode!='start') or (x==w-1 and mode!='end')) and not(y<2 and x<prep)
  incident=[i for i,e in enumerate(edges) if a in e]
  none=1;one=-1
  for i in incident:
   q=mgr.var(i);one=mgr.union(mgr.conjunction(one,-q),mgr.conjunction(none,q));none=mgr.conjunction(none,-q)
  valid=mgr.conjunction(valid,mgr.union(none,one) if boundary else one)
 assert valid==roots['valid']
 initial=valid;target=valid
 for x in range(0,finish,2):
  for y in range(2):
   q=mgr.var(edges.index(((x,y),(x+1,y))));target=mgr.conjunction(target,q)
   if x<prep:initial=mgr.conjunction(initial,q)
 assert initial==roots['initial'] and target==roots['target']==roots['sweep_0']
 cycles=data['cycles'];assert len(cycles)==len(set(tuple(c) for c in cycles))
 for cyc in cycles:
  assert len(cyc)==len(set(cyc))==4 and all(0<=i<len(edges) for i in cyc)
  vertices={v for i in cyc for v in edges[i]}
  assert len(vertices)==4 and all(sum(v in edges[i] for i in cyc)==2 for v in vertices)
 # Completeness of the supplied cycle list is not required: a subset of valid
 # moves already proves sufficient connectivity if the inclusion check passes.
 reached=target;start=time.monotonic();rounds=len(roots)-4
 for j in range(1,rounds+1):
  for cyc in cycles:
   image=mgr.toggle(reached,frozenset(cyc));reached=mgr.union(reached,mgr.conjunction(image,valid))
   if len(mgr.cache)>1000000:mgr.cache.clear()
  assert reached==roots[f'sweep_{j}'],f'checkpoint mismatch {j}'
  print('checkpoint',mode,j,'nodes',len(mgr.nodes),'seconds',round(time.monotonic()-start,2),flush=True)
 assert mgr.conjunction(initial,-reached)==-1
 result={'implementation':'independent-Python-ROBDD','mode':mode,'verified':True,'initial_states':mgr.count(initial),'move_sweeps':rounds,'move_count':len(cycles),'path_length_bound':rounds*len(cycles),'seconds':time.monotonic()-start}
 return result

if __name__=='__main__':
 path=Path(sys.argv[1]);result=verify(path);out=path.with_name(path.stem+'.verified.json');out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
