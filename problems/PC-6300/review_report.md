# PC-6300 finite-size correction for the 2D electron gas

For a spin-unpolarized two-dimensional electron gas in a square periodic cell, we add an Ewald sum–integral correction based on a thermodynamic trial structure factor. Under the regularity assumptions in the derivation, its leading contribution at fixed positive temperature is $+k_B T/(2N)$. A separate residual fitted from two cells accounts empirically for the size dependence left by the mesh correction.

The direct tests hold $r_s$ and $\Theta=k_B T/E_F$ fixed as N varies. The measured states $(r_s,\Theta)$ are (10, 4), (30, 1), (30, 4), with coupling parameters $e^2/(r_s a_0 k_B T)=r_s/\Theta$ of 2.5, 30, 7.5, respectively.

At (10,4) and P=80 the HNC correction changes the N=14 to 54 reduced-energy gap from +0.01023970 to -0.00107400 (95% interval [-0.00285925, +0.00071125]). At (30,1) and P=80 it changes the N=14 to 70 gap from +0.00129031 to -0.00098858. The original N=14 prediction also misses the N=70 measurement by -0.00083970 (observed minus predicted, checked 95% interval [-0.00128041, -0.00039900]). These results motivate the residual fit below.

The fitted residual reduces the observed size gap in 4 of 4 tests by the conservative statistical criterion. The nominal 95% prediction residual interval includes zero in 3 tests.

## Correction and conventions

Let $A=N/n$, $u(q)=2\pi e^2/q$, and $\xi_A$ be the Madelung constant in the measured energy convention. Use

```text
Delta_N[S_*] = (1/2) integral d^2q/(2*pi)^2 u(q)[S_*(q)-1]
             - (1/(2A)) sum_(G!=0) u(G)[S_*(G)-1] - xi_A/2
v_N^corr = v_N + Delta_N[S_*]
```

With $I$ and $Q_N$ denoting the weighted half-integral and half-sum, the exact residual is $Q_N[S_N-S]+(Q_N-I)[S-S_*]$. The first term measures the change in the structure factor induced by the finite cell. The second measures trial-model error in the correction. The derivation shows the cancellation of the self/background term, the contribution of the missing zero mode, and the next term if the small-wavevector expansion has a quadratic coefficient. It gives a conditional bound on the trial-model mesh error and the exact mesh crossover for the Debye-Hückel model. [Full derivation](derive.md) [Bound checks](results/mesh_model_error_check.json) [Debye-Hückel checks](results/debye_mesh_check.json)

The implementation uses exact square-lattice shell multiplicities, the exact $S(q)/q$ limit, a spline residual, and an analytic inverse-cubic tail. The full HNC reference curve retains the crossover and the correlation peak. The spread under origin and tail variations is tabulated separately from the statistical errors. [Correction code](correction.py) [Reference sensitivity](results/direct_model_sensitivity.json)

For comparison, the exact Debye-Hückel mesh benchmark at $(r_s,\Theta)=(1,4)$ and $N=34$ gives about $0.755\, k_B T/(2N)$, illustrating the finite-cell effect of the screening scale. [Benchmark calculation](results/debye_mesh_check.json)

## Direct energy measurements

Here and below, $E=r_s v$ is in reduced Hartree units per electron. PIMC runs use canonical spin sectors, independent seeds, and the primitive imaginary-time action. The energy is the ratio of the signed Ewald potential numerator to the mean sign. The analysis checks the full measurement count and the independently stored accumulation means. Each reported standard error is the maximum across the selected correlated-block and block-jackknife estimates. [Run-level data](results/direct_validation.json) [Chain diagnostics](results/chain_diagnostics.json)

The production data contain 26 independent histories and 4,800,000 measurements.

