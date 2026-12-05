"""High-precision numerical realization of the finite candidate construction.

This is NOT an exact decision procedure or the official checker. Coefficient
merging, zero recognition and root isolation use tolerances. The written theorem
and the separate exact-rational example certificate carry the rigorous claims.
"""
from pathlib import Path
from itertools import combinations
import json
import mpmath as mp

mp.mp.dps = 80
ZERO = mp.mpf('1e-55')
ROOT = mp.mpf('1e-38')


def canonical(terms):
    terms=sorted((mp.mpf(b),mp.mpf(c)) for b,c in terms if c)
    buckets=[]
    for b,c in terms:
        if buckets and abs(b-buckets[-1][0]) < ZERO:
            bb,cc,scale=buckets[-1];buckets[-1]=(bb,cc+c,scale+abs(c))
        else:buckets.append((b,c,abs(c)))
    return [(b,c) for b,c,scale in buckets if abs(c)>ZERO*scale]


def evaluate_scaled(terms,t):
    """A positive rescaling preserves both sign and zeros (t is nonnegative)."""
    if not terms:return mp.mpf(0),mp.mpf(0)
    bmax=max(b for b,c in terms)
    values=[c*mp.exp((b-bmax)*t) for b,c in terms]
    return mp.fsum(values),mp.fsum(abs(x) for x in values)


def value(terms,t):return mp.fsum(c*mp.exp(b*t) for b,c in terms)


def unique(points):
    out=[]
    for x in sorted(points):
        if not out or abs(x-out[-1])>ROOT*10:out.append(x)
    return out


def bisect_sign(f,a,b):
    fa=f(a)
    for _ in range(400):
        c=(a+b)/2;fc=f(c)
        if fc==0 or b-a<ROOT:return c
        if fa*fc<0:b=c
        else:a,fa=c,fc
    raise RuntimeError('Bisection limit exceeded')


def roots(terms,lo,hi):
    """Rolle recursion including tangent roots; numerical, not certified."""
    terms=canonical(terms)
    if len(terms)<=1:return []
    b0=terms[0][0]
    derivative=canonical([(b-b0,c*(b-b0)) for b,c in terms if b!=b0])
    critical=roots(derivative,lo,hi)
    knots=unique([lo]+critical+[hi]);answer=[]
    for t in knots:
        y,s=evaluate_scaled(terms,t)
        if abs(y)<=ZERO*s:answer.append(t)
    for a,b in zip(knots,knots[1:]):
        fa,sa=evaluate_scaled(terms,a);fb,sb=evaluate_scaled(terms,b)
        # An approximately recognized endpoint root is already included.
        if abs(fa)<=ZERO*sa or abs(fb)<=ZERO*sb:continue
        if fa*fb<0:
            answer.append(bisect_sign(lambda t:evaluate_scaled(terms,t)[0],a,b))
    return unique(answer)


def matrix_generator(pi,conductances):
    n=len(pi);L=mp.matrix(n)
    for c,(i,j) in zip(conductances,combinations(range(n),2)):
        L[i,j]=c/pi[j];L[j,i]=c/pi[i]
    for j in range(n):L[j,j]=-mp.fsum(L[i,j] for i in range(n) if i!=j)
    return L


def gibbs(energies,T):
    weights=[mp.exp(-e/T) for e in energies];z=mp.fsum(weights)
    return mp.matrix([x/z for x in weights])


def spectral(L,pi):
    n=len(pi);d=mp.diag([mp.sqrt(x) for x in pi]);di=mp.diag([1/mp.sqrt(x) for x in pi])
    symmetric=di*L*d
    vals,U=mp.eigsy((symmetric+symmetric.T)/2)
    modes=[]
    for k in range(n-1):
        u=U[:,k];P=d*(u*u.T)*di
        if modes and abs(vals[k]-modes[-1][0])<ZERO:
            lam,old=modes[-1];modes[-1]=(lam,old+P)
        else:modes.append((vals[k],P))
    return modes


def evolve(modes,pi,p,t):
    q=pi*mp.fsum(p)
    for lam,P in modes:q+=mp.exp(lam*t)*(P*p)
    return q


