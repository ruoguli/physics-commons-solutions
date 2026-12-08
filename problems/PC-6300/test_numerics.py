"""Independent numerical checks of normalization, Ewald signs, and scaling."""
from math import pi,sqrt
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy.special import zeta
from correction import MADELUNG,Z_SQUARE_2,shell_table,madelung_constant,StructureModel,pole_structure,data_shells
from parse_data import read_curves

out={}
# Split-parameter invariance tests real and reciprocal contributions separately.
c=[madelung_constant(a,max_index=16) for a in [0.7,1.0,sqrt(pi),2.5,4.0]]
assert np.ptp(c)<2e-13
out['madelung_by_alpha']=c
mp.mp.dps=40
z2=4*mp.zeta(2)*mp.catalan
assert abs(float(z2)-Z_SQUARE_2)<1e-14
out['square_zeta_2']=str(z2)
# A Gaussian test structure factor with analytic continuum energy.
# S(x)=1-exp(-x^2)+a*x*exp(-x^2); q^2 coefficient b=1.
a=0.7
vinf=(-sqrt(pi)/2+a/2)/sqrt(2)
z3=float(4*mp.zeta(mp.mpf('1.5'))*mp.dirichlet(mp.mpf('1.5'),[0,1,0,-1]))
pred=z3/(4*pi**1.5)
vals=[]
for N in [64,256,1024,4096]:
    k=sqrt(2*pi/N);z,d=shell_table(int((12/k)**2));x=k*np.sqrt(z)
    h=(-1+a*x)*np.exp(-x*x)
    vn=float(np.sum(d*h/x)/(sqrt(2)*N)+MADELUNG/(2*sqrt(pi*N)))
    delta=vinf-vn
    bcoef=(delta-a/(sqrt(2)*N))*N**1.5
    vals.append(dict(N=N,delta=delta,scaled_remainder=bcoef,expected=pred))
assert abs(vals[-1]['scaled_remainder']/pred-1)<0.0003
out['gaussian_asymptotic']=vals
# Exact origin slope, positive temperatures and broad plasma crossover.
slopes=[]
for rs,theta in [(0.5,4),(4,1),(50,1),(30,0.5)]:
    ratio=float(pole_structure(1e-12,rs,theta)/1e-12)
    expected=theta/(sqrt(2)*rs)
    assert abs(ratio/expected-1)<2e-10
    slopes.append([rs,theta,ratio,expected])
out['origin_slopes']=slopes
# Check the table implementation independently against known Gaussian integral
# and direct reciprocal sum. This tests the integrator, not physical PIMC.
x=np.linspace(0,12,2401);y=1+(-1+a*x)*np.exp(-x*x)
# Set rs,theta so the imposed slope equals a.
model=StructureModel(x,y,1,a*sqrt(2),tail_coefficient=0)
assert abs(model.continuum()-vinf)<2e-9
for N in [14,34,70]:
    k=sqrt(2*pi/N);z,d=shell_table(int((12/k)**2));q=k*np.sqrt(z)
    vn=float(np.sum(d*(-1+a*q)*np.exp(-q*q)/q)/(sqrt(2)*N)+MADELUNG/(2*sqrt(pi*N)))
    assert abs(model.finite(N)-vn)<2e-9
out['analytic_model_integral_error']=model.continuum()-vinf
# Every scalar S(q) curve used in the five independent theory comparisons.
for suffix in 'abcef':
    for c in read_curves(Path(__file__).parent/f'reference_data/rodare_4982/2D_Fig2{suffix}.txt'):
        if c.N:data_shells(c,c.N)
out['selected_data_shell_inventories']='complete through each final shell'
print(json.dumps(out,indent=2))
(Path(__file__).parent/'results/numerical_checks.json').write_text(json.dumps(out,indent=2)+'\n')