| State | N | P | Samples | Raw E | SE | HNC corrected E | Mean sign |
| --- | --- | --- | --- | --- | --- | --- | --- |
| (10, 4) | 14 | 160 | 200000 | -0.91340382 | 0.00048603 | -0.89827459 | 0.96863 |
| (10, 4) | 14 | 40 | 100000 | -0.91448294 | 0.00065277 | -0.89935371 | 0.96764 |
| (10, 4) | 14 | 40 | 100000 | -0.91366377 | 0.00067992 | -0.89853454 | 0.96992 |
| (10, 4) | 14 | 80 | 100000 | -0.91456829 | 0.00072674 | -0.89943906 | 0.96110 |
| (10, 4) | 34 | 40 | 100000 | -0.90575025 | 0.00082092 | -0.89964658 | 0.90430 |
| (10, 4) | 54 | 160 | 200000 | -0.90386330 | 0.00056582 | -0.90004778 | 0.88150 |
| (10, 4) | 54 | 40 | 200000 | -0.90337054 | 0.00055769 | -0.89955502 | 0.85379 |
| (10, 4) | 54 | 80 | 200000 | -0.90432859 | 0.00053259 | -0.90051306 | 0.87336 |
| (10, 4) | 74 | 80 | 200000 | -0.90189646 | 0.00055116 | -0.89912430 | 0.83435 |
| (30, 1) | 14 | 160 | 200000 | -1.03048957 | 0.00013597 | -1.02785058 | 0.94268 |
| (30, 1) | 14 | 320 | 200000 | -1.03012132 | 0.00011459 | -1.02748233 | 0.93200 |
| (30, 1) | 14 | 80 | 200000 | -1.03052424 | 0.00013525 | -1.02788525 | 0.94014 |
| (30, 1) | 14 | 80 | 200000 | -1.03025223 | 0.00012300 | -1.02761324 | 0.93583 |
| (30, 1) | 34 | 160 | 200000 | -1.02910127 | 0.00014688 | -1.02825966 | 0.84896 |
| (30, 1) | 34 | 320 | 200000 | -1.02926326 | 0.00015316 | -1.02842165 | 0.86085 |
| (30, 1) | 34 | 80 | 200000 | -1.02909020 | 0.00015366 | -1.02824859 | 0.83202 |
| (30, 1) | 54 | 80 | 200000 | -1.02896762 | 0.00016995 | -1.02848116 | 0.77045 |
| (30, 1) | 70 | 160 | 200000 | -1.02881512 | 0.00021058 | -1.02845503 | 0.66682 |
| (30, 1) | 70 | 80 | 200000 | -1.02908504 | 0.00017365 | -1.02872495 | 0.78782 |
| (30, 1) | 98 | 80 | 200000 | -1.02893654 | 0.00019041 | -1.02869307 | 0.60348 |
| (30, 1) | 98 | 80 | 200000 | -1.02850808 | 0.00017898 | -1.02826461 | 0.72115 |
| (30, 4) | 14 | 80 | 200000 | -1.00347981 | 0.00021087 | -0.99802196 | 0.99879 |
| (30, 4) | 34 | 200 | 200000 | -0.99995642 | 0.00021721 | -0.99781076 | 0.99535 |
| (30, 4) | 34 | 80 | 200000 | -1.00078957 | 0.00022780 | -0.99864391 | 0.99835 |
| (30, 4) | 34 | 80 | 200000 | -1.00009682 | 0.00021166 | -0.99795116 | 0.99865 |
| (30, 4) | 54 | 80 | 200000 | -0.99938093 | 0.00022470 | -0.99805343 | 0.99578 |

| State | N | P | Independent seeds | Pooled raw E | SE | Replica energy p |
| --- | --- | --- | --- | --- | --- | --- |
| (10, 4) | 14 | 40 | 2 | -0.91409003 | 0.00047089 | 0.385 |
| (30, 1) | 14 | 80 | 2 | -1.03037536 | 0.00009100 | 0.137 |
| (30, 1) | 98 | 80 | 2 | -1.02870907 | 0.00013041 | 0.101 |
| (30, 4) | 34 | 80 | 2 | -1.00041778 | 0.00015506 | 0.026 |

The two N=98 runs have mean signs 0.603 ± 0.079 and 0.721 ± 0.068 (one standard error) and integrated sign autocorrelation times of 841 and 839 measurements.

