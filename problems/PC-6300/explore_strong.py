"""Held-out strong-coupling validation: model trained only on the smaller cell."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import CubicSpline
from parse_data import read_curves
from correction import StructureModel,residual_estimate,data_shells
R=Path(__file__).parent
obs=sorted(read_curves(R/'reference_data/rodare_5025/Annalen_Fig5a.txt'),key=lambda c:c.N)
rows=[]
for trainN in [14,34]:
 train=next(c for c in obs if c.N==trainN)
 x,d=data_shells(train,trainN)
 # No large-cell observations enter the fit. Bound origin slope with plasma ref.
 for tailQ in [4.5,5.5,6.5] if trainN==34 else [6.5,8.0,10.0]:
  use=x<tailQ
  xx=np.r_[0,x[use],20.0];yy=np.r_[0,train.y[use],1.0]
  model=StructureModel(xx,yy,50,1,tail_coefficient=0)
  # Do not extrapolate cubic splines across 6 to 20: add analytic tail nodes.
  xx=np.r_[0,x[use],np.arange(x[use][-1]+0.2,20.0,0.2),20.0]
  yy=np.r_[0,train.y[use],np.ones(len(xx)-len(x[use])-1)]
  model=StructureModel(xx,yy,50,1,tail_coefficient=0)
  vals=[]
  for c in obs:
   if c.N<trainN:continue
   res,diag,worst=residual_estimate(c,c.N,model,Q=4.5)
   vals.append(dict(N=c.N,v=model.finite(c.N)+res,corr=model.continuum()+res,
                    delta=model.delta(c.N),diag=diag,worst=worst))
  gap=vals[-1]['corr']-vals[0]['corr'];raw=vals[-1]['v']-vals[0]['v']
  rows.append(dict(trainN=trainN,tailQ=tailQ,values=vals,gap=gap,raw_gap=raw))
  print('train',trainN,'tail',tailQ,'raw_gap',raw,'corr_gap',gap,'deltas',[v['delta'] for v in vals],
        'diag,max',np.hypot(vals[0]['diag'],vals[-1]['diag']),np.hypot(vals[0]['worst'],vals[-1]['worst']))
(R/'results/strong_validation_exploratory.json').write_text(json.dumps(rows,indent=2)+'\n')
