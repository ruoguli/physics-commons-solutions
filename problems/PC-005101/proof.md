# PC-5101 variant: area-density weighted round inverse

## Exact scope

This is a partial computational result for the canonical PC-005101 card. It does not solve the generic near-merger or total-cost question. The tested family is the same equal-mass, time-symmetric, axisymmetric Brill–Lindquist common-horizon family used by accepted issue #12047.

## Construction

The normalized horizon metric used by the pinned code is

\[g = w\left(\frac{q^2}{u}dx^2+u\,d\varphi^2\right),\qquad u=1-x^2,\qquad dA=wq\,dx\,d\varphi.\]

Let `D` be the diagonal round-sphere inverse square root with entries
\[D_{\ell m}= [t(t-1)]^{-1/2},\qquad t=\ell(\ell+1),\]
on the constant-free harmonic space. If `Pi` denotes synthesis to the round quadrature grid and `Pi*` its weighted analysis, the prior accepted packet used
\[P_-=D\,\Pi^* M_{w/q}\,\Pi D.\]

The new bounded variant replaces the multiplier by the area-density factor:
\[\boxed{P_+=D\,\Pi^* M_{wq}\,\Pi D.}\]

The implementation changes only this pointwise multiplier in the accepted `verify.py`; all horizon construction, weak-form operators `M,B`, fixed random starting block, batching, tolerances, eigenvalue checks, and action-count accounting are unchanged.

For any fixed smooth positive horizon, if `c_-=min(wq)>0` and `c_+=max(wq)`, then the positive multiplier gives the elementary bound
\[c_-\|Dr\|_2^2 \le r^T P_+ r \le c_+\|Dr\|_2^2.\]
This establishes positive definiteness and fixed-geometry spectral equivalence to the round inverse factor. A principal-symbol comparison makes the pointwise choice more explicit. In a round orthonormal covector frame, write squared components as `a,b >= 0`. The principal symbol of `H+G` is

\[p(a,b)=\frac{q}{w}\left(\frac{a}{q^2}+b\right)^2,\qquad p_0(a,b)=(a+b)^2.\]

Its ratio to the round symbol ranges from `1/(w q^3)` (radial covectors) to `q/w` (azimuthal covectors). Multiplying by the `w/q` used in the accepted preconditioner puts the principal preconditioned ratio in `[q^{-4},1]`; multiplying by `wq` instead gives `[q^{-2},q^2]`. Within the scalar family `w q^alpha`, the `alpha=1` choice centers the two logarithmic endpoint factors: their exponents are `-2` and `+2`. Equivalently, it minimizes `max(|alpha-3|, |alpha+1|)`. The endpoint ratio, and hence the local condition-number envelope `q^4`, is unchanged; this is a balance around one, not a sharper condition-number bound or a uniform PCG convergence theorem. Lower-order curvature terms and discrete projection also matter.

## Reproducible comparison

The baseline replay is the exact pinned revision with `w/q`; the variant uses `wq`. Both were run under Python 3.14.4 with NumPy 2.3.5 and SciPy 1.18.1, with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1`. The outer residual target is `2e-7`; each PCG residual target is `1e-11`; at most six columns are batched.

| separation `a` | `L` | baseline mean PCG | variant mean PCG | baseline M/B columns | variant M/B columns | dense M/B |
|---:|---:|---:|---:|---:|---:|---:|
| 0.70 | 20 | 16.000 | 14.931 | 1224 / 1296 | 1147 / 1219 | 360 / 360 |
| 0.70 | 30 | 18.292 | 16.944 | 1389 / 1461 | 1292 / 1364 | 840 / 840 |
| 0.76 | 20 | 21.440 | 18.881 | 1885 / 1969 | 1670 / 1754 | 360 / 360 |
| 0.76 | 30 | 23.556 | 21.578 | 2210 / 2300 | 2032 / 2122 | 840 / 840 |
| 0.76 | 46 | 28.244 | 24.344 | 2632 / 2722 | 2281 / 2371 | 2024 / 2024 |

Every variant run recovered the same three lowest generalized eigenvalues as the baseline to the stated residual tolerance, with the fourth eigenvalue separated by more than `0.001` in the recorded checks. The hardest case therefore improves the accepted preconditioner by 13.8% in mean inner iterations and 13.3% and 12.9% in M and B action columns, respectively, but still uses more operator-action columns than dense assembly. Wall times are hardware-dependent and are not claimed as a result.

## Novelty boundary

The accepted #12047 packet explicitly uses `w/q` and reports its counts. The opened Chaudhary et al. paper (arXiv:2608.12211v1, Sec. 5 and Appendix B) discusses simple matrix-free preconditioners but gives no `wq` formula or these horizon tests. I found no exact PC-5101 issue other than #12047 and no opened source stating this `wq` construction. This is a bounded novelty comparison, not a priority claim.

## Limits

- Only two distorted separations and resolutions through `L=46` were tested, all axisymmetric and time-symmetric.
- The variant has no proof of uniform convergence as the horizon shape changes and no test on generic merger horizons.
- It remains above the dense assembly action count at the largest case and therefore does not close the card's total-cost target.
- The result is an improvement of the published partial record, not a full solution.
