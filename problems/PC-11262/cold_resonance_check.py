#!/usr/bin/env python3
"""Verify the exact cold-plasma cyclotron resonance and asymptotic scalings."""
from __future__ import annotations
import math


def resonance_K(beta: float, a: float) -> float:
    # For u=v_parallel/v_th=-a<0 and n=-1:
    # w(K)+a K-1=0, w=K^2/(beta+K^2), hence a*K=beta/(beta+K^2).
    lo, hi = 0.0, max(1.0/a, (beta/a)**(1/3))*4.0
    for _ in range(160):
        mid=(lo+hi)/2
        g=a*mid - beta/(beta+mid*mid)
        if g>0: hi=mid
        else: lo=mid
    return (lo+hi)/2


def gprime(beta: float, a: float, K: float) -> float:
    return a + 2*beta*K/(beta+K*K)**2

print("beta a K exact K_asym relerr derivative")
for beta in (10., 40., 100., 1000.):
    for a in (1e-1, 1e-2, 1e-3, 1e-4):
        K=resonance_K(beta,a)
        asym=(beta/a)**(1/3) if a*math.sqrt(beta)<0.1 else 1/a
        print(f"{beta:g} {a:.1e} {K:.8g} {asym:.8g} {abs(K-asym)/K:.3g} {gprime(beta,a,K):.8g}")

# If W(K) proportional to K^-alpha, delta-function integral scales as W/|G'|.
for alpha in (2.,3.,4.):
    beta=100.
    print(f"alpha={alpha:g}")
    vals=[]
    for a in (1e-2,1e-3,1e-4,1e-5):
        K=resonance_K(beta,a)
        rate=K**(-alpha)/gprime(beta,a,K)
        vals.append(rate)
    for i in range(len(vals)-1):
        slope=math.log(vals[i+1]/vals[i])/math.log(1e-1)
        print(f"  a={10**(-2-i):.0e}->{10**(-3-i):.0e}, rate={vals[i]:.8g}->{vals[i+1]:.8g}, fitted exponent {slope:.5f}")
