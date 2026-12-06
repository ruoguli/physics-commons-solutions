#!/usr/bin/env python3
"""Produce exhaustive finite witnesses for the strip induction theorem."""
import json
from collections import deque
from pathlib import Path
from triangular_search import graph
ROOT=Path(__file__).resolve().parents[1]
WINDOWS={3:6,4:7,5:6,6:5}
BASES={3:[6],4:[5,6],5:[4],6:[3,4]}

def build_case(w,n,removed_rows,kind):
    vs,es,cs,_=graph(w,n);eid={e:i for i,e in enumerate(es)}
    removed={r*n+n-1 for r in removed_rows};active=set(range(w*n))-removed
    inc=[[] for _ in vs]
    for i,(a,b) in enumerate(es):inc[a].append((b,i));inc[b].append((a,i))
    def enum(rem,mask):
        if not rem:yield mask;return
        a=(rem&-rem).bit_length()-1
        for b,i in inc[a]:
            if rem>>b&1:yield from enum(rem^(1<<a)^(1<<b),mask|(1<<i))
    ms=sorted(enum(sum(1<<a for a in active),0));index={a:i for i,a in enumerate(ms)}
    moves=[sum(1<<i for i in c) for c in cs if all(v in active for i in c for v in es[i])]
    if kind=='peel':
        target=sum(1<<eid[(r*n,r*n+1)] for r in range(w))
        roots=[i for i,m in enumerate(ms) if m&target==target]
    else:
        canonical=[(r*n+c,r*n+c+1) for r in range(w) for c in range(0,n-1,2)]
        if n%2:canonical += [(r*n+n-1,(r+1)*n+n-1) for r in range(0,w,2)]
        target=sum(1<<eid[e] for e in canonical);roots=[index[target]]
    parent=[None]*len(ms);dist=[None]*len(ms);queue=deque(roots)
    for i in roots:parent[i]=-1;dist[i]=0
    while queue:
        i=queue.popleft();a=ms[i]
        for q in moves:
            if (a&q).bit_count()!=2:continue
            j=index[a^q]
            if parent[j] is None:parent[j]=i;dist[j]=dist[i]+1;queue.append(j)
    assert None not in parent,(w,n,removed_rows,kind)
    return {'kind':kind,'width':w,'length':n,'removed_rows':removed_rows,
        'target':format(target,'x'),'matchings':[format(m,'x') for m in ms],
        'parent':parent,'distance':dist,'maximum_distance':max(dist),'root_count':len(roots)}

def main():
    data={'format':'pc6117-strip-certificate-v1','cases':[]};summary=[]
    for w,n in WINDOWS.items():
        cases=[]
        for s in range(1<<w):
            rows=[r for r in range(w) if s>>r&1]
            if len(rows)%2!=(w*n)%2:continue
            c=build_case(w,n,rows,'peel');data['cases'].append(c);cases.append(c)
        summary.append({'width':w,'window':n,'boundary_cases':len(cases),
            'total_matchings':sum(len(c['matchings']) for c in cases),
            'peeling_distance':max(c['maximum_distance'] for c in cases)})
        print(summary[-1],flush=True)
    for w,ns in BASES.items():
        for n in ns:
            c=build_case(w,n,[],'base');data['cases'].append(c)
            print('base',w,n,len(c['matchings']),c['maximum_distance'],flush=True)
    (ROOT/'results/strip_certificate.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
    (ROOT/'results/certificate_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
if __name__=='__main__':main()
