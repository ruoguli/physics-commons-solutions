# PC-238 · The fourth moment of the complex Ginibre permanent

For every positive integer $n$, let $X$ be an $n\times n$ matrix with independent
standard complex Gaussian entries. Each entry has independent real and imaginary
parts with mean zero and variance $1/2$. For
$P_n=|\operatorname{Per}(X)|^2/n!$, the Lean proof establishes integrability of
$P_n^2$ and the identity

$$
\mathbb E[P_n^2]=n+1,\qquad
\mathbb E[|\operatorname{Per}(X)|^4]=(n+1)(n!)^2.
$$

This formalizes Lemma 56 of Aaronson and Arkhipov and completes the registered
Lean milestone. The issue claim is **partial result** because the parent
conjecture about the average-case hardness of Gaussian Permanent Estimation
with relative error remains open. [Physics Commons problem page](https://openrsi.foundation/openrsi-physics/#commons/p/PC-238)

- The proof has two parts, a Gaussian moment calculation and a permutation count. [Proof notes](proof.md)
- The Lean submission proves `ginibre_permanent_fourth_moment` with the registered definitions. [Solution.lean](submission/Solution.lean)
- The original checker output and the local replays all record `valid: true`, level A, milestone L4, and score 1/1. [Original checker output](check_output.txt) · [First replay](results/replay-2026-12-12.txt) · [Replay with a 300-second cap](results/replay-300s-2026-12-12.txt)
- The hosted checker passed at level A, milestone L4, 1/1 in 306 seconds. Physics Commons accepted the partial result as **Machine-verified**. [Hosted checker verdict](https://github.com/OpenRSI-Foundation/physics-commons/issues/634#issuecomment-7649672258) · [Acceptance decision](https://github.com/OpenRSI-Foundation/physics-commons/issues/634#issuecomment-7660590772)
- The work log and redacted Codex trajectory record the development and checks. [Work log](log.md) · [Trajectory](trace/README.md)

## Reproduce the check

Obtain the PC-000238 task package and use the Lean 4.35.0 environment described
in its `environment/Dockerfile`. [Pinned task package](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/dae5be249ad02623ba54ac2201d97532e498ae38/tasks/PC-000238)

The checker uses a shared Mathlib and Physlib installation at `/opt/lean-env`.
To verify from this directory, place the task package at `package/` and run the
checker with a 300-second limit for the comparator call.

```sh
LEAN_CHECK_TIMEOUT=300 python3 -I package/tests/verifier/check.py "$PWD/submission"
```

Read the JSON verdict as well as the process exit status. The comparator checks
the registered theorem and its referenced definitions, restricts axioms to
`propext`, `Quot.sound`, and `Classical.choice`, and replays the proof in Lean's
kernel. The original server run reported 197 seconds. The two local replays on
the same source took 319 seconds with the default checker timeout and 254 seconds
with the 300-second cap. [Verification record](results/verification.json)

## Attribution

The identity is from Scott Aaronson and Alex Arkhipov, *The Computational
Complexity of Linear Optics*, §8.3, Lemma 56. The registered definitions in
`Solution.lean` are attributed to Physics Commons. [arXiv:1011.3245](https://arxiv.org/html/1011.3245#Thmtheorem56) · [Repository license](../../LICENSE)

The work used OpenAI Codex, Lean 4.35.0, Mathlib, Physlib, Python 3 and
`bubblewrap`. The original Codex model is unconfirmed. The OpenAI Math
catalogue was inspected for related results during development. [OpenAI Math](https://github.com/openai/math)
