from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline,PchipInterpolator,Akima1DInterpolator
from parse_data import read_curves
from correction import StructureModel,data_shells,pole_structure
R=Path(__file__).parent
obs=sorted(read_curves(R/'reference_data/rodare_5025/Annalen_Fig5a.txt'),key=lambda c:c.N)
train=obs[1];test=obs[2];x,_=data_shells(train,34)
model=StructureModel(np.r_[0,x],np.r_[0,train.y],50,1)
pchip=PchipInterpolator(np.r_[0,x],np.r_[0,train.y])
akima=Akima1DInterpolator(np.r_[0,x],np.r_[0,train.y])
q=np.linspace(0,5,1001)
fig,axes=plt.subplots(2,1,figsize=(7,7),sharex=True,gridspec_kw={'height_ratios':[2,1]})
for c in obs:
 axes[0].errorbar(c.x,c.y,c.err,fmt='.',ms=3,label=c.title)
axes[0].plot(q,model(q),lw=1,label='cubic fit to N=34')
axes[0].set_ylabel('S(q)');axes[0].legend()
for name,fn in [('cubic',model),('PCHIP',pchip),('Akima',akima)]:
 axes[1].errorbar(test.x,test.y-fn(test.x),test.err,fmt='.-',ms=3,lw=.7,label=name)
axes[1].axhline(0,c='k',lw=.7);axes[1].set_xlim(0,5);axes[1].set_xlabel('q / k_F')
axes[1].set_ylabel('N=70 minus N=34 fit');axes[1].legend()
fig.suptitle('Strong-coupling holdout: r_s=50, theta=1')
fig.tight_layout();fig.savefig(R/'results/strong_holdout.png',dpi=170)
# Quadrature-weighted heldout residual by shell.
xx,d=data_shells(test,70)
for name,fn in [('cubic',model),('PCHIP',pchip),('Akima',akima)]:
 weight=d/(np.sqrt(2)*70*xx)
 res=weight*(test.y-fn(xx))
 print(name,'total',sum(res),'lowq',sum(res[xx<1]),'peak',sum(res[(xx>=2)&(xx<3.5)]))
 idx=np.argsort(-abs(res))[:8]
 print([(round(float(xx[i]),3),round(float(res[i]),7)) for i in idx])
