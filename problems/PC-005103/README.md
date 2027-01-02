# PC-005103 fixed-profile transition sensitivity

A partial, single-factor extension to the accepted manufactured-solution result in Commons issue #12264. The entire ingoing continuation differs between layouts; comparisons use common outgoing and central/worldtube domains where profiles and nodes coincide. It holds `(a,r0,m)=(0.9,3,1)`, the exact central manufactured profile, outer interface, worldtube width, angular partition, DG discretization, and preconditioner fixed while moving only the inner v-to-t transition from 30% to 60% of the inner light-surface-to-orbit interval. On 8x8 nodes/element, the error on the identical outgoing domain changes from `9.83e-5` to `2.19e-3` and on the identical worldtube element from `9.89e-5` to `2.11e-3`; both cases meet true relative residual below `1e-10`. At 9x9, both same-domain errors improve but the moved-interface case remains about 20–23x larger. Moving only the outer transition changes the outgoing-element error by less than 10 percent in a control run; those outgoing intervals are not identical because their start radius moves. A second high-m point shows the effect is not universal.

This is a manufactured-source discretization/layout sensitivity study. It does not set physical-source error, claim an optimal domain layout, derive a complex shift rule, or solve PC-005103 in full. The immutable packet revision is listed in `ISSUE_DRAFT.md`.

## Reproduction

The runner first independently reconstructs the light-surface roots and interface positions using NumPy polynomial roots. It imports the exact-operator code copied under `prior/` from predecessor commit `9a99dee82c02650afaacb09defec6f4ef0933177`, then replaces only its layout constructor and the central test-profile origin/frequency scale. It recomputes the source, assembles the ten-component DG matrix and solves from zero.

```sh
python3 -Bu run_reference.py
```

See `RESULT.md`, `SOURCE_LOCATORS.md`, the complete output files, independent SciPy-GMRES QC output, the English evidence summary `TRACE.md`, `ISSUE_DRAFT.md`, and `SHA256SUMS`. Python 3.14.4, NumPy 2.3.5, SciPy 1.18.1; single-thread BLAS settings as above. Exact inherited code commit: `9a99dee82c02650afaacb09defec6f4ef0933177`.

## Literature and novelty

Nishimura et al., arXiv:2611.05259v2, Sec. IV.1.1 and Sec. V.4 report a physical-solution sensitivity to worldtube and vtu transitions and leave a systematic rule for future work. The present claim is narrower: a controlled fixed-manufactured-source, fixed-worldtube-width one-factor experiment, not the already published qualitative observation. #12264 provides the baseline manufactured-solution family and exact solver; this packet adds moved-interface numerical comparisons. No exact-ID issue besides #12264 was found in the all-state search run on 2027-01-02. Exact source locators and checked-paper scope are listed in `SOURCE_LOCATORS.md`.
