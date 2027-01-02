#!/usr/bin/env python3
"""Exact and independent numerical checks for the spin-3/2, m=1/2 orbit."""
import math
import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
from sympy.physics.wigner import wigner_3j, wigner_6j

j=sp.Rational(3,2); m=sp.Rational(1,2); d=4
ms=[j-a for a in range(d)]
lam=[sp.simplify(d*wigner_3j(j,j,L,m,-m,0)**2) for L in range(d)]
assert lam == [sp.Integer(1),sp.Rational(1,15),sp.Rational(1,5),sp.Rational(9,35)]
assert len(set(lam))==d and all(x>0 for x in lam)

# Exact orthogonal projectors onto rank-L tensor operators, in column-vector order.
Ps=[]
for L in range(d):
    P=sp.zeros(d*d,d*d)
    for q in range(-L,L+1):
        T=sp.zeros(d,d)
        for a,ma in enumerate(ms):
            for b,mb in enumerate(ms):
                T[a,b]=(-1)**int(j-ma)*sp.sqrt(2*L+1)*wigner_3j(j,L,j,-ma,q,mb)
        v=sp.Matrix([T[a,b] for b in range(d) for a in range(d)])
        P += v*v.conjugate().T
    P=P.applyfunc(sp.simplify)
    assert sp.trace(P)==2*L+1
    Ps.append(P)
assert (sum(Ps,sp.zeros(d*d,d*d))-sp.eye(d*d)).applyfunc(sp.simplify)==sp.zeros(d*d,d*d)

# Choi convention C_(out,in),(out',in')=S_(out,out'),(in,in') for column-stacked S.
Cs=[]
for P in Ps:
    C=sp.zeros(d*d,d*d)
    for o in range(d):
        for op in range(d):
            for i in range(d):
                for ip in range(d):
                    C[o*d+i,op*d+ip]=P[o+d*op,i+d*ip]
    Cs.append(C.applyfunc(sp.simplify))

# Total-spin projectors in the Choi representation U_j tensor conjugate(U_j).
Jz=sp.diag(*ms); Jp=sp.zeros(d,d)
for a,ma in enumerate(ms):
    if a>0:
        Jp[a-1,a]=sp.sqrt(j*(j+1)-ma*(ma+1))
Jm=Jp.T; Jx=(Jp+Jm)/2; Jy=(Jp-Jm)/(2*sp.I)
H=sp.zeros(d*d,d*d); Id=sp.eye(d)
for A in (Jx,Jy,Jz):
    B=sp.kronecker_product(A,Id)-sp.kronecker_product(Id,A.conjugate())
    H += B*B
coeff=[]
for K in range(d):
    Q=sp.eye(d*d)
    for K2 in range(d):
        if K2!=K:
            Q=Q*(H-K2*(K2+1)*sp.eye(d*d))/(K*(K+1)-K2*(K2+1))
    Q=Q.applyfunc(sp.simplify)
    assert sp.trace(Q)==2*K+1
    row=[sp.simplify(sp.trace(Q*C)/(2*K+1)) for C in Cs]
    recoupled=[sp.simplify((-1)**(2*j+K+L)*(2*L+1)*wigner_6j(j,j,L,j,j,K)) for L in range(d)]
    assert row==recoupled,(K,row,recoupled)
    coeff.append(row)
assert coeff[1]==[sp.Rational(1,4),sp.Rational(11,20),sp.Rational(1,4),-sp.Rational(21,20)]
gamma1=sp.simplify(sum(c*sp.log(x) for c,x in zip(coeff[1],lam)))
assert sp.simplify(20*gamma1-sp.log(sp.Rational(5**5*7**21,3**53)))==0
assert 5**5*7**21 < 3**53
# Independent matrix-level Choi test, using the explicit spectral projectors.
Clog=sum((sp.log(lam[L])*Cs[L] for L in range(d)),sp.zeros(d*d,d*d))
Q1=sp.eye(d*d)
for K2 in (0,2,3):
    Q1=Q1*(H-K2*(K2+1)*sp.eye(d*d))/(2-K2*(K2+1))
Q1=Q1.applyfunc(sp.simplify)
ident=sp.Matrix([1 if a==b else 0 for a in range(d) for b in range(d)])
assert (Q1*ident)==sp.zeros(d*d,1)
restricted=(Q1*Clog*Q1).applyfunc(sp.simplify)
numeric=np.array(restricted.evalf(25).tolist(),dtype=complex)
negative_sector=np.linalg.eigvalsh((numeric+numeric.conj().T)/2)
assert np.sum(np.abs(negative_sector-float(gamma1))<1e-12)==3
assert np.sum(np.abs(negative_sector)<1e-12)==d*d-3
assert float(gamma1) < 0
Pcond=sp.eye(d*d)-ident*ident.conjugate().T/d
conditional=(Pcond*Clog*Pcond).applyfunc(sp.simplify)
conditional_np=np.array(conditional.evalf(25).tolist(),dtype=complex)
conditional_eigs=np.linalg.eigvalsh((conditional_np+conditional_np.conj().T)/2)
assert np.sum(np.abs(conditional_eigs-float(gamma1))<1e-12)==3
assert conditional_eigs[0] < 0
print("integer sign witness: 5^5*7^21 < 3^53 PASS")
print("exact spectrum",lam)
print("Choi K=1 coefficients",coeff[1])
print("20*Gamma_1 = log(5^5*7^21/3^53) < 0")
print("Gamma_1",float(gamma1))
print("K=1 block projection eigenvalues",np.array2string(negative_sector,precision=12))
print("identity-orthogonal conditional-Choi eigenvalues",np.array2string(conditional_eigs,precision=12))
print("conditional Choi has three K=1 eigenvalues gamma_1 < 0: PASS")

# Independent sphere quadrature builds Phi directly from rotated fiducial projectors.
# Spin matrices in descending-m basis; use dense exponentials only for this sanity check.
Jp_np=np.zeros((d,d),complex)
for a,ma in enumerate(ms):
    if a>0: Jp_np[a-1,a]=math.sqrt(float(j*(j+1)-ma*(ma+1)))
Jm_np=Jp_np.conj().T
Jy_np=(Jp_np-Jm_np)/(2.0j)
# initial |j,m=1/2> is basis index 1.
psi=np.zeros(d,complex);psi[1]=1
z,wz=leggauss(12); phis=2*np.pi*np.arange(16)/16
S=np.zeros((d*d,d*d),complex); resolution=np.zeros((d,d),complex)
for zz,ww in zip(z,wz):
    theta=math.acos(float(zz)); weight=float(ww)/(2*len(phis))
    # Numeric spectral exponential for Ry(theta)=exp(-i theta Jy).
    from scipy.linalg import expm
    Ry=expm(-1j*theta*Jy_np)
    for ph in phis:
        Rz=np.diag(np.exp(-1j*ph*np.array([float(x) for x in ms])))
        U=Rz@Ry; v=U@psi; P=np.outer(v,v.conj())
        resolution += weight*d*P
        pv=P.reshape(-1,order='F')
        S += weight*d*np.outer(pv,pv.conj())
sv=np.linalg.eigvalsh((S+S.conj().T)/2)
err=float(np.linalg.norm(resolution-np.eye(d),ord=np.inf))
expected=sorted([float(lam[L]) for L in range(d) for _ in range(2*L+1)])
assert err<2e-13
assert np.max(np.abs(sv-np.array(expected)))<2e-12,(sv,expected)
print("quadrature resolution error",err)
print("quadrature superoperator eigenvalues",np.array2string(sv,precision=12))
print("quadrature spectrum agrees with exact multiplets: PASS")
