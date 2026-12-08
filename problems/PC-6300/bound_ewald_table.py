"""Conservative analytic bound on cubic interpolation of the regular Coulomb sum.
Floating-point evaluation is reported separately; this is not interval arithmetic.
"""
import numpy as np,json
from pathlib import Path
M=512;h=.5/M;D=.5+2*h;K=100
z=np.arange(-K,K+1)
x,y=np.meshgrid(z,z,indexing='ij');mask=(x!=0)|(y!=0)
d2=np.maximum(abs(x)-D,0)**2+np.maximum(abs(y)-D,0)**2
finite=float(np.sum(d2[mask]**(-2.5)))
# Group tail by max norm k. 8k sites and distance >= k-D.
# f(t)=t/(t-D)^5 decreasing on t>D. Sum_{k=K+1}∞ f(k)<=∫_K∞f(t)dt.
tail=8*(1/(3*(K-D)**3)+D/(4*(K-D)**4))
M4=24*(finite+tail)
# 1D four-point Lagrange remainder: (9/16)/24=3/128.
# Tensor product interpolation: Lebesgue constant <=5/4.
bound=(1+5/4)*3/128*h**4*M4
result=dict(M=M,h=h,domain_half_width=D,lattice_sum_upper=finite+tail,
            derivative_bound=M4,interpolation_bound_L_times_V=bound,
            energy_bound_reduced_per_particle={str(N):(N-1)*bound/(2*np.sqrt(np.pi*N)) for N in [14,34,54,70,100]},
            caveat='Analytic conservative bound evaluated with ordinary doubles, not an interval-certified proof. Ewald truncation and floating point added separately.')
p=Path(__file__).parent/'results/ewald_table_bound.json';p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
