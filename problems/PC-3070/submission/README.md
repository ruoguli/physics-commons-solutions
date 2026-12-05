# Lean proof accepted by the original local checker

`Solution.lean` proves the exact registered theorem `no_flux_law_representation` with the original definitions. The original checker returned valid=true, score=1, milestone=L4. It compiled the proof, checked its type and all referenced definitions against the challenge, checked permitted axioms, and performed kernel replay.

See `../check_output.txt` for the actual verdict and `../results/proof_certificate.json` for hashes. The formal proof uses exact static transport certificates and a two-copy A-to-B flux transfer for every admissible bounded Borel protocol.

Reproduce with the authorized package and its pinned environment:

```bash
python3 -I package/tests/verifier/check.py /absolute/path/to/submission
```

Only the required solution file is submitted to the checker; this README is explanatory. No solution issue has been submitted.
