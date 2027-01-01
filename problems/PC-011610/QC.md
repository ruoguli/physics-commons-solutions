# Independent QC — PC-011610

## Re-derivation

Let `p=m/N` and condition the uniform law on an event `A` of probability `p`. For any fixed compatible partial table `B`, `Pr(B | A) <= Pr(B)/p`. Under a uniform permutation, a size-`k` partial forward table has probability `1/(N)_k`; a partial inverse table has the same probability because inversion is a bijection. With `delta=log_N(1/p)` and `k>=1`, `(N)_k>=N` gives `Pr(B | A) <= (N)_k^{-(1-delta)}`. The `k=0` case is exact. The test `accept iff P(1) in S` has probability one under the conditional law and `p` under uniform, hence gap `1-p`.

For `m=floor(N/e)`, the gap stays bounded away from zero while `delta=Theta(1/log N)`, forcing `a>=b`. For `m=N-1`, the gap is `1/N` and `delta=Theta(1/(N log N))`; if `b>1`, the proposed bound divided by `1/N` tends to zero, forcing `b<=1`.

## Checks performed

- Reopened the live card and confirmed density is required for both forward and inverse tables.
- Re-read Conjecture 4.4 in arXiv:2411.14416v4; its explicit inverse-parity example fails inverse density.
- Ran `python3 verify.py`: 52 conditioning subsets and 57,312 partial assignments checked across both directions.
- Repeated exact GitHub searches; no exact PC-011610 issue or contribution exists.
- Compiled `PAPER_PREVIEW.tex` twice with pdfLaTeX without errors.

The finite enumeration supports the all-N proof but does not replace it.
