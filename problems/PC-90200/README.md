# PC-90200: Uniqueness on forests and unicyclic graphs

## Result

Every finite graph whose connected components are trees or unicyclic has exactly one normalized simultaneous PEPS belief-propagation fixed point for arbitrary finite edge dimensions and positive-definite local Gram matrices. This subclass result has no finite condition-number ceiling. It does not cover graphs with two or more independent cycles or assert convergence of synchronous iteration.

## Files and replay

- PROOF.md gives the analytic cone-map argument and scope.
- The PDF and TeX in paper/ are the Paper Preview.
- code/verify.py checks an exact binary-triangle example at condition number 100; it does not prove the general theorem.
- trace/trace.md is a sanitized English evidence summary.

Run python3 -B code/verify.py with Python 3 and SymPy.

## Review

Prepared as a partial result for maintainer and expert review. The statement and limitations are documented in PROOF.md.