Both original strong-coupling anchors and their named holdouts are retained. The N=34 anchor followed the first N=14 comparison and was frozen before its larger-cell histories were examined. The report includes every baseline, the half- and quarter-chain estimates, the sign benchmarks, and the complete imaginary-time and replica checks. [Direct validation](direct_validation.md)

At (30,4) and N=34, the original P=80 sign motivated two further histories. The P=200 row uses the resolution of the published benchmark. [Sign diagnostic](sign_check_protocol.md) [Published sign data](reference_data/rodare_5025/Annalen_Fig6a.txt)

| History | P | Mean sign | SE | Raw energy | SE |
| --- | --- | --- | --- | --- | --- |
| Training | 80 | 0.998350 | 0.000523 | -1.00078957 | 0.00022780 |
| Replica | 80 | 0.998650 | 0.000443 | -1.00009682 | 0.00021166 |
| Finer step | 200 | 0.995350 | 0.001221 | -0.99995642 | 0.00021721 |
| Published | 200 | 0.995878 | 0.000036 |  |  |

| Comparison | Quantity | Difference | 95% statistical interval |
| --- | --- | --- | --- |
| Replica minus training | Mean sign | +0.00030000 | [-0.00106502, +0.00166502] |
| Replica minus training | Raw energy | +0.00069275 | [+0.00007853, +0.00130698] |
| P=200 minus pooled P=80 | Mean sign | -0.00317453 | [-0.00580233, -0.00054673] |
| P=200 minus pooled P=80 | Raw energy | +0.00046137 | [-0.00007043, +0.00099316] |

The same-P benchmark difference is -0.43 combined standard errors. The new histories sample only N=34, so this check leaves the time-step dependence of the third-state size gap unresolved. The frozen prediction used the training history alone.

## Fitted residual and independent larger-cell tests

Set $y_N(P)=E_N(P)+r_s\Delta_N[S_*]$, and fit $y_N(P)=E_\infty(P)+b_P/N$ using the two listed smaller cells. The net correction is $r_s\Delta_N[S_*]-b_P/N$. A $1/N$ intrinsic correction follows if the finite-cell structure factor has an integrated expansion of that order. Here the coefficient is empirical, and its value depends on density, temperature and the time discretization. We selected the residual form after examining the original runs. All predictions below were frozen before their named new simulations started. The N=70, P=160 test uses a fresh history at a previously measured cell size. [Frozen inputs](results/prospective_residual_predictions.json)

