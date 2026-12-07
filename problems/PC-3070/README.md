# PC-3070: formally verified obstruction for flux-law thermodynamic costs

[PDF](paper/PC-3070_flux_law_obstruction.pdf) · [LaTeX](paper/PC-3070_flux_law_obstruction.tex) · [Markdown](manuscript.md) · [Source bundle](paper/PC-3070_source_bundle.zip) · [Extended results and open questions](extensions.md)

Contact Ruogu Li at DEEPCURVE. [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

**The original registered checker passed: valid=true, score=1, milestone=L4.** The exact theorem `no_flux_law_representation` is proved in [submission/Solution.lean](submission/Solution.lean), with the original definitions. The checker used Lean 4.35.0, exact-type comparison, permitted-axiom checking, and kernel replay. See [check_output.txt](check_output.txt) for its actual verdict and [results/proof_certificate.json](results/proof_certificate.json) for hashes and scope.

The result answers the negative branch of PC-3070 for a specified physically motivated class. On the unit-edge three-vertex path, with freely controlled locally detailed-balanced jumps, **no endpoint-independent functional of the joint time distribution of one-way probability fluxes has optimized value equal to the static squared Wasserstein distance for every positive endpoint pair.**

The class includes arbitrary nonlinear combinations of integrated total entropy production, activity, and logarithmic mobility. It excludes costs using populations, explicit time ordering, heat alone, or restrictions on controls. No impossibility result for all thermodynamic interpretations is claimed.

## Proof

Two strictly positive endpoint pairs have the same increment `(-1/4,0,1/4)`:

| Pair | Initial | Final | Static W₂² |
|---|---|---|---|
| A | `(1/2,1/4,1/4)` | `(1/4,1/4,1/2)` | `1/2` |
| B | `(1/2,1/8,3/8)` | `(1/4,1/8,5/8)` | `3/4` |

For **every** admissible A protocol, executing two compressed copies of its flux schedule, with unchanged flux amplitudes, gives an admissible B protocol with exactly the same joint time distribution. Thus every cost in the class satisfies `V(B) <= V(A)`. The supposed static representation would give `3/4 <= 1/2`, a contradiction. Exact feasible couplings and lower bounds establish the static values.

The [manuscript](manuscript.md) also proves a stronger general equality of attainable flux-law sets for positive endpoint pairs sharing their increment. That stronger result is a written theorem; the Lean file proves the entire registered obstruction using the shorter two-copy argument. The official bounded-Borel controls and simultaneous two-way edge shutoff are handled by the formal proof.

## Paper files

The PDF and editable LaTeX source are in `paper/`, together with the bibliography
and figure. From that directory, run `python3 build_pc3070.py` with pdfLaTeX
and BibTeX installed. The source bundle also includes the supplementary proof
and computational materials.

## Reproduction

With authorized access to the official task package and its pinned environment:

```bash
python3 -I package/tests/verifier/check.py /absolute/path/to/submission
```

The package is `tasks/PC-003070/` in the Hugging Face dataset `OpenPhysics-Bench/physics-commons-tasks`. Place an authorized copy under `package/` when reproducing. It is excluded from this repository. Its Dockerfile specifies the full environment. Our local installation used the checksum-verified identical Lean release and exact library revisions. The Dockerfile-prescribed cache replay repaired a read-only metadata failure on the first checker run; the unchanged checker then passed. See `results/lean_environment.json` and the work log.

Independent numerical support can be reproduced from this directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/verify.py > results/numerical_check_output.txt
python scripts/illustrate.py
```

All 602 rational primal/dual certificates, 602 generic SciPy LP comparisons, and 280 exact finite-protocol audits passed. These support the manuscript; the official Lean verifier establishes the registered universal theorem. The figure in `results/protocol_repetition.pdf` illustrates the more general repetition construction.

## Materials and publication status

- `submission/Solution.lean`: complete proof accepted by the original local checker.
- `check_output.txt` and `official_check_output.txt`: original checker verdict.
- `manuscript.md`: self-contained written proof and physical scope.
- `audit.md`: requirement-by-requirement audit.
- `scripts/` and `results/`: reproducibility code and evidence.
- `log.md`: work log, including failed attempts and environment repair.

Physics Commons accepted the submission with Machine-verified status after its
hosted checker returned L4 and score 1. [Issue #236](https://github.com/OpenRSI-Foundation/physics-commons/issues/236) ·
[Acceptance notice](https://github.com/OpenRSI-Foundation/physics-commons/issues/236#issuecomment-7454900394)

## Sources

Opened sources and precise references are documented in the manuscript and source manifest:

1. Vu and Saito, *Physical Review X* 13, 011013 (2023), arXiv:2206.02684v4.
2. Official PC-003070 statement, participation guide, and authorized Lean task package.
3. The README, catalogue, and Lean documentation of `openai/math`; no result from that repository is used.
4. Sawchuk and Sivak, arXiv:2601.01273v3, Eq. (16), describing a distinct equilibrium-path-restricted dynamical transport geometry.
