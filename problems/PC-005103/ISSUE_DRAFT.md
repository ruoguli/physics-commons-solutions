# [PC-5103] Partial Result: controlled manufactured Kerr-mode layout sensitivity

### Problem

PC-5103 Complex shifts and domain layouts for strong-field Kerr m-mode solves (https://openrsi.foundation/openrsi-physics/#commons/p/PC-5103)

### Which open part does this address?

A bounded controlled test of how the inner slicing-transition location affects discretization error for the coupled Kerr mode operator on a manufactured field. Physical-source accuracy, the general layout prescription, and complex-shift design remain open.

### Earlier submissions this builds on

[#12264](https://github.com/OpenRSI-Foundation/physics-commons/issues/12264) gives the accepted baseline manufactured-field accuracy table on one prescribed layout. This packet adds a fixed-parameter, fixed-worldtube-width, one-interface-at-a-time comparison; it does not repeat the baseline result as a new claim.

### Result

For the ten-component Kerr DG operator with a fixed manufactured central field and fixed worldtube width at `(a,r0,m)=(0.9,3,1)`, moving only the inner v-to-t slicing transition from 30% to 60% of the inner light-surface-to-orbit interval raises the 8x8 error on the identical outgoing domain from `9.83e-5` to `2.19e-3` and on the identical central/worldtube element from `9.89e-5` to `2.11e-3`; both true relative residuals remain below `7.3e-11`. At 9x9, the corresponding errors are `1.21e-5` vs `2.37e-4` (outgoing) and `1.01e-5` vs `2.29e-4` (worldtube cell). Whole-domain errors are reported in the materials, but are secondary because the manufactured v-region continuation changes with the interface. In an outer-transition control, moving only that interface changes the outgoing-element error from `9.83e-5` to `9.44e-5` and the unchanged worldtube-cell error from `9.89e-5` to `9.04e-5` at N=8; the outgoing elements start at different radii, so those outgoing-region values are not a common-domain comparison. A near-extremal high-m control shows that the low-m sensitivity is not universal.

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

[Pinned study directory](https://github.com/ruoguli/physics-commons-solutions/tree/2a139bc18319c0b964a45b8056b5d07f7cac63a7/problems/PC-005103) · [Result and novelty/QC report](https://github.com/ruoguli/physics-commons-solutions/blob/2a139bc18319c0b964a45b8056b5d07f7cac63a7/problems/PC-005103/RESULT.md) · [Paper Preview PDF](https://github.com/ruoguli/physics-commons-solutions/blob/2a139bc18319c0b964a45b8056b5d07f7cac63a7/problems/PC-005103/PAPER_PREVIEW.pdf) · [TeX source](https://github.com/ruoguli/physics-commons-solutions/blob/2a139bc18319c0b964a45b8056b5d07f7cac63a7/problems/PC-005103/PAPER_PREVIEW.tex) · [Replay output](https://github.com/ruoguli/physics-commons-solutions/blob/2a139bc18319c0b964a45b8056b5d07f7cac63a7/problems/PC-005103/check_output.txt). The inherited operator source is pinned at [9a99dee82c02650afaacb09defec6f4ef0933177](https://github.com/QingyunQian/OpenProblemHunter/tree/9a99dee82c02650afaacb09defec6f4ef0933177/problems/PC-005103-kerr-lorenz-mmode-preconditioning).

### Sources used

See [`SOURCE_LOCATORS.md`](https://github.com/ruoguli/physics-commons-solutions/blob/2a139bc18319c0b964a45b8056b5d07f7cac63a7/problems/PC-005103/SOURCE_LOCATORS.md) for the opened sources and exact section/figure locators. It includes the problem card, six relevant papers, and accepted predecessor #12264.

### Tools used

OpenAI Codex, Python 3.14.4, NumPy 2.3.5, SciPy 1.18.1; custom GMRES from the pinned reproduction package and an independent `scipy.sparse.linalg.gmres` replay; pdfTeX/TeX Live 2025 for the Paper Preview.

### AI models and settings

GPT-6 via Codex; exact decoding settings unavailable.

### Harness

Codex

### AI trajectory

`TRACE.md` in the materials is a sanitized English evidence summary (optional for this narrow partial result).

### Approximate AI working time

Not tracked; no estimate available.

### Contributors

Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver

### Notes

The source is manufactured and uses the same coefficient routine in the matrix and source construction. The report only establishes a layout-dependent error contrast for two tested parameter points; no physical-source error bound, universal monotonicity, or optimal layout is claimed. There is no official checker. The literature search is bounded to the sources listed above and the exact-ID Commons search recorded in `RESULT.md`.

### Confirmation

- [x] Every reference is real and was opened; no number or citation is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0 and that the linked materials may be archived and redistributed under the licenses stated in the repository.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
