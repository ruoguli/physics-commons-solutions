# Sources and novelty comparison

## Sources opened

- [Canonical PC-005101 card](https://openrsi.foundation/openrsi-physics/#commons/p-5101). The exact statement used for this work is preserved in `ORIGINAL_STATEMENT.md`.
- [Accepted Physics Commons issue #12047](https://github.com/OpenRSI-Foundation/physics-commons/issues/12047), “Iteration savings and measured action counts for a horizon preconditioner,” and its immutable source tree at commit [`9a99dee82c02650afaacb09defec6f4ef0933177`](https://github.com/QingyunQian/OpenProblemHunter/tree/9a99dee82c02650afaacb09defec6f4ef0933177/problems/gravitation/PC-005101-spin-preconditioner). Its exact verifier was replayed; the replay is `pinned_replay_output.txt`. The accepted multiplier is `w/q`; the verifier SHA and exact variant diff are recorded in `BASELINE_SOURCE.md`.
- H. Chaudhary, R. Owen, M. A. Scheel, and S. A. Teukolsky, “Finding black hole spins efficiently during a numerical binary evolution,” [arXiv:2608.12211v1](https://arxiv.org/abs/2608.12211), posted 12 August 2026. Relevant locators: Sec. 2, Eqs. (8)–(11), for the AKV operator; Sec. 4.1 for the numerical method; Sec. 5 and Appendix B for the matrix-free solver and unresolved preconditioning limitations.
- Exact all-state issue searches were repeated on 2027-01-02 with the padded ID `PC-005101` and unpadded ID `PC-5101`; the sole match was #12047. The recorded command/output is `duplicate_scan.txt`.

## Claim-by-claim comparison

| Substantive claim | Classification in this packet | Comparison and locator |
| --- | --- | --- |
| The normalized metric, AKV eigenproblem, and need for a cheap matrix-free geometric preconditioner | Already published / problem premise | Chaudhary et al., Sec. 2 Eqs. (8)–(11), Sec. 4.1, Sec. 5, App. B; also the canonical card. No novelty is claimed for these definitions or aims. |
| The round-inverse preconditioner with pointwise `w/q` and its baseline action counts | Already in the prior Commons record | Accepted issue #12047 and exact pinned packet at `9a99dee82c02650afaacb09defec6f4ef0933177`, especially its verifier and checks. Replayed output is retained. |
| The tested `P_+=D Pi* M_(wq) Pi D` variant and five paired comparisons | Independent bounded extension | The above paper and accepted packet describe other methods/`w/q`; neither inspected source gives this `wq` tested variant or these paired runs. Detailed values and assumptions are in `proof.md` and `check_output.txt`. |
| The principal-symbol endpoint factors `[q^-2,q^2]` for the `wq` multiplier | Routine algebraic re-expression of the stated principal symbol, used to motivate the tested multiplier | Derived explicitly in `proof.md`; it balances endpoints but preserves the endpoint ratio `q^4`. It is not a uniform convergence or stronger condition-number theorem. |
| Performance on generic merger horizons, a uniform bound, or lower total operator cost than dense assembly | Unresolved | The tests cover only the stated axisymmetric, equal-mass, time-symmetric Brill–Lindquist family. At `a=0.76,L=46`, variant action counts remain 2281/2371 versus dense 2024/2024. No broader claim is made. |

The novelty search is limited to the canonical card, the accepted issue and exact pinned packet, all-state exact-ID issue matches, and the primary paper listed above. It is a bounded comparison, not a priority claim.
