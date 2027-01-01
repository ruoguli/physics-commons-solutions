# PC-014773 — independent source-consistency audit

## QC verdict

**GO as a clearly bounded partial result; not a full solution.** No accepted result or all-state issue targets `PC-014773` (exact six-digit ID/title searches were run on January 1, 2027). The record is marked `partially_resolved`, expert-verified, with no checker.

## Exact problem

**Reconciliation of ALICE pion–kaon femtoscopy with dispersive scattering.** The open part asks whether a scattering-constrained amplitude can fit the three ALICE `pi^± K_S^0` correlation selections with an emission-separation distribution and correlated-pair strength compatible with independent source information, and what explains the unusually small fitted radii.

## New bounded result

The independent Gaussian-source model gives an exact cross-species radius identity. Let the pion and kaon emission coordinates be independent, co-centered isotropic Gaussians with Cartesian variances `sigma_pi^2` and `sigma_K^2`. In the convention `S_ij(r)=exp[-r^2/(4 R_ij^2)]/(4 pi R_ij^2)^(3/2)`, the Fourier transform is `exp(-R_ij^2 q^2)`, the identical-pair radius is `R_ii=sigma_i`, and

`R_piK^2 = (R_pipi^2 + R_KK^2)/2`.                                  (1)

For each mixed-pair selection, the published mean `k_T` is applied as an equal-momentum proxy to both identical-pair source fits, using `m_T,i=sqrt(k_T^2+m_i^2)`. For the main table, `m_K±=0.493677 GeV` is used with the measured charged-kaon line. The direct neutral check separately uses the measured K_S^0 source radius. The mixed pair does not assign the same transverse momentum to each species event by event. The Table 4 central-value lines from ALICE arXiv:2310.07509 are used consistently for both checks. Table 4 gives the uncorrected PRF radius coefficients. Pion/charged-kaon multiplicity bins are the nearest available event classes, not identical samples.

| ALICE `pi K` selection | equal-`k_T` proxy | predicted `R_piK` (fm) | dispersive fit `R` (fm) | central ratio |
|---|---:|---:|---:|---:|
| 0–100% multiplicity, `k_T>0`, mean `k_T=0.655` | `N_trk=3–18 (pi), 1–18 (K±)` | 1.1819 | 0.36 | 3.2830 |
| 0–100% multiplicity, `k_T<0.5`, mean `k_T=0.323` | `N_trk=3–18 (pi), 1–18 (K±)` | 1.2584 | 0.41 | 3.0694 |
| 0–5% multiplicity, `k_T<0.5`, mean `k_T=0.326` | `N_trk>30` | 1.6160 | 0.68 | 2.3765 |

The Table 4 radius uncertainties are marginal. Their coefficient covariance is unavailable, so the checker’s zero-covariance propagation is illustrative only and no significance is inferred.

### Direct neutral-kaon cross-check for selection I

ALICE arXiv:2111.06611 Table 3 reports a 13 TeV minimum-bias `K_S^0K_S^0` Gaussian source radius `R=1.039±0.089` fm, averaged over `k_T=0.5–0.7 GeV/c`. That interval contains the mixed-pair mean `k_T=0.655`, but it does not establish an event-by-event or identical event-selection match. Combining this neutral-kaon radius with the Table 4 pion line under the same equal-`k_T` proxy gives `R_piK=1.1600` fm and central ratio `1.1600/0.36=3.2221`. This removes the charged-kaon species proxy for that selection, while retaining the minimum-bias versus PC multiplicity-selection mismatch. The direct check also has an illustrative zero-covariance uncertainty only.

## Interpretation and limits

