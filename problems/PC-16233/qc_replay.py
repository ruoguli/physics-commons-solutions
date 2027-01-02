#!/usr/bin/env python3
"""Round-2 independent replay with SciPy of the Fig. 4 Fisher input check."""
from math import log, exp, erfc, sqrt
from scipy.stats import chi2, norm

means = (2.46, 29.11, 183.43)
errors = (170.19, 253.41, 333.13)
cmb = (-25.65, -244.90, 275.92)
z = tuple(abs(m - c) / s for m, c, s in zip(means, cmb, errors))
p = tuple(2.0 * norm.sf(value) for value in z)
x2 = -2.0 * sum(log(value) for value in p)
combined = chi2.sf(x2, 6)
normal_sigma = norm.isf(combined / 2.0)
closed_form = exp(-x2 / 2.0) * (1.0 + x2 / 2.0 + (x2 / 2.0) ** 2 / 2.0)

print("independent_impl=scipy.stats.norm and scipy.stats.chi2")
print("z=" + ",".join(f"{v:.12f}" for v in z))
print("p=" + ",".join(f"{v:.12f}" for v in p))
print(f"fisher_X2_df6={x2:.12f}")
print(f"chi2_sf={combined:.12f}")
print(f"normal_two_sided_sigma={normal_sigma:.12f}")
print(f"closed_form_chi2_sf={closed_form:.12f}")
print(f"difference={combined - closed_form:.3e}")
assert abs(combined - closed_form) < 1e-14
assert abs(normal_sigma - 0.295997239777) < 1e-10
print("PASS")
