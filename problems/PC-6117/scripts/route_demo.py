#!/usr/bin/env python3
"""Sample exact random strip matchings, then explicitly route with the certificate."""
import json,random,hashlib
from functools import lru_cache
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def sample(w,n,rng):
    coords=[(r,c) for c in range(n) for r in range(w)];idx={v:i for i,v in enumerate(coords)}
    adj=[]
    for r,c in coords:
        adj.append([idx[v] for v in [(r+1,c),(r-1,c),(r,c+1),(r,c-1),(r+1,c-1),(r-1,c+1)] if v in idx])
    @lru_cache(None)
    def count(rem):
        if rem==0:return 1
        a=(rem&-rem).bit_length()-1
        total=0
        for b in adj[a]:
            if rem>>b&1:total+=count(rem^(1<<a)^(1<<b))
        return total
    rem=(1<<(w*n))-1;total=count(rem);matching={}
    while rem:
        a=(rem&-rem).bit_length()-1;choices=[]
        for b in adj[a]:
            if rem>>b&1:choices.append((b,count(rem^(1<<a)^(1<<b))))
        draw=rng.randrange(sum(q for _,q in choices))
        for b,q in choices:
            if draw<q:break
            draw-=q
        matching[coords[a]]=coords[b];matching[coords[b]]=coords[a]
        rem^=(1<<a)|(1<<b)
    return matching,total

def edges(w,n):
    vertices=[(r,c) for r in range(w) for c in range(n)];index={v:i for i,v in enumerate(vertices)}
    es=[]
    for i,(r,c) in enumerate(vertices):
        for dr,dc in [(1,0),(0,1),(1,-1)]:
            q=(r+dr,c+dc)
            if q in index:es.append(tuple(sorted((i,index[q]))))
    return vertices,sorted(es)

def route(w,n,matching,cases):
    windows={3:6,4:7,5:6,6:5};bases={3:{0:6},4:{0:6,1:5},5:{0:4},6:{0:4,1:3}}
    b=bases[w][n%2];offset=0;steps=[]
    def apply(case,offset):
        length=case['length'];vs,es=edges(w,length);eid={e:i for i,e in enumerate(es)}
        masks=[int(t,16) for t in case['matchings']];lookup={m:i for i,m in enumerate(masks)}
        mask=0
        for i,(r,c) in enumerate(vs):
            mate=matching[r,c+offset]
            if 0<=mate[0]<w and offset<=mate[1]<offset+length:
                j=mate[0]*length+mate[1]-offset
                if i<j:mask|=1<<eid[i,j]
        state=lookup[mask]
        while case['parent'][state]!=-1:
            parent=case['parent'][state];newmask=masks[parent];difference=mask^newmask
            removed=[];added=[]
            for j,(a,bv) in enumerate(es):
                if not difference>>j&1:continue
                aa=(vs[a][0],vs[a][1]+offset);bb=(vs[bv][0],vs[bv][1]+offset)
                (removed if mask>>j&1 else added).append((aa,bb))
            assert len(removed)==len(added)==2
            for a,bv in removed:
                assert matching[a]==bv and matching[bv]==a
                del matching[a];del matching[bv]
            for a,bv in added:
                assert a not in matching and bv not in matching
                matching[a]=bv;matching[bv]=a
            steps.append({'removed':removed,'added':added})
            mask=newmask;state=parent
    while n-offset>b:
        L=windows[w];removed=[]
        for r in range(w):
            mate=matching[r,offset+L-1]
            if mate[1]>=offset+L:removed.append(r)
        case=cases['peel',w,L,tuple(removed)];apply(case,offset)
        assert all(matching[r,offset]==(r,offset+1) for r in range(w));offset+=2
    apply(cases['base',w,b,()],offset)
    return steps

def replay(w,n,initial,steps):
    m={}
    for a,b in initial:a=tuple(a);b=tuple(b);m[a]=b;m[b]=a
    for step in steps:
        removed=[tuple(map(tuple,e)) for e in step['removed']];added=[tuple(map(tuple,e)) for e in step['added']]
        assert len({v for e in removed for v in e})==4
        assert {v for e in removed for v in e}=={v for e in added for v in e}
        assert set(removed).isdisjoint(added)
        for a,b in removed:assert m[a]==b and m[b]==a;del m[a];del m[b]
        for a,b in added:
            assert (b[0]-a[0],b[1]-a[1]) in {(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)}
            assert a not in m and b not in m;m[a]=b;m[b]=a
        assert len(m)==w*n
    expected={}
    for r in range(w):
        for c in range(0,n-1,2):expected[r,c]=(r,c+1);expected[r,c+1]=(r,c)
    if n%2:
        for r in range(0,w,2):expected[r,n-1]=(r+1,n-1);expected[r+1,n-1]=(r,n-1)
    assert m==expected

if __name__=='__main__':
    data=json.loads((ROOT/'results/strip_certificate.json').read_text())
    cases={(c['kind'],c['width'],c['length'],tuple(c['removed_rows'])):c for c in data['cases']}
    rng=random.Random(6117);results=[]
    for w,n in [(3,100),(4,101),(5,100),(6,101)]:
        matching,count=sample(w,n,rng);initial=sorted((a,b) for a,b in matching.items() if a<b)
        steps=route(w,n,matching,cases);replay(w,n,initial,steps)
        results.append({'width':w,'length':n,'perfect_matching_count':str(count),
            'flips':len(steps),'initial':initial,'steps':steps,'replay_verified':True})
        print(json.dumps({'width':w,'length':n,'flips':len(steps),'replay_verified':True}),flush=True)
    (ROOT/'results/route_examples.json').write_text(json.dumps(results,separators=(',',':'))+'\n')
