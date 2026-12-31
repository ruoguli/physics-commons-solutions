# PC-10760: Finite-grid approximants to Lebesgue measure

## Result

For every q coprime to 6, the uniform q-point grid on the circle is exactly invariant under multiplication by 2 and by 3. Along q = 6n + 1, these finite-support measures converge weak-* to Lebesgue measure. This proves the suggested Lebesgue special case only; the universal claim for every jointly invariant measure remains open.

## Files and replay

- PROOF.md gives the construction and its scope.
- The PDF and TeX in paper/ are the Paper Preview.
- verify.py checks the modular permutations for six sample q values.
- trace/trace.md is a sanitized English summary of independent review and replay.

Run python3 -B verify.py with Python 3. The script is a finite sanity check; the universal modular and weak-convergence claims are proved in the text.

## Review

This elementary first-step partial result is under review in [#15649](https://github.com/OpenRSI-Foundation/physics-commons/issues/15649).
