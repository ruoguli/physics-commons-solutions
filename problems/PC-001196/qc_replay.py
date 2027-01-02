#!/usr/bin/env python3
"""Small numerical sanity checks; the proof in proof.md is analytic."""
import math
import numpy as np
from scipy.special import j0

# On this grid, verify a candidate c0=1 in the factorwise Bessel inequality.
u = np.arange(1, 200_001, dtype=np.float64) * 0.0005
values = (np.abs(j0(u)) ** -4 - 1.0) / (u * u)
values = values[np.isfinite(values)]
print(f"grid_u=[0.0005,100.0], points={len(u)}")
print(f"min ((abs(J0(u))**-4 - 1)/u**2)={np.min(values):.15f}")
print(f"candidate c0=1 grid check: {bool(np.all(values >= 1.0))}")
print(f"nine equal weights: max a_j^2={1/9:.15f}; exponent=9/4={9/4:.2f}")
print(f"equal-two-phasor slope sqrt(2)/pi={math.sqrt(2)/math.pi:.15f}")
