"""Independent Gaussian-regulated check of the established 2D N^(-5/4) law."""
from pathlib import Path
import json
import numpy as np
import mpmath as mp
from scipy.special import gamma
from correction import shell_table,MADELUNG

mp.mp.dps=45
s=mp.mpf(5)/4
z=4*mp.zeta(s)*mp.dirichlet(s,[0,1,0,-1])
C=-mp.sqrt(2)*mp.gamma(s)/mp.gamma(-mp.mpf(1)/4)*z
z3=4*mp.zeta(mp.mpf('1.5'))*mp.dirichlet(mp.mpf('1.5'),[0,1,0,-1])
coefficient_q2=float(z3/(4*mp.pi**mp.mpf('1.5')))
a=.7
coefficient=float(-2*a/(2*mp.pi)**s*mp.gamma(s)/mp.gamma(-mp.mpf(1)/4)*z)
# S(x)=1-exp(-x^2)+a*x^(3/2)*exp(-x^2); leading coefficient a,
# next coefficient b=1, and a physical integrable ultraviolet decay.
continuum=(-np.sqrt(np.pi)/2+a*gamma(1.25)/2)/np.sqrt(2)
rows=[]
for N in [64,256,1024,4096]:
 k=np.sqrt(2*np.pi/N);q2,multiplicity=shell_table(int((12/k)**2));x=k*np.sqrt(q2)
 finite=np.sum(multiplicity*(-1+a*x**1.5)*np.exp(-x*x)/x)/(np.sqrt(2)*N)+MADELUNG/(2*np.sqrt(np.pi*N))
 delta=continuum-finite
 value=(delta-coefficient_q2/N**1.5)*N**1.25
 rows.append(dict(N=N,delta=float(delta),scaled_after_q2_subtraction=float(value),expected=coefficient))
assert abs(rows[-1]['scaled_after_q2_subtraction']/coefficient-1)<.001
out=dict(C_square=str(C),square_zeta_5_over_4=str(z),gaussian_check=rows,
         interpretation='Zero-temperature quadrature check only; not validation of finite-temperature PIMC extrapolation.')
p=Path(__file__).resolve().parent/'results/zero_temperature_coefficient_check.json'
p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
