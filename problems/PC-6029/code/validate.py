"""Independent numerical checks for PC-6029; not an official problem checker."""
from __future__ import annotations
import json, math, itertools, functools, time
from pathlib import Path
import numpy as np
from scipy.special import expit
from scipy.integrate import solve_ivp
from scipy.optimize import root
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
mp.mp.dps = 45


def cjson(z):
    z = complex(z)
    return {'real': z.real, 'imag': z.imag}


def shift_matrix(dim, k):
    return np.diag(np.ones(dim-abs(k)), -k) if abs(k)<dim else np.zeros((dim, dim))


class FiniteGas:
    """Plane waves with a kinetic-energy cutoff and a twist avoiding degeneracy.

    A finite-basis consistency test, not an approximation certified for the 3D gas.
    Density and volume normalization in this test are both one.
    """
    def __init__(self, cutoff=5, twist=.19, temperature=.73, mu=1.17, coupling=.65):
        self.p = np.arange(-cutoff,cutoff+1)+twist
        self.e = self.p**2/2
        self.dim = len(self.e)
        self.T,self.mu,self.g=temperature,mu,coupling
        self.f=expit((mu-self.e)/temperature)
        self.N=float(self.f.sum())
        self.shifts={k:shift_matrix(self.dim,k) for k in range(-2*cutoff,2*cutoff+1)}
        self.delta=self.e[:,None]-self.e[None,:]
        self.modes=np.arange(1,2*cutoff+1)

    def density(self,rho,k):
        return np.trace(self.shifts[-k]@rho)

    def causal_matrix(self, inputs):
        @functools.lru_cache(None)
        def rec(mask):
            if mask==0: return np.diag(self.f).astype(complex)
            ids=[j for j in range(len(inputs)) if mask>>j&1]
            z=sum(inputs[j][1] for j in ids)
            rhs=np.zeros((self.dim,self.dim),dtype=complex)
            for j in ids:
                prev=rec(mask^(1<<j)); t=self.shifts[inputs[j][0]]
                rhs += t@prev-prev@t
            return rhs/(z-self.delta)
        return rec((1<<len(inputs))-1)

    def causal(self,*inputs):
        return self.density(self.causal_matrix(inputs),sum(q[0] for q in inputs))

    def eps(self,q):
        k,z=q
        return 1-self.g/k**2*self.causal(q) if k else 1.

    def dynamic_prediction(self,omega,eta):
        plus=(1,omega+1j*eta); minus=(-1,-omega+1j*eta)
        twice=(2,2*omega+2j*eta); out=(1,omega+3j*eta)
        z=self.causal(plus,plus,minus)
        cascade=self.causal(twice,minus)*(self.g/4/self.eps(twice))*self.causal(plus,plus)
        return self.causal(plus)/(2*self.eps(plus)),(z+cascade)/(16*self.eps(out)*self.eps(plus)**2*self.eps(minus))

    def static(self,*ks):
        # Fréchet derivatives by Hermite divided differences, including repeats.
        n=len(ks); T=mp.mpf(self.T); mu=mp.mpf(self.mu)
        @functools.lru_cache(None)
        def dd(nodes):
            es=[mp.mpf(self.e[j]) for j in nodes]
            if es[0]==es[-1]:
                f=1/(1+mp.exp((es[0]-mu)/T)); r=len(es)-1
                return [f,-f*(1-f)/T,f*(1-f)*(1-2*f)/(2*T*T),
                        -f*(1-f)*(1-6*f+6*f*f)/(6*T**3)][r]
            return (dd(nodes[1:])-dd(nodes[:-1]))/(es[-1]-es[0])
        result=mp.mpf('0')
        for start in range(self.dim):
            for perm in itertools.permutations(ks):
                nodes=[start]; valid=True
                for k in perm:
                    nxt=nodes[-1]+k
                    if not 0<=nxt<self.dim: valid=False; break
                    nodes.append(nxt)
                if valid:
                    nodes=tuple(sorted(nodes,key=lambda j:self.e[j]))
                    result+=dd(nodes)
        return float(result)

    def static_prediction(self):
        l=self.static(1); l2=self.static(2); l00=self.static(0)
        y00=self.static(1,-1); y10=self.static(1,0)
        z=self.static(1,1,-1); zn=z-2*y10*y00/l00
        eps=1-self.g*l; eps2=1-self.g*l2/4
        cascade=self.static(2,-1)*(self.g/4/eps2)*self.static(1,1)
        return {'linear':l/(2*eps),'cubic':(zn+cascade)/(16*eps**4),
                'cubic_without_number_correction':(z+cascade)/(16*eps**4),
                'L00':l00,'Y_k_zero':y10,'Y_k_minus_k':y00,
                'Z_grand':z,'Z_fixed_number':zn,'cascade':cascade}

    def thermal_solve(self,A):
        def unpack(x):
            h=np.diag(self.e.copy())
            for k,phi in zip(self.modes,x[:-1]):
                h+=phi*(self.shifts[k]+self.shifts[-k])
            eig,u=np.linalg.eigh(h)
            rho=(u*expit((x[-1]-eig)/self.T))@u.T
            dens=np.array([self.density(rho,k) for k in self.modes])
            return rho,dens
        def resid(x):
            rho,dens=unpack(x)
            ext=np.zeros(len(self.modes));ext[0]=A/2
            return np.r_[x[:-1]-ext-self.g/self.modes**2*dens, np.trace(rho)-self.N]
        guess=np.r_[np.zeros(len(self.modes)),self.mu]
        guess[0]=A/(2*(1-self.g*self.static(1)))
        sol=root(resid,guess,tol=1e-11)
        err=float(np.max(np.abs(resid(sol.x))))
        if err>1e-10: raise AssertionError((sol.message,err))
        rho,dens=unpack(sol.x)
        return float(dens[0]),err

    def adiabatic_solve(self,A):
        # Follow eigenstates with their INITIAL occupations; no thermal bath.
        fsorted=self.f[np.argsort(self.e)]
        def unpack(x):
            h=np.diag(self.e.copy())
            for k,phi in zip(self.modes,x):
                h+=phi*(self.shifts[k]+self.shifts[-k])
            eig,u=np.linalg.eigh(h)
            rho=(u*fsorted)@u.T
            return np.array([self.density(rho,k) for k in self.modes])
        def resid(x):
            ext=np.zeros(len(self.modes));ext[0]=A/2
            return x-ext-self.g/self.modes**2*unpack(x)
        guess=np.zeros(len(self.modes));guess[0]=A/(2*(1-self.g*self.static(1)))
        sol=root(resid,guess,tol=1e-11)
        if np.max(abs(resid(sol.x)))>1e-10:raise AssertionError(sol.message)
        return float(unpack(sol.x)[0])

    def evolve(self,A,omega,eta,rtol=1e-11,atol=2e-13):
        # Direct nonlinear Hartree evolution, independent of response recursion.
        t0=-25/eta
        shift_stack=np.stack([self.shifts[k] for k in self.modes])
        def rhs(t,r):
            rho=r.reshape((self.dim,self.dim))
            dens=np.einsum('kij,ij->k',shift_stack,rho)
            fields=self.g/self.modes**2*dens
            fields[0]+=A/2*np.exp((eta-1j*omega)*t)
            u=np.einsum('k,kij->ij',fields,shift_stack)
            h=np.diag(self.e)+u+u.conj().T
            return (-1j*(h@rho-rho@h)).ravel()
        sol=solve_ivp(rhs,(t0,0),np.diag(self.f).astype(complex).ravel(),
                      method='DOP853',rtol=rtol,atol=atol)
        if not sol.success: raise RuntimeError(sol.message)
        rho=sol.y[:,-1].reshape((self.dim,self.dim))
        return self.density(rho,1),float(abs(np.trace(rho)-self.N)),len(sol.t)


