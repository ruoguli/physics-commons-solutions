# Quantile benchmark for the Population III halo occupation probability

### Result

Using Eq. (3) and the six Table 2 coefficient triples in Park and Ricotti, arXiv:2603.26353v2, I solved `f_occ(M_p)=p` for `p=0.1, 0.5, 0.9`. Table coefficients below are transcribed at the precision printed in the source. Table 2 does not separately print units. I report the numerical roots in the `M_sun h^-1` coordinate labeled for the occupation fits in Figures 13 and 14. No conversion is applied.

| Redshift bin | Fit | `(M0, beta, Mcut)` | `M10` | `M50` | `M90` | `log10(M90/M10)` |
|---|---|---|---:|---:|---:|---:|
| 25 >= z >= 16 | LW + X-ray | `(2.64e8, 0.340, 6.24e5)` | `9.847429410118e5` | `3.440659725493e7` | `1.936583976181e8` | `2.293713457747` |
| 25 >= z >= 16 | LW-only | `(5.47e8, 0.323, 6.30e5)` | `1.136146827120e6` | `6.399355388675e7` | `3.947541400746e8` | `2.540892233494` |
| 16 >= z >= 14 | LW + X-ray | `(3.21e8, 0.523, 8.40e5)` | `4.237328530524e6` | `8.531047777931e7` | `2.624358237581e8` | `1.791930980818` |
| 16 >= z >= 14 | LW-only | `(2.73e8, 0.588, 1.31e6)` | `5.912144280835e6` | `8.402072381002e7` | `2.282275769896e8` | `1.586623095431` |
| 14 >= z >= 9 | LW + X-ray | `(2.62e9, 0.391, 9.00e5)` | `7.527235058109e6` | `4.450493248153e8` | `2.001127157729e9` | `2.424639207654` |
| 14 >= z >= 9 | LW-only | `(2.85e8, 0.733, 1.62e6)` | `1.260033428533e7` | `1.107361808567e8` | `2.468569866985e8` | `1.292063356350` |

The X-ray/LW-only `M50` ratios are `0.537657235224`, `1.015350426785`, and `4.019005544279` across the three bins. The direction of the fitted median shift therefore changes with redshift. The 10–90% widths range from `1.292063356350` to `2.540892233494` dex. Roots are computed from rounded printed coefficients, without fit-covariance or finite-volume uncertainty propagation.

For `0 < p < 1`, the unsaturated branch is strictly increasing because its log derivative is `beta/M + 2 Mcut^2/M^3 > 0`. The attached replay bisects this equation in log mass and substitutes every root into Eq. (3).
