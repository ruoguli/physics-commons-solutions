# PC-6117 work log

## 2026-12-05: intake

- Read the official join instructions and problem record. The broad problem requests structural hypotheses for uniform bounded-cycle connectivity on nonbipartite plane graphs. The scoped Lean milestone concerns four-edge flips on triangular-lattice parallelograms.
- Retrieved and opened all three cited arXiv HTML sources, the OpenAI math catalogue and Lean README, and the GitHub issue search (zero matching issues).
- Public Hugging Face tree metadata is accessible. The task.md download returned HTTP 401; no Hugging Face token is present in the environment. Package access remains to be resolved or recorded as unavailable.
- No Lean, Lake, elan, or gh executable on PATH. pdftotext and Python are available.
- No AGENTS.md found in the working directory or its ancestors. Work isolated in openrsi_6117.
- Web tool returned no visible content; primary sources were obtained directly with urllib.request.

## Exact enumeration and the finite-window proof

- Read Hartarsky–Lichev–Toninelli arXiv:2304.10930v2, especially Figure 1(c),
  Theorem 8 and Section 6. The k=6 theorem applies to all even rectangles;
  eventual k=4 is explicitly open. The model is [m]×[n] with diagonals (1,-1).
- `triangular_search.py --mode exhaustive` found component sizes [1,14] for
  3×4 and [3,3,50] for 4×4. Larger tested whole rectangles were connected.
  Frozen-state MILP scans found no frozen states in the tested larger boxes;
  these were exploratory and not used to infer connectivity.
- Developed a finite boundary peeling lemma: enumerate all matchings of a
  fixed window with any allowed subset of its last column deleted, and check
  reachability of a matching clearing the first two columns. This gives an
  induction on arbitrarily large lengths, provided the terminal bases connect.
- Passing windows: (width,length)=(3,6),(4,7),(5,6),(6,5). All boundary subsets
  of the parity required by the remaining vertex count are included.
- Tried shorter windows: width-4 lengths 5 and 6 fail for some boundary cases;
  width-5 lengths 4 and 5 fail; width-6 length 4 fails. These results explain
  the final window sizes and were not omitted from the exploratory data.
- `build_certificate.py` produced 60 peeling cases plus 6 base cases.
- `python -I scripts/verify_certificate.py` independently checked all 106,150
  matchings, exact catalogue cardinalities, parent four-cycles and decreasing
  ranks. Verdict: local_certificate_valid=true. This is not the official
  Lean checker, and does not prove the all-width target.
- `verify_exceptions.py`, using pair-of-dimer rewiring rather than cycle lists,
  independently reproduced the 3×4 and 4×4 component sizes.
- Explicit peeling distances are 7,13,17,18 for widths 3,4,5,6. Base distances
  are tabulated in manuscript.md and give linear diameter upper bounds.
- Constructed a maximal outerplanar family with degree ≤6, triangular faces,
  treewidth 2 and exactly two perfect matchings needing a 2q-cycle. The all-q
  counting proof is in manuscript.md; obstruction.py checked q=3,...,30.
- route_demo.py initially exceeded Python's recursion limit due to generator
  stack frames in its exact counting sampler. Replaced the inner generator
  with an ordinary loop. All four demonstrations then replayed successfully:
  3×100:155 flips; 4×101:199; 5×100:200; 6×101:305.

## Attempt to extend to arbitrary widths

- A corner 6×5 patch passed all feasible external boundary conditions on its
  opposite two sides (321,890 states). A second pair, allowing the previous
  pair to move and return, also passed when the left side is the true domain
  boundary.
- Permanently deleting previously fixed dimers failed for the middle 6×5 and
  6×6 windows. This is an obstruction to that local proof, not a counterexample
  to the problem's complete rectangles.
- Allowing one previous pair to move still failed on 6×5 and 6×6 middle windows.
- Wrote an equivalent C++ checker, cross-checked against the Python 6×5 case:
  both stopped at case 137 after 192,410 states, with the same witness and 12
  unreachable initial states.
