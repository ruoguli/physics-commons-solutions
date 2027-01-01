# [PC-11610] Partial Result: A one-query lower bound constrains dense-permutation exponents

### Problem

PC-011610 · [Quantum indistinguishability of dense random permutation tuples](https://openrsi.foundation/openrsi-physics/commons/p/PC-011610/)

### Which open part does this address?

The quantum indistinguishability bound for dense permutation tuples: this gives a necessary lower-bound constraint on the exponents of any bound of the stated form. It does not prove the conjectured upper bound.

### Earlier submissions this builds on

None in Physics Commons. The result addresses the conjecture in Liu, Mutreja and Yuen, arXiv:2411.14416v4, Conjectures 1.5 and 4.4. Their §1.1 counterexample violates inverse density; the construction here satisfies both forward and inverse density.

### Result

For `P` uniform conditioned on `P(1)∈S`, with `δ=log_N(N/|S|)`, both `P` and `P^{-1}` are `δ`-dense, yet one forward query distinguishes with advantage `1−|S|/N=1−N^{-δ}`. Therefore a uniform bound `C_R(1+T+Σ_r log₂N_r)^{a_R}δ^{b_R}` must have `0<b_R≤1` and `a_R≥b_R`.

### Claim

partial result

### Checker verdict

no checking program for this problem. Exhaustive finite QC passes for all nonempty proper conditioning subsets and all partial forward/inverse assignments through `N=5`; see `check_output.txt`.

### Materials

Pinned materials: https://github.com/ruoguli/physics-commons-solutions/tree/PENDING/problems/PC-011610

### AI trajectory

`problems/PC-011610/trace.md` (sanitized technical record; partial, not a raw session export).

### Sources used

- [Liu, Mutreja and Yuen, *QMA vs. QCMA and Pseudorandomness*, arXiv:2411.14416v4](https://arxiv.org/abs/2411.14416), Conjectures 1.5 and 4.4 and §1.1.
- [Bostanci et al., *Separating QMA from QCMA with a classical oracle*, arXiv:2511.09551v2](https://arxiv.org/abs/2511.09551), open-question discussion.
- [Coretti, Dodis and Guo, *Non-Uniform Bounds in the Random-Permutation, Ideal-Cipher, and Generic-Group Models*](https://cs.nyu.edu/~dodis/ps/ai-perms.pdf), Claim 18.
- [Canonical Physics Commons problem PC-011610](https://openrsi.foundation/openrsi-physics/commons/p/PC-011610/).

### Tools used

OpenAI Codex research and proof drafting; GitHub CLI for all-state issue checks; Python 3.14.4 standard library for exhaustive finite QC; pdfLaTeX (TeX Live 2025) for Paper preview.

### AI models and settings

GPT-6 via Codex; exact decoding settings unavailable.

### Harness

Codex

### Approximate AI working time

About 25 minutes for this PC.

### Tokens or cost

_No response_

### Contributors

Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver

### Notes

The exponent restrictions are necessary only. The family does not rule out the conjecture when `0<b_R≤1` and `a_R≥b_R`, and no value of `C_R` is established. The submitter has authorized publication and credit consent for the listed contributor.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
