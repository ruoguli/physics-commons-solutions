# PC-3070 work log

## 2026-12-05 — problem acquisition and initial argument

Read the full OpenRSI participation guide and the official PC-003070 JSON record. The statement explicitly allows an obstruction for a specified physically motivated cost class. The advertised Lean milestone concerns joint time distributions of one-way fluxes on the unit-edge three-vertex path.

Direct HTTPS downloads work; the web search/browser tool returned no usable source text or citation identifiers. Downloaded arXiv:2206.02684v4 HTML, the openai/math README and CONTENTS, official problem JSON, and the public Hugging Face package tree. GitHub issue search for 3070 in physics-commons returned zero results. No public posts have been made.

Initial derivation: if a flux protocol with increment delta is repeated N times, each compressed to tau/N while its flux amplitudes are held fixed, its joint time distribution is exactly preserved. Its new state path at a different initial probability r is r + k*delta/N + (rho(s)-p)/N. For N sufficiently large this stays positive near the segment r to r+delta. Thus all attainable flux laws, and all optimized costs depending only on them, agree for positive endpoint pairs sharing delta. This is an exact equality of attainable costs, not an argument about just two trajectories or a continuity-dependent limit.

Candidate explicit contradiction: A=(1/2,1/4,1/4) to (1/4,1/4,1/2), B=(1/2,1/8,3/8) to (1/4,1/8,5/8). Both increments are (-1/4,0,1/4), but static W2 squared is respectively 1/2 and 3/4. Need check with exact primal/dual certificates, verify locally detailed-balanced realization, read official formal interface, and audit literature and assumptions.

## Exact proof and computational audit

Wrote `manuscript.md` with explicit positive integrable controls, arbitrary duration, single-bath detailed-balance realization, exact equality of flux-law sets, and two primal/dual static transport certificates. Strengthened the positivity estimate to the uniform bound eta_i >= min(r_i,s_i)-1/N, requiring no regularity of the cost. Added a constructive nonemptiness argument and explained the restrictions on control landscapes, kinetic prefactors, heat, populations, and time ordering.

Ran `python scripts/verify.py > check_output.txt` from the research directory: 602 exact rational transport certificates passed and agreed with 602 independent SciPy/HiGHS LPs (maximum error 8.881784197001252e-16). All 280 finite-protocol repetition audits passed. Of 200 same-increment examples, 88 direct path translations violated positivity; N=5 or 9 repetitions repaired all of them while exactly preserving the joint flux law. These are reproducibility checks, not a machine proof of the universal theorem.

The official package tree is public, but all content requests returned HTTP 401. No Hugging Face token is present in the standard local environment/cache. Public metadata marks the dataset as automatically gated. No access-control workaround was attempted. The official Lean statement, task restrictions, and checker remain unread and unrun.

Explored the openai/math README, CONTENTS, and Lean README. Transport families 360, 373, and 374 concern different questions; no theorem from them is used. A guessed manuscript README URL returned 404 and was discarded. The source paper's actual abstract metadata confirms PRX 13, 011013 (2023) and arXiv v4 dated 5 February 2023; an HTML rendering date is not a new scientific revision.

Prepared a local issue draft with accurate scope, a NOT RUN official-checker status, pending materials and contributor details, and unticked credit-consent boxes. No external messages or public posts were sent.

## Illustration and thermodynamics

Added `scripts/illustrate.py` to reproduce a two-stage flux protocol. Directly shifting its starting probabilities makes the middle population -3/40; nine repeated copies instead yield minimum 37/360. The first attempt failed because matplotlib was unavailable in the base Python. Created a separate local virtual environment and installed matplotlib to run the figure and entropy-balance check; outputs and any subsequent results are recorded below.

The illustration and thermodynamic audit then passed in the separate virtual environment. Original and repeated protocols both give total entropy production 0.804484808821831, activity 0.9, and mobility approximately 0.3859293955941824. The B endpoint system entropy change is -0.07405870160081263 and its medium entropy change is 0.8785435104226438; their sum equals the total entropy production. Generated and visually inspected `results/protocol_repetition.png`; the export PDF is also present. Numerical thermodynamic integrals are supporting checks, while positivity and flux-law identity for the example were checked rationally.

Added a note showing the argument also permits edges simultaneously switched off in both directions; no one-direction-only infinite-affinity assumption is required. Wrote `audit.md` covering the required mathematical claims and the outstanding official validation. The Windows user's standard Hugging Face cache locations also contain no token. No secrets were printed.

Final local status: written obstruction and independent reproduction materials complete; official package rules, formal interface, and Lean verifier remain unavailable. Public publication and credit consent are unapproved. Created a local draft archive from an explicit allowlist, excluding downloaded source caches and personal data. The active goal remains open pending the required formal-package access.

