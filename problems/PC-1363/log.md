# PC-1363 work log

## 2026-12-05

- Read the participation instructions and authoritative founding-list statement.
- No existing PC-1363 work directory was present; created this directory.
- Retrieved source and checker metadata; public posting is not authorized.
- Initial route: compare the two-stage endpoint at the direct hitting time, then use real-exponential-polynomial zero bounds to make the optimization finite.

- Web tool calls returned no source text or citation handles. Retrieved primary sources by HTTPS with Python urllib and saved local copies.
- GitHub issue search returned zero matching submissions. Read review arXiv:2502.01758v3, particularly section 8.1.1 and reference 65 (Gal and Raz, PRL 124, 060602). The review distinguishes asymptotic mode cancellation from an elapsed-time speedup at a specified tolerance.
- Explored openai/math README, catalogue and Lean README. No directly applicable exponential-polynomial/thermal-control tool identified; the proof below is self-contained and does not rely on its unverified manuscripts.
- Hugging Face exposes the PC-001363 package tree, but all attempted file downloads returned HTTP 401. No authenticated HF credential is configured. Official task rules, Challenge.lean and checker are unread; formal compliance and checker success cannot yet be claimed.
- Derived the fixed-deadline equivalence, spectral expansion with at most n(n-1) real exponents, finite critical-point test, and a polynomial upper bound on candidate count.
- Proved the opposite-temperature preparation cannot decrease target TV distance using reversibility and the Gibbs likelihood-ratio order. Derived no-speedup results for all two-state systems and reset-type target generators in any dimension.
- Exploratory command: OPENBLAS_NUM_THREADS=1 python scripts/search_examples.py. A seeded search found a three-state cooling speedup (saved in results/exploratory_examples.json); the search is not an exhaustive or certified test.
- Exact command: python scripts/certify_example.py. Rational uniformization bounds prove TV_direct(8/5) > 0.006 and TV_two_step(8/5) < 0.0045 with tolerance 0.005 and auxiliary duration 1/25. Tail errors are below 10^-30. Output is in results/exact_certificate.json.

- Access update: scripts/fetch_package.py found configured HF authentication and downloaded all 19 official files successfully. No credential was printed or copied. The earlier unauthenticated HTTP 401 is no longer a blocker.
- Read task.md, Challenge.lean, verifier/check.py, Dockerfile and tests/README.md. The actual formal target uses coordinate roots, signed-threshold roots, and midpoint tests with bound 1+(1+n^3)(1+n^2). Added an exact written proof of that formulation as Section 4.6; the earlier stationary-point criterion remains a valid alternative.
- The official environment pins Lean 4.35.0, Physlib 4a0b4acf65e13854b5c99a167749d295f849c958, and Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. No extra source restrictions were found in task.md. Formal proof work remains.
- Exact example prerequisite checks now also verify Gibbs weights, column sums, detailed balance, strict positive rates and stationarity with rational arithmetic.
- Numerical finite-test checks passed 26 physical cases and 5 scalar root-engine cases (including a tangent/double root); independent scipy.expm reconstruction error was below 3.1e-15. Extending these checks to the exact official midpoint construction.
- Plotting initially lacked matplotlib and the first temporary Python environment lacked scipy. Installed plotting dependencies in /tmp/pc1363-venv. The resulting plot gives direct time approximately 1.74265063427 and the certified schedule time approximately 1.51208005444; plotted values are illustrative, separately supported by the exact certificate.
- Docker environment build failed at the Ubuntu base-image pull with a Docker Hub TLS handshake timeout. Switched to acquiring the same pinned Lean release and source dependencies locally; no verification settings are being weakened.

