# PC-014773 — independent source-consistency audit

## QC verdict

**GO as a clearly bounded partial result; not a full solution.** No accepted result or all-state issue targets `PC-014773` (exact six-digit ID/title searches were run on January 1, 2027). The record is marked `partially_resolved`, expert-verified, with no checker.

## Exact problem

**Reconciliation of ALICE pion–kaon femtoscopy with dispersive scattering.** The open part asks whether a scattering-constrained amplitude can fit the three ALICE `pi^± K_S^0` correlation selections with an emission-separation distribution and correlated-pair strength compatible with independent source information, and what explains the unusually small fitted radii.

## New bounded result

The independent Gaussian source model gives an exact cross-species radius identity. Let the single-particle emission coordinates for pions and kaons be independent, co-centered isotropic Gaussians with Cartesian variances `sigma_pi^2` and `sigma_K^2`. In the convention used by the dispersive paper,

`S_ij(r) = exp[-r^2/(4 R_ij^2)]/(4 pi R_ij^2)^(3/2)`. Its Fourier transform is `exp(-R_ij^2 q^2)`, matching the Gaussian-radius convention used for identical-pair fits. An identical-pair radius is `R_ii = sigma_i`, while the relative separation variance for a pion-kaon pair gives

`R_piK^2 = (R_pipi^2 + R_KK^2)/2`.                                   (1)

This is an exact null-model test, not a fit assumption about the scattering amplitude. Using the corrected spherical-event pion and kaon radius fits in ALICE arXiv:2310.07509 Table 5 (`R=a+b m_T`). That paper explicitly converts its exponential pion radii to a Gaussian form by dividing by `sqrt(pi)` before the pion/kaon comparison, and the three mean `k_T` values quoted for the ALICE `pi K` selections in arXiv:2503.19746 Sec. 3, equation (1) predicts:

| ALICE `pi K` selection | independent source bin used | predicted `R_piK` (fm) | dispersive fit `R` (fm) | ratio |
|---|---:|---:|---:|---:|---:|
| 0–100% multiplicity, `k_T>0`, mean `k_T=0.655` | `N_trk=3–18 (pi), 1–18 (K±)` | `1.070` | `0.36` | `2.97` |
| 0–100% multiplicity, `k_T<0.5`, mean `k_T=0.323` | `N_trk=3–18 (pi), 1–18 (K±)` | `1.197` | `0.41` | `2.92` |
| 0–5% multiplicity, `k_T<0.5`, mean `k_T=0.326` | `N_trk>30` | `1.533` | `0.68` | `2.25` |

The low Table 5 bin is `3(1)–18`: 3–18 for pions and 1–18 for charged kaons. Its `dN_ch/deta=7.8±0.4` is close to the `pi K` paper's `6.89`; the high-multiplicity bin has `dN_ch/deta=25.4±1.0`, versus `21.2` in the `pi K` selection. These are not identical event partitions. More fundamentally, Table 5 measures charged-kaon (`K±`) pairs, whereas PC-014773 concerns `K_S^0`; treating their source scales as comparable is an explicit proxy assumption, not an experimentally established equality. The parenthetical errors are omitted from the table because the coefficient covariance is not supplied; the script reports only an illustrative zero-covariance propagation. Even the uncorrected Table 4 radii give larger central cross-radius estimates (`1.181`, `1.258`, and `1.615` fm), but this does not remove either source-matching limitation.

### Direct neutral-kaon cross-check for selection I

ALICE arXiv:2111.06611 Table 3 reports a direct 13 TeV minimum-bias `K_S^0K_S^0` Gaussian source radius `R=1.039±0.089` fm, averaged over `k_T=0.5–0.7 GeV/c`, which contains the PC selection-I mean `k_T=0.655`. Combining that measured neutral-kaon radius with the low-bin pion source line gives `R_piK=1.066` fm and central-value ratio `1.066/0.36=2.96`. This removes the charged-kaon-to-`K_S^0` species proxy for that one selection, but retains event-shape/multiplicity mismatch because the source-radius studies are not the same event partition. The accompanying checker reports `direct_KS_caseI` with illustrative zero-covariance propagation; no significance is inferred.

## Interpretation and limits

