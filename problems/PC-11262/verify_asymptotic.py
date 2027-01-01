#!/usr/bin/env python3
"""Independent check of the n=-1 whistler resonance asymptotics.

u=|v_parallel|/v_th, K=k_parallel*rho_e, beta=beta_e.
The exact cold Eq.(69) branch is w=K^2/(beta+K^2), so
w+u*K=1.  For comparison, c*w (c=0.23) is the empirical
low-k phase-speed rescaling used in PC-14710, not Eq.(69) itself.
"""
from __future__ import annotations
import math


def root(beta: float, u: float, c: float = 1.0) -> float:
    def f(k: float) -> float:
        return c*k*k/(beta+k*k) + u*k - 1.0
    lo, hi = 0.0, max(1.0, 2.0/u)
    while f(hi) < 0.0:
        hi *= 2.0
    for _ in range(180):
        mid = (lo + hi)/2.0
        if f(mid) > 0.0:
            hi = mid
        else:
            lo = mid
    return (lo + hi)/2.0


def jac(beta: float, u: float, K: float, c: float = 1.0) -> float:
    return u + 2.0*c*beta*K/(beta + K*K)**2


def rate(beta: float, u: float, alpha: float, c: float = 1.0) -> float:
    K = root(beta, u, c)
    return K**(-alpha)/jac(beta, u, K, c)


def fit_exp(us, vals):
    return math.log(vals[-1]/vals[0])/math.log(us[-1]/us[0])

print("Equation: c*K^2/(beta+K^2) + u*K - 1 = 0")
for c, label, expected_K, expected_nu in [
    (1.0, "exact Eq.69", "(beta/u)^(1/3)", "u^(alpha/3-1)"),
    (0.23, "alpha_w-rescaled (not Eq.69)", "(1-c)/u", "u^(alpha-1)"),
]:
    print(f"\n{label}: c={c}; expected K~{expected_K}; rate~{expected_nu}")
    beta = 100.0
    us = [10.0**(-j) for j in range(3, 8)]
    Ks = [root(beta, u, c) for u in us]
    Js = [jac(beta, u, k, c) for u,k in zip(us,Ks)]
    print("u K J/u")
    for u,k,j in zip(us,Ks,Js): print(f"{u:.0e} {k:.12g} {j/u:.12g}")
    for alpha in (3.0, 4.0):
        vals = [rate(beta,u,alpha,c) for u in us]
        print(f"alpha={alpha:g} rates=" + ", ".join(f"{v:.10g}" for v in vals))
        print(f"alpha={alpha:g} endpoint fitted exponent={fit_exp(us,vals):.9f}")

print("\nResidual and asymptotic ratios for exact Eq.69")
beta=100.0
for u in (1e-4,1e-5,1e-6,1e-7):
    k=root(beta,u,1.0)
    residual=k**3*u + beta*u*k - beta
    ratio=k/(beta/u)**(1/3)
    print(f"u={u:.0e} K={k:.12g} cubic_residual={residual:.3e} K/Kasy={ratio:.12g}")