- The exact official midpoint implementation passed all 26 cases and agreed with the stationary-point implementation; the root-engine checks also passed. The accelerating example uses 4 threshold cuts and 3 midpoint tests.
- Created README, source manifest, local issue draft (consent unchecked), and an explicitly non-passing checker status file. Nothing was published.
- Resumed the interrupted Lean archive; its SHA-256 now matches the official Dockerfile. The standard /opt/lean-env installation was simultaneously being provisioned by another existing workspace task, so its files were preserved; our verified extracted copy was used to fetch caches.
- All 9031 pinned Mathlib cache artifacts downloaded and decompressed successfully. Formal work is in formal/Foundation.lean, with a project under /opt/pc1363-lean and compilation output in results/foundation_compile.log. No final target theorem or official verdict yet.
- Wrote formal proof drafts for Gibbs normalization, finite-set bounds, Rolle-based global exponential-sum zero counts, sign constancy, and consecutive gaps. These drafts must compile before being claimed as formal results.

- Narrowed the helper imports and required tactics to reduce peak memory on the shared machine. Corrected two actual Lean errors (the derivative sum's definitional function equality and an opaque local function in the arithmetic bound).
- Foundation.lean compiled with exit code 0. The global zero theorem allows repeated exponents and zero coefficients; coordinateCuts_bound proves the finite first-cut bound. The sign and consecutive-gap lemmas also compile.
- Lean reports only propext, Classical.choice and Quot.sound for expPoly_zero_bound, coordinateCuts_bound, signedThreshold_eq_on_gap and exists_consecutive_around. No sorry or additional axiom is used in these results. Created a compiled Foundation.olean for continued local development.
- Began Cuts.lean with the abstract finite-gap midpoint criterion, coordinate cut membership and root exclusion, and threshold cut interval bounds. This is supporting formal work; the registered target is not yet present/proved.

- Foundation source checking had passed, but the first attempt to emit its .olean failed because the symlinked source resolved outside the project root. Added the correct --root flag; the helper .olean was then produced with exit code 0. This environment/path issue did not invalidate the earlier source proof.
- Cuts.lean's initial errors were local unfolding of function negation and the signed-threshold alias. Corrected these. Cuts.lean now compiles with exit code 0 and emits its .olean. The actual threshold-midpoint equivalence, conditional only on continuity and finite cuts, has axiom set [propext, Classical.choice, Quot.sound].
- Completion audit: written full-scope candidate and exact/numerical checks exist, but final threshold-set bound, spectral-to-Markov connection, semigroup/hitting-time formalization, full Solution.lean and official verdict remain. Goal remains active. CONTINUE.md records exact current state and next work. No public posting/consent.

## Continued formal proof work, 2026-12-05

- Revalidated source hashes and existing compiled Foundation/Cuts lemmas. Previous turn classified as progress.
- Added CutBounds.lean: finite consecutive-pair count by injection into cuts minus the right endpoint; threshold union bound; affine exponential root bound; exact official cut bound. Compiled successfully with only permitted axioms.
- Added Spectral.lean: detailed balance conjugates the generator to a real Hermitian matrix; unitary spectral theorem gives a real diagonalization; the whole two-stage deadline curve has n² shared exponential terms plus a constant. Combined this with the cut theorem and midpoint equivalence into reversible_finite_midpoint_test. All compile with permitted axioms.
- Added Markov.lean: matrix exponential series, shift to a nonnegative matrix, positive powers along irreducible paths, strictly positive transition kernels, semigroup identity, continuity, preservation of row sums and total mass, and stationarity. Scoped matrix norms required an explicitly continuous finite-dimensional evaluation map for the series proof.
- Added Contraction.lean: uniform contraction coefficient from a positive stochastic matrix; strict target-TV contraction; geometric decay at integer times; existence of a positive least direct entry time.
- Added Timing.lean: continuity gives an earlier point when the deadline distance is strictly inside tolerance; contraction proves the converse for protocols with shorter total time. Assembled speedup_iff_threshold_midpoint with the exact official hypotheses and conclusion. Lean reports only [propext, Classical.choice, Quot.sound].
- Bundled the seven modules into submission/Solution.lean (60,390 bytes; SHA-256 in results/submission_manifest.json). No imports of Challenge or custom helper modules remain in the bundle.
- Started the unchanged official verifier: python -I package/tests/verifier/check.py <submission>. Session 13274 is live; comparator is building/exporting inside actual bubblewrap. No official passing claim until its output is available.

- First official comparator run returned valid=false after 366 seconds: Const does not match between challenge and target 'PC001363.Consecutive'. The theorem and all helper modules compiled, but targeted imports elaborated a task definition differently than the challenge's full Mathlib import. Saved the actual verdict as results/check_attempt_1.txt. This is a real rejection, not a passing theorem result.
- Corrective action: bundle with import Mathlib and assert that the entire official definition prefix is verbatim identical to Challenge.lean. The mathematical target, checker and permitted axioms remain unchanged. Rerun the official comparator on the corrected bundle.

- An assembly assertion caught a blank-line difference in the copied prefix before the corrected bundle was written. Stopped the accidentally started stale comparison process, copied the official prefix verbatim, and restarted only after assembly succeeded. Current bundle SHA-256: 64dac86c6ca74eba331abb27e4d8065fe58acdf6a9fb2fc02bf744562e059e58.
- Static audit confirms exact definition prefix and target signature, matching source/bundle hashes, and no sorry/axiom/admit/native_decide/unsafe/Challenge import. This audit deliberately remains incomplete until a real passing comparator verdict is present.
- Rechecked public PC-1363 record and repository issues: status still open and the issue query returned zero matches. These checks are not a comprehensive novelty review. The web tool again returned no search output; primary-site/API copies are saved.

- SUCCESS: corrected single-file submission passed the unchanged official comparator, including sandboxed leanchecker replay. Verdict: {"valid": true, "level": "A", "milestone": "L4", "score": 1, "message": "accepted 1/1: ['speedup_iff_threshold_midpoint']; time all:526s"}.
- Final accepted submission SHA-256: 64dac86c6ca74eba331abb27e4d8065fe58acdf6a9fb2fc02bf744562e059e58. Exact example certificate rerun successfully. Static audit confirms official definition prefix, target signature, unmodified checker/challenge, source hashes and absence of unproved/bypass constructs.
- The official target, full written explanation, tolerance edge cases, reproducible exact example, code, logs and review materials are complete locally. Public posting, contributor identities/consent, and later Physics Commons expert/novelty review remain separate and have not been represented as complete.

## 2026-12-06

- The solution was filed as Physics Commons issue #237 on December 5. The hosted checker accepted `speedup_iff_threshold_midpoint` at L4 with score 1 on December 6. [Issue and checker verdict](https://github.com/OpenRSI-Foundation/physics-commons/issues/237#issuecomment-7454450345)
- Revised the written proof in response to the requested changes. Section 9 compares Nava and Egger's elapsed-time definition, cutoff, and strong Pontus–Mpemba class with the finite midpoint test. Section 6 now proves the strict switching-distance inequality and positive initial right derivative. Section 7 labels the three truncation orders individually. [Revision request](https://github.com/OpenRSI-Foundation/physics-commons/issues/237#issuecomment-7455728866) · [Nava and Egger](https://arxiv.org/abs/2505.14622v2)
- Reran the rational certificate. The direct, auxiliary, and final orders were 1021, 84, and 998, and the TV intervals matched the original certificate. The certified Lean file matched the filed proof byte for byte.

## 2026-12-07

- Added a redacted partial export from the original Codex proof and review-revision sessions in `trace/`. The export contains 23 tool call-return pairs, four progress-message excerpts, and two model records, with their original UTC timestamps.
- Recorded `gpt-6-astra` for the original proof development and `gpt-6.2-sol` for the review revisions. One progress-message excerpt was translated from Chinese into English and explicitly marked in the export and its README.
- Checked the event counts, call-return pairing, JSONL digest, and public-materials manifest. The accepted Lean file has SHA-256 `64dac86c6ca74eba331abb27e4d8065fe58acdf6a9fb2fc02bf744562e059e58`.
