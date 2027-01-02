# Sources and novelty comparison — PC-1197

Audit date: 2027-01-02.

| Source | Exact locator inspected | Relation to this claim |
|---|---|---|
| PC-1197, [accepted issue #10014](https://github.com/OpenRSI-Foundation/physics-commons/issues/10014), prior materials at commit [`78659d0d97689a61802633f5c5722badefeaa8a0`](https://github.com/QingyunQian/OpenProblemHunter/tree/78659d0d97689a61802633f5c5722badefeaa8a0/problems/PC-001197) | `proof.md`, sections “Stroboscopic gain” and “A cell that cannot yet equilibrate”; `checks.md`; README. | Establishes the phase-uniform fourth-root lower bound at return times `t=2πj`, and return-time hitting obstruction. The new statement extends the same lower bound to `t=2πj+τ`, `0≤τ<2π`, by adding one partial-period backward tube. Exponent and unresolved positive-residue/typical-scaling questions are unchanged. |
| Abraham, Colin & Valentini (2014), [arXiv:1310.1899](https://arxiv.org/abs/1310.1899), *J. Phys. A* 47, 395306 | §2 Eq. (8) defines `H̄`; §2, pp. 4–6 of the arXiv manuscript states that the numerical integral uses `16×16` non-overlapping cells in a square of side 10 and reports the `M=25` run for five periods and `M=4` run up to 50 periods; §§3–5 discuss results and numerical accuracy. | Defines the coarse-grained H-function and reports finite-window simulations. It does not prove a full-plane all-time lower bound. |
| Underwood (2017), [arXiv:1705.06757](https://arxiv.org/abs/1705.06757) | §3 and Figs. 3–6. | Studies selected far-field drift and trajectories numerically, not the continuous-time full-grid entropy bound here. |
| Lustosa, Colin & Pérez Bergliaffa (2022), [arXiv:2205.13701](https://arxiv.org/abs/2205.13701) | §§3–5, especially §4.2. | Studies coupled oscillators and numerical long-time residues, a different dynamics; no bound for the uncoupled isotropic ensemble in PC-1197. |

## Scope and limits

The accepted issue's independent verification report names Underwood as the closest related source and explicitly limits its own literature search. This packet's novelty claim is correspondingly narrow: the explicit all-observation-times extension of the accepted return-time inequality. The lower bound tends to zero and gives no positive `liminf`, typical-phase probability, median, or saturation-time law. No claim is made that the full PC-1197 problem is solved.

The source texts were opened and checked in the prior audit. This package records bibliographic URLs and exact locators; it does not redistribute source PDFs or source-text extracts.
