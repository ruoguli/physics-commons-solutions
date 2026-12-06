"""Check the genuine absorption/population pole of the ideal cubic kernel.

This is distinct from an undefined Coulomb value at spatial momentum zero.
The calculation uses the exact collinear transverse reduction of the 3D gas.
"""
import functools,json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from validate import Continuum,cjson

ROOT=Path(__file__).resolve().parents[1]
c=Continuum(N=500)
k,omega=1.1,1.3
pstar=c.m*omega/k-k/2
d=c.occ(pstar)-c.occ(pstar+k)
leading=1j*np.pi*c.m/abs(k)*d


def adaptive_kernel(inputs):
    size=len(inputs);full=(1<<size)-1
    sums={mask:(sum(inputs[j][0] for j in range(size) if mask>>j&1),
                sum(inputs[j][1] for j in range(size) if mask>>j&1)) for mask in range(full+1)}
    points=set()
    for mask in range(1,full+1):
        K,z=sums[mask]
        if abs(K)<1e-14:continue
        for shift in range(full+1):
            if mask&shift:continue
            p=c.m*z.real/K-K/2-sums[shift][0]
            if -12<p<12:points.add(p)
    def func(p):
        @functools.lru_cache(None)
        def rec(mask,shift):
            pp=p+sums[shift][0]
            if mask==0:return c.occ(pp)
            K,z=sums[mask];rhs=0j
            for j in range(size):
                b=1<<j
                if mask&b:rhs+=rec(mask^b,shift)-rec(mask^b,shift|b)
            return rhs/(z-(2*pp*K+K*K)/(2*c.m))
        return rec(full,0)
    val,err=quad(func,-12,12,points=sorted(points),complex_func=True,
                 epsabs=2e-8,epsrel=2e-9,limit=1000)
    return val,err

rows=[]
for eta in [.12,.06,.03,.015,.0075,.00375]:
    q=(k,omega+1j*eta);qb=(-k,-omega+1j*eta)
    z,err=adaptive_kernel((q,q,qb))
    row={'eta':eta,'Z':cjson(z),'eta_squared_Z':cjson(eta**2*z),
         'relative_error_to_leading':float(abs(eta**2*z-leading)/abs(leading)),
         'quadrature_error':cjson(err)}
    rows.append(row);print(row,flush=True)
assert rows[-1]['relative_error_to_leading']<.025
out={'parameters':{'k':k,'omega':omega,'T':c.T,'mu':c.mu,'m':c.m,'spin':c.spin},
     'analytic_limit_eta_squared_Z':cjson(leading),
     'imaginary_linear_boundary':float(-leading.imag),'rows':rows,
     'claim':'Z = -i Im(L_R)/eta^2 + O(eta^-1), for equal input regulators and omega != 0.'}
(ROOT/'results/secular.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: finite-temperature continuum cubic kernel has a genuine population pole.',flush=True)

# At strictly zero real frequency the eta^-2 residue vanishes, but an eta^-1
# Bragg-degeneracy contribution remains in the thermodynamic collisionless gas.
static_leading=c.spin*c.m**2/(4*np.pi*k)/(1+np.exp((k*k/(8*c.m)-c.mu)/c.T))
static_rows=[]
for eta in [.06,.03,.015,.0075,.00375]:
    z,err=adaptive_kernel(((k,1j*eta),(k,1j*eta),(-k,1j*eta)))
    row={'eta':eta,'Z':cjson(z),'eta_Z':cjson(eta*z),
         'relative_error_to_leading':float(abs(eta*z-static_leading)/abs(static_leading)),
         'quadrature_error':cjson(err)}
    static_rows.append(row);print('Static',row,flush=True)
assert static_rows[-1]['relative_error_to_leading']<.025
out['static']={'analytic_limit_eta_Z':float(static_leading),'rows':static_rows,
               'claim':'At omega=0, Z = spin*m^2*f_FD(k^2/(8m))/(4*pi*k*eta) + O(1).'}
(ROOT/'results/secular.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: distinct continuum static population pole is also confirmed.',flush=True)