A correction affine in $1/N$ cancels from the raw target prediction after the two-cell fit. The HNC correction changes the raw prediction through the curvature of the mesh correction across the sizes. [Prediction algebra](derive.md#residual-size-dependence)

At (30,4) the N=14 and 34 training histories were complete before the N=54 prediction was frozen and its simulation started. The density matches (30,1) and the degeneracy parameter matches (10,4). [Third-state protocol](cross_regime_protocol.md) [Frozen inputs](results/prospective_cross_regime_predictions.json)

| State | P | Training N | Larger N | E_inf(P) | Intercept SE | Predicted raw E |
| --- | --- | --- | --- | --- | --- | --- |
| (10, 4) | 80 | 14, 54 | 74 | -0.90088896 | 0.00076266 | -0.90338682 |
| (30, 1) | 80 | 14, 34 | 98 | -1.02860715 | 0.00026887 | -1.02872622 |
| (30, 1) | 160 | 14, 34 | 70 | -1.02854602 | 0.00026722 | -1.02876703 |
| (30, 4) | 80 | 14, 34 | 54 | -0.99907928 | 0.00041444 | -1.00013266 |

| State | P | Larger N | Raw size gap | Observed raw E | Prediction residual | 95% residual interval | Upper ratio | Reduction p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (10, 4) | 80 | 74 | +0.01267183 | -0.90189646 | +0.00149036 | [-0.00009124, +0.00307196] | 0.312 | 2.7e-20 |
| (30, 1) | 80 | 98 | +0.00166629 | -1.02870907 | +0.00001715 | [-0.00050683, +0.00054113] | 0.477 | 6.1e-06 |
| (30, 1) | 160 | 70 | +0.00167444 | -1.02881512 | -0.00004810 | [-0.00063876, +0.00054256] | 0.669 | 0.0018 |
| (30, 4) | 80 | 54 | +0.00409887 | -0.99938093 | +0.00075172 | [+0.00002231, +0.00148114] | 0.467 | 3.6e-14 |

The raw size gap uses the smallest training cell. The upper ratio divides an upper limit on the absolute residual by a lower limit on the absolute raw gap, with approximate joint 95% coverage for each target. Reported upper ratios are rounded upward. The supplementary reduction test uses two linear contrasts with the covariance induced by sharing the same inputs. [Comparison data](results/residual_validation.json) [Validation protocol](validation_protocol.md)

## Dependence on the extrapolation model

Each intercept uses the same two smaller cells at the stated density, temperature and time resolution. [Frozen predictions](results/prospective_residual_predictions.json)

| State | P | HNC + 1/N | HNC + N^-3/2 | Raw linear in 1/N | HNC constant | Thermal constant |
| --- | --- | --- | --- | --- | --- | --- |
| (10, 4) | 80 | -0.90088896 | -0.90067640 | -0.90074469 | -0.90013780 | -0.90050528 |
| (30, 1) | 80 | -1.02860715 | -1.02843254 | -1.02819058 | -1.02786936 | -1.02903302 |
| (30, 1) | 160 | -1.02854602 | -1.02840657 | -1.02812946 | -1.02803936 | -1.02898159 |
| (30, 4) | 80 | -0.99907928 | -0.99886726 | -0.99890640 | -0.99830896 | -0.99876907 |

Larger-cell residuals (observed minus predicted) with the same training pairs.

| State | P | Target N | HNC + 1/N | HNC + N^-3/2 | Raw linear in 1/N | HNC constant | Thermal constant | Raw constant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (10, 4) | 80 | 74 | +0.00149036 | +0.00145028 | +0.00146351 | +0.00101350 | +0.00131152 | +0.00600997 |
| (30, 1) | 80 | 98 | +0.00001715 | -0.00007065 | -0.00020637 | -0.00059623 | +0.00049402 | +0.00133260 |
| (30, 1) | 160 | 70 | -0.00004810 | -0.00009819 | -0.00021364 | -0.00041567 | +0.00040456 | +0.00103378 |
| (30, 4) | 80 | 54 | +0.00075172 | +0.00070224 | +0.00071116 | +0.00025553 | +0.00062270 | +0.00285743 |

At (10,4) the HNC-only prediction has the smallest absolute point residual. At (30,1) the two fitted HNC residuals both give predictions consistent with the N=98 result, while the HNC-only and thermal-only constant fits miss it at their nominal 95% statistical resolution. The tests leave the residual exponent and the infinite-size intercept model dependent.

The fitted prediction at (30,4) misses the N=54 energy by +0.00075172 (nominal 95% interval [+0.00002231, +0.00148114]). The HNC-only residual there is +0.00025553 (95% interval [-0.00028120, +0.00079226]). The third-state result supports size-gap reduction and exposes residual model sensitivity within that gap.

For the retrospective seed sensitivity check, pooling both N=34 P=80 histories changes the N=54 prediction to -0.99966448. The resulting residual is +0.00028355 (95% interval [-0.00031333, +0.00088042]). [Comparison data](results/residual_validation.json)

Refits using every measured size give the following fixed-P thermodynamic intercepts. The standard errors are conditional on the fitted form. The reported chi-squared tests residual size dependence within each data set.

| State | P | Fit sizes | HNC + 1/N intercept | SE | χ² / dof |
| --- | --- | --- | --- | --- | --- |
| (10, 4) | 40 | 14, 34, 54 | -0.89984020 | 0.00069239 | 0.05 / 1 |
| (10, 4) | 80 | 14, 54, 74 | -0.89988528 | 0.00053628 | 3.43 / 1 |
| (30, 1) | 80 | 14, 34, 54, 70, 98 | -1.02870374 | 0.00010451 | 2.28 / 3 |
| (30, 1) | 160 | 14, 34, 70 | -1.02857630 | 0.00019256 | 0.03 / 1 |
| (30, 4) | 80 | 14, 34, 54 | -0.99826295 | 0.00022929 | 0.88 / 1 |

To test the residual exponent, fit $y_N(P)=C_P+B_PN^{-p}$ separately at each $P$ with at least three measured sizes. Sum the chi-squared values over time resolutions within each state. The column at zero uses the logarithmic limit of the finite-cell fits.

| State | Degrees of freedom | p → 0 | p=0.5 | p=1 | p=1.5 | p=2 |
| --- | --- | --- | --- | --- | --- | --- |
| (10, 4) | 2 | 3.62 | 3.55 | 3.48 | 3.42 | 3.37 |
| (30, 1) | 4 | 4.59 | 2.82 | 2.31 | 2.51 | 2.98 |
| (30, 4) | 1 | 1.03 | 0.95 | 0.88 | 0.81 | 0.76 |

These fits allow several powers at the measured sizes. At (30,1), the P=80 intercept is -1.02912439 for p=0.5, -1.02870374 for p=1 and -1.02857940 for p=1.5. As p approaches zero, a finite slope in log N over the observed sizes can give an unbounded intercept. The extrapolated energy requires physical assumptions about the residual. [Exponent profile](results/size_exponent_profile.json)

## Imaginary time and limits

| State | N | P increase | Energy difference | 95% interval |
| --- | --- | --- | --- | --- |
| (10, 4) | 14 | 40 to 80 | -0.00047826 | [-0.00219841, +0.00124189] |
| (10, 4) | 14 | 40 to 160 | +0.00068622 | [-0.00064831, +0.00202074] |
| (10, 4) | 14 | 80 to 160 | +0.00116447 | [-0.00057159, +0.00290054] |
| (10, 4) | 54 | 40 to 80 | -0.00095805 | [-0.00248346, +0.00056737] |
| (10, 4) | 54 | 40 to 160 | -0.00049276 | [-0.00206416, +0.00107865] |
| (10, 4) | 54 | 80 to 160 | +0.00046529 | [-0.00106132, +0.00199190] |
| (30, 1) | 14 | 80 to 160 | -0.00011421 | [-0.00044071, +0.00021229] |
| (30, 1) | 14 | 80 to 320 | +0.00025404 | [-0.00003586, +0.00054393] |
| (30, 1) | 14 | 160 to 320 | +0.00036824 | [+0.00001657, +0.00071991] |
| (30, 1) | 34 | 80 to 160 | -0.00001107 | [-0.00043427, +0.00041213] |
| (30, 1) | 34 | 80 to 320 | -0.00017306 | [-0.00060499, +0.00025886] |
| (30, 1) | 34 | 160 to 320 | -0.00016199 | [-0.00058448, +0.00026049] |
| (30, 1) | 70 | 80 to 160 | +0.00026992 | [-0.00028024, +0.00082008] |
| (30, 4) | 34 | 80 to 200 | +0.00046137 | [-0.00007043, +0.00099316] |

| State | N pair | P increase | Change in cell-size gap | 95% interval |
| --- | --- | --- | --- | --- |
| (10, 4) | 14 to 54 | 40 to 80 | -0.00047979 | [-0.00276603, +0.00180646] |
| (10, 4) | 14 to 54 | 40 to 160 | -0.00117897 | [-0.00323291, +0.00087496] |
| (10, 4) | 14 to 54 | 80 to 160 | -0.00069919 | [-0.00300212, +0.00160374] |
| (30, 1) | 14 to 34 | 80 to 160 | +0.00010314 | [-0.00042717, +0.00063344] |
| (30, 1) | 14 to 70 | 80 to 160 | +0.00038413 | [-0.00024985, +0.00101811] |
| (30, 1) | 14 to 34 | 80 to 320 | -0.00042710 | [-0.00094433, +0.00009014] |
| (30, 1) | 14 to 34 | 160 to 320 | -0.00053024 | [-0.00107663, +0.00001616] |
| (30, 1) | 34 to 70 | 80 to 160 | +0.00028099 | [-0.00040594, +0.00096792] |

The three-resolution campaign measures the two training cells in each regime. The larger-minus-smaller raw gap isolates the size dependence. The two-cell intercept uses the same HNC mesh correction and $1/N$ fit at each resolution. The primitive interaction-energy estimator converges at fixed N by the bridge argument in the derivation. [Campaign protocol](time_convergence_protocol.md) [Time estimates](results/time_convergence.json)

| State | N pair | P | Raw gap ± SE | Two-cell intercept ± SE |
| --- | --- | --- | --- | --- |
| (10, 4) | 14, 54 | 40 | +0.01071949 ± 0.00072990 | -0.89976299 ± 0.00077070 |
| (10, 4) | 14, 54 | 80 | +0.01023970 ± 0.00090100 | -0.90088896 ± 0.00076266 |
| (10, 4) | 14, 54 | 160 | +0.00954052 ± 0.00074591 | -0.90066839 ± 0.00078257 |
| (30, 1) | 14, 34 | 80 | +0.00128516 ± 0.00017858 | -1.02860715 ± 0.00026887 |
| (30, 1) | 14, 34 | 160 | +0.00138830 ± 0.00020015 | -1.02854602 ± 0.00026722 |
| (30, 1) | 14, 34 | 320 | +0.00085806 ± 0.00019129 | -1.02907918 ± 0.00027245 |

| State | N pair | Quantity | P increase | Change | 95% interval | Upper fraction of finer raw gap |
| --- | --- | --- | --- | --- | --- | --- |
| (10, 4) | 14, 54 | Raw gap | 40 to 80 | -0.00047979 | [-0.00276603, +0.00180646] | 0.379 |
| (10, 4) | 14, 54 | Raw gap | 80 to 160 | -0.00069919 | [-0.00300212, +0.00160374] | 0.425 |
| (10, 4) | 14, 54 | Two-cell intercept | 40 to 80 | -0.00112597 | [-0.00326798, +0.00101603] |  |
| (10, 4) | 14, 54 | Two-cell intercept | 80 to 160 | +0.00022057 | [-0.00192564, +0.00236679] |  |
| (30, 1) | 14, 34 | Raw gap | 80 to 160 | +0.00010314 | [-0.00042717, +0.00063344] | 0.764 |
| (30, 1) | 14, 34 | Raw gap | 160 to 320 | -0.00053024 | [-0.00107663, +0.00001616] | 2.739 |
| (30, 1) | 14, 34 | Two-cell intercept | 80 to 160 | +0.00006113 | [-0.00069163, +0.00081388] |  |
| (30, 1) | 14, 34 | Two-cell intercept | 160 to 320 | -0.00053316 | [-0.00129060, +0.00022429] |  |

The upper fraction uses an upper limit on the step change and a lower limit on the finer gap, with approximate joint 95% coverage for each pair. Fit the three points to a constant plus $P^{-1}$ or $P^{-2}$ and compare the continuum estimates. The last column tests the $P^{-2}$ law against the finest measurement using only the two coarser points to predict it.

| State | Quantity | Continuum if P^-1 | Continuum if P^-2 | 95% interval if P^-2 | Finest minus coarse prediction (95% interval) |
| --- | --- | --- | --- | --- | --- |
| (10, 4) | Raw gap | 0.00926673 | 0.00964416 | [+0.00832339, +0.01096492] | [-0.00326549, +0.00210701] |
| (10, 4) | Two-cell intercept | -0.90124185 | -0.90093602 | [-0.90223009, -0.89964194] | [-0.00194903, +0.00295316] |
| (30, 1) | Raw gap | 0.00090346 | 0.00104115 | [+0.00071611, +0.00136620] | [-0.00118397, +0.00007193] |
| (30, 1) | Two-cell intercept | -1.02904282 | -1.02888596 | [-1.02934221, -1.02842971] | [-0.00141407, +0.00031719] |

The continuum intervals are conditional on the assumed time law, equilibrium and the statistical errors. The intercept also assumes a $1/N$ residual size dependence. The remaining absolute bias of the thermodynamic intercept is unresolved.

The last step comparison at (10,4) limits the gap change to 0.425 of the finer raw gap. At (30,1) the gap remains positive at P=320. Its last step change is -0.00053024 and the upper fraction is 2.739, leaving its precision relative to the raw size gap unresolved.

As a sensitivity check using every measured cell in the two original states, fit $y_N(P)=C+B N^{-p}+D P^{-s}+F N^{-p}P^{-s}$. The mixed term permits the residual size coefficient to depend on P. These fits include the larger-cell observations used earlier to evaluate the frozen predictions.

| State | Time power | Mixed term | C at p=1 | 95% statistical interval | χ² / dof |
| --- | --- | --- | --- | --- | --- |
| (10, 4) | 1 | omitted | -0.90003711 | [-0.90106599, -0.89900822] | 6.13 / 5 |
| (10, 4) | 1 | included | -0.90068189 | [-0.90236436, -0.89899942] | 5.22 / 4 |
| (10, 4) | 2 | omitted | -0.90009924 | [-0.90091839, -0.89928008] | 6.16 / 5 |
| (10, 4) | 2 | included | -0.90039690 | [-0.90148306, -0.89931073] | 5.49 / 4 |
| (30, 1) | 1 | omitted | -1.02864500 | [-1.02893488, -1.02835511] | 7.54 / 7 |
| (30, 1) | 1 | included | -1.02889898 | [-1.02943628, -1.02836167] | 6.30 / 6 |
| (30, 1) | 2 | omitted | -1.02867898 | [-1.02891533, -1.02844263] | 7.68 / 7 |
| (30, 1) | 2 | included | -1.02881739 | [-1.02919920, -1.02843559] | 6.84 / 6 |

Across p=0.5, 1 and 1.5 and both time powers, the joint fit point estimates span -0.90176323 to -0.89986411 at (10, 4) and -1.02975363 to -1.02847648 at (30, 1). [Joint fit data](results/time_convergence.json)

![Raw and HNC-corrected direct energy measurements](results/direct_energy_validation.png)

Filled markers use all available replicas in a cell at the stated P. The fit lines and open diamonds use the original frozen training inputs. [Vector figure](results/direct_energy_validation.pdf)

At (50,1), interpolating a smaller cell's public structure factor worsens a larger-cell comparison. The public tabulations have incomplete directional coverage and omit mode covariances, so their energy reconstruction also requires a model. [Failed interpolation](results/strong_validation_exploratory.json) [Source audit](source_audit.md)

## Reproduction and sources

The compact materials contain the code, configurations, processed observations, and archived history digests for each admitted production run. The companion energy-series archive supplies the original arrays used to reproduce the run statistics and larger-cell comparisons. The full HDF5 histories remain in the separate original archive. [Reproduction guide](reproduce.md) [Original file manifest](review_manifest.json) [Local verification](verification.md)

- The 3D sum–integral method and intrinsic-error distinction precede this work. [Dornheim and Vorberger (2021)](https://arxiv.org/abs/2101.11364)
- The ground-state 2D image-sum result gives the distinct $N^{-5/4}$ scaling. [Drummond et al. (2008)](https://arxiv.org/abs/0806.0957v2)
- The fixed-cell time-step limit uses the periodic heat kernel and Brownian-bridge trace. [Faris (2004)](https://archive.math.arizona.edu/faris/talks/FKac.pdf)
- The finite-temperature HNC curves, structural comparisons, and independent sign benchmarks come from the two deposited studies. [Kalkavouras et al.](https://arxiv.org/abs/2601.14989v2) [Dornheim et al.](https://arxiv.org/abs/2607.11406v1) [RODARE dataset 4982](https://doi.org/10.14278/rodare.4982) [RODARE dataset 5025](https://doi.org/10.14278/rodare.5025)
- The PIMC implementation uses ISHTAR, commit `7ded456da30e2e14896c185f7aff7a4c5c65d213`, with two recorded source changes for the local 2D-only build and its Ewald pair evaluations. [ISHTAR software](https://doi.org/10.5281/zenodo.10497098) [Numerical audit](ewald_interpolation_bound.md)
