### Problem

[PC-10760 · Periodic approximation of jointly invariant measures for doubling and tripling](https://openrsi.foundation/openrsi-physics/commons/p/PC-010760/)

### Which open part does this address?

This proves the requested finite-support approximation for Lebesgue measure. It does not address the universal claim for every probability measure jointly invariant under doubling and tripling.

### Earlier submissions this builds on

No exact PC-10760 solution, challenge, or review issue was found in all-state searches for either `PC-10760` or `PC-010760` on 2026-12-31. The problem page lists no community result.

### Result

For every integer `q≥2` coprime to 6, define `μ_q=q⁻¹Σ_(j=0)^(q−1)δ_(j/q)` on the circle. Multiplication by 2 and by 3 each permutes the residues modulo q, so `μ_q` is exactly invariant under both maps. Taking `q_n=6n+1` for `n≥1` gives a sequence coprime to 6 with `q_n→∞`; the uniform Riemann sums therefore converge against every continuous function to Lebesgue measure. Thus Lebesgue measure is a weak-* limit of finite-support probabilities that are exactly jointly invariant.

### Claim

partial result

### Checker verdict

No official checking program is registered for PC-10760. The supplied `verify.py` passes and checks the exact permutation property for q in `{5,7,11,13,17,19}`. It does not verify the universal statement or weak convergence; these are proved directly in the written argument.

### Materials

https://github.com/ruoguli/physics-commons-solutions/tree/8c371c3926813c12a73b633be28a60a71978c7e1/problems/PC-10760

### AI trajectory

[Sanitized English evidence summary](https://github.com/ruoguli/physics-commons-solutions/blob/8c371c3926813c12a73b633be28a60a71978c7e1/problems/PC-10760/trace/trace.md). This is an independent-review summary, not a raw session transcript.

### Sources used

- [PC-10760 canonical problem page](https://openrsi.foundation/openrsi-physics/commons/p/PC-010760/)
- [Levit and Vigdorovich, arXiv:2206.02268](https://arxiv.org/abs/2206.02268), the posed source listed on the card
- [Yaari, Density of finitely supported invariant measures for automorphisms of compact abelian groups](https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/density-of-finitely-supported-invariant-measures-for-automorphisms-of-compact-abelian-groups/58D1FDED2D41AC76A39CBE3E915E8EBB), the progress source listed on the card and checked for scope

### Tools used

Codex-assisted mathematical review, GitHub CLI, Python 3 standard library, and LaTeX.

### AI models and settings

OpenAI Codex, GPT-6 family; exact decoding settings unavailable.

### Harness

Codex

### Approximate AI working time

About 10 minutes, matching the underlying solution note; review time is not separately tracked.

### Tokens or cost

Not separately tracked.

### Contributors

Ruogu Li | DEEPCURVE | | ruoguli | solver

### Notes

This is a correct but narrow special case. A finite convex combination of exactly invariant finite-orbit measures is already finite-supported and jointly invariant, so it satisfies the target approximation by the constant sequence. The open general case remains untouched. The general jointly invariant measure case remains open.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation, or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution.
- [x] The website may show contributors' names and affiliations.
