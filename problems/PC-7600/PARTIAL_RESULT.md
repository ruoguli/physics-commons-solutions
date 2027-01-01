# PC-007600 result and QC verdict

**Verdict: GO (partial result), with a narrow conditional claim.**

## Original problem

**PC-7600**, “Origin of the low-redshift discrepancy between angular and three-dimensional BAO measurements” asks what accounts for the low-redshift mismatch between SDSS angular BAO (`BAOtr`) and transverse distances from 3D clustering, especially at `z=0.510`, where the card quotes `4.81 +/- 0.17 deg` versus the DESI LRG1 equivalent angle `4.217 +/- 0.052 deg` and a `3.34 sigma` independent-error pull.

## New bounded result

The published diagnostic treats the two measurements as independent because their cross-covariance is unavailable. If instead their scalar errors are jointly Gaussian with the same reported marginal standard deviations and arbitrary admissible correlation `rho`, then

`T(rho) = |Delta theta| / sqrt(s_1^2+s_2^2-2 rho s_1 s_2)`.

Since `-1 <= rho <= 1`, `sqrt(s_1^2+s_2^2-2 rho s_1 s_2) <= s_1+s_2`; therefore the standardized residual has the correlation-robust lower bound

`T(rho) >= |Delta theta|/(s_1+s_2)`.

Using the pinned DESI vector values recorded in Sec. VII.1 of arXiv:2611.12556,

- `theta_BAOtr = 4.81 deg`, `s_BAOtr = 0.17 deg`;
- `x_DESI = 13.58758434`, `s_x = 0.16836678`, with `theta_DESI = (180/pi)/x_DESI = 4.2167745259 deg` and first-order `s_DESI = (180/pi)s_x/x_DESI^2 = 0.0522509911 deg`;
- `Delta theta = 0.5932254741 deg`;
- `T(0) = 3.3355622955`, while `min_{rho in [-1,1]} T(rho) = 2.6691690826` and `max T(rho)=5.0380506796`.

With the rounded card/source values `4.217 +/- 0.052 deg`, the corresponding values are `3.3356745143`, `2.6711711712`, and `5.0254237288`.

The same calculation for the SDSS DR12 point `D_M/r_d=13.366 +/- 0.204` gives `T(0)=2.8729271998` and `min T=2.2228601215` after the same first-order angle conversion.

## Scope and limitation

This constrains the effect of an unknown *statistical cross-correlation* under the scalar Gaussian model. It does not identify the origin of the BAOtr offset. In particular it does not bound a shared or method-specific systematic bias, a selection-window response, a non-Gaussian likelihood, or a mismatch in effective redshift weights. It therefore addresses only one explicit open subpart (“correlated statistical fluctuations”) and leaves the physical/systematic origin open.

## Independent QC

`submission/verify.py` checks both the algebraic inequality and the numerical values. `submission/qc_independent.py` recomputes the endpoints with an independent implementation and verifies monotonicity in `rho`. Both exit with code 0; full output is in `check_output.txt`.