- C++ overlap window 8×5, with two previously fixed pairs permitted to move,
  failed after 5,583 boundary cases and 58,585,906 states. Its witness is in
  results/overlap8x5_cpp.json. The slower redundant Python scan was explicitly
  terminated once the faster implementation produced this obstruction.
- A 7×6 overlap scan is running in a managed command session; consult its
  live handle/current output before treating it as complete or restarting.

## Official package access resolved

- Initial unauthenticated downloads returned HTTP 401. Contrary to the initial
  inference from absent environment variables, huggingface_hub.get_token()
  found an existing credential in the local cache. No credential was printed.
- Downloaded the complete PC-006117 package into package/ and read task.md,
  Challenge.lean, checker, tests README, and Dockerfile. There are no extra
  source restrictions or cutoff rules beyond honest attribution.
- The exact theorem is pc006117_eventual_four_flip_connectivity, asserting a
  cutoff on m*n for ALL m,n≥2 with even area. The existing strip theorem does
  not imply it. A standalone Solution.lean is required; native_decide, sorry,
  and extra axioms are rejected by the kernel/comparator verification.
- A shared Lean 4.35.0 environment and Mathlib/PhysLean already exist under
  /opt/lean-env, though they were not on the initial PATH. They should be reused
  without modifying the shared package checkouts.
- Manuscript, README, and issue draft have been corrected to reflect successful
  access. No public posts have been made; contributor data/consent are unset.

## Further local searches and formal groundwork

- The 7×6 overlap patch (two prior bottom dimers allowed to move and return)
  failed after 8,659 cases and 194,343,093 states. Its witness has six deleted
  boundary vertices and one bad initial state. This is only a failed lemma.
- Prepared blocks of depth 2 or 3 also failed in tested 6×5, 6×6, 7×5 and 8×5
  windows. Exact witnesses are preserved in results/block*_cpp.json.
- The one-sided strip window for width 7, length 6 PASSED all 64 parity cases
  and 6,675,200 states. This has not yet been promoted into the main independent
  certificate; the certified main theorem is still the width≤6 result.
- A larger prepared-block test (8×6, depth=2, two prior pairs) is live in
  command session 97756. Do not assume it has finished from this log: poll the
  handle or check the exact process and output file.
- Initial Lean compilation imported all Mathlib/Tactic and was slow. Narrow
  imports to Mathlib.Combinatorics.SimpleGraph.Matching and Data.Fin.Basic
  compiled successfully. The official definitions were preserved.
- Proved in Lean that the partner map of a perfect matching is an involution,
  has no fixed points, and uniquely determines the matching. A reverse
  construction from a graph-adjacent involution is under compilation.
- The official checker was actually invoked. Its genuine current verdict is
  invalid because submission/Solution.lean is missing. See
  official_check_output.txt; no accepted formal milestone is claimed.
- An arXiv API search for triangular lattice + perfect matchings returned
  the 2024 source and older unrelated results. This limited search is not a
  proof of novelty. OpenAI math family 113's formalization scope concerns
  counting/entropy and does not directly provide bounded local flip connectivity.

- Lean reverse construction and both directions of the partner-map equivalence
  compiled successfully (session 21712, exit code 0). Axiom audits list only
  propext, Classical.choice, and Quot.sound. Saved the actual source and audit
  output in formal/. This is useful infrastructure, not the target theorem.

## All-width breakthrough: two-row sweep

- Previous goal turn: progress (exact strip certificate and formal groundwork).
- Revalidated the original live 8×6 block scan session 97756. It was genuinely
  running, not restarted based on a stale log. Developed a faster exact forward
  search restricted to matchings containing the required prepared block.
- Cross-checked the forward variant on the known failing 6×5/depth-2 patch:
  both implementations reach the same first bad boundary case 114. The forward
  checker searches each initial state until a target or previously certified
  connected region is reached; every seen state is then safely cached as good.
