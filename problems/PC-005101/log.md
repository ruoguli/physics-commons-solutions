# English work log — PC-005101

**Date:** 2027-01-02 (Asia/Singapore).

- Inspected the canonical card, accepted issue #12047, and its exact pinned source tree at `9a99dee82c02650afaacb09defec6f4ef0933177`. Recovered all files listed in its SHA manifest; all ten source checks then passed.
- Read Chaudhary et al., arXiv:2608.12211v1, including the AKV operator equations, shift-invert section, and matrix-free Appendix B. The paper describes a need for a good, cheap preconditioner and reports unresolved slow cases for simple choices.
- Replayed the accepted verifier under Python 3.14.4, NumPy 2.3.5, and SciPy 1.18.1 using one BLAS thread. Its eigenpair checks passed. Numerical action counts agreed within a few columns with the accepted report; wall times were host-dependent and are not claimed.
- Changed the pointwise preconditioner multiplier from `w/q` to `wq`, holding the code path, tolerances, and count logic fixed. Five paired geometry/resolution cases passed dense eigenvalue and residual checks and show fewer PCG iterations and `M/B` actions than the accepted weight.
- Repeated the hardest case with a different initial trial-block seed and all three routes. The new weight again beat the round inverse, but not dense assembly in operator-action columns.
- Derived the principal symbol independently: the new multiplier centers radial/azimuthal endpoint factors at `q^-2` and `q^2`; their ratio stays `q^4`. This supports the scaling choice but is not a uniform condition-number or convergence theorem.
- Completed a separate QC replay and exact all-state issue search. Only #12047 matched the PC-5101 identifiers. No issue was created.
- Rechecked the upstream verifier SHA-256 at the exact source commit and recorded the byte-level three-change comparison in `BASELINE_SOURCE.md`.
