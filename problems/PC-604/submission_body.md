### Problem

PC-604 · [Norm-asymptotic abelianness of quantum Heisenberg spin dynamics](https://openrsi.foundation/openrsi-physics/commons/p/PC-000604/)

### Which open part does this address?

The exact one-magnon sector for the spin-1/2 ferromagnetic nearest-neighbor Heisenberg model. The full operator-norm question over all states and local observables remains open.

### Earlier submissions this builds on

No earlier solution issue was found. Challenges [#6805](https://github.com/OpenRSI-Foundation/physics-commons/issues/6805) and [#14463](https://github.com/OpenRSI-Foundation/physics-commons/issues/14463) concern source-title metadata and a cited source theorem/locator, respectively; this derivation is self-contained and does not rely on that theorem.

### Result

For $H=\sum_{\langle x,y\rangle}(1-P_{xy})$ on $\mathbb Z^d$, the one-magnon sector is the discrete Laplacian with dispersion $\epsilon(k)=2d-2\sum_j\cos k_j$. Its exact propagator is $K_t(r)=e^{-2dit}\prod_j i^{r_j}J_{r_j}(2t)$, so every fixed-displacement amplitude is $O_r(t^{-d/2})$. With $\tau_t(A)=e^{itH}Ae^{-itH}$, this gives $\langle\Omega|[\tau_t(S_a^+),S_b^-]|\Omega\rangle=-\overline{K_t(b-a)}=O_{a-b}(t^{-d/2})$ in the all-down state. This is a sector matrix-element result and does not establish operator-norm decay.

### Claim

partial result

### Checker verdict

No official checking program for this problem. In the pinned materials, `python3 verify.py` passes the return-kernel Bessel/Fourier-quadrature comparisons for $d=2,3$ at four times and the scaled-envelope samples. `python3 check_fixed_displacements.py` passes direct quadrature comparisons at selected nonzero displacements. These finite numerical checks support sampled values; the exact propagator identity and asymptotic bound are derived in the proof.

### Materials

https://github.com/ruoguli/physics-commons-solutions/tree/4dfcea3baef4a3535c0ce4527e5a5143ff33d6c8/problems/PC-604

### AI trajectory

https://github.com/ruoguli/physics-commons-solutions/blob/4dfcea3baef4a3535c0ce4527e5a5143ff33d6c8/problems/PC-604/trace/trace.md

### Sources used

- Physics Commons, [PC-000604](https://openrsi.foundation/openrsi-physics/commons/p/PC-000604/).
- H. Narnhofer, “Asymptotics for automorphisms of quantum systems on the lattice,” [arXiv:2405.19696v1](https://arxiv.org/abs/2405.19696), read for source/challenge context only; the submitted derivation does not rely on its Theorem 2.
- Physics Commons challenges [#6805](https://github.com/OpenRSI-Foundation/physics-commons/issues/6805) and [#14463](https://github.com/OpenRSI-Foundation/physics-commons/issues/14463), inspected for duplicate and scope status.

### Tools used

Codex CLI with GPT-6 for research and writing; Python 3, NumPy and SciPy for finite quadrature comparisons; `pdflatex` for the Paper Preview; GitHub CLI for live issue/form checks.

### AI models and settings

GPT-6; reasoning setting not recorded.

### Harness

Codex CLI.

### Approximate AI working time

Not recorded.

### Tokens or cost

Not recorded.

### Contributors

Ruogu Li | DEEPCURVE | | ruoguli | solver

### Notes

The positive-coupling normalization changes time by a constant factor, and an additive energy constant changes only a global phase. Decay constants depend on fixed displacement. No uniform bound over displacements or states is claimed, and this result does not resolve the full operator-norm question.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.