- BREAKTHROUGH: the 8×6 patch with 4 prepared columns in bottom 2 rows and target
  6 prepared columns PASSED all 32,768 boundary cases, 115,289,919 starts.
  Full output: results/forward8x6d2_cpp.json (358.6 seconds).
- Start patch: 6×6, true left/bottom boundary, arbitrary top/right external
  dimers; no preparation, target bottom-left 4×2 horizontal block. PASSED
  1,024 boundary cases, 4,331,040 states.
- End patch: 6×6, true right/bottom boundary, arbitrary top/left external dimers;
  initial bottom-left 4×2 horizontal block, target full bottom 6×2. PASSED
  256 cases, 88,817 starts.
- Wrote the resulting all-width induction in analysis/general_sweep_proof.md:
  prepare four columns, extend by two with an 8×6 overlapping patch, finish
  with 6×6, remove two rows, and terminate in the already certified height-4/5
  strips. This gives all even-area rectangles except 3×4,4×3,4×4 and area cutoff
  17, conditional on finite lemma verification. No dependency on bounded width.
- The slow original exhaustive scan was terminated deliberately after the
  equivalent forward statement finished successfully. It was not abandoned
  because of a polling timeout.
- Independent C++ implementation uses partner arrays, reverse vertex ordering,
  and pair-of-dimer rewiring instead of cycle masks. Start and End PASS with
  identical counts. Middle is in live session 17316; poll before restarting.
- General sweep routes for 18 independently sampled full matchings on 6×6,
  8×8,8×13,10×8,14×8,8×20 all independently replayed every 4-flip successfully.
- Symbolic CUDD BDD verification of Middle passed in 11 complete move sweeps:
  2,790,056,417 valid partial matchings; 115,289,919 initial states; 20,748,302
  targets. The symbolic state count agrees with both explicit enumerations.
  Only ~30,346 nodes were needed at peak for the reached-set root (not total
  manager memory). It ran in 31.8 seconds and saved symbolic_middle.bdd.json.
- Symbolic Start passed in eight sweeps; its first dump attempt used a newer
  roots-dictionary API unsupported by installed dd 0.5.7. Corrected to a list
  and reran to save a usable artifact. This API failure did not affect the
  completed reachability calculation. The successful rerun and End are live.
- Formal FlipBasics.lean compiled. It proves that four distinct cycle edges
  equal to matching symmetric difference give Flip 4 under the exact official
  definition. Axioms only propext, Classical.choice, Quot.sound.
- Still NOT an accepted official Lean solution: finite computation and global
  induction need to be reflected/formalized without native_decide or new axioms.

## Independent all-width verification completed

- Independent partner-rewiring Middle checker PASSED all 32,768 cases with
  exactly 115,289,919 starts, 327,429,084 searched states, largest individual
  search 133,954 states; runtime 678.7s. All three lemmas now independently pass.
- Implemented standalone exact Python ROBDD replay importing neither dd/CUDD
  nor generator graph code. It independently rebuilds graph constraints, checks
  every supplied cycle is a simple four-cycle, replays every reachability update,
  matches all checkpoints, and checks initial implies reached.
- All three symbolic replays PASSED: Start=8 sweeps,65 moves/sweep,4,331,040 starts;
  Middle=11 sweeps,93 moves/sweep,115,289,919 starts; End=2 sweeps,65 moves/sweep,
  88,817 starts. Middle runtime192.1s with transient 7.95m ROBDD nodes.
- Exported self-contained custom signed-ordered-BDD certificates with all sweep
  checkpoints: Start253,833 bytes,Middle1,151,257 bytes,End102,496 bytes. The
  external dd dumper had a shared __shelve__ directory collision in concurrent
  runs; replaced it with our own deterministic exporter, fixing that problem.
- Wrote the full all-width computer-assisted proof in manuscript.md; saved
  supporting old strip proof as analysis/strip_proof.md. Updated README and
  unposted issue draft to describe the final all-width result and cutoff17.
