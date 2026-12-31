# PC-000604 partial result: one-magnon sector

This package derives the exact one-magnon propagator for the spin-1/2 ferromagnetic nearest-neighbor Heisenberg model on $\mathbb Z^d$ and the fixed-displacement decay $O_r(t^{-d/2})$. It also derives the corresponding commutator matrix element in the all-down state. The result is confined to one invariant sector and one state expectation; it does not establish operator-norm asymptotic abelianness.

- [Proof preview (PDF)](paper_preview.pdf) · [TeX](paper_preview.tex)
- [Detailed proof](PROOF.md)
- [Independent audit](audit.md)
- [English review trace](trace/trace.md)
- [Checks and output](check_output.txt)

`verify.py` compares selected return-kernel values with Fourier quadrature. `check_fixed_displacements.py` checks selected nonzero-displacement formulas against direct quadrature. These finite checks support sampled values; the analytic derivation in the proof establishes the formula and fixed-displacement asymptotic.
