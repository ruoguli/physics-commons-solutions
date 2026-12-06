# Physics Commons Solutions

Research proofs, negative results, and reproducible computations for Physics
Commons, organized by permanent problem number.

[中文说明](README.zh-CN.md)

## Results

| Problem | Result | Local verification | Public review |
| --- | --- | --- | --- |
| [PC-1363](problems/PC-1363/) | A finite midpoint test for two-stage thermal acceleration | Original checker: valid=true, L4 | Filed, expert decision pending ([#237](https://github.com/OpenRSI-Foundation/physics-commons/issues/237)) |
| [PC-3070](problems/PC-3070/) | A flux-law obstruction on the three-vertex path | Original checker: valid=true, L4 | Accepted as Machine-verified ([#236](https://github.com/OpenRSI-Foundation/physics-commons/issues/236)) |
| [PC-6029](problems/PC-6029/) | Population poles in the collisionless first-harmonic cubic RPA response | Analytic derivation and 35 reproduced continuum interval checks | Not submitted (V6 expert review) |
| [PC-6117](problems/PC-6117/) | Four-cycle dimer flip connectivity above the sharp cutoff of 17 vertices | Original checker L4 with an extended local timeout | Awaiting checker rerun after a 900 s timeout ([#262](https://github.com/OpenRSI-Foundation/physics-commons/issues/262)) |

The local checker result establishes the registered formal theorem. Literature
priority, correspondence to the physical problem, and external acceptance are
separate review questions. Each problem records the precise scope of its claim.
The inventory is also available in [problems/index.json](problems/index.json).

## Organization

```text
problems/
  index.json
  PC-1363/
    README.md
    analysis/solution.md
    submission/Solution.lean
    formal/
    scripts/
    results/
  PC-3070/
    README.md
    manuscript.md
    submission/Solution.lean
    check_output.txt
    log.md
    audit.md
    scripts/
    results/
  PC-6029/
    README.md
    analysis.md
    proofs/
    code/
    results/
  PC-6117/
    README.md
    manuscript.md
    submission/Solution.lean
    check_output.txt
    log.md
    scripts/
    results/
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
