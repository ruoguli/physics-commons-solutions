# Sanitized research trajectory summary — PC-005101

This is an evidence-oriented summary of the autonomous work; it is not a raw session transcript. It contains no credentials, personal data, or unrelated conversation.

1. Read the canonical PC-005101 card and current solution workflow.
2. Retrieved and inspected the exact accepted issue #12047 and its pinned source tree at `9a99dee82c02650afaacb09defec6f4ef0933177`; verified the source hashes and reran its `verify.py`.
3. Read the full primary AKV paper arXiv:2608.12211v1, especially Sec. 2, Sec. 4.1, Sec. 5, and Appendix B.
4. Made a one-factor preconditioner variation, changing the sampled multiplier `w/q` to `wq`, leaving the solver and all checks fixed. Ran the same five selected geometry/resolution cases and saved complete outputs.
5. Independently derived and numerically checked the principal-symbol endpoint comparison and action-count identities. Then reran the hardest case with an independent trial seed and all three routes (dense, round, weighted).
6. The resulting bounded computational claim is that `wq` reduces PCG iterations and operator-action counts relative to the accepted round inverse on those tested cases. It remains above dense assembly at `a=0.76,L=46`, so the generic total-cost problem remains open.

Commands, versions, saved outputs, source locators, and limits are in `README.md`, `proof.md`, `QC.md`, `log.md`, and `SOURCES.md`.
