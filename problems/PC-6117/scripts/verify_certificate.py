#!/usr/bin/env python3
"""Independent, standard-library-only verification of PC-6117 strip certificates.

Imports no code from the search/generator. Completeness follows from an exact
perfect-matching count, distinct valid witnesses, and equality of cardinalities.
Only the claimed parent moves are checked; searching the whole flip graph is
unnecessary. This is NOT the official Physics Commons Lean checker.
"""
import json,sys
from collections import Counter
from functools import lru_cache
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def require(p,msg):
    if not p:raise ValueError(msg)

def independent_graph(w,n):
    coords=[(r,c) for r in range(w) for c in range(n)]
    edges=[];adj=[0]*len(coords)
    for a,(r,c) in enumerate(coords):
        for b in range(a+1,len(coords)):
            s,t=coords[b]
            if (s-r,t-c) in {(1,0),(0,1),(1,-1)}:
                edges.append((a,b));adj[a]|=1<<b;adj[b]|=1<<a
    return edges,adj

def verify(data,verbose=True):
    require(data['format']=='pc6117-strip-certificate-v1','format')
    windows={3:6,4:7,5:6,6:5};bases={3:[6],4:[5,6],5:[4],6:[3,4]}
    expected={('peel',w,n,s) for w,n in windows.items() for s in range(1<<w)
              if s.bit_count()%2==(w*n)%2}
    expected|={('base',w,n,0) for w,ns in bases.items() for n in ns}
    seen=set();total=0;summary=[];graphs={}
    for case in data['cases']:
        kind,w,n=case['kind'],case['width'],case['length']
        rows=case['removed_rows'];require(rows==sorted(set(rows)),'duplicate/unordered ports')
        s=sum(1<<r for r in rows);key=(kind,w,n,s)
        require(key in expected and key not in seen,'case missing, extra, or duplicate');seen.add(key)
        if (w,n) not in graphs:graphs[w,n]=independent_graph(w,n)
        edges,adj=graphs[w,n];edge_index={e:i for i,e in enumerate(edges)}
        full=(1<<(w*n))-1;deleted=sum(1<<(r*n+n-1) for r in rows);active=full^deleted
        @lru_cache(None)
        def count(rem):
            if not rem:return 1
            # Choice of vertex cannot change the exact count; choose minimum degree.
            vs=[a for a in range(w*n) if rem>>a&1]
            a=min(vs,key=lambda a:(adj[a]&rem).bit_count())
            choices=adj[a]&rem;result=0
            while choices:
                bit=choices&-choices;choices^=bit
                result+=count(rem^(1<<a)^bit)
            return result
        exact_count=count(active)
        masks=[int(h,16) for h in case['matchings']]
        require(len(masks)==len(set(masks))==exact_count,'incomplete/duplicate matching catalogue')
        for mask in masks:
            require(0<=mask<(1<<len(edges)),'edge bits out of range');covered=0
            for i,(a,b) in enumerate(edges):
                if not(mask>>i&1):continue
                bits=(1<<a)|(1<<b)
                require(not covered&bits,'witness is not a matching');covered|=bits
            require(covered==active,'witness does not cover precisely the active vertices')
        wanted=[(r*n,r*n+1) for r in range(w)]
        if kind=='base':
            wanted=[(r*n+c,r*n+c+1) for r in range(w) for c in range(0,n-1,2)]
            if n%2:wanted += [(r*n+n-1,(r+1)*n+n-1) for r in range(0,w,2)]
        target=sum(1<<edge_index[e] for e in wanted)
        require(target==int(case['target'],16),'incorrect induction target')
        parents=case['parent'];dists=case['distance']
        require(len(parents)==len(dists)==len(masks),'parent arrays wrong length')
        roots=0
        for i,(p,d) in enumerate(zip(parents,dists)):
            require(type(p) is int and type(d) is int and d>=0,'invalid parent/distance')
            if p==-1:
                roots+=1;require(d==0,'root distance')
                require(masks[i]&target==target,'root does not clear first two columns')
                if kind=='base':require(masks[i]==target,'base root not canonical')
                continue
            require(0<=p<len(masks) and d==dists[p]+1,'parent does not decrease rank')
            delta=masks[i]^masks[p];require(delta.bit_count()==4,'parent move not four edges')
            changed=[edges[j] for j in range(len(edges)) if delta>>j&1]
            deg=Counter(v for e in changed for v in e)
            require(len(deg)==4 and set(deg.values())=={2},'parent difference not a 4-cycle')
        require(roots==case['root_count'],'root count')
        require(max(dists)==case['maximum_distance'],'maximum distance')
        total+=exact_count
        summary.append({'kind':kind,'width':w,'length':n,'removed_rows':rows,
                        'matchings':exact_count,'roots':roots,'max_distance':max(dists)})
    require(seen==expected,'missing cases')
    result={'local_certificate_valid':True,'official_lean_checker_run':False,
            'cases':len(seen),'perfect_matchings_verified':total,'case_summary':summary}
    if verbose:
        for w,n in windows.items():
            cs=[c for c in summary if c['kind']=='peel' and c['width']==w]
            print(f'peel width={w}, window={n}: {len(cs)} boundary cases, '
                  f'{sum(c["matchings"] for c in cs)} matchings, '
                  f'maximum distance {max(c["max_distance"] for c in cs)}')
        for c in summary:
            if c['kind']=='base':print('base',c)
    return result

if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'results/strip_certificate.json'
    result=verify(json.loads(path.read_text()))
    (ROOT/'results/independent_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='case_summary'},sort_keys=True))
