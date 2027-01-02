"""Equal-mass Brill-Lindquist horizons. Python 3, NumPy and SciPy."""
import numpy as np
from numpy.polynomial.legendre import legder,legval,legvander
from scipy.special import roots_legendre,lpmv
from scipy.linalg import eigh,cho_solve,cho_factor
from time import perf_counter as clock

def surface(x,c,a):
    e=np.zeros(2*len(c)-1,dtype=c.dtype)
    e[::2]=c
    y,g,b=(legval(x,legder(e,j)) for j in range(3))
    r=np.exp(y)
    u=1-x*x
    q=np.sqrt(1+u*g*g)
    dq=(-x*g*g+u*g*b)/q
    psi=1.
    py=px=0.
    for p in (-a,a):
        D=r*r+p*p-2*r*p*x
        psi+=.5/np.sqrt(D)
        py-=.5*r*(r-p*x)*D**(-1.5)
        px+=.5*r*p*D**(-1.5)
    w=r*r*psi**4
    Fy=2+4*py/psi
    dF=Fy*g+4*px/psi
    res=Fy*q-((-2*x*g+u*b+u*g*dF)/q-u*g*dq/q**2)
    return res,w,g,dF,q,dq,r

def horizons():
    k=48
    c=np.zeros(k)
    x=roots_legendre(2*k)[0][k:]
    for a in [0,.2,.4,.52,.61,.68,.7,.72,.74,.75,.76]:
        def eq(u):return surface(x,u,a)[0]
        for _ in range(14):
            y=eq(c)
            if np.max(abs(y))<1.e-11: break
            jac=np.array([eq(c+1.e-18j*e).imag/1.e-18 for e in np.eye(k)]).T
            c-=np.linalg.solve(jac,y)
        assert np.max(abs(eq(c)))<1.e-9
        err=max(abs(surface(np.linspace(-1,1,501),c,a)[0]))
        if a in (0,.7,.76):
            assert err<1.e-6,(err,a)
            print("a, horizon residual, r(equator,pole)",a,err,surface(np.array([0.,1.]),c,a)[-1],flush=True)
            yield c,a

def problem(c,a,L):
    x,v=roots_legendre(max(132,3*L+8))
    u=1-x*x
    _,w,g,dF,q,dq,r=surface(x,c,a)
    ra2=(v*w*q).sum()/2
    w/=ra2
    P=legvander(x,len(x)-1)
    z=(.5*u*dF-x)/q
    f=((P.T@(v*z))*(np.arange(len(x))+.5))[:100]
    curv=-2*legval(x,legder(f))/(w*q)
    # Orthonormal real harmonics, axial symmetry makes m blocks exact.
    blocks=[]
    ell=[]
    for m in range(L-1):
        j=np.arange(max(m,1),L-1)
        b=lpmv(m,j,x[:,None])
        d=(j+m)*lpmv(m,j-1,x[:,None])
        d[:,j==m]=0
        d=(d-x[:,None]*j*b)/u[:,None]
        norm=np.sqrt(v@(b*b))
        b/=norm
        d/=norm
        t=j*(j+1.)
        lap=-(b*(t+m*m*g[:,None]**2)+d*(u*dq/q)[:,None])/(w*q**2)[:,None]
        def pair(coef,kind):
            if kind=='M':
                return [(lap,coef*w*q),(d,-coef*curv*u/q),(b,-coef*curv*m*m*q/u)]
            if kind=='B':return [(d,coef*u/q),(b,coef*m*m*q/u)]
            return [(b,coef*w/q)]
        for repeat in range(1+(m>0)):
            blocks.append((slice(len(ell),len(ell)+len(j)),[pair(v,s) for s in "MBP"]))
            ell.extend(t)
    ell=np.array(ell)
    assert len(ell)==(L-1)**2-1
    def apply(y,i):
        out=np.empty_like(y)
        for ix,ops in blocks:
            out[ix]=sum(B.T@((coef if y.ndim==1 else coef[:,None])*(B@y[ix])) for B,coef in ops[i])
        return out
    return ell,apply,ra2