- Synchronous symbolic BFS also finds every middle initial state within 24
  actual flips, but its 3.4MB certificate has not been independently replayed;
  the main result relies only on the verified 11-sweep certificate (bound1023).
- Added formal backward-reachability soundness lemma (axiom-free). Reversal of
  reachability paths is being adjusted for the actual Mathlib API before saving
  the combined formal file. No sorry-based lemma is being claimed as proved.
- No public posts. Official Solution.lean still absent; the goal remains active
  until the requested formal proof/checker obligations are handled.

## Related 2026 result found during priority check

Opened the full primary-source paper by Mehmet Emre, Daniel C. Jerison and
Ellen Veomett, "Connectivity of Districting Metagraphs", La Matematica 5:74,
published 2026-11-02, DOI10.1007/s44007-026-00252-7. It proves 4-flip/ReCom
connectivity for full/clipped triangular domains using finite-window exhaustive
checks and a two-column induction. Section5 explicitly leaves parallelograms
and hexagons open. Their calculation checked about140 billion tilings over17
 days on32 cores. This is closely related methodology and must be credited.
It was discovered after the present all-width rectangle proof and checks, but
we make no priority claim for the general method. Updated manuscript and draft.

## Formal global steps

- DimensionInduction.lean compiled: rectangle_bootstrap isolates small-side bases,
  symmetry, and two-row peeling and proves the area17 conclusion by strong
  induction. No unproved assumption is added as an axiom; the hypotheses are
  explicit theorem parameters awaiting the geometric/certificate proofs.
- Relabeling.lean compiled: maps perfect matchings through graph isomorphisms,
  maps official Flip/reachability paths, and proves the triangular coordinate
  swap preserves FlipConnected. Permitted axioms only.
- Reachability.lean compiled after adjusting the reverse-path induction to avoid
  generalizing its normalization hypothesis. Both generic lemmas are axiom-free.
- Patch restriction/replacement through partner functions is being compiled in
  session31764. Its finished proof will provide the matching part of patch lift.
- Completion audit: mathematical proof and independent computations cover the
  actual all-width conjecture; official Lean proof/comparator acceptance remains
  missing. Goal stays active. No publication approval has been requested yet
  because the full formal deliverable is not ready.

## Formal patch lifting

- Constructed restrictMatching on partner-closed vertex subsets and replaceMatching
  that substitutes an internal matching while retaining original outside partners.
- Proved the exact symmetric-difference identity under the inclusion map, then
  flip_replace and path_replace for the official Flip/ReflTransGen definitions.
  path_replace compiled with only propext, Classical.choice, Quot.sound.
- Proved the exact desired target conditionally on two explicit remaining lemmas:
  small-side connectivity and two-row peeling. The theorem is named
  eventual_four_flip_of_local_lemmas, NOT the official unconditional target name.
- Added internalVertices (patch vertices with their partners inside) to formalize
  deleting the endpoints of external matching edges. Compilation is being polled
  in session8390; no unfinished/sorry proof is saved as a successful artifact.
- All eighteen general-route examples remain independently replay-verified; all
  three symbolic certificates and all three independent enumerations agree.

- Session8390 finished exit0. Saved formal/PatchLift.lean and its permitted-axiom audit. No live searches remain at this checkpoint.

## Compact recipes and finite proof certificates

- Previous turn was progress: completed computer-assisted all-width proof and
  compiled patch-lifting/dimension lemmas. No live search was left at handoff.
- Exporting every intermediate BDD update costs16.9MB for Middle and would not
  fit the official2MB standalone source limit. Direct kernel benchmark of100k
  simple additions took57.5s. cbv alternative also produced large proof terms.
- Extracted universal partial-matching flip recipes from the verified reachability
  calculation: Start2678,Middle1187,End6. They require only listed initial dimers;
  replay leaves every untouched matching edge alone. Main file sizes: Start230KB,
  Middle134KB,End2.5KB. Maximum recipe lengths27,33,2 respectively.