Under the independent Gaussian source null model and the charged-kaon-as-`K_S^0` proxy, the published dispersive radii are smaller by factors about `2.38–3.28` than the cross-radius central estimates. The discrepancy does **not** by itself disprove the dispersive amplitude or prove a different hadron structure. It shows that the central-value mismatch motivates several possibilities, without showing that any one is required: (i) the `pi K` pair has a source distribution different from the source proxies; (ii) resonance/halo components and correlated-pair strength alter the effective fitted radius; (iii) the factorized finite-source fit trades interaction suppression against `R` and `lambda`; or (iv) the nearest-bin/equal-`k_T` mapping is inadequate. The charged-kaon versus `K_S^0` distinction is an additional proxy limitation for the three-selection table. A full answer requires a joint core–halo source fit using the actual ALICE pair data and purities.

A related ALICE paper, arXiv:2311.14527, explicitly studies a common primordial hadron-emission source and resonance-induced non-Gaussian effective sources; this reinforces that the Gaussian identity is a deliberately narrow null test, not a realistic source reconstruction. For the neutral-kaon transverse mass I used the PDG 2025 `K_S^0` mass 0.497611 GeV; the independent radius line itself remains a charged-kaon proxy. The same Gaussian null model also implies a core-fraction relation `lambda_piK^2=lambda_pipi lambda_KK` when `lambda_ij` is only the product of independent core fractions. The available source paper gives this information graphically rather than in a table, so I do not use it for a numerical claim here.

## Novelty map

| Claim | Status and locator |
|---|---|
| ALICE `pi K` fit radii `0.36`, `0.41`, `0.68` fm and fit uncertainties | Already published: arXiv:2503.19746 Table 1. |
| Qualitative observation that these radii are below the usual `≳1 fm` scale in other ALICE hadronic femtoscopy | Already published: arXiv:2503.19746 Sec. 3, paragraph after Table 1 (citing its refs. [1, 30]). |
| Same-species PRF source-radius lines and event-shape/multiplicity bins | Already published: arXiv:2310.07509 Secs. 4.2–5, Fig. 9 and Table 4. Table 4 gives the uncorrected PRF pion and charged-kaon radii; the samples are charged pions/kaons, not the PC `K_S^0` pair. |
| Identity (1) for independent Gaussian pion/kaon emissions | Elementary Gaussian-convolution derivation; it may be standard and is not claimed as a novel theorem. The equation was not located in the checked PC paper, ALICE `pi K` paper, identical-pair source paper, or common-source paper. |
| Applying identity (1) to the three PC selections and reporting the quantitative mismatch | Independent quantitative extension of a comparison that the dispersive paper already makes qualitatively; this particular cross-radius identity applied to these three same-event-shape selections was not found in the checked papers, the exact PC record, `commons_contributions.json`, or all-state GitHub issues. It remains conditional on using charged-kaon source radii as a `K_S^0` proxy and on the Gaussian source null. |

## Independent QC and reproduction

`check.py` independently re-derives the Gaussian variance identity, evaluates all three source predictions, propagates the published Table 4 marginal coefficient errors assuming zero covariance for display only, computes central-value ratios, and prints a JSON verdict. It does not infer a statistical significance because the published coefficient covariance is unavailable. `check_output.txt` records `PASS`. Inputs and units are explicit in the script. No official checker exists (`verification=expert`).

The source fit uses `m_T,i=sqrt(k_T^2+m_i^2)` for the pion and charged-kaon radius lines, with `m_pi=0.13957039 GeV` and charged-kaon mass `m_K±=0.493677 GeV`. The direct neutral check uses the published `K_S^0K_S^0` radius `1.039±0.089 fm`. The numerical comparison is only a bounded null-model test because the source and `pi K` analyses do not use identical multiplicity partitions.

## Files

- `check.py`, `check_output.txt`: deterministic self-QC and full JSON output.
- `README.md`: concise reproduction and scope.
- `log.md`: English work log and source locators.
- `PAPER_PREVIEW.tex`, `PAPER_PREVIEW.pdf`: short manuscript preview.
- `ISSUE_DRAFT.md`: current solution issue fields; no public issue was created.
- `trajectory_summary.md`: English sanitized trajectory summary.