## Continuation — official package obtained

The previous turn was progress (written proof, exact certificates, and reproducibility artifacts). Rechecked current state: an authorized Hugging Face credential is now available locally. Retrieved the official task, Lean definitions, manifest, Dockerfile, and checker without exposing the credential. This resolves the access blocker.

The official theorem is `no_flux_law_representation`, with bounded globally Borel measurable protocols, simultaneous two-way positivity or two-way zero on each edge, strictly positive integrated state paths, and unnormalized pushforward time measure. It matches the stated obstruction; normalization by the fixed positive duration does not change the cost class. No cutoff or extra source restrictions are imposed by task.md.

Started formalization in `lean_work/Solution.lean`, retaining the registered definitions exactly. The final proof must be one file and must not import Challenge, use sorry, native_decide, extra axioms, or custom elaborators. The official comparator checks definitional equivalence, permitted axioms, and a kernel replay.

The exact Docker build failed when Docker Hub timed out fetching the pinned Ubuntu image. Began installing the same checksum-pinned Lean/elan versions directly, using the already present exact Physlib checkout and Mathlib revision from the task. The prepared Lean work currently contains the exact static certificates; it is not yet a compiled full submission.

A sharper proof emerged during formalization: only a two-copy transfer A→B is needed. The first-half state is (1/4,0,1/4)+rho(2t)/2; the second-half state is (1/8,0,3/8)+rho(2t-tau)/2. Both are strictly positive for every original admissible protocol. This yields V(B) <= V(A), which already contradicts the exact 3/4 versus 1/2 values. Added this proof to the manuscript. The stronger general theorem is retained, while the formal proof uses the shorter sufficient argument.

Opened the newly cited Sawchuk–Sivak arXiv:2601.01273v3 paper and read its Eq. (16): equilibrium-path-restricted rate-dependent discrete transport in linear response. It is a different object from static shortest-path-squared Kantorovich transport and does not conflict with this obstruction.

The first large Lean archive download was truncated at 120862105 bytes and failed its checksum. Completed only the missing byte ranges with validated HTTP Content-Range responses; the resulting 594481375-byte archive matches the exact pinned SHA-256 7289597a44543246c9227b8cae501767e095ce17f6d448b95fc4a8dc97268f6d. Extracted the official Lean 4.35.0 toolchain. Detected another active task populating the exact shared Mathlib cache; stopped this task's duplicate cache invocation and reused the already live shared build.

## Lean compilation succeeded

The full registered theorem compiled with Lean 4.35.0 (commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc), against the pinned Mathlib revision. Development compile 1 exposed ordinary API/coercion issues; compile 2 left only two absolute-value bounds and a finite-ENNReal side condition; compile 3 exited 0 with only unused-variable/simp warnings. All intermediate diagnostics are archived in results/. No sorry, axioms, native_decide, unsafe code, or custom elaborators occur in Solution.lean.

Copied the compiled proof to submission/Solution.lean. Started the original, unmodified verifier from a fresh copy at /tmp/pc3070-original-checker, passing the absolute submission directory. Its live comparator process is building the registered Challenge in a real bubblewrap sandbox. No checker verdict has yet been returned.

The first original checker run returned valid=false solely because `lake build Challenge` attempted read-only cached metadata writes. It did not reach mathematical proof validation. Preserved its exact verdict as results/official_check_environment_failure.txt. Began the Dockerfile-prescribed `lake build Mathlib Batteries Aesop Qq Plausible` cache replay outside the sandbox to normalize short hash metadata. The submitted proof and registered checker remain unchanged.

The cache replay completed successfully (9050 jobs) and all .hash files now have the required length. The unchanged original checker was rerun against the identical compiled submission. Cached dependency proof artifacts were not modified by hand.

The second original checker run successfully built both Challenge.lean and Solution.lean in the real bubblewrap sandbox. It proceeded to the stock `leanchecker --silent --from-export` stage; the live process is consuming CPU. Final JSON is still pending. No final verification claim is made from this intermediate observation.

## Original checker passed

The unchanged original checker returned:

```json
{
  "valid": true,
  "level": "A",
  "milestone": "L4",
  "score": 1,
  "message": "accepted 1/1: ['no_flux_law_representation']; time all:538s"
}
```

The accepted proof hash is c0753888c4f241f36cb3ebed65ad9d1952df119627e41fcffc1fae8babe810ed. Retained the first environment failure and cache replay logs. Verified the current proof against the accepted hash and the exact original definitions, then refreshed the manuscript, audit, README, and issue draft to distinguish formal acceptance from numerical support and from public review. Created a clean solution archive excluding gated task files, source caches, credentials, and private paths. No public posting or contributor consent was inferred.
