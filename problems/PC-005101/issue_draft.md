# Archive issue draft — PC-5101

**Proposed title:** `[PC-5101] Partial Result: Area-density weighting reduces inner PCG work on two-puncture horizons`

This packet has not been published. The confirmation and credit boxes remain unchecked for human review.

### Problem

PC-5101 — Matrix-free preconditioning of approximate-Killing-vector spin calculations on distorted apparent horizons (https://openrsi.foundation/openrsi-physics/#commons/p/PC-5101)

### Which open part does this address?

A bounded improvement of the round-sphere matrix-free preconditioner on the same axisymmetric, equal-mass, time-symmetric Brill–Lindquist common-horizon family and parameter range as accepted issue #12047. It does not address generic merger horizons or close the matrix-free versus dense-assembly cost comparison.

### Earlier submissions this builds on

Accepted issue #12047, materials pinned at `9a99dee82c02650afaacb09defec6f4ef0933177`. That result used `P_- = D Pi* M_(w/q) Pi D`. This work changes only that pointwise weight to `wq` and reruns the same solver, horizon family, tolerances, and cost accounting.

### Result

On five paired cases (`a=0.70,L=20,30`; `a=0.76,L=20,30,46`), the area-density variant `P_+ = D Pi* M_(wq) Pi D` reduces mean inner PCG iterations and counted `M/B` action columns relative to the accepted `w/q` variant. At `a=0.76,L=46`, the reductions are 28.244 to 24.344 mean PCG iterations and 2632/2722 to 2281/2371 M/B columns, with the same three eigenpairs recovered to the stated residual tolerance. Dense assembly remains 2024/2024 columns, so this result is an improvement of the published partial record, not a total-cost win. A principal-symbol comparison shows the `wq` choice balances radial/azimuthal endpoint factors as `q^-2` and `q^2`, but does not improve their product envelope `q^4` or prove uniform convergence.

### Claim

improvement of the published record

### Checker verdict

No official checking program for this Founding Collection problem. The exact pinned research verifier and independent audit both passed; outputs and commands are included in the materials.

### Materials

Prepared materials revision: `72d8f37670598cb60a41189518089584b6de9b03` in the local-only branch `codex/pc-5101-weighted-inverse`; anticipated repository URL after an authorized push: https://github.com/ruoguli/physics-commons-solutions/tree/72d8f37670598cb60a41189518089584b6de9b03/problems/PC-005101. Do not post this draft until that commit is publicly available. The Paper preview source/PDF are `PAPER_PREVIEW.tex` and `PAPER_PREVIEW.pdf`.

### AI trajectory

Sanitized evidence-oriented trajectory summary: `trace/TRACE.md`. This partial computational comparison does not prove a uniform theorem or resolve the full cost objective.

### Sources used

- Canonical problem card: https://openrsi.foundation/openrsi-physics/#commons/p/PC-5101
- Prior accepted solution #12047: https://github.com/OpenRSI-Foundation/physics-commons/issues/12047
- Prior pinned material: https://github.com/QingyunQian/OpenProblemHunter/tree/9a99dee82c02650afaacb09defec6f4ef0933177/problems/gravitation/PC-005101-spin-preconditioner
- Chaudhary et al., “Finding black hole spins efficiently during a numerical binary evolution,” arXiv:2608.12211v1, Sec. 5 and Appendix B: https://arxiv.org/abs/2608.12211

### Tools used

OpenAI Codex session; GitHub CLI 2.108.0; Python 3.14.4; NumPy 2.3.5; SciPy 1.18.1; pdfTeX 1.40.28; `pdftotext`, `pdfinfo`.

### AI models and settings

GPT-6 via Codex; decoding settings unavailable.

### Harness

Codex CLI.

### Approximate AI working time

About 60 minutes on PC-5101.

### Contributors

Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver

### Notes

All five paired tests remain within the accepted submission’s axisymmetric, time-symmetric family. They do not establish performance on nonsymmetric merger horizons, a uniform-in-shape condition bound, or the requested advantage over dense assembly. Numerical wall time varied on the shared host and is not claimed. The full evidence audit and independent QC are included in `proof_new.md` and `QC.md`.

### Confirmation

- [ ] Every reference is real and was opened by me or my agent; no number, citation, or quotation is invented.
- [ ] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [ ] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [ ] The website may show contributors' names and affiliations.
