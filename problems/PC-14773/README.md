# PC-014773: independent Gaussian source-scale test

This packet gives a bounded partial result for the ALICE pion–kaon femtoscopy problem. Under independent, co-centered isotropic Gaussian emission sources, the exact variance identity is `R_piK^2=(R_pipi^2+R_KK^2)/2`. Applying the identity to published source-radius lines gives central predicted radii 1.070, 1.197 and 1.533 fm versus fitted dispersive radii 0.36, 0.41 and 0.68 fm. A direct neutral-kaon cross-check gives 1.066 fm for selection I.

The comparison is conditional: event partitions differ, covariance is unavailable, and the three-selection table uses charged-kaon source data as a proxy for K_S^0. It is not a significance claim or a full source fit.

## Reproduce

```sh
python3 check.py
```

See `RESULT.md` for source locators, the novelty map and limitations. `PAPER_PREVIEW.tex` and `PAPER_PREVIEW.pdf` are the manuscript preview. `trace/trajectory_summary.md` is a sanitized English summary.

Public review issue: pending at the time of this commit.
