# Novelty and source audit — PC-012899 (2027-01-02)

## Exact PC and accepted prior work

The live card `problem_card.json` says the broad question is to classify when a nonselective coherent-state measure-and-prepare channel is an exponential of a finite-dimensional time-homogeneous GKSL generator. It separately identifies standard SU(2) highest-weight spin-coherent states and notes the unresolved general classification.

- #6585: accepted result for SU(d) coherent orbits of `Sym^N(C^d)`, equivalent to the standard spin-j highest/lowest weight coherent orbit when d=2. Its scope is the conventional highest-weight orbit; the work does not cover arbitrary fiducial vectors.
- #11034: accepted extension to rectangular highest weights `m omega_k` on complex Grassmannians. It is likewise a highest-weight orbit classification, not a classification over arbitrary SU(2) fiducials.
- The live card gives a spin-`j=1` principal-log negative matrix element for the conventional highest-weight orbit. This is a different channel from the non-highest-weight polar seed `|1,0>`: its polar channel is singular and has spectrum `(1,0,2/5)` by operator ranks `L=0,1,2`. Therefore the full `|j,0>` family result is not duplicated by the card's highest-weight example. The full-rank `j=3/2,m=1/2` conditional-Choi obstruction is an additional case.
- The report found no other exact PC-012899 solution issue. Search result #12899 is a different problem, PC-4668; #11187 is PC-1357. The live card currently lists #6585 and #11034 as its two accepted records.
- Both exact prior packages were independently re-run on 2027-01-02; see the preserved outputs in `prior_symm/replay.txt` and `prior_grassmann/replay.txt`.

## Sources opened and compared

1. Masao Matsumoto, “SU(2) Coherent State Path Integrals Labeled by a Full Set of Euler Angles: Basic Formulation,” arXiv:1201.5258v2. Sections 3.1–3.2, Eqs. (16)–(22), explicitly construct spin coherent states from an arbitrary normalized fiducial vector and prove resolution of the identity. This supports using `|j,0>` as a generalized SU(2) coherent-state fiducial; it does not analyze the induced unread-measurement channel's embeddability.
   Direct source: https://arxiv.org/abs/1201.5258 (v2 inspected).
2. NIST Digital Library of Mathematical Functions, §34.3, Eqs. (34.3.5), (34.3.19), and (34.3.21). Eq. (34.3.19) gives the Legendre product expansion; (34.3.21) gives the triple-Legendre integral. Eq. (34.3.5) gives the zero-magnetic-number 3j factorial formula and its parity zero. These yield the exact channel spectrum below.
   Direct source: https://dlmf.nist.gov/34.3.
3. NIST DLMF §34.6, Eq. (34.6.2), provides the Racah formula for the 6j symbol; the total-spin Choi recoupling below is evaluated exactly from this finite sum and checked against the exact matrix projectors in the verifier.
   Direct source: https://dlmf.nist.gov/34.6.
4. Brody, Graefe, and Melanathuru, “Phase-space measurements and decoherence for angular momentum systems,” arXiv:2605.02696, Sec. III, Eqs. (17)–(27), derives the channel spectrum for the *highest-weight* spin coherent states, and Eqs. (30)–(33) compare its sampled Lindblad model for that standard family. It establishes context and the standard spin-1/2 case, but not the arbitrary-fiducial `m=1/2` spin-3/2 orbit treated here.
   Direct source: https://arxiv.org/abs/2605.02696.
   The prior articles by Brody et al. on canonical phase-space and universal tomographic measurement, arXiv:2406.19628 and 2511.07369 respectively, were also read. The former's finite-dimensional spin case is only mentioned as future work; the latter studies projective-space universal tomography, not the SU(2) arbitrary-fiducial orbit family.
5. G. Lindblad, “On the generators of quantum dynamical semigroups,” *Commun. Math. Phys.* 48, 119–130 (1976), and V. Gorini, A. Kossakowski, E. C. G. Sudarshan, “Completely positive dynamical semigroups of N-level systems,” *J. Math. Phys.* 17, 821–825 (1976), for the GKSL form / conditional complete-positivity criterion applied to the Choi block.
   Direct sources: https://doi.org/10.1007/BF01608499 and https://doi.org/10.1063/1.522979.
6. Current PC-012899 page and the exact pinned proofs for #6585 (commit `35f86127223756141feb6aaecf711ccd201ab83f`) and #11034 (commit `7fb780f824b4ff5c56b6b9b422302ea148ff4d2e`), inspected directly.

## Claim-by-claim novelty and scope

| Claim | Classification | Comparison |
|---|---|---|
| Arbitrary-fiducial SU(2) orbit vectors resolve identity | Already published | Matsumoto §3.2, Theorem 1. We do not claim this as new. |
| The polar seed `|j,0>` annihilates the vector multipole | Direct derivation / routine consequence | `Tr(P_n J_a)=0` follows immediately from the vanishing spin expectation in `|j,0>`. The exact zero is newly applied here to its unread measurement channel, but the calculation is short. |
| Exact spectrum `lambda_L=(2j+1)(3j-symbol)^2`, zero for odd L, and rank `(j+1)(2j+1)` | Independent application of standard harmonic analysis | Follows from the kernel `P_j(cos theta)^2` and DLMF Gaunt/Legendre identities. The standard highest-weight spin-1 example on the card is a different seed and channel. |
| No finite-dimensional generator for the polar family | New partial application to PC | Since the channel has nonzero kernel, it cannot equal `exp(tau L)` for finite `tau`; the generic kernel obstruction already appears in #6585, but the present orbit family is distinct from its highest-weight orbit. |
| Standard highest-weight SU(2) spin-coherent channel spectrum and spin-1/2 Lindblad match | Already published | Brody, Graefe, and Melanathuru (arXiv:2605.02696), Sec. III, Eqs. (17)–(33). We do not claim these results. |
| No generator for the full-rank spin-3/2, m=1/2 orbit | Independent finite-case extension | The named 2026 paper analyzes the highest-weight orbit `|j,j>` only. Here all eigenvalues are positive and distinct for the different, non-highest-weight seed `|3/2,1/2>`; the twirl forces the principal logarithm, whose exact conditional Choi eigenvalue on total spin 1 is negative. This specific orbit is outside #6585/#11034 and the named highest-weight paper. |
| Classification of all generalized coherent-state channels | Unresolved | Not claimed. |

The result is outside the exact accepted scopes under the broad group-orbit/generalized-fiducial definition. If “spin coherent state” is reserved for highest/lowest-weight Perelomov states, the spin-3/2 `m=1/2` case should be titled as an SU(2)-covariant arbitrary-fiducial orbit POVM and treated as an adjacent family. The mathematical claim is fully valid for the displayed rank-one POVM regardless of terminology.

The initial polar-seed obstruction alone is elementary, so the result was strengthened before handoff: the spin-3/2 `|3/2,1/2>` orbit is full rank and has pairwise distinct channel eigenvalues, yet the unique twirled logarithm fails conditional complete positivity with the exact Choi-sector coefficient `20 gamma_1=log(5^5 7^21/3^53)<0`. This avoids relying on the generic kernel argument and gives a concrete non-singular new family case. No claim of exhaustive literature priority is made beyond the named sources and exact issue comparison.
