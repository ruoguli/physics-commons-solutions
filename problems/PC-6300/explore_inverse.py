"""Exploratory change of interpolation variable; fixed held-out N=70 data.
This is model development on a seen holdout, not a new blind validation.
"""
from pathlib import Path
import numpy as np,json
from scipy.interpolate import CubicSpline,PchipInterpolator,Akima1DInterpolator
from parse_data import read_curves
from correction import data_shells,pole_structure,taper
R=Path(__file__).parent
cs=sorted(read_curves(R/'reference_data/rodare_5025/Annalen_Fig5a.txt'),key=lambda c:c.N)
train,test=cs[1],cs[2];x,_=data_shells(train,34);xt,d=data_shells(test,70)
W=d/(np.sqrt(2)*70*xt)*taper(xt,4.5)
rows=[]
for kind in ['ratio','inverse','log','inv_subtract_pole']:
 for interp in ['cubic','pchip','akima']:
  p=pole_structure(x,50,1);pt=pole_structure(xt,50,1)
  if kind=='ratio':y=train.y/p
  if kind=='inverse':y=p/train.y
  if kind=='log':y=np.log(train.y/p)
  if kind=='inv_subtract_pole':y=1/train.y-1/p
  # Before first data node use unmodified pure pole except constant regular part.
  if kind=='inv_subtract_pole':
   xx=x;yy=y
  else:xx=np.r_[0,x];yy=np.r_[1 if kind!='log' else 0,y]
  if interp=='cubic':fn=CubicSpline(xx,yy,bc_type='natural')
  elif interp=='pchip':fn=PchipInterpolator(xx,yy)
  else:fn=Akima1DInterpolator(xx,yy,extrapolate=True)
  v=fn(xt)
  if kind=='ratio':pred=pt*v
  if kind=='inverse':pred=pt/v
  if kind=='log':pred=pt*np.exp(v)
  if kind=='inv_subtract_pole':pred=1/(1/pt+v)
  diff=test.y-pred
  gap=float(W@diff)
  row=dict(kind=kind,interpolation=interp,gap=gap,max_abs_structure_error=float(max(abs(diff))),
           peak_rms=float(np.sqrt(np.mean(diff[(xt>2)&(xt<3.3)]**2))))
  print(row);rows.append(row)
(R/'results/inverse_interpolation_exploratory.json').write_text(json.dumps(rows,indent=2)+'\n')
