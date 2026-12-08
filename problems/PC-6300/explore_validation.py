from pathlib import Path
import csv,json
import numpy as np
from correction import StructureModel,residual_estimate
from parse_data import read_curves

ROOT=Path(__file__).parent
OUT=ROOT/'results';OUT.mkdir(exist_ok=True)
rows=[]
for suffix,rs,theta in [('a',1,4),('b',4,4),('c',10,4),('e',4,1),('f',10,1)]:
    curves=read_curves(ROOT/f'reference_data/rodare_4982/2D_Fig2{suffix}.txt')
    obs=sorted([c for c in curves if c.N],key=lambda c:c.N)
    commonQ=min(c.x[-1] for c in obs)
    for theory in ['HNC','STLS','RPA']:
        ref=next(c for c in curves if c.title==theory)
        model=StructureModel(ref.x,ref.y,rs,theta)
        for fraction in [0.75,0.875,1.0]:
            Q=commonQ*fraction
            item=[]
            for c in obs:
                res,diag,worst=residual_estimate(c,c.N,model,Q=Q)
                item.append(dict(N=c.N,v=model.finite(c.N)+res,corr=model.continuum()+res,
                    delta=model.delta(c.N),sigma_diag=diag,sigma_worst=worst))
            rawgap=item[1]['v']-item[0]['v'];gap=item[1]['corr']-item[0]['corr']
            leadinggap=rawgap+theta/(2*rs)*(1/item[1]['N']-1/item[0]['N'])
            rows.append(dict(rs=rs,theta=theta,theory=theory,Q=Q,N1=item[0]['N'],N2=item[1]['N'],
                raw_gap=rawgap,leading_gap=leadinggap,corrected_gap=gap,
                sigma_diag=np.hypot(item[0]['sigma_diag'],item[1]['sigma_diag']),
                sigma_worst=np.hypot(item[0]['sigma_worst'],item[1]['sigma_worst']),
                delta1=item[0]['delta'],delta2=item[1]['delta'],
                v1=item[0]['v'],v2=item[1]['v'],corr1=item[0]['corr'],corr2=item[1]['corr']))
            if fraction==1.0:
                print(f'rs={rs:2g} theta={theta} {theory:4s} Ns={item[0]["N"]},{item[1]["N"]} '
                    f'raw={rawgap:+.6f} leading={leadinggap:+.6f} corrected={gap:+.6f} '
                    f'diag={rows[-1]["sigma_diag"]:.6f} max={rows[-1]["sigma_worst"]:.6f} '
                    f'delta={item[0]["delta"]:.6f},{item[1]["delta"]:.6f}')
with (OUT/'dielectric_validation.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
