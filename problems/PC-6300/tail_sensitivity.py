"""Sensitivity of corrections to tabulated ultraviolet tails and interpolation."""
from pathlib import Path
import numpy as np,json
from correction import StructureModel
from parse_data import read_curves
R=Path(__file__).parent
out=[]
for suffix,rs,theta in [('a',1,4),('b',4,4),('c',10,4),('e',4,1),('f',10,1)]:
 cs=read_curves(R/f'reference_data/rodare_4982/2D_Fig2{suffix}.txt')
 for name in ['HNC','STLS','RPA']:
  c=next(c for c in cs if c.title==name)
  for cut in [10,15,20]:
   use=c.x<=cut
   for tail in ['matched','zero','nonnegative']:
    coeff={'matched':None,'zero':0,'nonnegative':max(0,(1-c.y[use][-1])*cut**3)}[tail]
    m=StructureModel(c.x[use],c.y[use],rs,theta,tail_coefficient=coeff)
    out.append(dict(rs=rs,theta=theta,theory=name,cut=cut,tail=tail,
     energy=m.continuum(),d14=m.delta(14),d34=m.delta(34),d54=m.delta(54),d70=m.delta(70)))
for rs,theta in [(1,4),(4,4),(10,4),(4,1),(10,1)]:
 rows=[r for r in out if r['rs']==rs and r['theta']==theta and r['theory']=='HNC']
 print(rs,theta,{key:float(np.ptp([r[key] for r in rows])) for key in ['energy','d14','d34','d54','d70']})
(R/'results/tail_sensitivity.json').write_text(json.dumps(out,indent=2)+'\n')
