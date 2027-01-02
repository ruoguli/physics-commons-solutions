#!/usr/bin/env python3
"""Exact spectral formula and numerical spin-1 POVM replay for PC-012899."""
from fractions import Fraction
from math import factorial
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre

def threej000_sq(j, r):
    """Exact ((j j 2r;0 0 0))^2, for integer j and 0<=r<=j."""
    num = factorial(j+r)**2 * factorial(2*r)**2 * factorial(2*j-2*r)
    den = factorial(r)**4 * factorial(j-r)**2 * factorial(2*j+2*r+1)
    return Fraction(num, den)

# Exact spectrum/rank identities for several integer spins.
for j in range(1, 31):
    d = 2*j+1
    vals = [d*threej000_sq(j,r) for r in range(j+1)]
    assert vals[0] == 1
    assert all(0 < x <= 1 for x in vals)
    assert sum((Fraction(4*r+1)*vals[r] for r in range(j+1)), Fraction()) == d
    rank = sum(4*r+1 for r in range(j+1))
    assert rank == (j+1)*(2*j+1)
    assert d*d-rank == j*(2*j+1)
assert [3*threej000_sq(1,r) for r in range(2)] == [Fraction(1),Fraction(2,5)]
# Independent Gauss-Legendre integration of the zonal-kernel eigenvalues.
xq,wq=leggauss(96)
for j in range(1,13):
    for L in range(2*j+1):
        numeric=(2*j+1)/2*sum(w*eval_legendre(j,x)**2*eval_legendre(L,x) for x,w in zip(xq,wq))
        exact=float((2*j+1)*threej000_sq(j,L//2)) if L%2==0 else 0.0
        assert abs(numeric-exact)<2e-12,(j,L,numeric,exact)
print("exact integer-spin spectrum/rank identities: j=1..30 PASS")
print("independent Gauss-Legendre spectrum replay: j=1..12 PASS")
print("spin-1 eigenvalues by L=0,1,2: 1, 0, 2/5; rank 6/9")

# Cartesian spin-1 representation and normalized sphere quadrature.
eps=np.zeros((3,3,3),dtype=int)
eps[0,1,2]=eps[1,2,0]=eps[2,0,1]=1
eps[0,2,1]=eps[2,1,0]=eps[1,0,2]=-1
J=[-1j*eps[a] for a in range(3)]
z,wz=leggauss(5)
phis=2*np.pi*np.arange(12)/12
points=[]
for zz,ww in zip(z,wz):
    rr=np.sqrt(1-zz*zz)
    for ph in phis:
        n=np.array([rr*np.cos(ph),rr*np.sin(ph),zz])
        points.append((n,ww/(2*len(phis))))

def channel(A):
    out=np.zeros((3,3),complex)
    for n,w in points:
        P=np.outer(n,n)
        out += 3*w*np.trace(P@A)*P
    return out

resolution=sum((3*w*np.outer(n,n) for n,w in points),np.zeros((3,3)))
err=np.linalg.norm(resolution-np.eye(3),ord=np.inf)
assert err<2e-14
for a,Ja in enumerate(J):
    pointwise=max(abs(np.trace(np.outer(n,n)@Ja)) for n,_ in points)
    image=channel(Ja)
    assert pointwise<2e-15 and np.linalg.norm(image)<2e-14
    print(f"J_{'xyz'[a]}: max |Tr(P_n J)|={pointwise:.3e}, ||Phi(J)||_F={np.linalg.norm(image):.3e}")
E=[np.eye(3,dtype=complex)[i:i+1].T @ np.eye(3,dtype=complex)[k:k+1] for i in range(3) for k in range(3)]
S=np.column_stack([channel(A).reshape(-1,order='F') for A in E])
s=np.linalg.svd(S,compute_uv=False)
assert int(np.sum(s>1e-11))==6
print("POVM resolution infinity-norm error",err)
print("superoperator singular values",np.array2string(s,precision=12))
print("superoperator rank at tolerance 1e-11: 6/9 PASS")
