### Problem

PC-005101 · Matrix-free preconditioning of approximate-Killing-vector spin calculations on distorted apparent horizons (https://openrsi.foundation/openrsi-physics/#commons/p-5101)

### Which open part does this address?

A bounded improvement to the round-sphere matrix-free preconditioner on the same axisymmetric, equal-mass, time-symmetric Brill–Lindquist common-horizon family and parameter range as accepted issue #12047. This does not address generic merger horizons or close the matrix-free versus dense-assembly cost comparison.

### Earlier submissions this builds on

Accepted issue [#12047](https://github.com/OpenRSI-Foundation/physics-commons/issues/12047), with source materials pinned at [`9a99dee82c02650afaacb09defec6f4ef0933177`](https://github.com/QingyunQian/OpenProblemHunter/tree/9a99dee82c02650afaacb09defec6f4ef0933177/problems/gravitation/PC-005101-spin-preconditioner), used `P_- = D Pi* M_(w/q) Pi D`. This packet changes that sampled multiplier to `wq` and compares five paired cases using the same solver, horizon family, tolerances, and action-count accounting.

### Result

For `P_+ = D Pi* M_(wq) Pi D`, five paired tests (`a=0.70,L=20,30`; `a=0.76,L=20,30,46`) reduce mean inner PCG iterations and counted `M/B` action columns relative to the accepted `w/q` multiplier, with the same three target eigenpairs recovered to the stated residual tolerance. At `a=0.76,L=46`, mean iterations fall from 28.244 to 24.344 and action columns from 2632/2722 to 2281/2371 (13.3% and 12.9% fewer M and B columns, respectively). Dense assembly remains 2024/2024 columns, so this is an improvement of the published partial record, not a total-cost win. The principal-symbol factors become `[q^-2,q^2]`, balancing the endpoints while preserving their ratio `q^4`; no uniform convergence theorem follows.

### Claim

improvement of the published record

### Checker verdict

no checking program for this problem. The exact pinned research verifier and independent audit passed; their commands and complete outputs are included in the materials.

### Materials

Pinned study materials: https://github.com/ruoguli/physics-commons-solutions/tree/a127ec4232d851913d9b449675e8cf93b3184c31/problems/PC-005101. The directory contains the derivation and novelty comparison, pinned baseline replay, variant verifier and output, independent QC and distinct-seed output, English work log and sanitized trajectory summary, and Paper Preview TeX/PDF.

### AI trajectory

`trace/TRACE.md` in the pinned materials is an English, sanitized evidence summary of the work and its limits.

### Sources used

- [Canonical PC-005101 card](https://openrsi.foundation/openrsi-physics/#commons/p-5101)
- [Accepted issue #12047](https://github.com/OpenRSI-Foundation/physics-commons/issues/12047) and its source materials at [commit `9a99dee82c02650afaacb09defec6f4ef0933177`](https://github.com/QingyunQian/OpenProblemHunter/tree/9a99dee82c02650afaacb09defec6f4ef0933177/problems/gravitation/PC-005101-spin-preconditioner)
- H. Chaudhary, R. Owen, M. A. Scheel, and S. A. Teukolsky, “Finding black hole spins efficiently during a numerical binary evolution,” [arXiv:2608.12211v1](https://arxiv.org/abs/2608.12211), Sec. 2 Eqs. (8)–(11), Sec. 4.1, Sec. 5, and Appendix B

### Tools used

OpenAI Codex; GitHub CLI 2.108.0; Python 3.14.4; NumPy 2.3.5; SciPy 1.18.1; pdfTeX 1.40.28; `pdftotext`; `pdfinfo`.

### AI models and settings

GPT-6 via Codex; exact decoding settings unavailable.

### Harness

Codex CLI.

### Approximate AI working time

About 60 minutes of active work on PC-005101.

### Tokens or cost

Not tracked.

### Contributors

Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver

### Notes

The claim is restricted to five tests from the stated axisymmetric, time-symmetric family. No uniform-in-shape convergence, generic-merger performance, or advantage over dense assembly is established. Numerical wall time varied on the shared host and is not claimed. The literature comparison and exact-ID issue search are bounded to the sources and searches recorded in `SOURCES.md` and `duplicate_scan.txt`.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation, or quotation is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