Under the independent Gaussian source null model and the charged-kaon-as-`K_S^0` proxy, the published dispersive radii are smaller by factors about `2.3–3.0` than the cross-radius central estimates. The discrepancy does **not** by itself disprove the dispersive amplitude or prove a different hadron structure. It shows that at least one of the following must be active within that proxy/null-model comparison: (i) the `pi K` pair has a source distribution different from the charged-pion/charged-kaon proxy sources (including a possible K± versus K_S^0 difference); (ii) resonance/halo components and the correlated-pair strength alter the effective fitted radius; (iii) the factorized finite-source fit trades interaction suppression against `R` and `lambda`; or (iv) the nearest-bin event-selection mapping is inadequate. A full answer requires a joint core–halo source fit using the actual ALICE pair data and purities.

A related ALICE paper, arXiv:2311.14527, explicitly studies a common primordial hadron-emission source and resonance-induced non-Gaussian effective sources; this reinforces that the Gaussian identity is a deliberately narrow null test, not a realistic source reconstruction. For the neutral-kaon transverse mass I used the PDG 2025 `K_S^0` mass 0.497611 GeV; the independent radius line itself remains a charged-kaon proxy. The same Gaussian null model also implies a core-fraction relation `lambda_piK^2=lambda_pipi lambda_KK` when `lambda_ij` is only the product of independent core fractions. The available source paper gives this information graphically rather than in a table, so I do not use it for a numerical claim here.

## Novelty map

| Claim | Status and locator |
|---|---|
| ALICE `pi K` fit radii `0.36`, `0.41`, `0.68` fm and fit uncertainties | Already published: arXiv:2503.19746 Table 1. |
| Qualitative observation that these radii are below the usual `≳1 fm` scale in other ALICE hadronic femtoscopy | Already published: arXiv:2503.19746 Sec. 3, paragraph after Table 1 (citing its refs. [1, 30]). |
| Same-species PRF source-radius lines and event-shape/multiplicity bins | Already published: arXiv:2310.07509 Secs. 4.2–5, Fig. 10 and Table 5. Table 5 uses Gaussian-converted pion radii and charged-kaon radii; the samples are charged pions/kaons, not the PC `K_S^0` pair. |
| Identity (1) for independent Gaussian pion/kaon emissions | Elementary Gaussian-convolution derivation; it may be standard and is not claimed as a novel theorem. The equation was not located in the checked PC paper, ALICE `pi K` paper, identical-pair source paper, or common-source paper. |
| Applying identity (1) to the three PC selections and reporting the quantitative mismatch | Independent quantitative extension of a comparison that the dispersive paper already makes qualitatively; this particular cross-radius identity applied to these three same-event-shape selections was not found in the checked papers, the exact PC record, `commons_contributions.json`, or all-state GitHub issues. It remains conditional on using charged-kaon source radii as a `K_S^0` proxy and on the Gaussian source null. |

## Independent QC and reproduction

`check.py` independently re-derives the Gaussian variance identity, evaluates all three source predictions, propagates the published Table 5 marginal coefficient errors assuming zero covariance for display only, computes central-value ratios, and prints a JSON verdict. It does not infer a statistical significance because the published coefficient covariance is unavailable. `check_output.txt` records `PASS`. Inputs and units are explicit in the script. No official checker exists (`verification=expert`).

The source fit uses `m_T,i=sqrt(k_T^2+m_i^2)` for the pion and charged-kaon radius lines, with `m_pi=0.13957039 GeV` and PDG 2025 `m_KS=0.497611 GeV` for the target neutral kaon. The charged-kaon line evaluated at the neutral-kaon mass is only a proxy. The numerical comparison is only a bounded null-model test because the source and `pi K` analyses do not use identical multiplicity partitions.

## Files

- `check.py`, `check_output.txt`: deterministic self-QC and full JSON output.
- `README.md`: concise reproduction and scope.
- `log.md`: English work log and source locators.
- `PAPER_PREVIEW.tex`, `PAPER_PREVIEW.pdf`: short manuscript preview.
- `ISSUE_DRAFT.md`: current solution issue fields; no public issue was created.
- `trajectory_summary.md`: English sanitized trajectory summary.
