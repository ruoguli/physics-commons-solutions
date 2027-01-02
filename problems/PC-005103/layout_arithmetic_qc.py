"""Independent polynomial-root reconstruction of layout positions."""
import numpy as np

def rplus_ok(rp,rv,r0,ru):
    return rp<rv<r0<ru

for a,r0 in ((.9,3.),(.99,1.6)):
    omega=1.0/(r0**1.5+a)
    roots=np.roots([omega**2,0.,-(1-a*a*omega**2),2*(1-a*omega)**2])
    real=sorted(float(x.real) for x in roots if abs(x.imag)<1e-11 and x.real>0)
    print(f"a={a} r0={r0} omega={omega:.15f} light_roots={real}")
    l1,l2=real
    rv0=l1+.3*(r0-l1);rv1=l1+.6*(r0-l1);ru=r0+.9*(l2-r0)
    rp=1+np.sqrt(1-a*a)
    wt=.45*min(r0-rv0,ru-r0)
    print(f"rplus={rp:.15f} rv30={rv0:.15f} rv60={rv1:.15f} ru90={ru:.15f} wt={wt:.15f}")
    assert l1<r0<l2 and rplus_ok(rp,rv0,r0,ru)
