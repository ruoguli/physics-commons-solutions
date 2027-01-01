# PC-011610 — one-query necessary exponents for dense-permutation indistinguishability

## Result

For any dimension `N` and any nonempty proper subset `S ⊂ [N]`, let `D` be a uniform permutation conditioned on `P(1) ∈ S`, and define `δ = log_N(N/|S|)`. This law is `δ`-dense in both the forward and inverse tables, but a one-query algorithm distinguishes it from a uniform permutation with advantage `1-|S|/N = 1-N^{-δ}`. Consequently, any uniform conjectured bound `C_R(1+T+Σ log₂ N_r)^{a_R} δ^{b_R}` must have `b_R ≤ 1` and `a_R ≥ b_R`.

This is a partial result giving necessary exponent constraints. It does not prove the conjectured upper bound or rule it out for `0 < b_R ≤ 1` and `a_R ≥ b_R`.

## Reproduction

```bash
python3 verify.py
pdflatex -interaction=nonstopmode -halt-on-error PAPER_PREVIEW.tex
```

`verify.py` exhaustively checks the forward and inverse density inequalities for every nonempty proper conditioning subset through `N=5`, then checks the exact one-query distinguishing probabilities and the asymptotic exponent tests.

## Files

- `proof.md` — self-contained construction and exponent consequences
- `QC.md` — separate independent QC pass
- `verify.py`, `check_output.txt` — exhaustive small-instance QC and output
- `SOURCES.md` — opened primary sources and novelty comparison
- `ISSUE_DRAFT.md` — current solution issue fields
- `PAPER_PREVIEW.tex`, `PAPER_PREVIEW.pdf` — Paper preview
- `log.md`, `trace.md` — English work record and sanitized technical trace
- `SHA256SUMS` — hashes of the final packet files