def tv(p,q):return mp.fsum(abs(x-y) for x,y in zip(p,q))/2


def hitting_time(modes,pf,p,eps):
    if tv(p,pf)<=eps:return mp.mpf(0)
    right=mp.mpf(1)
    f=lambda t:tv(evolve(modes,pf,p,t),pf)-eps
    while f(right)>0:right*=2
    return bisect_sign(f,mp.mpf(0),right)


def construct(Lf,La,pi,pf,pa,eps):
    sf=spectral(Lf,pf);sa=spectral(La,pa);D=hitting_time(sf,pf,pi,eps)
    n=len(pi);components=[[] for _ in pi]
    auxiliary=[(mp.mpf(0),pa-pf)]+[(mu,Q*pi) for mu,Q in sa]
    for lam,P in sf:
        for mu,b in auxiliary:
            v=mp.exp(lam*D)*(P*b)
            for i in range(n):components[i].append((mu-lam,v[i]))
    components=[canonical(c) for c in components]
    # The union of exponents, counted with the same numerical grouping rule.
    exponents=canonical([(b,mp.mpf(1)) for c in components for b,_ in c]);m=len(exponents)
    breaks=[mp.mpf(0),D]
    for c in components:breaks.extend(r for r in roots(c,0,D) if 0<r<D)
    breaks=unique(breaks);candidates=breaks[:];constant_intervals=0
    for left,right in zip(breaks,breaks[1:]):
        midpoint=(left+right)/2
        signs=[mp.sign(value(c,midpoint)) for c in components]
        derivative=canonical([(b,sign*c*b/2) for sign,terms in zip(signs,components) for b,c in terms])
        if not derivative:constant_intervals+=1;continue
        candidates.extend(r for r in roots(derivative,left,right) if left<r<right)
    candidates=unique(candidates)
    objective=lambda t:mp.fsum(abs(value(c,t)) for c in components)/2
    tau=min(candidates,key=objective);minimum=objective(tau)
    return dict(D=D,m=m,breaks=breaks,candidates=candidates,tau=tau,minimum=minimum,
                F=objective,sf=sf,sa=sa,components=components,constant_intervals=constant_intervals)


def threshold_test(r,eps):
    """The official coordinate/threshold cuts and final-gap midpoint procedure."""
    components=r['components'];cuts=r['breaks'][:]
    for left,right in zip(r['breaks'],r['breaks'][1:]):
        sample=(left+right)/2
        signs=[1 if value(c,sample)>0 else -1 for c in components]
        threshold=canonical([(b,sign*c/2) for sign,terms in zip(signs,components) for b,c in terms]+[(mp.mpf(0),-eps)])
        if threshold:cuts.extend(t for t in roots(threshold,left,right) if left<t<right)
    cuts=unique(cuts)
    samples=[(left+right)/2 for left,right in zip(cuts,cuts[1:])]
    passed=any(r['F'](t)<eps-mp.mpf('1e-25') for t in samples)
    return cuts,samples,passed


def check_root_engine():
    cases=[([(0,4),(1,-4),(2,1)],0,2,[mp.log(2)]),
           ([(0,2),(1,-3),(2,1)],0,2,[mp.mpf(0),mp.log(2)]),
           ([(0,1),(1,1),(2,1)],0,2,[]),
           ([(0,1),(0,-1)],0,2,[]),
           ([(0,3)],0,2,[])]
    for terms,lo,hi,expected in cases:
        got=roots(terms,mp.mpf(lo),mp.mpf(hi))
        assert len(got)==len(expected),(got,expected)
        assert all(abs(a-b)<mp.mpf('1e-30') for a,b in zip(got,expected))


