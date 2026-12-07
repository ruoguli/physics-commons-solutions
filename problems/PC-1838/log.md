# PC-1838 work log

## Research archive

- Constructed overlapping real orbitals whose squared amplitudes sum to one
  at each interior interface and whose adjacent overlaps integrate to zero.
  Tensor products and a common phase make the kinetic ratio exactly one
  in the cell cores. The density variation is confined to the outer boundary.
- Derived the analytic lower bound for unit-cube Coulomb energy from radial
  moments and a convexity estimate. A separate Gaussian integral calculation
  gave $0.94115632219483$ by composite Simpson integration.
- The first corrected-bound argument used the first moment of $(R-1)_+$.
  The final argument truncates the gradient amplitude and uses the positive
  excess of $\sqrt R$. A limit with the free Fermi-sea covariance gives the
  Dirac constant via the ball decomposition. The same determinants rule out
  every smaller positive power in this moment condition.
- The first Lean check flagged syntax errors in the limit proof. After
  correction, Lean checked the scalar identities, strict inequalities, and
  the conditional contradiction. The contributor identified the research
  model as `gpt-6.2-sol` in OpenAI Codex. Other tools were Lean, Mathlib, and Python.

## Publication preparation, 2026-12-07

- Compared the two proofs with the archived registration. The current task
  statement could not be retrieved anonymously, so the claim is tied to the
  archived files. The APS article confirms the cited density-only value
  $1.5342$. [Source record](source_manifest.json)
- The archive's Lake command reached the local time limit. Lean 4.35.0 with
  the installed libraries at the recorded revisions then replayed the
  unmodified scalar file and reproduced the five output lines byte for byte.
  The standalone release project also passed with the same locked library
  revisions and the same output.
  [Lean replay](results/scalar_lean_replay.json)
- Independently checked the orbital Gram matrices, mass, density variation,
  and interface kinetic excess for two, four, and nine cells. Numerical
  cube energy agreed with the archived estimate across three panel counts.
  [Numerical check results](results/counterexample_checks.json)
