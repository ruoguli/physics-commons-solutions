"""Illustrative numerical plot; rigorous inequalities are certified separately."""
from pathlib import Path
import json
from fractions import Fraction
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from search_examples import gen, spectral, evolve, tv, hit

root=Path(__file__).resolve().parents[1]
data=json.loads((root/'results/exact_certificate.json').read_text())
def numbers(key):return np.array([float(Fraction(s)) for s in data[key]])
pi,pf,pa=[numbers(k) for k in ['initial','target','auxiliary_stationary']]
Lf=gen(pf,numbers('conductances_final'));La=gen(pa,numbers('conductances_auxiliary'))
sf,sa=spectral(Lf,pf),spectral(La,pa)
eps=float(Fraction(data['epsilon']));tau=float(Fraction(data['auxiliary_duration']))
q=evolve(sa,pi,tau);direct_time=hit(sf,pi,pf,eps);two_time=tau+hit(sf,q,pf,eps)
times=np.linspace(0,2.1,800)
direct=[tv(evolve(sf,pi,t),pf) for t in times]
two=[tv(evolve(sa,pi,t) if t<tau else evolve(sf,q,t-tau),pf) for t in times]
fig,axes=plt.subplots(1,2,figsize=(10.4,4.1),layout='constrained')
ax=axes[0]
ax.semilogy(times,direct,label='Direct cooling',color='#536779',lw=2)
ax.semilogy(times,two,label='Pre-heat for 0.04, then cool',color='#ae3f23',lw=2)
ax.axhline(eps,color='#333333',ls=':',label='Tolerance 0.005')
ax.plot([direct_time,two_time],[eps,eps],'o',color='#333333',ms=4)
ax.annotate(f'{two_time:.3f}',(two_time,eps),xytext=(-17,-20),textcoords='offset points',fontsize=9)
ax.annotate(f'{direct_time:.3f}',(direct_time,eps),xytext=(0,10),textcoords='offset points',fontsize=9)
ax.set(xlabel='Total elapsed time',ylabel='Total-variation distance to target',title='The auxiliary time is included')
ax.legend(frameon=False,fontsize=8);ax.grid(alpha=.15)
ax=axes[1]
aux=np.linspace(0,.18,650)
objective=[tv(evolve(sf,evolve(sa,pi,t),direct_time-t),pf) for t in aux]
ax.plot(aux,objective,color='#ae3f23',lw=2)
ax.axhline(eps,color='#333333',ls=':',label='Direct distance at its deadline')
ax.scatter([tau],[tv(evolve(sf,q,direct_time-tau),pf)],color='#333333',s=23,zorder=3,label='Certified schedule: auxiliary time 0.04')
ax.set(xlabel='Auxiliary duration',ylabel='Distance at the direct completion time',title='A finite minimum test detects the speedup')
ax.legend(frameon=False,fontsize=8);ax.grid(alpha=.15)
fig.savefig(root/'results/cooling_example.pdf');fig.savefig(root/'results/cooling_example.png',dpi=180)
(root/'results/plot_values.json').write_text(json.dumps({'direct_time':direct_time,'two_stage_time':two_time,'auxiliary_duration':tau,'fractional_time_reduction':1-two_time/direct_time,'status':'numerical illustration; exact certificate is separate'},indent=2)+'\n')
print('Plot saved; direct time',direct_time,'two-stage time',two_time)