def fit_odd(amplitudes, values):
    # Fit n(A)/A = c1+c3 A^2+c5 A^4+c7 A^6 in a scaled variable.
    a=np.asarray(amplitudes);scale=max(a*a)
    coef=np.polynomial.polynomial.polyfit(a*a/scale,np.asarray(values)/a,3)
    return coef[0],coef[1]/scale


class Continuum:
    """Exact transverse reduction of collinear 3D parabolic-gas kernels."""
    def __init__(self,N=700,T=.8,mu=1.,m=1.,spin=2):
        self.T,self.mu,self.m,self.spin=T,mu,m,spin
        x,w=np.polynomial.legendre.leggauss(N)
        self.p=12*x;self.weights=12*w
        self.pref=spin*m*T/(4*np.pi**2)
        self.n=self.integrate(self.occ(self.p))
    def occ(self,p):
        return self.pref*np.logaddexp(0,(self.mu-p*p/(2*self.m))/self.T)
    def integrate(self,a): return np.sum(self.weights*a)
    def kernel(self,*inputs):
        full=(1<<len(inputs))-1
        @functools.lru_cache(None)
        def sums(mask):
            return (sum(inputs[j][0] for j in range(len(inputs)) if mask>>j&1),
                    sum(inputs[j][1] for j in range(len(inputs)) if mask>>j&1))
        @functools.lru_cache(None)
        def rec(mask,shift):
            p=self.p+sums(shift)[0]
            if mask==0:return self.occ(p)
            K,z=sums(mask);rhs=np.zeros_like(p,dtype=complex)
            for j in range(len(inputs)):
                b=1<<j
                if mask&b:rhs+=rec(mask^b,shift)-rec(mask^b,shift|b)
            return rhs/(z-(2*p*K+K*K)/(2*self.m))
        return self.integrate(rec(full,0))


