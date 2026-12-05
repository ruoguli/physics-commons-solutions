"""Rigorous rational uniformization certificate for a three-state speedup.

No floating-point arithmetic is used to establish either strict inequality.
The approximation is a normalized truncated Poisson mixture; its TV error
is bounded by an exact rational geometric estimate of the Poisson tail.
"""
from fractions import Fraction as Q
from math import factorial, gcd, lcm
from pathlib import Path
import json


def generator(pi, c):
    n=len(pi); L=[[Q(0) for _ in pi] for _ in pi]; k=0
    for i in range(n):
        for j in range(i+1,n):
            L[i][j]=c[k]/pi[j]; L[j][i]=c[k]/pi[i];k+=1
    for j in range(n):L[j][j]=-sum(L[i][j] for i in range(n) if i!=j)
    return L


def tv(p,q):return sum(abs(x-y) for x,y in zip(p,q))/2


def uniformize(L,p,t,K=None):
    """Return rational probability v and error bound TV(exp(tL)p,v) <= error."""
    n=len(p);rate=max(-L[j][j] for j in range(n));x=rate*t
    if x==0:return p,Q(0),0
    if K is None: K=(2*x.numerator)//x.denominator+80
    assert Q(K+2)>x
    A=[[t*(L[i][j]+(rate if i==j else 0)) for j in range(n)] for i in range(n)]
    assert all(z>=0 for row in A for z in row)
    d=lcm(*(z.denominator for row in A for z in row))
    B=[[int(z*d) for z in row] for row in A]
    e=lcm(*(z.denominator for z in p));a=[int(e*z) for z in p]
    assert sum(a)==e and all(z>=0 for z in a)
    # Horner evaluation of sum_{k=0}^K A^k p/k!, with a shared denominator.
    b=a[:];z=1
    for k in range(K,0,-1):
        factor=d*k;znew=z*factor
        b=[a[i]*znew+sum(B[i][j]*b[j] for j in range(n)) for i in range(n)]
        z=znew
    mass=sum(b); v=[Q(bi,mass) for bi in b]
    partial_exp=Q(mass,e*z)
    tail_upper=x**(K+1)/factorial(K+1)/(1-x/Q(K+2))
    error=tail_upper/partial_exp
    assert sum(v)==1 and all(vi>=0 for vi in v)
    return v,error,K


def outward(q, places=18, upper=False):
    scale=10**places; a=q.numerator*scale; b=q.denominator
    k=(a+b-1)//b if upper else a//b
    return f'{k//scale}.{k%scale:0{places}d}'


def main():
    pii=[Q(16,21),Q(4,21),Q(1,21)]
    pf=[Q(64,73),Q(8,73),Q(1,73)]
    pa=[Q(4,7),Q(2,7),Q(1,7)]
    cf=[Q(1,8),Q(4),Q(1,32)];ca=[Q(1,16),Q(1,32),Q(8)]
    Lf=generator(pf,cf);La=generator(pa,ca)
    for pi,beta in [(pii,2),(pf,3),(pa,1)]:
        weights=[Q(1,2**(beta*i)) for i in range(3)]
        assert pi==[x/sum(weights) for x in weights]
    for L,stationary in [(Lf,pf),(La,pa)]:
        for j in range(3):
            assert sum(L[i][j] for i in range(3))==0
            for i in range(3):
                if i!=j:assert L[i][j]>0
                assert L[i][j]*stationary[j]==L[j][i]*stationary[i]
        assert all(sum(L[i][j]*stationary[j] for j in range(3))==0 for i in range(3))
    eps=Q(1,200);tau=Q(1,25);total=Q(8,5)
    direct,ed,kd=uniformize(Lf,pii,total)
    prep,ea,ka=uniformize(La,pii,tau)
    two,ef,kf=uniformize(Lf,prep,total-tau)
    dd=tv(direct,pf);dt=tv(two,pf);et=ea+ef
    assert dd-ed>eps, 'Direct protocol must still be outside tolerance.'
    assert dt+et<eps, 'Two-stage protocol must already be inside tolerance.'
    # Auditable, simpler rational comparison bounds (each proved exactly).
    assert dd-ed>Q(6,1000)
    assert dt+et<Q(45,10000)
    out={
      'certificate':'exact rational arithmetic; normalized uniformization with rigorous TV tails',
      'energies':'(0, log(2), 2 log(2)); k_B=1',
      'temperatures':{'initial':'1/2','final':'1/3','auxiliary':'1'},
      'initial':[str(z) for z in pii],'target':[str(z) for z in pf],'auxiliary_stationary':[str(z) for z in pa],
      'conductances_final':[str(z) for z in cf],'conductances_auxiliary':[str(z) for z in ca],
      'L_final':[[str(z) for z in row] for row in Lf],
      'L_auxiliary':[[str(z) for z in row] for row in La],
      'epsilon':str(eps),'auxiliary_duration':str(tau),'comparison_total_time':str(total),
      'direct_TV_interval':[outward(dd-ed),outward(dd+ed,upper=True)],
      'two_stage_TV_interval':[outward(dt-et),outward(dt+et,upper=True)],
      'tail_bounds_below_1e_minus_30':bool(ed<Q(1,10**30) and et<Q(1,10**30)),
      'truncations':{'direct':kd,'auxiliary':ka,'final':kf},
      'proved':'two-stage hitting time <= 8/5 < direct hitting time at epsilon=1/200',
      'official_checker':False
    }
    p=Path(__file__).resolve().parents[1]/'results/exact_certificate.json'
    p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))

if __name__=='__main__':main()
