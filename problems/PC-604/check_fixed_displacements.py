#!/usr/bin/env python3
"""Numerically compare fixed-displacement Bessel products with Fourier quadrature."""
import math
import numpy as np
from scipy.special import jv

def factorized(t, r):
    d = len(r)
    out = np.exp(-2j * d * t)
    for n in r:
        out *= (1j ** n) * jv(n, 2 * t)
    return out

def quadrature_factor(t, n, count=200_000):
    k = np.linspace(-math.pi, math.pi, count, endpoint=False)
    return np.mean(np.exp(1j * n * k + 1j * 2 * t * np.cos(k)))

def main():
    for r, t in [((0,), 0.25), ((2,), 1.0), ((-3,), 3.0), ((0, 0), 1.0), ((1, -2), 3.0), ((2, 0, -1), 10.0)]:
        exact = factorized(t, r)
        quad = np.exp(-2j * len(r) * t)
        for n in r:
            quad *= quadrature_factor(t, n)
        err = abs(exact - quad)
        print(f'r={r} t={t:g} exact={exact.real:.12g}{exact.imag:+.12g}i quad_err={err:.3e}')
        assert err < 2e-5

if __name__ == '__main__':
    main()