def main():
    start=time.time(); gas=FiniteGas()
    plus=(1,1.13+.35j);minus=(-1,-1.13+.35j)
    population=gas.causal_matrix((plus,minus))
    ward={'zero_output_abs':float(abs(np.trace(population))),
          'nonzero_population_matrix_norm':float(np.linalg.norm(population)),
          'uniform_input_abs':float(abs(gas.causal(plus,(0,.41j)))),
          'cubic_uniform_input_abs':float(abs(gas.causal(plus,minus,(0,.41j))))}
    assert ward['zero_output_abs']<1e-12
    assert ward['uniform_input_abs']<1e-12 and ward['cubic_uniform_input_abs']<1e-12
    assert ward['nonzero_population_matrix_norm']>.01
    print('Ward identities',ward,flush=True)

    static=gas.static_prediction()
    amps=[.012,.022,.032,.042,.052,.062]
    results=[gas.thermal_solve(a) for a in amps]
    lin,cub=fit_odd(amps,[r[0] for r in results])
    static.update(fitted_linear=float(lin),fitted_cubic=float(cub),
                  relative_error=float(abs(cub-static['cubic'])/abs(static['cubic'])),
                  max_solver_residual=max(r[1] for r in results))
    assert static['relative_error']<2e-6
    assert abs(static['Y_k_zero']-static['Y_k_minus_k'])<1e-12
    print('Static diagonalization',static,flush=True)

    omega,eta=1.13,.35
    lin,cub=gas.dynamic_prediction(omega,eta)
    amps=[.014,.024,.034,.044,.054,.064]
    values=[gas.evolve(a,omega,eta) for a in amps]
    fl,fc=fit_odd(amps,[v[0] for v in values])
    dynamic={'omega':omega,'eta':eta,'predicted_linear':cjson(lin),'fitted_linear':cjson(fl),
             'predicted_cubic':cjson(cub),'fitted_cubic':cjson(fc),
             'relative_error':float(abs(fc-cub)/abs(cub)),
             'max_number_error':max(v[1] for v in values),'ODE_steps':[v[2] for v in values]}
    assert dynamic['relative_error']<2e-5
    print('Direct time evolution',dynamic,flush=True)

    # Adiabatic isolated zero-frequency result is generally not thermal equilibrium.
    isolated=[]
    for et in [.05,.02,.01,.005,.002]:
        _,v=gas.dynamic_prediction(0.,et)
        isolated.append({'eta':et,'cubic':cjson(v)})
    adamps=[.003,.006,.009,.012,.015,.018]
    adlin,adcub=fit_odd(adamps,[gas.adiabatic_solve(a) for a in adamps])
    isolated_check={'fitted_frozen_occupation_cubic':float(adcub),
                    'thermal_cubic':static['cubic'],'rows':isolated}
    assert abs(adcub-static['cubic'])>.02
    assert abs(isolated[-1]['cubic']['real']-adcub)<3e-5
    print('Isolated static approach',isolated_check,flush=True)

    cont=Continuum();C=4*np.pi*.35;wp2=C*cont.n/cont.m
    k,z,w=1.1,1.3+.4j,-1.3+.4j
    r,zr=k,z;nu=z+w
    outer_slope=r/(cont.m*nu**2)*(cont.kernel((r,zr))-cont.kernel((r,zr+nu)))
    inner_slope=k/(cont.m*nu**2)*(cont.kernel((k,w))-cont.kernel((k,z)))
    expected=C*outer_slope*inner_slope/(1-wp2/nu**2)
    soft=[]
    for P in [.08,.04,.02,.01,.005,.0025]:
        inner=cont.kernel((k,z),(-k+P,w));outer=cont.kernel((P,nu),(r,zr))
        W=(C/P**2)/(1-(C/P**2)*cont.kernel((P,nu)))
        value=outer*W*inner
        soft.append({'P':P,'cascade':cjson(value),'relative_error':float(abs(value-expected)/abs(expected)),
                     'outer_slope_error':float(abs(outer/P-outer_slope)/abs(outer_slope)),
                     'inner_slope_error':float(abs(inner/P-inner_slope)/abs(inner_slope))})
    assert soft[-1]['relative_error']<.025
    assert abs(expected)>1e-5
    print('Distinct soft transfer',{'limit':cjson(expected),'rows':soft},flush=True)

    result={'checks':'local consistency checks, not an official verdict','ward':ward,'static':static,
            'dynamic':dynamic,'isolated_static_limit':isolated_check,
            'soft_limit':{'analytic':cjson(expected),'exact_zero_cascade':0,'rows':soft},
            'runtime_seconds':time.time()-start}
    (ROOT/'results/validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS; results/validation.json written',flush=True)


if __name__=='__main__':main()
