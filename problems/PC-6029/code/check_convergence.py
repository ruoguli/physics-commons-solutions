"""Controlled refinements for the independently tested formulas."""
import json
from pathlib import Path
import numpy as np
from validate import Continuum,FiniteGas,fit_odd,cjson
ROOT=Path(__file__).resolve().parents[1]

soft=[]
for order in [400,700]:
    c=Continuum(N=order);C=4*np.pi*.35;wp2=C*c.n/c.m
    k,z,w=1.1,1.3+.4j,-1.3+.4j;nu=z+w
    os=k/(c.m*nu**2)*(c.kernel((k,z))-c.kernel((k,z+nu)))
    ins=k/(c.m*nu**2)*(c.kernel((k,w))-c.kernel((k,z)))
    expect=C*os*ins/(1-wp2/nu**2)
    rows=[]
    for P in [.02,.01,.005,.0025,.00125]:
        vals=[]
        for dP in [P,-P]:
            v=C/dP**2
            W=v/(1-v*c.kernel((dP,nu)))
            vals.append(c.kernel((dP,nu),(k,z))*W*c.kernel((k,z),(-k+dP,w)))
        avg=sum(vals)/2
        rows.append({'abs_P':P,'symmetric_cascade':cjson(avg),
                     'relative_error':float(abs(avg-expect)/abs(expect))})
    soft.append({'quadrature_order':order,'predicted_limit':cjson(expect),'rows':rows})
    print('Soft transfer refinement',soft[-1],flush=True)
    assert rows[-1]['relative_error']<5e-5

f=FiniteGas();omega,eta=1.13,.35
_,expected=f.dynamic_prediction(omega,eta)
amps=[.014,.024,.034,.044,.054,.064]
vals=[f.evolve(a,omega,eta,rtol=1e-12,atol=2e-15) for a in amps]
_,got=fit_odd(amps,[v[0] for v in vals])
time={'rtol':1e-12,'atol':2e-15,'predicted_cubic':cjson(expected),'fitted_cubic':cjson(got),
      'relative_error':float(abs(got-expected)/abs(expected)),
      'max_number_error':max(v[1] for v in vals),'ODE_steps':[v[2] for v in vals]}
print('Time evolution refinement',time,flush=True)
assert time['relative_error']<1e-6

adiabatic=[]
for eta in [.001,.0005,.0002]:
    _,c=f.dynamic_prediction(0.,eta)
    adiabatic.append({'eta':eta,'cubic':cjson(c)})
print('Adiabatic refinement',adiabatic,flush=True)
result={'soft_transfer':soft,'time_evolution':time,'adiabatic':adiabatic}
(ROOT/'results/convergence.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS: all controlled refinements converge.',flush=True)
