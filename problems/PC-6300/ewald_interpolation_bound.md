# Smooth Ewald table: implementation and error control

The production kernel in `build/ishtar_2d` is the algebraically regrouped exact
finite Ewald sum. A separate build `build/ishtar_table` additionally supports a
smooth-remainder table, activated only for alpha=sqrt(pi), k_index=6,
r_index=20. Existing running jobs continue using their original executable.

Let s=(r_i−r_j)/L reduced modulo the nearest image, so its absolute coordinates
are in [0,1/2]. The periodic potential is written L V(s)=1/|s|+F(s).
The singular term is evaluated exactly. F is finite and smooth around s=0.
We evaluate F on a tensor grid of spacing h=1/1024, padded by two grid steps,
and use four-node cubic Lagrange interpolation in each coordinate.

For the infinite periodic potential, derivatives of order four are absolutely
convergent after subtraction of the central charge. Background and self terms
are constant and drop out. For any noncentral lattice image R,

|∂_x^4 |s+R|^(-1)| ≤ 4! |s+R|^(-5).

This follows from the Legendre-polynomial derivative formula with |P_4|≤1.
The same holds for y. For |s_x|,|s_y|≤D=1/2+2h, a common bound is

M_4 ≤ 24 Σ_{(i,j)≠(0,0)}
  [max(|i|−D,0)²+max(|j|−D,0)²]^(-5/2).

`bound_ewald_table.py` sums the square |i|,|j|≤100 and bounds its remainder
by grouping the 8k sites with max norm k>100. Their distance is at least k−D.
The tail is bounded by

8 ∫_100^∞ t/(t−D)^5 dt = 8/[3(100−D)^3]+2D/(100−D)^4.

This gives M_4 < 3726.52. The one-dimensional Lagrange product at nodes
−1,0,1,2 obeys |(t+1)t(t−1)(t−2)|≤9/16 on [0,1], while the absolute
sum of the four weights is ≤5/4. Applying the one-dimensional error bound
in each coordinate yields

|F−I_x I_y F| ≤ (1+5/4)(3/128) h^4 M_4 < 1.788×10^(-10).

This is an analytic bound evaluated numerically with ordinary double precision,
not a formally verified interval certificate. For N≤100, the corresponding
worst-case bound on r_s times the potential energy per particle is
(N−1)/(2 sqrt(pi N)) times this number, below 5.0×10^(-10).
It bounds the potential function; a bound on an equilibrium expectation
also involves the induced Gibbs-weight perturbation. The conditional signed
expectation bound below states what additional information is required.

The table values use a converged Ewald sum. At alpha=sqrt(pi), the real-space
omitted terms start at radius 5 and are suppressed as exp(−pi×25); reciprocal
omitted indices begin at 7 and are smaller still. Finite evaluation and rounding
are checked separately. The original central real-space term is analytically
combined as −erf(alpha r)/r, with its limit at r=0, so no cancellation of two
singular terms is performed.

A direct check against the original finite-sum formula on 100000 random pairs
found max |L δV|=2.182×10^(-11). Checks also include near-coincident particles,
nearest-image boundaries and cell corners. Results and timing are in
`results/ewald_table_cached_check.json`; this empirical test complements, and does not
replace, the derivative bound. Exact code and all parameters are retained.

No test of the pair kernel by itself establishes that a Monte Carlo trajectory
has equilibrated or sampled fermionic exchange adequately.

## Signed path-weight perturbation

The pair-potential bound alone must not be read as a rigorous bound on a
signed energy expectation. For the primitive action used by these runs, let
`epsilon_A = beta N epsilon_v`, where `epsilon_v` is a uniform bound on the
per-electron potential perturbation in Hartree. The absolute reweighting
factor obeys `|r-1| <= eta = exp(epsilon_A)-1`.

Under the original normalized absolute path measure, let the mean sign be
`m > eta`, the reduced energy observable be `O`, and its signed expectation
be `mu = E[s O]/m`. If the directly measured observable changes by at most
`epsilon_O`, then the elementary ratio identity gives

`|mu_new - mu| <= (eta E[|O-mu|] + exp(epsilon_A) epsilon_O)/(m-eta)`.

This also requires the indicated first absolute moment to be finite. It is
an exact conditional inequality: subtract `mu E[s r]` from the reweighted
numerator and use `E[s(O-mu)]=0`. For the analytic interpolation bound at
N=70, rs=30, theta=1, `epsilon_A < 8.74e-7`. Its smallness explains why the
kernel tests are adequate for this numerical campaign, but an empirical
absolute moment and mean sign cannot turn it into a rigorous equilibrium
error certificate. Floating-point and Ewald truncation errors are additional.
