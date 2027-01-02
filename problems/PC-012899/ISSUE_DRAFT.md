### Problem

PC-012899 — Time-homogeneous Lindblad realizations of repeated nonorthogonal (coherent-state) measurement channels (https://openrsi.foundation/openrsi-physics/commons/p/PC-012899/)

### Which open part does this address?

This treats two non-highest-weight arbitrary-fiducial SU(2) orbit families. For every integer `j>=1`, the `|j,0>` polar orbit has a singular unread channel. Separately, the full-rank `j=3/2`, `|3/2,1/2>` orbit has no time-homogeneous Lindblad embedding. The conventional highest-weight orbit and a general arbitrary-fiducial classification remain open.

### Earlier submissions this builds on

Accepted [#6585](https://github.com/OpenRSI-Foundation/physics-commons/issues/6585) and [#11034](https://github.com/OpenRSI-Foundation/physics-commons/issues/11034) classify conventional highest-weight coherent orbits of symmetric and rectangular representations. The present result uses the broader arbitrary-fiducial SU(2) orbit construction and adds the polar family and a distinct full-rank spin-3/2 case.

### Result

For integer `j>=1`, the polar orbit `|j,0>` has exact multipole eigenvalues `lambda_L=(2j+1)(j j L;0 0 0)^2`; all odd ranks vanish and `rank(Phi)=(j+1)(2j+1)`, so `Phi` cannot be `exp(tau L)` for any finite-dimensional generator. For the distinct full-rank seed `|3/2,1/2>`, the positive pairwise-distinct spectrum is `(1,1/15,1/5,9/35)`. Symmetry twirling forces the principal logarithm, whose total-spin-1 Choi eigenvalue satisfies `20 gamma_1=log(5^5*7^21/3^53)<0`; conditional complete positivity therefore fails.

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

[Pinned study directory](https://github.com/ruoguli/physics-commons-solutions/tree/11b1d694855f760348eb7a1ff6dfc451a3ee17a4/problems/PC-012899/) · [Proof](https://github.com/ruoguli/physics-commons-solutions/blob/11b1d694855f760348eb7a1ff6dfc451a3ee17a4/problems/PC-012899/proof.md) · [Paper Preview PDF](https://github.com/ruoguli/physics-commons-solutions/blob/11b1d694855f760348eb7a1ff6dfc451a3ee17a4/problems/PC-012899/paper_preview.pdf) · [TeX source](https://github.com/ruoguli/physics-commons-solutions/blob/11b1d694855f760348eb7a1ff6dfc451a3ee17a4/problems/PC-012899/paper_preview.tex) · [Replay output](https://github.com/ruoguli/physics-commons-solutions/blob/11b1d694855f760348eb7a1ff6dfc451a3ee17a4/problems/PC-012899/check_output.txt)

### AI trajectory

`trajectory.md` in the materials is a sanitized English evidence summary. It records the research path and verification rather than a raw hidden transcript.

### Sources used

- Matsumoto, arXiv:1201.5258v2, Sec. 3.2: https://arxiv.org/abs/1201.5258
- NIST DLMF §§34.3 and 34.6: https://dlmf.nist.gov/34.3 and https://dlmf.nist.gov/34.6
- Brody, Graefe and Melanathuru, arXiv:2605.02696, Sec. III (highest-weight comparison): https://arxiv.org/abs/2605.02696
- Lindblad (1976), DOI https://doi.org/10.1007/BF01608499; Gorini–Kossakowski–Sudarshan (1976), DOI https://doi.org/10.1063/1.522979
- Accepted PC-012899 issues [#6585](https://github.com/OpenRSI-Foundation/physics-commons/issues/6585) and [#11034](https://github.com/OpenRSI-Foundation/physics-commons/issues/11034)

### Tools used

OpenAI Codex GPT-6 (xhigh), Python 3.14.4 with NumPy, SciPy and SymPy, GitHub CLI, and pdfLaTeX. Exact commands and outputs are in `check_output.txt`.

### AI models and settings

Codex GPT-6, xhigh reasoning.

### Harness

Codex CLI.

### Approximate AI working time

About 50 minutes.

### Tokens or cost

Not tracked.

### Contributors

Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver

### Notes

The polar no-go uses a kernel/invertibility obstruction. The spin-3/2 case is full rank and uses an exact conditional-Choi obstruction. No official checker exists; the included exact scripts and independent quadrature are replay evidence. The claim is limited to the displayed arbitrary-fiducial SU(2) families and does not classify all fiducials, half-integer polar seeds, SU(d) nonrectangular families, SU(1,1), or non-Gaussian phase-space POVMs.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
