# PC-014773: independent Gaussian source-scale test

This packet gives a bounded partial result for the ALICE pion–kaon femtoscopy problem. Under independent, co-centered isotropic Gaussian emission sources, the exact variance identity is `R_piK^2=(R_pipi^2+R_KK^2)/2`. Applying the ALICE Table 4 PRF radius lines gives central predicted radii 1.1819, 1.2584 and 1.6160 fm versus fitted dispersive radii 0.36, 0.41 and 0.68 fm. The three-selection calculation uses the measured charged-kaon line and mass. A separate neutral-kaon cross-check combines the Table 4 pion line with the published minimum-bias `K_S^0K_S^0` radius and gives 1.1600 fm for selection I. Mixed-pair mean $k_T$ is applied to both identical-pair samples as an equal-momentum proxy. The direct neutral source interval contains this mean but is minimum-bias and does not match the event partition.

The comparison is conditional: event partitions differ, covariance is unavailable, and the three-selection table uses charged-kaon source data as a proxy for `K_S^0`. It is not a significance claim or a full source fit.

## Reproduce

```sh
python3 check.py
```

See `RESULT.md` for source locators, the novelty map and limitations. `PAPER_PREVIEW.tex` and `PAPER_PREVIEW.pdf` are the manuscript preview. `trace/trajectory_summary.md` is a sanitized English summary.

The maintainer's requested revision is documented in issue #17863. This packet updates its source convention and proxy explanation. The original result issue remains under review.
