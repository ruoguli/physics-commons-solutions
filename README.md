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
