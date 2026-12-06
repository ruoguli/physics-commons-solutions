#!/usr/bin/env python3
"""Symbolic exact reachability for sweep patches, using CUDD BDDs.
Exploratory compression toward a kernel-verifiable certificate.
"""
import json,sys,time
from pathlib import Path
from dd import cudd
from triangular_search import graph

def export_bdd(bdd,roots,path,metadata):
 nodes=[];memo={}
 def visit(f):
  if f==bdd.true:return 1
  if f==bdd.false:return -1
  sign=-1 if f.negated else 1
  g=~f if f.negated else f
  key=int(g)
  if key not in memo:
   low=visit(g.low);high=visit(g.high)
   index=len(nodes)+2;nodes.append([g.level,low,high]);memo[key]=index
  return sign*memo[key]
 pointers={name:visit(root) for name,root in roots.items()}
 data={'format':'signed-ordered-bdd-v1','variable_count':len(bdd.vars),'nodes':nodes,'roots':pointers,**metadata}
 path.write_text(json.dumps(data,separators=(',',':'))+'\n')
 print('certificate nodes',len(nodes),'bytes',path.stat().st_size,flush=True)

def run(mode,out):
 w,h=(8,6) if mode=='middle' else (6,6);prep=0 if mode=='start' else 4;finish=4 if mode=='start' else 6
 vs,es,cs,_=graph(w,h);eid={e:i for i,e in enumerate(es)};idx={v:i for i,v in enumerate(vs)}
 bdd=cudd.BDD();bdd.configure(reordering=False,max_memory=8*1024**3)
 names=[f'e{i}' for i in range(len(es))];bdd.declare(*names);var=[bdd.var(n) for n in names]
 boundary={i for i,(x,y) in enumerate(vs) if (y==5 or (x==0 and mode!='start') or (x==w-1 and mode!='end')) and not(y<2 and x<prep)}
 inc=[[] for _ in vs]
 for i,(a,b) in enumerate(es):inc[a].append(i);inc[b].append(i)
 valid=bdd.true;t0=time.monotonic()
 for a in range(w*h):
  none=bdd.true;one=bdd.false
  for i in inc[a]:
   one=(one&~var[i])|(none&var[i]);none&=~var[i]
  valid&=one|none if a in boundary else one
 print('valid',mode,'nodes',len(valid),'count',bdd.count(valid,len(es)),flush=True)
 initial=valid;target=valid
 for y in range(2):
  for x in range(0,finish,2):
   i=eid[tuple(sorted((idx[x,y],idx[x+1,y])))];target&=var[i]
   if x<prep:initial&=var[i]
 print('initial',bdd.count(initial,len(es)),'target',bdd.count(target,len(es)),flush=True)
 moves=[]
 for c in cs:
  toggles={names[i]:~var[i] for i in c};moves.append(toggles)
 reached=target;stats=[];checkpoints=[target]
 for sweep in range(100):
  previous=reached
  for tog in moves:
   reached|=bdd.let(tog,reached)&valid
  missing=initial&~reached
  row={'sweep':sweep+1,'reachable_nodes':len(reached),'missing_nodes':len(missing),'seconds':time.monotonic()-t0}
  stats.append(row);checkpoints.append(reached);print(json.dumps(row),flush=True)
  if missing==bdd.false:
   result={'mode':mode,'passed':True,'initial_states':int(bdd.count(initial,len(es))),'sweeps':stats,'total_nodes':len(bdd)}
   Path(out).write_text(json.dumps(result,indent=2)+'\n')
   export_bdd(bdd, {'valid':valid,'initial':initial,'target':target, **{f'sweep_{i}':r for i,r in enumerate(checkpoints)}}, Path(out).with_suffix('.certificate.json'), {'mode':mode,'edge_order':[[list(vs[a]),list(vs[b])] for a,b in es],'cycles':cs})
   return
  if reached==previous:break
 result={'mode':mode,'passed':False,'sweeps':stats,'missing':int(bdd.count(missing,len(es)))}
 Path(out).write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':run(sys.argv[1],sys.argv[2])