def main():
    import numpy as np
    from scipy.linalg import expm
    check_root_engine();rng=np.random.default_rng(1363)
    cases=[]
    p=Path(__file__).resolve().parents[1]
    exact=json.loads((p/'results/exact_certificate.json').read_text())
    def rational(s):
        a,*b=s.split('/');return mp.mpf(a)/(mp.mpf(b[0]) if b else 1)
    def v(key):return mp.matrix([rational(s) for s in exact[key]])
    cases.append(('certified_cooling',v('initial'),v('target'),v('auxiliary_stationary'),
                  [rational(s) for s in exact['conductances_final']],
                  [rational(s) for s in exact['conductances_auxiliary']],mp.mpf('0.005'),False))
    for k in range(24):
        n=2+k%3;energies=[mp.mpf(i)/2 for i in range(n)]
        Ti=mp.mpf(1);Tf=mp.mpf(2) if k%2 else mp.mpf('0.5');Ta=mp.mpf('0.5') if k%2 else mp.mpf(2)
        pi,pf,pa=[gibbs(energies,T) for T in [Ti,Tf,Ta]]
        cf=[mp.mpf(int(z))/8 for z in rng.integers(1,17,n*(n-1)//2)]
        ca=[mp.mpf(int(z))/8 for z in rng.integers(1,17,n*(n-1)//2)]
        cases.append((f'random_{k}_n{n}',pi,pf,pa,cf,ca,tv(pi,pf)/5,False))
    # A repeated-eigenvalue target whose analytic answer must be no acceleration.
    energies=[mp.mpf(i) for i in range(4)];pi,pf,pa=[gibbs(energies,T) for T in [1,mp.mpf('0.5'),2]]
    cf=[pf[i]*pf[j] for i,j in combinations(range(4),2)]
    ca=[mp.mpf(1) for _ in cf]
    cases.append(('reset_target_n4',pi,pf,pa,cf,ca,tv(pi,pf)/5,True))
    results=[]
    for name,pi,pf,pa,cf,ca,eps,reset in cases:
        Lf,La=matrix_generator(pf,cf),matrix_generator(pa,ca)
        r=construct(Lf,La,pi,pf,pa,eps);D=r['D'];m=r['m'];n=len(pi)
        assert m<=n*(n-1)
        assert len(r['candidates'])<=1+m*(n*(m-1)+1)
        assert abs(r['F'](0)-eps)<mp.mpf('1e-30')
        assert r['F'](D)>=tv(pi,pf)-mp.mpf('1e-30')
        gridmin=min(r['F'](D*k/100) for k in range(101))
        assert r['minimum']<=gridmin+mp.mpf('1e-28')
        # Independent double-precision matrix-exponential reconstruction.
        lf=np.array(Lf.tolist(),float);la=np.array(La.tolist(),float)
        pp=np.array(list(pi),float);ff=np.array(list(pf),float)
        maxerr=0.
        for frac in [0,.07,.31,.62,1]:
            t=float(D)*frac;q=expm((float(D)-t)*lf)@expm(t*la)@pp
            err=abs(np.abs(q-ff).sum()/2-float(r['F'](mp.mpf(str(t)))))
            maxerr=max(maxerr,err)
        assert maxerr<1e-10,(name,maxerr)
        win=r['minimum']<eps-mp.mpf('1e-25')
        threshold_cuts,midpoints,midpoint_pass=threshold_test(r,eps)
        assert len(threshold_cuts)<=1+(1+n**3)*(1+n**2)
        assert midpoint_pass==win,(name,midpoint_pass,win)
        total=None
        if win:
            prep=evolve(r['sa'],pa,pi,r['tau'])
            total=r['tau']+hitting_time(r['sf'],pf,prep,eps)
            assert total<D
        if n==2 or reset:assert not win
        result=dict(name=name,states=n,exponents=m,breakpoints=len(r['breaks']),
                    candidates=len(r['candidates']),threshold_cuts=len(threshold_cuts),midpoint_tests=len(midpoints),
                    midpoint_pass=bool(midpoint_pass),direct_time=float(D),tau=float(r['tau']),
                    deadline_minimum=float(r['minimum']),epsilon=float(eps),
                    numerical_speedup=bool(win),total_time_at_witness=float(total) if total is not None else None,
                    maximum_scipy_reconstruction_error=maxerr)
        results.append(result);print(json.dumps(result),flush=True)
    out=dict(status='26 numerical cases and 5 root-engine cases passed; NOT an official or exact global checker',
             working_decimal_digits=mp.mp.dps,cases=results)
    (p/'results/finite_test_checks.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
