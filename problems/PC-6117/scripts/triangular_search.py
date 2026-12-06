#!/usr/bin/env python3
"""Exact graph construction and exhaustive/MILP tests of triangular dimer flips."""
from __future__ import annotations
import argparse, itertools, json, time
from pathlib import Path

def graph(m,n):
    vertices=list(itertools.product(range(m),range(n)))
    index={v:i for i,v in enumerate(vertices)}
    edges=[]
    for x,y in vertices:
        for dx,dy in [(1,0),(0,1),(1,-1)]:
            if (x+dx,y+dy) in index:
                edges.append(tuple(sorted((index[x,y],index[x+dx,y+dy]))))
    edges=sorted(set(edges)); adj=[set() for _ in vertices]
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    eid={e:i for i,e in enumerate(edges)};cycles=set()
    for a in range(len(vertices)):
        for c in range(a+1,len(vertices)):
            for b,d in itertools.combinations(sorted(adj[a]&adj[c]),2):
                es=[eid[tuple(sorted(e))] for e in [(a,b),(b,c),(c,d),(d,a)]]
                cycles.add(tuple(sorted(es)))
    pairs=set()
    for cyc in cycles:
        for e,f in itertools.combinations(cyc,2):
            if set(edges[e]).isdisjoint(edges[f]):pairs.add((e,f))
    return vertices,edges,sorted(cycles),sorted(pairs)

def enumerate_matchings(vertices,edges):
    inc=[[] for _ in vertices]
    for i,(a,b) in enumerate(edges):inc[a].append((b,i));inc[b].append((a,i))
    def rec(rem,mask):
        if not rem:
            yield mask;return
        a=(rem&-rem).bit_length()-1
        for b,i in inc[a]:
            if rem>>b&1:yield from rec(rem^(1<<a)^(1<<b),mask|(1<<i))
    return list(rec((1<<len(vertices))-1,0))

def exhaustive(m,n):
    v,e,c,p=graph(m,n);matches=enumerate_matchings(v,e);known=set(matches)
    moves=[sum(1<<a for a in cyc) for cyc in c];sizes=[];frozen=[]
    while known:
        start=known.pop();stack=[start];size=0
        while stack:
            x=stack.pop();size+=1
            for mask in moves:
                if (x&mask).bit_count()==2:
                    y=x^mask
                    if y in known:known.remove(y);stack.append(y)
        sizes.append(size)
        if size==1:frozen.append([list(e[i]) for i in range(len(e)) if start>>i&1])
    return {'m':m,'n':n,'matching_count':len(matches),'components':len(sizes),
            'component_sizes':sorted(sizes),'frozen':frozen,'four_cycle_count':len(c)}

def find_frozen(m,n,seconds=10):
    import numpy as np
    from scipy.optimize import milp,Bounds,LinearConstraint
    from scipy.sparse import lil_matrix
    v,e,c,p=graph(m,n);A=lil_matrix((len(v)+len(p),len(e)),dtype=float)
    for i,(a,b) in enumerate(e):A[a,i]=1;A[b,i]=1
    for j,(a,b) in enumerate(p):A[len(v)+j,a]=1;A[len(v)+j,b]=1
    lower=np.r_[np.ones(len(v)),np.zeros(len(p))]
    upper=np.ones(len(v)+len(p))
    t=time.monotonic()
    sol=milp(np.zeros(len(e)),integrality=np.ones(len(e)),bounds=Bounds(0,1),
        constraints=LinearConstraint(A.tocsc(),lower,upper),options={'time_limit':seconds})
    result={'m':m,'n':n,'status':int(sol.status),'message':sol.message,'seconds':time.monotonic()-t}
    if sol.x is not None:
        chosen=[i for i,x in enumerate(sol.x) if x>.5]
        covered=[w for i in chosen for w in e[i]]
        assert sorted(covered)==list(range(len(v)))
        chosen=set(chosen)
        assert all(not (a in chosen and b in chosen) for a,b in p)
        result['matching']=[[list(v[a]),list(v[b])] for i,(a,b) in enumerate(e) if i in chosen]
        result['exactly_verified']=True
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--mode',choices=['exhaustive','frozen'],default='exhaustive')
    parser.add_argument('--shapes',nargs='+',default=['2x2','3x4','3x6','4x4','4x5','4x6'])
    parser.add_argument('--seconds',type=float,default=10);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();results=[]
    for shape in args.shapes:
        m,n=map(int,shape.split('x'))
        result=exhaustive(m,n) if args.mode=='exhaustive' else find_frozen(m,n,args.seconds)
        results.append(result);args.output.write_text(json.dumps(results,indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k not in ['matching','frozen','component_sizes']}),flush=True)
