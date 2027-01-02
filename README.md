# Physics Commons Solutions

This repository collects proposed solutions, proofs, negative results, and
reproducible computations for physics problems, developed through collaboration
between people and AI. Publication here carries no guarantee of scientific
correctness, physical validity, or novelty. Each result should be examined in
light of its assumptions, verification evidence, and public review status.

Solving a problem gives us a starting point for further work. We want to
understand what a result teaches us, examine its limits, and explore the
questions it opens. Anyone interested is welcome to help reproduce, critique,
explain, or extend these results.

Ruogu Li | [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

[中文说明](README.zh-CN.md)

## Results

| Problem | Result | Paper preview | Local verification | Public review | Further exploration |
| --- | --- | --- | --- | --- | --- |
| [PC-1363](problems/PC-1363/) | A finite midpoint test for two-stage thermal acceleration | [PDF](problems/PC-1363/paper/PC-1363_thermal_acceleration_revised.pdf) · [TeX](problems/PC-1363/paper/PC-1363_thermal_acceleration.tex) · [MD](problems/PC-1363/analysis/solution.md) | Original checker valid=true, L4 | Filed, expert decision pending ([#237](https://github.com/OpenRSI-Foundation/physics-commons/issues/237)) | [Not started](problems/PC-1363/extensions.md) |
| [PC-3070](problems/PC-3070/) | A flux-law obstruction on the three-vertex path | [PDF](problems/PC-3070/paper/PC-3070_flux_law_obstruction.pdf) · [TeX](problems/PC-3070/paper/PC-3070_flux_law_obstruction.tex) · [MD](problems/PC-3070/manuscript.md) | Original checker valid=true, L4 | Accepted as Machine-verified ([#236](https://github.com/OpenRSI-Foundation/physics-commons/issues/236)) | [Not started](problems/PC-3070/extensions.md) |
| [PC-6029](problems/PC-6029/) | Population poles in the collisionless first-harmonic cubic RPA response | [PDF](problems/PC-6029/paper/PC-6029_cubic_response.pdf) · [TeX](problems/PC-6029/paper/PC-6029_cubic_response.tex) · [MD](problems/PC-6029/analysis.md) | Analytic derivation and 35 reproduced continuum interval checks | Accepted as AI-checked ([#273](https://github.com/OpenRSI-Foundation/physics-commons/issues/273)) | [Not started](problems/PC-6029/extensions.md) |
| [PC-6117](problems/PC-6117/) | Four-cycle dimer flip connectivity above the sharp cutoff of 17 vertices | [PDF](problems/PC-6117/paper/PC-6117_four_cycle_connectivity.pdf) · [TeX](problems/PC-6117/paper/PC-6117_four_cycle_connectivity.tex) · [MD](problems/PC-6117/manuscript.md) | Original checker L4 with an extended local timeout | Accepted as Machine-verified; expert evaluation pending ([#262](https://github.com/OpenRSI-Foundation/physics-commons/issues/262)) | [Not started](problems/PC-6117/extensions.md) |
| [PC-1838](problems/PC-1838/) | Counterexample to the archived Dirac endpoint and a bound with additional kinetic control | [Counterexample](problems/PC-1838/COUNTEREXAMPLE.md) · [Corrected bound](problems/PC-1838/BOUND.md) | Written proofs and five supporting scalar lemmas checked in Lean | Challenge upheld ([#302](https://github.com/OpenRSI-Foundation/physics-commons/issues/302)); statement revised | [Not started](problems/PC-1838/extensions.md) |
| [PC-6300](problems/PC-6300/) | Positive-temperature finite-size correction for the 2D electron gas, tested at three state points | [Report](problems/PC-6300/review_report.md) · [Derivation](problems/PC-6300/derive.md) · [Figure PDF](problems/PC-6300/results/direct_energy_validation.pdf) | 26 runs and four larger-cell comparisons replayed from 4.8 million measurements | Not submitted | [Not started](problems/PC-6300/extensions.md) |
| [PC-604](problems/PC-604/) | Exact one-magnon propagator and fixed-displacement decay (partial result) | [PDF](problems/PC-604/paper_preview.pdf) · [TeX](problems/PC-604/paper_preview.tex) · [Proof](problems/PC-604/PROOF.md) | Two finite Fourier-quadrature checks passed; analytic proof documented | Filed, maintainer review pending ([#15579](https://github.com/OpenRSI-Foundation/physics-commons/issues/15579)) | Not started |
| [PC-238](problems/PC-238/) | Lean formalization of the complex Ginibre permanent fourth moment | [Proof notes](problems/PC-238/proof.md) | Original checker valid=true, A/L4, 1/1 | Accepted as Machine-verified ([#634](https://github.com/OpenRSI-Foundation/physics-commons/issues/634)) | [Not started](problems/PC-238/extensions.md) |
| [PC-90200](problems/PC-90200/) | Unique normalized fixed points on forests and unicyclic PEPS graphs for arbitrary finite condition numbers | [PDF](problems/PC-90200/paper/PC-90200_unicyclic_uniqueness.pdf) · [TeX](problems/PC-90200/paper/PC-90200_unicyclic_uniqueness.tex) · [Proof](problems/PC-90200/PROOF.md) | Analytic theorem; exact condition-number-100 triangle example checked | Submitted, expert review pending ([#15647](https://github.com/OpenRSI-Foundation/physics-commons/issues/15647)) | Not started |
| [PC-1911](problems/PC-1911/) | Thermal-contrast localization bounds extended to every temperature ratio above one | [PDF](problems/PC-1911/paper/PAPER_PREVIEW.pdf) · [TeX](problems/PC-1911/paper/PAPER_PREVIEW.tex) · [Proof](problems/PC-1911/PROOF.md) | Analytic extension; result-specific numerical checks | Improved record submitted, review pending ([#15650](https://github.com/OpenRSI-Foundation/physics-commons/issues/15650)) | Not started |
| [PC-7600](problems/PC-7600/) | Correlation-robust lower envelope for the z=0.510 BAOtr–3D pull (partial result) | [PDF](problems/PC-7600/PAPER_PREVIEW.pdf) · [TeX](problems/PC-7600/PAPER_PREVIEW.tex) · [Result](problems/PC-7600/PARTIAL_RESULT.md) | Independent algebraic and numerical QC; two verifiers pass | Pending Physics Commons review | Not started |

| [PC-9915](problems/PC-9915/) | Seven-model TIPMIP warming/cooling endpoint ratios (partial result) | [PDF](problems/PC-9915/PAPER_PREVIEW.pdf) · [TeX](problems/PC-9915/PAPER_PREVIEW.tex) · [Result](problems/PC-9915/RESULT.md) | Independent data replay and endpoint QC pass | Filed, review pending ([#17862](https://github.com/OpenRSI-Foundation/physics-commons/issues/17862)) | Not started |
| [PC-14773](problems/PC-14773/) | Independent Gaussian source-scale test for ALICE pion–kaon femtoscopy (partial result) | [PDF](problems/PC-14773/PAPER_PREVIEW.pdf) · [TeX](problems/PC-14773/PAPER_PREVIEW.tex) · [Result](problems/PC-14773/RESULT.md) | Analytic identity and numerical replay pass | Filed, review pending ([#17863](https://github.com/OpenRSI-Foundation/physics-commons/issues/17863)) | Not started |
| [PC-11262](problems/PC-11262/) | Exact cold-dispersion asymptotic near 90 degrees (partial result) | [PDF](problems/PC-11262/PAPER_PREVIEW.pdf) · [TeX](problems/PC-11262/PAPER_PREVIEW.tex) · [Result](problems/PC-11262/DERIVATION.md) | Independent asymptotic verifier passes | Filed, review pending ([#17864](https://github.com/OpenRSI-Foundation/physics-commons/issues/17864)) | Not started |
| [PC-5932](problems/PC-5932/) | Exact two-stream Eckart stress relation (partial result) | [PDF](problems/PC-5932/PAPER_PREVIEW.pdf) · [TeX](problems/PC-5932/PAPER_PREVIEW.tex) · [Result](problems/PC-5932/PARTIAL_RESULT.md) | 4 symbolic identities and 250 projections pass | Filed, review pending ([#17865](https://github.com/OpenRSI-Foundation/physics-commons/issues/17865)) | Not started |

| [PC-1286](problems/PC-1286/) | Time-normalized entangled-clock rate/dead-time bound (partial result) | [PDF](problems/PC-1286/PAPER_PREVIEW.pdf) · [TeX](problems/PC-1286/PAPER_PREVIEW.tex) · [Result](problems/PC-1286/RESULT.md) | Independent rational and direct-cycle replay pass | Filed; review pending ([#18026](https://github.com/OpenRSI-Foundation/physics-commons/issues/18026)) | Not started |
| [PC-3181](problems/PC-3181/) | Transient parity spectrum benchmark audit and local PTA retuning (partial result) | [PDF](problems/PC-3181/PAPER_PREVIEW.pdf) · [TeX](problems/PC-3181/PAPER_PREVIEW.tex) · [Result](problems/PC-3181/RESULT.md) | Analytic derivative, bin and integral replay pass | Filed; review pending ([#18027](https://github.com/OpenRSI-Foundation/physics-commons/issues/18027)) | Not started |
| [PC-091152](problems/PC-091152/) | Second 48Ca 2+ excitation as a bounded counterexample to pinning one posted M0nu pair | [PDF](problems/PC-091152/PAPER_PREVIEW.pdf) · [TeX](problems/PC-091152/PAPER_PREVIEW.tex) · [Result](problems/PC-091152/RESULT.md) | Pinned BIGSTICK spectrum replay and factor check; M0nu values remain imported premises | Filed; review pending ([#18044](https://github.com/OpenRSI-Foundation/physics-commons/issues/18044)) | Not started |
| [PC-10233](problems/PC-010233/) | Injective finite-radius local rule nonpermutive in every coordinate (partial result) | [PDF](problems/PC-010233/paper_preview.pdf) · [TeX](problems/PC-010233/paper_preview.tex) · [Result](problems/PC-010233/PARTIAL_RESULT.md) | Two exact local-rule verifiers and periodic-word replay pass | Filed; review pending ([#19203](https://github.com/OpenRSI-Foundation/physics-commons/issues/19203)) | Not started |
| [PC-5976](problems/PC-005976/) | Exact-density Q=49 TVZ certificate at R=1/4 and rho=24/49 (partial result) | [PDF](problems/PC-005976/PAPER_PREVIEW.pdf) · [TeX](problems/PC-005976/PAPER_PREVIEW.tex) · [Proof](problems/PC-005976/PROOF.md) | Exact scalar replay; cited tower/decoder theorem inputs | Filed; review pending ([#19230](https://github.com/OpenRSI-Foundation/physics-commons/issues/19230)) | Not started |
| [PC-12818](problems/PC-012818/) | Archived Venus O2 model column cutoff audit (partial result) | [PDF](problems/PC-012818/paper/paper.pdf) · [TeX](problems/PC-012818/paper/paper.tex) · [Result](problems/PC-012818/solution.md) | Checksum-verified archive; native sum and independent trapezoid replay | Filed; review pending ([#19231](https://github.com/OpenRSI-Foundation/physics-commons/issues/19231)) | Not started |
| [PC-2762](problems/PC-2762/) | Square-zero divisor obstruction to Fibre Inflation on the polytope-161 quintessence threefold (partial result) | [PDF](problems/PC-2762/PAPER_PREVIEW.pdf) · [TeX](problems/PC-2762/PAPER_PREVIEW.tex) · [Proof](problems/PC-2762/PROOF.md) | Exact symbolic divisor-intersection case split; bounded integer replay | Prepared for Physics Commons submission | Not started |
| [PC-141](problems/PC-141/) | Uniform SU(3) Wilson character-score gap and central-label tail (partial result) | [PDF](problems/PC-141/PAPER_PREVIEW.pdf) · [TeX](problems/PC-141/PAPER_PREVIEW.tex) · [Proof](problems/PC-141/PROOF.md) | Analytic proof; no checker | Filed; expert review pending ([#20820](https://github.com/OpenRSI-Foundation/physics-commons/issues/20820)) | Not started |
| [PC-11610](problems/PC-011610/) | One-query necessary exponents for two-sided dense-permutation indistinguishability (partial result) | [PDF](problems/PC-011610/PAPER_PREVIEW.pdf) · [TeX](problems/PC-011610/PAPER_PREVIEW.tex) · [Proof](problems/PC-011610/proof.md) | Analytic proof; 57,312 exact finite checks pass | Filed; review pending ([#19027](https://github.com/OpenRSI-Foundation/physics-commons/issues/19027)) | Not started |
| [PC-16233](problems/PC-16233/) | DESI quasar component Fisher-statistic reproducibility check (partial result) | [PDF](problems/PC-16233/PAPER_PREVIEW.pdf) · [TeX](problems/PC-16233/PAPER_PREVIEW.tex) · [Result](problems/PC-16233/README.md) | Independent SciPy and standard-library replays; printed-input rounding bound | Filed; review pending ([#20966](https://github.com/OpenRSI-Foundation/physics-commons/issues/20966)) | Not started |

A checker pass applies to the registered formal statement under its recorded
definitions and assumptions. Physical interpretation, novelty, and review
decisions require their own evidence. The further-exploration pages describe proposed
research directions. Broader exploration of those directions has not started.
The inventory is also available in [problems/index.json](problems/index.json).

## Organization

```text
problems/
  index.json
  PC-1363/
    README.md
    analysis/solution.md
    paper/
    extensions.md
    submission/Solution.lean
    formal/
    scripts/
    results/
  PC-3070/
    README.md
    manuscript.md
    paper/
    extensions.md
    submission/Solution.lean
    check_output.txt
    log.md
    audit.md
    scripts/
    results/
  PC-6029/
    README.md
    paper/
    analysis.md
    extensions.md
    proofs/
    code/
    results/
  PC-6117/
    README.md
    paper/
    manuscript.md
    extensions.md
    submission/Solution.lean
    check_output.txt
    log.md
    scripts/
    results/
  PC-1838/
    README.md
    COUNTEREXAMPLE.md
    BOUND.md
    extensions.md
    log.md
    verification/
    scripts/
    results/
  PC-6300/
    README.md
    review_report.md
    derive.md
    data/
    results/
    reproduce.md
  PC-238/
    README.md
    proof.md
    extensions.md
    submission/Solution.lean
    check_output.txt
    log.md
    results/
    trace/
```

One directory contains one problem's public research materials. Additional
problems can be added without mixing their statements, dependencies, verification
records, or submission status. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Reproduction

Read the problem's README for commands and dependencies. Supporting numerical
checks and the original formal checker are documented separately. Some official
checkers require an authorized download and pinned Lean environment; restricted
task packages are not included in this repository.

## Licensing and attribution

Original code and Lean proofs: [Apache-2.0](LICENSES/Apache-2.0.txt).
Original explanatory text, figures, and data:
[CC BY 4.0](LICENSES/CC-BY-4.0.txt).
See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) for scope and third-party material.
Per-problem manuscripts and logs identify sources and disclose AI assistance.

This repository is independently maintained and is not an official OpenRSI
Foundation repository.