- An independent standard-library checker validates every recipe as a path on
  its fixed support and independently checks coverage via RUP proof replay.
  All three pass. Coverage clause sets have3047,1711,381 clauses respectively.
- CaDiCaL emitted UNSAT LRAT certificates. Trimmed to dependency cores:
  Start1905 original clauses+807 RUP steps; Middle771+910; End26+24.
- EndCore.lean kernel checked via decide_cbv and Std LRAT soundness, permitted
  axioms only. EndTerms.lean compiled ordinary propositional proofs of every
  RUP step, also permitted axioms only. These establish CNF unsatisfiability,
  not yet its semantic matching bridge or the overall theorem.
- Full expanded propositional proofs exceed source limits for Start/Middle;
  developing a compact untrusted RUP proof producer invoked with standard
  run_tac. It emits ordinary proofs; no native_decide, axioms, custom commands
  or custom syntax elaborators are used. Source inputs together under520KB.
- MiddleCore.lean decide_cbv attempt is live in session48280. An untrimmed End
  computation was intentionally stopped after the trimmed End proof succeeded.

## Recipe proof architecture

- Compiled Switching.lean: switchMatching_flip proves a two-dimer rewiring is
  the official Flip4; preservation and new-edge lemmas also compiled.
- Compiled Recipes.lean: recipe_sound proves every certified finite switch list
  works inside any full matching containing its required edges.
- Compiled RecipeMaps.lean: recipes transport through injective graph homomorphisms.
- Compiled EndRules.lean: all six concrete end recipes satisfy the move checker
  and include the target dimers. Avoided deciding an unnecessary universal
  quantifier over all Sym2 values by checking finite-list inclusion directly.
- Compiled PatchCoordinates.lean: translation preserves adjacency and injectivity;
  all neighbors of a patch vertex stay inside unless it is on a permitted exit.
- Compiled CoverageBridge.lean: a refutation of correctly annotated saturation,
  exclusion, initial and recipe-negation clauses implies some recipe applies.
- End proof succeeds through kernel LRAT checking, explicit proposition proof,
  compact proof-producing tactic, and split-lemma variant. All allowed axioms.
- Large one-shot/array-encoded proof variants were slow, not accepted. Retired
  superseded ones explicitly; they are not reported as checker successes.
- Current coverage attempts: MiddleText session54902 and StartText session77922
  use untrusted textual traces and ordinary generated theorem proofs. Modular
  Middle session83117 limits each learned clause lemma to its actual premises.
  Check live status before treating any as finished or restarting.
- Formal PatternMatching bridge is compiling in session76652; only save once
  successful. No required task gate has been bypassed or weakened.

## Concrete end patch and larger proof checks

- MiddleModular.lean finished exit0 with a fully kernel-checked ordinary
  propositional refutation; permitted axioms only. This is a completed formal
  coverage result, not merely a solver report. Saved source and audit.
- EndCoverageBridge.lean finished exit0: decoded matching constraints plus
  initial preparation imply one of the six end recipes. Replaced expensive
  broad logical automation with specific list lemmas.
- EndFinitePatch.lean finished exit0: for any injective graph embedding,
  a perfect matching satisfying the explicit end constraints reaches the target
  via official Flip4. This assembles concrete coverage, all six concrete rules,
  and universal recipe soundness.
- EndGeometry.lean is compiling (session9367) to discharge those constraints for
  arbitrary full rectangles at the right boundary. Only save after success.
- Kernel proof producer now has an expression-based modular form: each RUP
  clause is a checked theorem over only its actual premises. All generated
  auxiliary declarations use Lean's allowed current-declaration prefix and
  ordinary addDecl theorem verification. End test passed with permitted axioms.
- Compact MiddleExprModular.lean is live in session7898. StartExprModular was
  stopped deliberately because its concurrent memory use reached~7GB; source
  retained for sequential testing. No acceptance inferred from its execution.
