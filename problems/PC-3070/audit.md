# Proof and completion audit — PC-3070

Date: 2026-12-05. This audit combines the written proof, supporting computations, and successful original Lean checker output. It is not independent peer review.

## Mathematical requirements and evidence

| Requirement from the public problem and advertised scope | Current evidence | Assessment |
|---|---|---|
| Fixed graph metric independent of varied rates | `manuscript.md`, Eq. (1): the unit-edge path, cost matrix `[[0,1,4],[1,0,1],[4,1,0]]` | Satisfied in the written theorem |
| Strictly positive endpoints | Both explicit witness pairs have all coordinates at least `1/8`; rational checks confirm normalization | Satisfied |
| Prescribed arbitrary positive duration | Repetition uses `t=(k*tau+u)/N`; net displacement and total time are unchanged | Satisfied for every `tau>0` |
| Precisely specified physically motivated control class | Positive integrable time-dependent rates; free energies and symmetric prefactors; no fixed bounds across controls | Specified explicitly |
| Locally detailed-balanced processes | Explicit energies in Eq. (17) and Gibbs detailed-balance check in Section 4 | Satisfied; even instantaneous global detailed balance holds |
| Cost depends only on the full joint time distribution of one-way fluxes | Eq. (4), with the same functional for all endpoint pairs | Specified explicitly |
| Inclusion of dissipation and kinetic observables | Total entropy production, activity, and logarithmic mobility are given as functions of the flux vector | Satisfied for this stated observable class |
| A theorem about optimized costs, not merely two individual protocols | Section 3 transfers every admissible flux law in both directions | Satisfied by equality of attainable cost sets |
| Positivity after changing the starting probability | Eq. (14): `eta_i >= m_* - 1/N > 0` | Satisfied by a finite, explicit choice of N |
| Reconstructed Markov controls are admissible | Eq. (15); integrability follows from the positive lower bound; time-inhomogeneous linear master equation is satisfied | Satisfied in the written proof |
| Exact cost preservation, without an unproved limiting step | Eq. (16) for every bounded Borel test function | Satisfied exactly at finite N |
| Static transport values differ | Feasible plans and dual potentials prove `1/2` and `3/4` | Exact analytic and rational certificates |
| Nonattainment, discontinuous costs, infinite costs handled | Set equality is established before taking the infimum | Satisfied without regularity of the cost functional |
| Scope of the negative result made clear | Populations, time ordering, heat alone, and constrained controls are excluded | Explicit limitation; no universal no-go claim |

## Attempts to falsify the argument

1. **Only translating a path is insufficient.** The explicit two-stage example drives the translated middle probability to `-3/40`. The finite-repetition construction instead keeps it at least `37/360`. The randomized exact audit also detected 88 direct translations that violated positivity and repaired all of them by repetition.
2. **Equality for two trajectories does not imply equality of optimal values.** The proof avoids that gap by beginning with an arbitrary admissible protocol, preserving its entire flux law, and transferring in both directions.
3. **Rapid time rescaling might multiply dissipation.** The construction does not multiply flux amplitudes. Each original time interval contributes `1/N` of its duration on each of N repetitions, so every flux-law integral remains exactly the same. Population excursions, rather than flux amplitudes, are divided by N.
4. **Local detailed balance might obstruct arbitrary rates.** The graph is a tree, and the displayed scalar energies realize all edge rate ratios simultaneously. This argument would require additional cycle conditions on general graphs if one insisted on a single conservative energy landscape.
5. **New controls might be singular or depend on feedback.** The new probabilities have a uniform positive lower bound, so integrable fluxes yield integrable rates. The original trajectory is a deterministic known function and all reconstructed controls are fixed in advance.
6. **The infimum might be unattained or the cost discontinuous.** Neither issue affects equality of attainable cost sets. No approximation of the cost is used.
7. **The cost might encode the endpoints or time ordering.** Such dependence is excluded by the precise definition. Allowing it would change the theorem and is not claimed to be impossible.
8. **Medium entropy flow might fail to be preserved.** It is outside the cost class. The explicit thermodynamic example checks that its change compensates the different system entropy change, while total irreversible entropy production is preserved.
9. **All endpoint pairs might lack admissible controls.** A straight probability path with constant net currents and positive reciprocal background fluxes constructs admissible rates for every positive endpoint pair.

## Reproduction evidence and its limits

`results/numerical_check_output.txt` and `results/verification.json` contain the supporting numerical results: 602 rational primal/dual certificates, 602 generic LP solves, and 280 rational finite-protocol transfer checks. The maximum LP discrepancy is below `9e-16`. Rational checks certify the displayed finite witnesses exactly. Random protocol checks are useful attempts to detect bugs; they do not prove the universal theorem. That theorem is the written argument in Section 3.

`results/thermodynamic_demo.json` and the illustration provide one concrete dissipative protocol and its valid detailed-balanced transfer, with equality of entropy production, activity, and mobility. The thermodynamic integrals involving logarithms use numerical quadrature and are auxiliary checks.

No outside reviewer or second agent has reviewed the result. No formal theorem from `openai/math` is used. The elementary proof can be read independently of that repository. The complete registered Lean theorem passed the original comparator, including exact-type comparison, allowed axioms, and kernel replay. The stronger general equality theorem is not claimed to be formalized.

## Formal validation and optional publication steps

| Requirement | Current evidence | Status |
|---|---|---|
| Read official `environment/task/task.md` | Authorized package downloaded and read; hashes in `results/package_download.json` | Complete |
| Match the official `Challenge.lean` theorem | Original comparator accepted the submitted theorem; definitions also match verbatim | Verified |
| Follow source restrictions, output format, and pinned Lean environment | Task rules read; all sources logged; required single-file format; version/commit/checksum pins checked | Complete for prepared proof |
| Run original `tests/verifier/check.py` on a fresh package | Successful original verdict in `check_output.txt`: valid=true, score=1, milestone=L4 | Verified |
| Complete contributor details and credit consent | No user-supplied contributor details or consent | Pending, only needed for public submission |
| Public permanent materials and issue | Exact local draft exists; no publication authorization | Not published |
| Expert review or official acceptance | No submission has been made | Not obtained |

The original checker has now accepted the full registered obstruction. Its first run stopped before proof validation on read-only library metadata; the prescribed cache replay repaired that environment issue, and the unchanged proof and checker passed. The requested mathematical result, formal validation, written explanation, and reproducibility package are complete. Public posting and contributor consent remain separate, unrequested actions requiring human approval under the guide.

## Final completion audit

The actual current `Solution.lean` hash matches the proof accepted by the original checker. The registered definitions were retained verbatim, and the checker verified the exact theorem type and absence of unsupported axioms. The proof covers all positive durations and all bounded Borel admissible protocols in the registered cost class, including inactive edges and extended-infinite penalties. The contradiction uses exact formal static values and transfers every admissible A protocol, so it is a theorem about infima, not merely sampled paths.

The local solution archive contains the accepted proof, actual checker verdict, manuscript, independent reproduction scripts and outputs, work log, precise source records, and issue draft. Source caches, authorized gated package files, and credentials are excluded. No public acceptance, comprehensive novelty result, or universal obstruction outside the stated class is claimed.
