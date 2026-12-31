# Exact one-magnon decay for the ferromagnetic Heisenberg dynamics (partial result)

## Scope

This result addresses a nontrivial invariant sector of PC-000604. It does **not** settle the operator-norm question on the full infinite-volume algebra.

Take the spin-1/2 ferromagnetic nearest-neighbor Heisenberg Hamiltonian in the equivalent normalization
\[
H=\sum_{\langle x,y\rangle}(1-P_{xy}),
\]
where `P_xy` swaps the two spins. An overall positive coupling and an additive constant only rescale the time variable or add a phase. Let `|Omega>` be the all-down product state and `|x>=S_x^+|Omega>` the one-magnon basis vector.

## One-magnon reduction

The one-magnon sector is invariant and, after subtracting the vacuum energy,
\[
H_{1\mathrm{m}}|x\rangle=2d|x\rangle-\sum_{j=1}^d\bigl(|x+e_j\rangle+|x-e_j\rangle\bigr).
\]
Consequently the dispersion relation is
\[
\varepsilon(k)=2d-2\sum_{j=1}^d\cos k_j,\qquad k\in[-\pi,\pi]^d.
\]
The exact lattice propagator is therefore
\[
K_t(r)=\langle r|e^{-itH_{1\mathrm m}}|0\rangle
 =\int_{[-\pi,\pi]^d}\frac{e^{ik\cdot r-it\varepsilon(k)}}{(2\pi)^d}\,dk.
\]
For `r=0`, the integral factorizes:
\[
K_t(0)=e^{-2dit}J_0(2t)^d,
\]
where `J_0` is the Bessel function of the first kind. The standard asymptotic expansion
\[
J_0(2t)=\frac{\cos(2t-\pi/4)}{\sqrt{\pi t}}+O(t^{-3/2})
\]
gives
\[
|K_t(0)|\le C_d(1+t)^{-d/2}.
\]
For every fixed lattice displacement `r`, stationary phase gives the same bound `K_t(r)=O_r(t^{-d/2})`.

## Consequence for a local commutator matrix element

For local spin operators at sites `a,b`, use `A=S_a^+` and `B=S_b^-`. Since `S_b^-|Omega>=0`,
\[
\langle\Omega|[\tau_t(S_a^+),S_b^-]|\Omega\rangle
 =-\langle\Omega|S_b^-\tau_t(S_a^+)|\Omega\rangle
 =-\overline{K_t(a-b)}.
\]
Thus this exact vacuum-to-one-magnon matrix element tends to zero at least as `O_{a-b}(t^{-d/2})` in every dimension `d\ge1`, and in particular for the dimensions `d\ge2` of PC-000604. The calculation is independent of a state-dependent thermodynamic limit because it is performed in the explicitly invariant one-magnon sector of the infinite lattice.

## Limitation

A single matrix element tending to zero does not imply
`||[tau_t(A),B]|| -> 0`; the operator norm is a supremum over all states. The full norm-asymptotic-abelianness question therefore remains open in this partial result. The result supplies an exact benchmark sector and decay exponent against which any proposed full proof or numerical calculation can be checked.
