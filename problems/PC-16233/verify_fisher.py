#!/usr/bin/env python3
"""Recompute Chen et al.'s DESI DR1/CMB component Fisher statistic from Fig. 4."""

from itertools import product
from math import erfc, exp, log, sqrt
from statistics import NormalDist


# Values printed in the labels of Fig. 4, page 6, arXiv:2606.00551v1.
means_kms = (2.46, 29.11, 183.43)
stds_kms = (170.19, 253.41, 333.13)
cmb_kms = (-25.65, -244.90, 275.92)

z_components = tuple(
    abs(mean - cmb) / sigma
    for mean, cmb, sigma in zip(means_kms, cmb_kms, stds_kms)
)
p_components = tuple(erfc(z / sqrt(2.0)) for z in z_components)
fisher_x2 = -2.0 * sum(log(p) for p in p_components)

# For a chi-square random variable with 6 degrees of freedom, this is the
# exact survival function: exp(-x/2) * (1 + x/2 + (x/2)^2 / 2).
t = fisher_x2 / 2.0
p_combined = exp(-t) * (1.0 + t + t * t / 2.0)
sigma_two_sided = NormalDist().inv_cdf(1.0 - p_combined / 2.0)

# The paper's 3.45-sigma claim implies this two-sided Gaussian p-value.
p_for_345 = erfc(3.45 / sqrt(2.0))

# Enumerate all endpoint combinations implied by the 2-decimal labels.
rounding_sigmas = []
for endpoints in product((-0.005, 0.005), repeat=9):
    rounded_means = tuple(x + endpoints[i] for i, x in enumerate(means_kms))
    rounded_stds = tuple(x + endpoints[i + 3] for i, x in enumerate(stds_kms))
    rounded_cmb = tuple(x + endpoints[i + 6] for i, x in enumerate(cmb_kms))
    rounded_z = tuple(
        abs(mean - cmb) / sigma
        for mean, cmb, sigma in zip(rounded_means, rounded_cmb, rounded_stds)
    )
    rounded_p = tuple(erfc(z / sqrt(2.0)) for z in rounded_z)
    rounded_x2 = -2.0 * sum(log(p) for p in rounded_p)
    rounded_t = rounded_x2 / 2.0
    rounded_combined_p = exp(-rounded_t) * (1.0 + rounded_t + rounded_t * rounded_t / 2.0)
    rounding_sigmas.append(NormalDist().inv_cdf(1.0 - rounded_combined_p / 2.0))

print("inputs_source=Chen et al., arXiv:2606.00551v1, Fig. 4, p. 6")
print("means_km_s=", ",".join(f"{x:.2f}" for x in means_kms))
print("stds_km_s=", ",".join(f"{x:.2f}" for x in stds_kms))
print("cmb_components_km_s=", ",".join(f"{x:.2f}" for x in cmb_kms))
print("absolute_component_z=", ",".join(f"{x:.12f}" for x in z_components))
print("component_two_sided_p=", ",".join(f"{x:.12f}" for x in p_components))
print(f"fisher_chi2_df6={fisher_x2:.12f}")
print(f"fisher_combined_p={p_combined:.12f}")
print(f"two_sided_gaussian_equivalent_sigma={sigma_two_sided:.12f}")
print(f"two_sided_p_implied_by_3p45_sigma={p_for_345:.12f}")
print(
    "rounding_equivalent_sigma_range="
    f"{min(rounding_sigmas):.12f},{max(rounding_sigmas):.12f}"
)
print("PASS: source-printed figure inputs and stated independent-Gaussian Fisher method replayed")
