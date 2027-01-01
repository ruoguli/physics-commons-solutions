# Sanitized English trajectory summary

- Loaded the live Physics Commons workflow and exact PC-014773 JSON record.
- Checked accepted-contribution JSON and all-state GitHub searches for duplicate coverage.
- Read the full HTML text of the dispersive pion–kaon paper, ALICE pion/charged-kaon source-radius paper, ALICE common-source paper, and direct ALICE K_S^0K_S^0/K_S^0K± source paper arXiv:2111.06611; checked the PDG 2025 K0 mass listing.
- Re-derived the independent, co-centered Gaussian source variance identity for a cross-species pair.
- Transcribed the published radius-fit coefficients and computed the three nearest-bin source predictions and a direct K_S^0 cross-check for selection I; marginal-error propagation assumes zero covariance and is not used for significance.
- Re-ran the algebra and numerical calculations in a deterministic Python script.
- Checked an alternative using uncorrected source-radius fits and documented the selection mismatch.
- Prepared compact local review materials only; no public mutation was performed.

Maintainer correction: current result consistently uses Table 4 uncorrected PRF radii. The mixed-pair mean kT is applied to the identical-pair source lines as an equal-momentum proxy. The direct neutral-kaon source interval includes the mixed-pair mean but remains minimum-bias rather than matching the PC multiplicity selection.
