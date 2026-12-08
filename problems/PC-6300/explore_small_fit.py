"""Cross-size test with a model fitted exclusively to the smaller PIMC cell."""
from pathlib import Path
import csv
import numpy as np
from scipy.interpolate import CubicSpline
from parse_data import read_curves
from correction import StructureModel,residual_estimate,data_shells
R=Path(__file__).parent
rows=[]
for suffix,rs,theta in [('a',1,4),('b',4,4),('c',10,4),('e',4,1),('f',10,1)]:
 cs=read_curves(R/f'reference_data/rodare_4982/2D_Fig2{suffix}.txt')
 obs=sorted([c for c in cs if c.N],key=lambda c:c.N);train=obs[0];test=obs[1]
 for name in ['HNC','STLS']:
  ref=next(c for c in cs if c.title==name);base=StructureModel(ref.x,ref.y,rs,theta)
  x,deg=data_shells(train,train.N)
  # Smooth return to the reference after the last measured small-cell point.
  extra=np.arange(x[-1]+0.1,20,0.1)
  xx=np.r_[0,x,extra,20];yy=np.r_[0,train.y,base(extra),base(20)]
  model=StructureModel(xx,yy,rs,theta,tail_coefficient=base.c3)
  commonQ=min(train.x[-1],test.x[-1]);vals=[]
  for c in obs:
   res,diag,worst=residual_estimate(c,c.N,model,Q=commonQ)
   vals.append((model.finite(c.N)+res,model.continuum()+res,diag,worst))
  row=dict(rs=rs,theta=theta,tail_reference=name,trainN=train.N,testN=test.N,
           raw_gap=vals[1][0]-vals[0][0],corrected_gap=vals[1][1]-vals[0][1],
           diag=np.hypot(vals[1][2],vals[0][2]),worst=np.hypot(vals[1][3],vals[0][3]),
           delta1=model.delta(train.N),delta2=model.delta(test.N))
  rows.append(row);print(row)
with (R/'results/smallfit_validation_exploratory.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
