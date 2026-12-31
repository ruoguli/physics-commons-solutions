# PC-3805: Quantiles of published Population III occupation fits

## Result

This finite-volume benchmark computes the 10%, 50%, and 90% masses from six published LW-only and LW + X-ray halo-occupation fits in three redshift bins. It does not identify the fit's occupation fraction with the card's cold, dense core criterion or solve the fixed-ensemble mechanism-separation question.

## Files and replay

- PROOF.md gives the fit equation, quantiles, and unit convention.
- The PDF and TeX in paper/ are the Paper Preview.
- verify.py independently solves and substitutes all 18 quantiles using the printed fit coefficients.
- trace/trace.md is a sanitized English audit summary; no raw internal transcript is included.
- review.md records the independent source and scope audit.

Run python3 -B verify.py with Python 3. The result is based on rounded Table 2 coefficients and has no fit-covariance uncertainty propagation.

## Review

Submitted as an additional fit-based partial benchmark in [#15651](https://github.com/OpenRSI-Foundation/physics-commons/issues/15651), distinct in method and observable from #6142.
