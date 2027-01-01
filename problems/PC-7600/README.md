# PC-007600: correlation-robust diagnostic partial result

This packet gives a narrowly scoped partial result for **Origin of the low-redshift discrepancy between angular and three-dimensional BAO measurements**.

## Result

Using the same scalar Gaussian comparison model used in the published BAOtr--3D diagnostics, let the two reported angle errors have marginal standard deviations `s1` and `s2` and let their unknown cross-correlation be `rho`. The standardized difference is

`T(rho) = |theta_1-theta_2| / sqrt(s1^2+s2^2-2*rho*s1*s2)`.

Positive semidefiniteness gives `-1 <= rho <= 1`, hence `T(rho) >= |delta|/(s1+s2)`. With the exact DESI values quoted in Sec. VII.1 of arXiv:2611.12556, the z=0.510 BAOtr--DESI lower envelope is **2.66917** standard deviations; the independent-error value is **3.33556**. Using the rounded 4.217 +/- 0.052 degree value gives 2.67117 and 3.33567. The SDSS DR12 comparison gives a corresponding lower envelope **2.22286** (independent-error value 2.87293).

This is a **partial, conditional diagnostic**, not a calibrated p-value and not an explanation of the discrepancy. It assumes a bivariate Gaussian error model with the reported marginal errors and allows every admissible correlation. Unknown selection-dependent bias, non-Gaussian likelihoods, and systematic mean shifts are outside the bound.

## Reproduce

```bash
python3 submission/verify.py
python3 submission/qc_independent.py
```

The full output is in `check_output.txt`. `proof.md` contains the derivation and source locators; `NOVELTY.md` records the claim-by-claim literature comparison. `PAPER_PREVIEW.tex` and `PAPER_PREVIEW.pdf` are the compact manuscript preview.
