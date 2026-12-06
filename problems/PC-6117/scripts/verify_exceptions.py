#!/usr/bin/env python3
"""Independent tiny-graph check using pair-of-dimer rewiring, not cycle lists."""
import itertools,json
from pathlib import Path

def check(w,n):
    verts=tuple(itertools.product(range(w),range(n)))
    def adjacent(a,b):return (b[0]-a[0],b[1]-a[1]) in {(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)}
    edges={tuple(sorted((a,b))) for a,b in itertools.combinations(verts,2) if adjacent(a,b)}
    def enum(rem):
        if not rem:yield frozenset();return
        a=min(rem)
        for b in sorted(rem-{a}):
            e=tuple(sorted((a,b)))
            if e in edges:
                for m in enum(rem-{a,b}):yield m|{e}
    states=set(enum(set(verts)));unseen=set(states);sizes=[];representatives=[]
    while unseen:
        first=min(unseen,key=lambda m:sorted(m));unseen.remove(first);todo=[first];size=0
        while todo:
            m=todo.pop();size+=1
            for e,f in itertools.combinations(m,2):
                a,b=e;c,d=f
                for candidate in [((a,c),(b,d)),((a,d),(b,c))]:
                    new=frozenset(tuple(sorted(g)) for g in candidate)
                    if new<=edges:
                        q=(m-{e,f})|new
                        assert q in states
                        if q in unseen:unseen.remove(q);todo.append(q)
        sizes.append(size);representatives.append(sorted(first))
    return {'width':w,'length':n,'matching_count':len(states),'component_sizes':sorted(sizes),
            'component_representatives':representatives}
if __name__=='__main__':
    rs=[check(3,4),check(4,4)]
    if rs[0]['component_sizes']!=[1,14] or rs[1]['component_sizes']!=[3,3,50]:raise ValueError('Unexpected classification')
    root=Path(__file__).resolve().parents[1]
    (root/'results/exception_verification.json').write_text(json.dumps(rs,indent=2)+'\n')
    print(json.dumps({'local_exception_check_valid':True,'components':{f'{r["width"]}x{r["length"]}':r['component_sizes'] for r in rs}}))
