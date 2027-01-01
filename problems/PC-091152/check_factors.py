from pathlib import Path
import math
base_path=Path(__file__).with_name('gx1a.int')
base=[]
for line in base_path.read_text().splitlines():
    parts=line.split()
    if len(parts)==7 and all(p.lstrip('+-').isdigit() for p in parts[:6]):
        base.append((tuple(map(int,parts[:6])),float(parts[6])))
assert len(base)==195, len(base)
for name in ('ca48_low.int','ca48_high.int'):
    rows=[]
    for line in Path(__file__).with_name(name).read_text().splitlines():
        parts=line.split()
        if len(parts)==7 and all(p.lstrip('+-').isdigit() for p in parts[:6]):
            rows.append((tuple(map(int,parts[:6])),float(parts[6])))
    assert len(rows)==195, len(rows)
    assert [a for a,_ in rows]==[a for a,_ in base]
    factors=[v/b for (_,v),(_,b) in zip(rows,base)]
    assert all(math.isfinite(x) and .9-1e-6 <= x <= 1.1+1e-6 for x in factors)
    print(name, 'n=',len(rows),'factor range=',f'{min(factors):.6f}',f'{max(factors):.6f}','max |factor-1|=',f'{max(abs(x-1) for x in factors):.6f}')

# Rounded table chi-squared cross-check from issue #10021.
means=[0.0423,3.832,4.503,7.953,0.984,2.296,3.333,0.008,0.063,1.09,0.014]
errors=[None,0.15,0.15,0.15,0.15,0.15,0.15,0.001,0.003,0.28,0.005]
observed={
    'low':[0.0405,3.812,4.385,7.964,0.867,2.081,3.064,0.0060,0.0617,1.111,0.0150],
    'high':[0.0509,3.857,4.467,7.915,1.086,2.316,3.238,0.0062,0.0603,0.975,0.0131],
}
for name,qs in observed.items():
    terms=[]
    for q,m,e in zip(qs,means,errors):
        if e is None: e=0.0036 if q>m else 0.0041
        terms.append(((q-m)/e)**2)
    chi=sum(terms)
    assert chi <= 11.0, (name,chi)
    print(name,'rounded-table chi2=',f'{chi:.10f}')
