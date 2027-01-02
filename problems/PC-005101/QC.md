# Independent QC — PC-005101 `wq` variant

## Verdict

**GO for a narrowly scoped computational partial result / improvement of published record.** The result is reproducible and improves the accepted preconditioner's convergence on the same tested axisymmetric family. It does not beat dense matrix assembly in operator-call count in the hardest case, and it does not establish a general near-merger result. A reviewer must not read it as solving the original total-cost objective.

## Independent checks

1. Reopened the canonical card and verified that it asks for a cheap geometric preconditioner and a cost comparison for the three smallest-magnitude eigenpairs. The new result improves a previous partial preconditioner only.
2. Replayed the exact accepted verifier from commit `9a99dee82c02650afaacb09defec6f4ef0933177`, after downloading the pinned file and checking its SHA-256 as documented in `BASELINE_SOURCE.md`. It passed all internal eigenvalue, residual, subspace, and action-count assertions. Local NumPy 2.3.5/SciPy 1.18.1 counts matched within a few columns; timing changed greatly, so timing is excluded from claimed evidence.
3. Verified that `verify.py` differs from the pinned verifier only in the `P` pointwise analysis weight, solver mode, and selected cases: `w/q` became `w*q`; the same horizon solver, `M/B`, PCG, block iteration, tolerances, dense reference, and count assertions remain.
4. Re-ran five selected cases. All completed with exit code 0, satisfied the `2e-7` eigenpair residual condition and dense-reference/subspace assertions, and returned the same three lowest eigenvalues as the baseline. The complete variant output is `check_output.txt`.
5. Used a distinct random trial seed at `a=0.76,L=46` and reran dense, round, and variant methods. The variant still reduced mean PCG iterations from 43.464 to 24.214 versus the round inverse, and actions from 3735/3819 to 2118/2202. It still required more than the dense route's 2024/2024. Output: `alternate_seed_output.txt`.
6. Independently derived and sampled the principal symbol: for `g=w diag(q^2,1)` in a round orthonormal covector frame, `p/p0=(q/w)(a/q^2+b)^2/(a+b)^2`; the unweighted-symbol range is `[1/(wq^3),q/w]`. Multiplication by `w/q` gives `[q^-4,1]`, whereas `wq` gives `[q^-2,q^2]`. Their endpoint ratio remains `q^4`; the `wq` choice balances endpoints but does not improve the worst-case product bound. The independent grid arithmetic is saved in `qc_output.txt`.
7. Independently checked five output rows' `M/B` formulas `C_M=I+6s`, `C_B=I+12s`, the dimension `N=(L-1)^2-1`, and strict reductions relative to the paired accepted preconditioner. `qc.py` reports PASS.
8. Checked novelty against #12047 and full Chaudhary et al. arXiv:2608.12211v1, especially Sec. 5 and Appendix B. This is a new tested multiplier within the checked packet/literature scope; no priority claim is made. The earlier paper states matrix-free preconditioning as an open future improvement. Exact issue search yielded only #12047.

## Limitations retained

- Tested geometries are axisymmetric, equal-mass, time-symmetric Brill–Lindquist horizons only.
- Only two distorted separations and `L` up to 46 are included in the five-case paired comparison.
- The symbol argument is principal-part local and does not prove uniform PCG convergence after lower-order terms/discretization.
- The variant reduces its previous solver's iteration and action counts but still loses to dense assembly at `a=0.76,L=46`.
- No task checker exists for this Founding Collection card; the verifier is the pinned research script, not an official checker.
