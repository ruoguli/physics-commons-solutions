# Sanitized trajectory summary (PC-005932)

This is an evidence-oriented English summary, not a raw hidden transcript. It omits private prompts, credentials, unrelated tasks, and local authentication details.

1. Read the current Physics Commons workflow and the PC-005932 card. The card asks which electron orbits carry the heat-flow part of the relativistic generalized Ohm law near a symmetric X-line and whether that term can rival pressure-tensor divergence for cold, highly magnetized pair plasma.
2. Queried all-state Physics Commons issues and the accepted-contribution data by the exact six-digit and unpadded identifiers. No prior solution or challenge for this PC was found.
3. Opened the complete arXiv HTML text for the 2018 Zenitani paper, the 2022 Goodbred–Liu paper, the 2024 Zenitani review, and the 2026 McGrae-Menge preprint. The 2018 paper identifies energetic Speiser-like electrons as a heat-flow source in one initially hot PIC run and says the cold/high-magnetization case remains future work. The later sources do not give the exact relativistic Eckart cross-stress relation below.
4. Tested a narrow analytic model: two cold streams with velocities `(v_y,v_z)=(v,+w)` and `(v,-w)`, unequal stream weights controlled by `δ`, and a common current-carrying drift `v`. Constructed `N^μ` and `T^{μν}`, projected into the particle-number Eckart frame, and simplified the `yz` components of `P` and `Q`.
5. Obtained the exact formulas in `PARTIAL_RESULT.md`, including `Q^{yz}/P^{yz}=-(1+δ²w²/(1-v²))` and `(P+Q)^{yz}=O(δ³)` near the symmetric crossing.
6. Independently verified the formulas using SymPy identities and direct numerical Lorentz projections for 250 random timelike parameter sets. A centered finite-difference test at `v=0.6,w=0.4` gave `dQ/dP=-1.000000000028` near `δ=0`.
7. QC scope: the algebra and limits are verified; no claim is made about an actual PIC distribution, orbit population, upstream-σ threshold, or the omitted `x` derivative/time derivative. The resulting packet is therefore classified as a modest, checkable partial result.