- Old large one-shot or full-context attempts were intentionally retired after
  identifying representation overhead. They are recorded as experiments, not
  proof successes. All successful finite/mathematical checks remain intact.

## Decomposing the remaining heavy local proof

- EndGeometry.lean completed successfully: endRectangleSweep proves the actual
  rectangle end step (m,n≥6), not merely an abstract constraint theorem.
  Includes arbitrary-dimension translation, boundary-neighbor reasoning,
  finite incidence/exclusivity checks, coverage and concrete recipe execution.
- Split Start into Seed (prepare first2 bottom columns) and Extend (2→4):
  independent exact recipe/RUP checks passed215 and370 rules; max12 and21 flips.
  Coverage cores shrink to240 clauses/99 RUP steps and364 clauses/349 steps.
- Seed coverage compiled with the compact expression-based modular producer;
  seedRefutation has permitted axioms only. Extend compilation is live in47572.
- SeedRules compilation is live in30557. Coverage-to-constraints bridge sources
  for Seed/Extend have been generated. Their graph-level instances are pending.
- Split Middle through a vertical dimer in column4: Midone requires B4 and
  achieves B4 plus that vertical dimer; Midtwo converts it to B6. Exact independent
  checks passed328 and716 recipes. Coverage cores267/282 and443/494 respectively.
  These are exploratory alternatives if the large Middle build remains too slow;
  already checked all-width mathematical argument is unchanged.
- Compact MiddleExprModular remains live in7898; a separately emitted larger
  MiddleModular proof already passed. Do not confuse source size/runtime tuning
  with a new mathematical proof obligation or with official comparator success.

## Latest verified formal milestones

- ExtendRefutation completed exit0; both Seed and Extend coverage statements
  have kernel-checked proofs with only permitted axioms.
- SeedRules.lean completed exit0: all215 concrete Seed recipes and endpoints
  checked in Lean. ExtendRules is live in84176.
- RecipeFrame.lean compiled: embedded recipe execution preserves the partner
  map at every vertex outside the patch. This supports the global sweep invariant.
- EndRectangleSweep is a completed concrete all-dimension local theorem.
  It is not by itself the full PC-6117 theorem.
- LocalFrameAssembly compilation is live in55641; collect before saving.
- The compact Middle proof experiment remains live7898. Existing larger
  MiddleModular.lean is already verified; source-size/runtime constraints
  motivate optimizing it rather than changing the mathematical statement.
- Formal hypotheses still remaining: concrete Seed/Extend/Middle geometry and
  iteration, strip-base formalization, final assembly and official comparator.

## Row deletion and sweep induction completed

- Decomposition.lean passed the general prepared-complement reduction.
- RowGeometry.lean passed twoRowPeeling for the exact triangularBox graph:
  bottomPrepared closes the upper-rows vertex subset under partners, all prepared
  matchings agree outside it, and upperRowsIso identifies the induced graph with
  triangularBox m (n-2).
- SweepInduction.lean passed row_peel_from_local_steps: Start4, Middle p→p+2,
  End(m−2)→m suffice to normalize both rows for every even m≥6. Axioms permitted.
- ExtendRulesKernel is live71181, a sequential direct-kernel alternative to the
  earlier cbv run stopped for resource use. Do not infer success from its source.
- SeedCoverageBridge live86606 connects checked Seed refutation to matching
  constraints; compact Middle proof live7898 continues to be observed.
- A *local methodology smoke test*, not PC6117's registered target, is running
  lake comparator on the checked End refutation in /tmp/pc6117-comparator-smoke,
  session98577. It tests export/replay compatibility of normal auxiliary theorem
  generation. Any pass must be clearly labeled as a smoke test, not problem solved.

- Comparator methodology smoke test session98577 completed exit0: standalone
  End-refutation producer built, exported and was accepted by Lean's default
  kernel. Saved source/config/result in formal/comparator_smoke. This verifies
  the proof-production mechanism only, NOT the registered PC6117 theorem.

