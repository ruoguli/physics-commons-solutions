# Sanitized English audit trace for PC-002443

- **Task scope:** Check the current PC-002443 record and exact all-state challenge/solution coverage, locate a concrete partial result, inspect its scope, replay relevant pinned ancillary calculations, and prepare local review artifacts.
- **Approach outline:**
  1. Read the Physics Commons skill and current solution and challenge examples.
  2. Fetch the canonical problem card and compare its last-check date with current literature.
  3. Search open and closed GitHub issues for padded and unpadded exact PC IDs, separately checking solution and challenge labels.
  4. Read arXiv version 1 of the December 2026 Einstein–Vlasov monograph, focusing on its first-peak theorem and fixed-$a$ King theorem.
  5. Check nearby accepted records to separate related evidence from exact PC-002443 duplicates.
  6. Verify source archive checksums and replay the archived King meshes, scalar checks, separator, and probe.
  7. Draft a limited partial result that distinguishes linear evolution from nonlinear stability.
- **Key result:** For analytic simple-cutoff profiles in the sufficient regime $A_0\Phi'(0)N_*^2>C_\Phi$, Lin and Wang’s Theorem 8.2 constructs a fixed-number equilibrium graph through its first strict binding maximum and proves a uniform coercive bound for the radial linearized evolution on the accessible subspace through an interval beyond that maximum. Their Theorem 10.1 gives a fixed-$a$ King example with a later finite growing-mode threshold.
- **Verification:** The v1 ancillary checksum manifest passed. Main and fine King meshes matched the archived CSV files. Rational scalar checks, selected bounds, the adaptive separator, and an independent probe passed. Under g++ 15.2.0 the bundled combined King wrapper merges a compiler diagnostic into separator input and fails. Running the components with stderr separated passes.
- **Coverage:** No exact PC-002443 or PC-2443 challenge or solution record was found. Search hits on the unpadded string are different PC proposals or unrelated issue-number references. The related PC-90561 and PC-90634 records are kept separate.
- **Limitations:** The cited results bound a linearized group and do not establish nonlinear stability. The checks validate source files and ancillary King calculations, not the full mathematical theorems. General profiles and later transitions remain open in the scope considered here.
- **Public artifact status:** This summary contains no hidden prompt, raw reasoning transcript, credentials, or unrelated user data.
