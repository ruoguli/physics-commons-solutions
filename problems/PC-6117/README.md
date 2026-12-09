# PC-6117: four-cycle connectivity of triangular parallelograms

[PDF](paper/PC-6117_four_cycle_connectivity.pdf) · [LaTeX](paper/PC-6117_four_cycle_connectivity.tex) · [Markdown](manuscript.md) · [Source bundle](paper/PC-6117_source_bundle.zip) · [Further exploration — not started](extensions.md)

Contact Ruogu Li at DEEPCURVE. [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

**Computer-assisted mathematical result:** for all m,n≥2 with mn even,
four-edge flips connect all perfect matchings of the triangular-lattice
parallelogram T(m,n), except for **3×4, 4×3, and 4×4**.

Thus **k=4** is optimal and the sharp integer area cutoff is **17**.
A two-row sweep reduces the arbitrary-dimension statement to three finite
boundary lemmas and independently certified strip bases. The manuscript
also gives a bound for plane graphs whose allowed-edge components induce
such boxes or bounded-size pieces.

The local run of the registered checker accepted the standalone Lean 4.35.0 proof with
**level A, milestone L4, score 1**. It compared the theorem and its definitions
against the registered challenge and replayed the proof in the Lean kernel.
[Checker output](check_output.txt)

The first hosted checker attempt timed out after 900 seconds. On its second
run, the hosted checker accepted the registered theorem in 700 seconds
(valid=true, level A, milestone L4, score 1). PC-6117 was accepted as
**Machine-verified**; evaluation by a field expert is pending. [Issue #262](https://github.com/OpenRSI-Foundation/physics-commons/issues/262) ·
[first attempt](https://github.com/OpenRSI-Foundation/physics-commons/issues/262#issuecomment-7454457121) ·
[successful rerun](https://github.com/OpenRSI-Foundation/physics-commons/issues/262#issuecomment-7523622404) ·
[acceptance decision](https://github.com/OpenRSI-Foundation/physics-commons/issues/262#issuecomment-7529319288)

The accepted `submission/Solution.lean` has SHA-256
`ecd4b7355043d2ddb48bcd37ba6eb4c722ce4c00d8cf04d992db51a29a8e4c3e`.
The [independent comparator replay](results/lean_comparator_replay.txt) records
the same source hash.

The three sweep lemmas were checked by two independently implemented exact
programs on all boundary conditions and all initial matchings:

| Patch | Boundary cases | Initial matchings |
|---|---:|---:|
| Start, 6×6 | 1,024 | 4,331,040 |
| Middle, 8×6 | 32,768 | 115,289,919 |
| End, 6×6 | 256 | 88,817 |

A separate symbolic method compresses these statements into Boolean decision
diagrams. A standard-library-only verifier independently replays the symbolic
calculations. The BDD certificates total about 1.5 MB. A newer explicit-rule certificate
reduces this to 2,678/1,187/6 rules with paths of at most 27/33/2 flips; its
coverage is independently checked through short RUP traces. Detailed output and status
are in `results/*certificate.verified.json`.

- [Manuscript](manuscript.md) for the finite lemmas, induction and obstructions.
- [Strip proof](analysis/strip_proof.md) and [strip certificate](results/strip_certificate.json) for the narrow boxes.
- [Standalone Lean proof](submission/Solution.lean) of the registered statement.
- [Work log](log.md).

Obtain the authorized PC-006117 task package separately. Run the registered
checker from this directory with that package available as `package/` and the
Lean 4.35.0 environment described in its Dockerfile.

```sh
LEAN_CHECK_TIMEOUT=10800 python3 -I package/tests/verifier/check.py "$PWD/submission"
```

The accepted local run took 3,085 seconds. The command above sets the
registered checker's local timeout. The package's separate 1,200-second
wrapper would time out at the measured runtime.
[PC-006117 task package](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/main/tasks/PC-006117)

Reproduce the independent certificate checks with Python's standard library.

```sh
python3 -I scripts/verify_symbolic_sweep.py results/symbolic_start.certificate.json
python3 -I scripts/verify_symbolic_sweep.py results/symbolic_middle.certificate.json
python3 -I scripts/verify_symbolic_sweep.py results/symbolic_end.certificate.json
python3 -I scripts/verify_recipes.py start middle end
python3 -I scripts/verify_certificate.py
python3 -I scripts/verify_exceptions.py
python3 scripts/general_route_demo.py
```

The independent middle symbolic replay took about 192 seconds on the working
machine and used several GB of memory. The exhaustive C++ alternative took
about 679 seconds:

```sh
g++ -O3 -std=c++17 scripts/independent_block_check.cpp -o /tmp/pc6117-independent
/tmp/pc6117-independent start results/independent_start.json
/tmp/pc6117-independent middle results/independent_middle.json
/tmp/pc6117-independent end results/independent_end.json
```

To regenerate symbolic certificates, install `dd==0.5.7` in a virtual environment
and run `scripts/symbolic_sweep.py MODE results/symbolic_MODE.json` for each mode.
Certificate verification itself does not depend on `dd` or CUDD.

The manuscript lists the research sources and the Physics Commons materials.
The work used OpenAI Codex, Lean, Python, C++17, CUDD via `dd`, and CaDiCaL.
Copyright and source attribution are recorded in [LICENSE_NOTE.md](LICENSE_NOTE.md).

## Paper files

The formal English manuscript and editable LaTeX source are in `paper/`.
From that directory, run `python3 build_pc6117.py` with pdfLaTeX and BibTeX
installed. The source bundle also includes the bibliography, figure generator,
and public supplementary materials. Broader follow-up research is recorded
as not started in [Further exploration](extensions.md).