## 2026-12-06: final assembly convergence

- Previous goal turn: progress; outstanding ExtendRulesKernel completed exit0
  and all370 rules were preserved. SeedCoverageFast passed and replaced the
  slow superseded SeedCoverageBridge run, which was deliberately terminated.
- Seed/Extend full finite statements and both corner geometry lemmas now pass.
  StartComposition.lean proves startRectanglePrepared exactly as needed by sweep.
- PreparedCoordinates/PreparedBridge passed translated block membership,
  preparation-to-initial-edge transfer, and prefix preservation outside a patch.
- Midone and Midtwo coverage, concrete rules, finite families, and rectangle
  geometry all passed. MiddleComposition is now in the final assembly queue.
- EndComposition passed endRectanglePrepared, including correct prefix and frame.
- WidthTwo.lean passed the unbounded width2 theorem; widths3/4 strip-local
  geometry and their finite certificates also pass. Width5 full finite patch
  passed through the compact untrusted recipe proof producer.
- Base certificates optimized legitimately: T(6,3) clears one row then uses
  width2; T(5,4) clears two rows then uses width2; T(4,6) clears one row then uses
  the transpose of T(5,4). Independent standard-library recipe/RUP checks passed
  all three. Their Lean finite certificates passed; first two geometry proofs
  passed. Base46peelGeometry and remaining final assembly are in live93829.
- This removes redundant full-matching enumeration in the base proof, preserving
  the exact all-width statement and sharp cutoff17.
- Added RecipeProducer and CoverageProducer as untrusted proof producers:
  they generate ordinary Lean theorem terms and invoke kernel checking. Small
  examples passed. No native_decide, added axiom, custom command elaborator,
  or kernel bypass. This compresses the final staged standalone source to
  1,479,509 bytes, below the2MB official limit, including all needed data.
- Staged /tmp/pc6117-packed/Solution.lean is NOT yet compiled. It remains a
  candidate, not the official submission. Root definitions and target theorem
  match the downloaded Challenge.lean. Source is free of sorry and checker-
  forbidden constructs. Those static checks do not establish the theorem.
- Final assembly live session93829 builds optimized bases, width5 geometry,
  all small widths, middle composition, and FullTheorem in dependency order.

## 2026-12-06: standalone proof and verifier runs

- The modular `FullTheorem` build exited 0. The target depends on
  `propext`, `Classical.choice`, and `Quot.sound`.
- The first standalone compile failed on inequalities written without spaces
  beside a variable such as `m`. The umbrella Mathlib import defines a matroid
  relation with the same spelling. Replaced it with the narrow imports of the
  compiled modules, leaving all challenge definitions and the theorem type intact.
- Ran the registered `python3 -I package/tests/verifier/check.py "$PWD/submission"`
  against the corrected imports. The 1,479,706-byte candidate reached the
  checker's 1,800-second timeout during solution compilation.
- Reduced the kernel proof size by sharing the projections of the input clauses
  and passing only the used premises to each new clause proof. The width-five
  refutation compiled in 31.22 seconds with 15.34 user CPU seconds. Its
  `.olean` shrank from 37,155,760 to 9,877,408 bytes.
- Combined switch legality and the final target check in a Boolean function
  with a Lean soundness theorem. The width-five finite patch compiled in
  347.47 seconds with parsed recipe tactics and in 193.79 seconds with direct
  proof terms. Both used only the three permitted axioms.
- Installed the candidate containing both changes as `submission/Solution.lean`.
  Started the registered checker with its supported `LEAN_CHECK_TIMEOUT=4800`.
- Moved the strip certificate to `results/` and reran the strip and exception
  checks and route demonstration. Verified 106,150 strip matchings, component
  sizes `1,14` and `3,3,50`, and 18 example routes. Added an explicit
  three-matching component to witness the sharp cutoff and a parity proof
  for the bridge criterion in the manuscript.
