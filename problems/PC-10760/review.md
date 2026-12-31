# PC-010760 independent review

Review date 2026-12-31.

## Verdict

The submitted partial result is mathematically correct and exactly within the stated scope. It proves a requested special case by constructing exact finite-support joint-invariant approximants to Lebesgue measure. It does not address the open universal quantifier over every jointly invariant probability measure. The result is elementary and modest, consistent with the card's suggested first step.

The original note says the same construction gives approximants to any finite convex combination of finite-orbit invariant measures. This observation is correct but redundant. Any such finite combination is already a finite-support jointly invariant probability measure, so the constant sequence equal to that measure meets the requested approximation. The draft says this explicitly and centers the contribution on Lebesgue measure.

## Problem and proof

The live canonical page [PC-10760](https://openrsi.foundation/openrsi-physics/commons/p/PC-010760/) asks whether every Borel probability measure jointly invariant under `D(x)=2x mod 1` and `T(x)=3x mod 1` is a weak-* limit of finite-support probabilities exactly invariant under both maps. It explicitly permits measures supported on multiple finite joint orbits and suggests Lebesgue measure as a first case.

For any integer `q≥2` with `gcd(q,6)=1`, the residues `j=0,…,q−1` form the q-grid. Multiplication by either 2 or 3 permutes `Z/qZ`. Therefore the uniform grid measure

`μ_q = q⁻¹ Σ_{j=0}^{q−1} δ_(j/q)`

is exactly invariant under both maps. For any continuous function `f` on the circle, `∫f dμ_q` is its uniform Riemann sum. For example, `q_n=6n+1` is coprime to 6 and tends to infinity, so these sums converge to `∫₀¹f(x)dx`. Thus `μ_q` converges weak-* to Lebesgue measure.

Every `μ_q` has finite support and is exactly invariant, not just approximately invariant. It decomposes into finite joint orbits with uniform weight on each orbit, as allowed by the problem. No ergodic-theoretic premise is needed for the construction.

## Checker review

The supplied `verify.py` was replayed. It checks that multiplication by 2 and 3 permutes the q residues for `q∈{5,7,11,13,17,19}`. The script is a finite sanity check only. It does not test arbitrary `q`, prove the coprimality condition, or establish weak convergence. Those universal claims follow directly from the modular permutation argument and the Riemann-sum theorem in the written proof. The draft labels this distinction accurately and does not describe the script as a formal checker.

## Related sources and issue overlap

The card's posed source is Levit and Vigdorovich, [arXiv:2206.02268](https://arxiv.org/abs/2206.02268). Its abstract concerns dense periodic measures in the setting of compact abelian group automorphisms. The card's cited 2026 progress article by Rotem Yaari likewise states results for automorphisms. The maps ×2 and ×3 on the circle are noninvertible endomorphisms, so those automorphism results do not directly subsume the candidate's calculation or its open generalization. Neither source is needed for the elementary grid proof; both were checked to understand the card's context.

Fresh all-state GitHub searches on 2026-12-31 returned no exact issue matches for either `PC-010760` or `PC-10760`. The local all-issues inventory also contains no PC-10760 issue. The current page lists no community result. Recent solution issues #15577 and #15572 were inspected for the live headings and title pattern.

## Limits and disposition

- The result proves approximability for Lebesgue measure, not every jointly invariant measure.
- The finite-orbit-mixture observation is immediate from the target definition.
- The checker samples six q values and does not certify the theorem's universal statements.
- No current-scope result material beyond this partial theorem was found in the reviewed package.
- Recommendation: retain as a narrow partial result if the campaign accepts elementary first-step cases. It should not be presented as substantial progress on the ×2×3 measure problem.
- If submitted, current examples support labels `type:solution`, `needs-review`, and `no-checker` (the card has no official checker). No issue was created or edited, and no shared repository files were changed.

## Prepared files

- `draft.md` — current-form English solution draft.
- `trace.md` — sanitized English review summary for this review only.
- `PAPER_PREVIEW.tex` and `PAPER_PREVIEW.pdf` — self-contained proof preview.
- `verify.py` and `verify_output.txt` — exact original sample checker and replay output.