def benchmark(c,a,L):
    start=clock()
    t,A,R2=problem(c,a,L)
    common=clock()-start
    n=len(t)
    counts=[0,0]
    def apply(y,i):
        counts[i]+=y.shape[1]
        return A(y,i)
    M=lambda x:apply(x,0)
    B=lambda x:apply(x,1)
    start=clock()
    w=1/np.sqrt(t*(t-1))
    probe=w*A(w,2)
    setup=clock()-start
    start=clock()
    eye=np.eye(n)
    H,G=[np.column_stack([op(eye[:,i:i+6]) for i in range(0,n,6)]) for op in (M,B)]
    fact=cho_factor(H+G)
    build=clock()-start
    X0=np.random.default_rng(5101).standard_normal((n,6))/t[:,None]
    output=[]
    for mode in ['dense','round','weighted']:
        if mode!="dense":counts[:]=[0,0]
        calls=[]
        def solve(rhs):
            if mode=='dense':return cho_solve(fact,rhs)
            # Independent scalar PCGs. Batch the operator calls on active columns.
            def P(r):return w[:,None]*A(w[:,None]*r,2) if mode=='weighted' else (w*w)[:,None]*r
            y=np.zeros_like(rhs)
            r=rhs.copy()
            z=P(r)
            p=z.copy()
            idx=np.arange(rhs.shape[1])
            d=(r*z).sum(axis=0)
            bound=1.e-11*np.linalg.norm(rhs,axis=0)
            for i in range(300):
                b=M(p)+B(p)
                s=d/(p*b).sum(axis=0)
                y[:,idx]+=s*p
                r-=s*b
                keep=np.linalg.norm(r,axis=0)>bound[idx]
                calls.extend([i+1]*np.count_nonzero(~keep))
                idx=idx[keep]
                if not idx.size:return y
                r=r[:,keep]
                z=P(r)
                e=(r*z).sum(axis=0)
                p=z+(e/d[keep])*p[:,keep]
                d=e
            raise ValueError("pcg")
        def mul(Aop,D,X):
            return D@X if mode=='dense' else Aop(X)
        start=clock()
        X=X0.copy()
        for it in range(90):
            X=solve(mul(B,G,X))
            Y=mul(B,G,X)
            Z=mul(M,H,X)
            l,V=eigh(X.T@Z,X.T@Y)
            X=X@V
            err=max((np.linalg.norm((Z@V)-(Y@V)*l,axis=0)/np.linalg.norm(Y@V,axis=0))[:3])
            if err<2.e-7:break
        elapsed=clock()-start
        assert err<2.e-7,(a,L,mode,err,l)
        l=l[:3]
        output.append((l,X[:,:3]))
        assert counts==([n,n] if mode=='dense' else [sum(calls)+6*(it+1),sum(calls)+12*(it+1)])
        print('cost',a,L,n,mode,*counts,round((build if mode=='dense' else setup)+elapsed,5),round(np.mean(calls),3) if calls else 0,flush=True)
        print("L",L,mode,"common/setup/solve s",*(round(x,6) for x in (common,build if mode=='dense' else setup,elapsed)),"iters",it+1,"mean/max pcg",round(np.mean(calls),2) if calls else 0,max(calls or [0]),"eval",l,"R2",R2,"err",err,flush=True)
    exact=eigh(H,G,eigvals_only=True,subset_by_index=[0,3])
    for l,U in output:
        assert max(abs(l-exact[:3]))<1.e-7 and exact[3]>l[2]+.001, (l,exact)
        assert min(np.linalg.svd(output[0][1].T@G@U,compute_uv=False))>1-1.e-8
    print("4th",exact[3])
for c,a in horizons():
    for L in ([12] if a==0 else [12,20,30]+([46] if a==.76 else [])):
        benchmark(c,a,L)