- A fresh search found Titov's public width-ten result and mobility results
  in Physics Commons issue #253. Read the issue and its intake comment.
  Also read Theorem C2 and Remark 3.4 of Xu's December 2026 preprint
  on the larger move set. The rectangle proof uses our own finite patches.
  https://github.com/OpenRSI-Foundation/physics-commons/issues/253
  https://arxiv.org/html/2612.02204

### Smaller proof reconstruction

- Verified all 16 requested outer and split-patch recipe sets with
  `scripts/verify_recipes.py`. The independent sweep reports agree on the
  total of 119,709,776 initial matchings.
- Replaced repeated tactic parsing with indexed SAT clauses and checked
  list lookups. The width-five coverage theorem compiled in 73.54 seconds
  with 36.91 user CPU seconds. The source for that module fell from
  87,499 to 17,316 bytes.
- Used ordered pairs of integer vertex codes for repeated edge comparisons.
  Proved injectivity and agreement with the original recipe transitions in Lean.
  The width-five finite patch compiled in 182.39 seconds with 116.25 user CPU
  seconds, down from 182.08 user CPU seconds before the edge-key change.
- `scripts/pack_indexed_coverage.py` regenerated all 13 indexed coverage
  fragments from their original recipe clauses and coverage-core maps,
  verifying that the clause lists agreed with the previous candidate.
  The resulting 1,146,861-byte standalone proof is in a separate build.
- The fresh invocation of the registered checker finished exporting the
  unmodified challenge and proceeded to build the 1,484,037-byte candidate.
  The challenge export was preserved for diagnostic replay with the same
  comparator configuration. Its challenge source matched the registered file
  byte for byte. The export took about 38 minutes on the local machine by
  itself. The task's outer runner has a 1,200-second limit, so its timing
  is a separate test from acceptance by the comparator.
- Generalized the bridge criterion to pieces induced by components of the
  allowed-edge graph and proved the corresponding Cartesian product.
- The registered invocation finished with a timeout at 4,801 seconds during
  solution compilation. The exact verdict is in `official_check_output.txt`.
  Continued the 1,146,861-byte build independently.
- The compact standalone build exited zero in 1,932.71 seconds. Lean
  reported only `propext`, `Classical.choice` and `Quot.sound` for the
  target theorem. Copied the exact source to `submission/Solution.lean`.
  Its SHA-256 is
  `ecd4b7355043d2ddb48bcd37ba6eb4c722ce4c00d8cf04d992db51a29a8e4c3e`.
- Exported this compiled proof and used the unchanged challenge export and
  matching comparator configuration for diagnostic replay. The comparator
  moved past statement and axiom checks into Lean kernel replay. Started the
  registered checker on the same source with `LEAN_CHECK_TIMEOUT=10800`.
- The independent comparator invocation exited zero and printed
  `Lean default kernel accepts the solution` and `Your solution is okay!`.
  The reference was the completed export of the registered challenge and the
  solution export came from the standalone build above. Saved the transcript
  in `results/lean_comparator_replay.txt`.
- The experimental bitset step proof was checked by Lean. The width-five
  recipe benchmark took 102.64 user CPU seconds versus 116.25 for the integer
  edge keys in the accepted proof.
- Ran the unmodified registered checker on the compact standalone submission
  with `LEAN_CHECK_TIMEOUT=10800 python3 -I package/tests/verifier/check.py "$PWD/submission"`.
  The fresh exports matched the independently accepted exports byte for byte.
  The registered checker returned `valid: true`, level A, milestone L4 and
  score 1 after 3,085 seconds. The exact output is in `check_output.txt`.
  The separate 1,200-second wrapper would time out at the measured runtime.
- Replayed the review copy's independent scripts from the listed publication
  files. All three symbolic checks, the outer recipe checks, the strip and
  exception checks, the 18 route examples and the obstruction examples passed.
