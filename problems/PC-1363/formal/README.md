# Formal proof

The full target `speedup_iff_threshold_midpoint` is proved in `Timing.lean`, with
exactly the official hypotheses and conclusion. All seven source modules compile
with Lean 4.35.0 and the pinned Mathlib. The target axiom list is
`[propext, Classical.choice, Quot.sound]`.

Modules, in dependency order:

1. `Foundation.lean`: task definitions; Gibbs normalization; Rolle induction and
   exponential root bound; first coordinate-cut bound; sign/gap lemmas.
2. `Cuts.lean`: the precise official threshold-midpoint equivalence for finite cuts.
3. `CutBounds.lean`: consecutive-pair count and the official cardinality bound.
4. `Spectral.lean`: reversible diagonalization, real-exponential curves, and the
   finite midpoint test derived from reversible generators.
5. `Markov.lean`: positivity, mass preservation, stationarity and semigroup laws.
6. `Contraction.lean`: strict contraction and existence of positive direct entry.
7. `Timing.lean`: elapsed-time equivalence and the final target theorem.

Run `python scripts/check_formal_helpers.py` from the project root to rebuild the
modules. Run `python scripts/assemble_submission.py` to bundle them into the
required `submission/Solution.lean`.

The bundle uses `import Mathlib` and the official task definitions verbatim.
Targeted imports in the helper modules are useful for development, but the first
comparator attempt showed they can elaborate the same definition text differently.
The unchanged official comparator now accepts the complete bundled target
(L4, score 1), including sandboxed kernel replay. Its verdict is recorded verbatim
in `../check_output.txt`. The first rejected attempt is preserved in the work log.
