#!/usr/bin/env python3
"""Numerical check of K_t(0)=exp(-2 d i t) J_0(2t)^d."""
import cmath, math
import numpy as np
try:
    from scipy.special import j0
except Exception:
    j0 = None

def discrete_kernel_1d(t, n=200000):
    k = np.linspace(-math.pi, math.pi, n, endpoint=False)
    return np.mean(np.exp(1j * 2.0 * t * np.cos(k)))

def main():
    if j0 is None:
        raise SystemExit('scipy is required for the numerical check')
    for d in (2, 3):
        for t in (0.25, 1.0, 3.0, 10.0):
            exact = cmath.exp(-2j*d*t) * (j0(2*t) ** d)
            one = discrete_kernel_1d(t)
            quad = cmath.exp(-2j*d*t) * (one ** d)
            err = abs(exact - quad)
            print(f'd={d} t={t:g} exact={exact.real:.12g}{exact.imag:+.12g}i quad_err={err:.3e}')
            assert err < 2e-5
    # Check the predicted power envelope at late times.
    d = 2
    vals=[]
    for t in (20.0, 40.0, 80.0):
        vals.append(abs(cmath.exp(-2j*d*t)*(j0(2*t)**d)) * t**(d/2))
    print('scaled envelope samples:', vals)
    assert max(vals) < 2.0

if __name__ == '__main__': main()
