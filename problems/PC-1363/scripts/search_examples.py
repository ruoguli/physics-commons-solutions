"""Exploratory search; outputs numerical witnesses, not certified decisions."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq


def gen(pi, conductances):
    n=len(pi); L=np.zeros((n,n)); k=0
    for i in range(n):
        for j in range(i+1,n):
            L[i,j]=conductances[k]/pi[j]
            L[j,i]=conductances[k]/pi[i]
            k+=1
    np.fill_diagonal(L, -L.sum(axis=0))
    return L


def spectral(L,pi):
    d=np.sqrt(pi)
    vals,U=eigh(L*d[None,:]/d[:,None])
    vals[-1]=0.
    return vals, d[:,None]*U, U.T/d[None,:]


def evolve(spec,p,t):
    vals,R,B=spec
    return R@(np.exp(vals*t)*(B@p))


def tv(p,q):return np.abs(p-q).sum()/2


def hit(spec,p,pf,eps):
    if tv(p,pf)<=eps:return 0.
    h=1.
    while tv(evolve(spec,p,h),pf)>eps:h*=2
    return brentq(lambda t:tv(evolve(spec,p,t),pf)-eps,0,h,xtol=1e-13)


def search():
    rng=np.random.default_rng(1363)
    found={}
    for it in range(12000):
        mode='heating' if it%2==0 else 'cooling'
        pi=np.array([16,4,1])/21
        pf=np.array([4,2,1])/7 if mode=='heating' else np.array([64,8,1])/73
        pa=np.array([64,8,1])/73 if mode=='heating' else np.array([4,2,1])/7
        cf=2.**rng.integers(-5,4,3);ca=2.**rng.integers(-5,4,3)
        Lf,La=gen(pf,cf),gen(pa,ca);sf,sa=spectral(Lf,pf),spectral(La,pa)
        eps=tv(pi,pf)*0.05;D=hit(sf,pi,pf,eps)
        x=evolve(sf,pi,D)-pf
        derivative=np.sign(x)@(evolve(sf,(La-Lf)@pi,D))/2
        ts=np.linspace(0,D,121)
        fs=[tv(evolve(sf,evolve(sa,pi,t),D-t),pf) for t in ts]
        k=int(np.argmin(fs))
        if fs[k]<eps*.7:
            key=mode if derivative<0 else mode+'_nonlocal'
            if key not in found:
                tau=float(ts[k]);total=tau+hit(sf,evolve(sa,pi,tau),pf,eps)
                found[key]=dict(iteration=it,pi=pi.tolist(),pf=pf.tolist(),pa=pa.tolist(),cf=cf.tolist(),ca=ca.tolist(),epsilon=eps,direct_time=D,tau=tau,total_time=total,deadline_distance=fs[k],initial_derivative=derivative)
                print(key, json.dumps(found[key]),flush=True)
        if len(found)==4:break
    out=Path(__file__).resolve().parents[1]/'results/exploratory_examples.json'
    out.write_text(json.dumps(found,indent=2)+'\n')

if __name__=='__main__':search()
