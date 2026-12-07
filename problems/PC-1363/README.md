# PC-1363: a verified finite test for thermal acceleration

[PDF](paper/PC-1363_thermal_acceleration_revised.pdf) · [LaTeX](paper/PC-1363_thermal_acceleration.tex) · [Markdown](analysis/solution.md) · [Source bundle](paper/PC-1363_source_bundle.zip) · [Extended results and open questions](extensions.md)

Contact Ruogu Li at DEEPCURVE. [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

The **unchanged official checker accepts the complete registered theorem**:

```json
{"valid": true, "level": "A", "milestone": "L4", "score": 1, "message": "accepted 1/1: ['speedup_iff_threshold_midpoint']; time all:526s"}
```

This is a local machine-checked solution of the registered finite-state,
reversible, two-stage, positive-total-variation-tolerance statement. The checker
compared the theorem and its definitions with the fixed challenge and replayed the
exported proof through the Lean kernel.

The result was filed on December 5, 2026. The Physics Commons checker accepted
the submission at L4 with score 1 in a fresh run on December 6. The expert
decision is pending. [Issue #237](https://github.com/OpenRSI-Foundation/physics-commons/issues/237) ·
[Hosted checker verdict](https://github.com/OpenRSI-Foundation/physics-commons/issues/237#issuecomment-7454450345)

Contributor: **Ruogu Li | DEEPCURVE | ruoguli | solver**.
AI assistance used OpenAI Codex with `gpt-6-astra` for the original proof
development and `gpt-6.2-sol` for the review revisions, as recorded in the
original session metadata. Software and development are documented in the work log.

## Result

Let `D` be the direct protocol's first entry into the target TV tolerance `ε`.
For an allowed auxiliary bath `a`, define

$$
 F_a(\tau)=\tfrac12\left\|
 e^{(D-\tau)L_f}e^{\tau L_a}\pi_i-\pi_f\right\|_1.
$$

Some two-stage protocol accelerates equilibration, **counting the auxiliary time**,
if and only if some allowed bath satisfies

$$
 \min_{0\leq\tau\leq D}F_a(\tau)<\varepsilon.
$$

This condition has a finite test per bath: cut `[0,D]` at coordinate zeros and,
within each original coordinate-sign interval, at the signed threshold zeros.
Test one midpoint per resulting gap. A passing midpoint exists exactly when a
faster protocol exists. Reversibility gives a shared real-exponential expansion,
which bounds the number of cuts by

$$
 1+(1+n^3)(1+n^2).
$$

The proof handles repeated eigenvalues, unexcited modes, identically zero
functions, tangent roots, and equality at the tolerance. For a finite accessible
bath set the overall test is finite. For an unrestricted infinite bath set the
existential quantifier over baths remains; no finite temperature-sampling theorem
is asserted. The finite-root characterization over real input data is not a claim
of an unconditional finite-bit decision algorithm for arbitrary real encodings.

Read [the complete derivation](analysis/solution.md) or
[the verified submission](submission/Solution.lean).

## Additional checks and example

For positive initial TV distance, the written proof shows that a positive hold
in the opposite-temperature bath leaves the switching state farther from the
target. It also gives no-speedup results for all two-state systems and for a
reset-type target generator in any dimension.

An exact rational certificate supplies a three-state cooling example. At tolerance
`0.005`, auxiliary duration `0.04`, and total time `1.6`, the direct distance lies
in `[0.006281165224293978, 0.006281165224293979]`, while the two-stage distance lies
in `[0.004344201929650304, 0.004344201929650305]`. The rigorous proof uses normalized
uniformization and rational tail bounds. The plotted hitting times, approximately
`1.74265` and `1.51208`, are numerical illustrations.

![Three-state example](results/cooling_example.png)

The numerical finite-test implementation also passed 26 physical cases and five
scalar root-engine cases. These checks supplement the proof; they do not replace
the official checker.

## Materials

- `submission/Solution.lean`: exactly the 59,533-byte file accepted by the checker.
- `check_output.txt`: unedited official verdict.
- `analysis/solution.md`: full mathematical argument, edge cases and source relationship.
- `formal/`: seven readable modules from which the single submission is assembled.
- `results/completion_audit.json`: exact statement/definition and checksum audit.
- `results/submission_manifest.json`: accepted bundle and source hashes.
- `scripts/certify_example.py` and `results/exact_certificate.json`: rigorous example.
- `scripts/finite_test.py` and `results/finite_test_checks.json`: numerical implementation checks.
- `results/cooling_example.pdf`: standalone scientific figure.
- `log.md`: attempts, failures, corrections and final verification.
- The [redacted Codex trajectory](trace/README.md) provides selected original
  session events, model records, and notes on redaction and translation.

Accepted submission SHA-256:
`64dac86c6ca74eba331abb27e4d8065fe58acdf6a9fb2fc02bf744562e059e58`.

## Paper files

The PDF and editable LaTeX source are in `paper/`, together with the bibliography
and figure. From that directory, run `python3 build_pc1363.py` with pdfLaTeX
and BibTeX installed. The source bundle also includes the supplementary proof
and computational materials.

## Reproduce

From this directory, the exact example needs only Python's standard library:

```sh
python scripts/certify_example.py
```

For the numerical implementation and figure:

```sh
python -m venv .venv
.venv/bin/pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/finite_test.py
OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/plot_example.py
```

Formal verification uses the official package's environment: Lean **4.35.0**,
Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679`, and Physlib commit
`4a0b4acf65e13854b5c99a167749d295f849c958`. Obtain the authorized PC-001363 task
package and follow its `environment/Dockerfile`. Place an authorized copy under `package/` when reproducing; that restricted
package is excluded from this repository.

```sh
python -I package/tests/verifier/check.py "$(pwd)/submission"
python scripts/audit_submission.py
```

For development, `scripts/check_formal_helpers.py` records the original local
helper build (its `/opt` toolchain/project locations must match your environment); `python scripts/assemble_submission.py` recreates the single submission.
The assembly uses `import Mathlib` and the official definition prefix verbatim.
The first comparator attempt rejected a definition elaborated under narrower
imports; the corrected bundle passed without changing the target or verifier.

## Sources actually opened

OpenRSI's participation instructions and PC-1363 record; the official PC-001363
task and Lean target; arXiv:2502.01758v3, especially Section 8.1.1; and the
openai/math README, manuscript catalogue and Lean README. No manuscript result
from openai/math is needed. Section 9 of the derivation compares the elapsed-time
criterion, finite cutoff, and strong Pontus–Mpemba class with this Gibbs setting.
[Nava and Egger, arXiv:2505.14622v2](https://arxiv.org/abs/2505.14622v2)
