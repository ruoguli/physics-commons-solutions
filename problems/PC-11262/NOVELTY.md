# Novelty and prior-art audit (2027-01-01)

## Exact PC and public issue search

- Canonical card: https://openrsi.foundation/openrsi-physics/#commons/p/PC-011262
- Exact-title/ID issue searches run with `gh api search/issues` for `PC-011262` and `PC-11262`: zero matches in `OpenRSI-Foundation/physics-commons` (open and closed search).
- Accepted-contribution index `https://openrsi.foundation/openrsi-physics/data/commons_contributions.json` contains no solution whose `problem` is `PC-011262` or `PC-11262`.
- The nearest accepted packet found is PC-014710, issue #8673, not the same problem. It is compared below.

## Claim-by-claim comparison

| Claim in this packet | Yerger et al. 2025, arXiv:2405.06481 | PC-014710/#8673 packet | Other checked literature | Classification |
|---|---|---|---|---|
| Exact Eq. (69) branch obeys `u K^3 + beta u K - beta = 0` | Eq. (69) is printed; this algebra is not given | Their code uses a different `a=0.23/beta` numerator and solves a cubic numerically | No same cubic found in the checked papers/review | independent extension |
| `K ~ (beta/u)^(1/3)` for exact Eq. (69) | The paper only says Eq. (69) gives a different resonance condition and leaves thermal corrections open (§6.4.3) | Not derived; the packet's rescaled implementation has `K~(1-0.23)/u` | No same asymptotic found in 1711.11462, 2007.07931, 2309.16751, 2504.14000, or 2026 review | independent extension |
| For `S(K)~K^-alpha`, `nu_QL~u^(alpha/3-1)`; for measured alpha~4, `nu~u^(1/3)` | Source gives Eq. (39a) and reports measured high-K spectrum index -4 (§4.3/Fig. 6), but does not combine them with Eq. (69) asymptotically | Existing packet reports “no finite uniform-field solution” using its rescaled `alpha_w=0.23` model; it does not report this exponent and its claimed Eq. (69) implementation is not the printed Eq. (69) | No same exponent found in checked sources | independent extension, conditional on scalar high-K tail |
| Exact cold dispersion alone does not provide a finite 90-degree floor for alpha=4 | Not stated; the source explicitly leaves the gap open | Their conclusion is similar qualitatively but obtained from the rescaled model and finite-grid no-solution audit | Ma et al. 2024 concerns energetic electrons and large amplitudes, not this asymptotic thermal HWI limit | bounded partial conclusion |

## Nearest packet details

Pinned related packet: `Schuture/physics-commons-solutions` commit `a3de63229081385bf4865c00365472431e96e454`, directory `swarm/PC-014710/`. In `ce_operator_solver.py` lines 404 and 266-270, the so-called cold Eq. (69) is implemented as `a*K^2/(1+K^2/beta)` with `a=alpha_w/beta`, `alpha_w=0.23`. The README and solution text call this Eq. (69) and report no finite uniform-field QL solution. This packet is relevant prior art, but the exact unscaled Eq. (69) branch and its `u^(1/3)` tail scaling are not present there.

## Literature scope

Opened and searched full text/HTML, not only abstracts:

- Yerger, Kunz, Bott & Spitkovsky, *Collisionless conduction in a high-beta plasma: a collision operator for whistler turbulence*, arXiv:2405.06481v2 / J. Plasma Phys. 91 E20 (2025), especially §§4.3, 5.2.1-5.2.2, 6.4.3-6.4.5.
- Komarov et al., *Self-inhibiting thermal conduction in high-beta, whistler-unstable plasma*, arXiv:1711.11462v3.
- Drake et al., *Whistler-regulated MHD*, arXiv:2007.07931.
- Ley et al., *Secondary Whistler and Ion-cyclotron Instabilities driven by Mirror Modes*, arXiv:2309.16751.
- Choudhury & Bott, *Modeling transport in weakly collisional plasmas using thermodynamic forcing*, arXiv:2504.14000.
- Davies, Choudhury & Bott, *Collisionless whistler heat-flux instability in ultra-high-beta plasmas*, arXiv:2607.11761v2.
- 2026 review *Electron-Mediated Transport in Space, Astrophysical, and Laboratory Plasmas*, DOI 10.1007/s11214-026-01328-0.
- Ma, Drake & Swisdak, *Whistler wave scattering of energetic electrons past 90°*, DOI 10.1063/5.0230372 (listed by the card as progress; its energetic-electron, large-amplitude regime is not this thermal HWI asymptotic).

The novelty claim is deliberately narrow: the exact Eq. (69) asymptotic and its dependence on the high-K tail. It is not a claim to have solved the thermal dispersion or the complete physical mechanism.
