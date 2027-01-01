# Claim-by-claim novelty audit

| Claim | Classification | Evidence checked |
|---|---|---|
| The z=0.510 BAOtr--DESI comparison is 3.34 sigma in angle space and about 3.70 sigma after reciprocal-distance propagation | Already published | Xu et al., arXiv:2602.11936v4, Sec. III.4.1, direct-comparison paragraph; Pantos & Perivolaropoulos, arXiv:2604.11106v2, Sec. 7; Magklara & Perivolaropoulos, arXiv:2611.12556v2, Sec. VII.1. |
| Published analyses lack public BAOtr--3D cross-covariance and therefore treat the diagnostic as independent or caveated | Already published | arXiv:2602.11936v4 Sec. III.4.1 and Table 3; arXiv:2604.11106v2 conclusion/outlook; arXiv:2611.12556v2 Sec. VII.1 and Sec. II. |
| Same-tracer DESI DR1 angular/3D errors are correlated and should not be read as formal pulls | Already published | Paopiamsap et al., arXiv:2610.10215v1, Sec. 5.3, same-sample comparison paragraph. |
| For two scalar Gaussian observables with fixed marginal errors and arbitrary unknown correlation, the standardized difference is bounded below by `|Delta|/(s1+s2)` | **Independent extension** | No occurrence of this rho-profile or sum-of-marginal-errors lower envelope was found in the four opened papers or the all-state Commons search for `PC-007600`/`PC-7600`. This packet derives and verifies it explicitly. |
| DESI z=0.510 lower envelope is 2.66917 (2.67117 with rounded source values); SDSS lower envelope is 2.22286 | **Independent recalculation of the new extension** | Reproduced by `submission/verify.py` from the exact values in arXiv:2611.12556v2 Sec. VII.1 and the rounded values in arXiv:2602.11936v4 Sec. III.4.1. |
| The bound explains the discrepancy or excludes all systematic/selection mechanisms | Unresolved / not claimed | The papers explicitly leave survey selection, estimator response, and method-specific systematics open; see arXiv:2611.12556v2 Sec. VII.1 and arXiv:2604.11106v2 Sec. 7 Outlook. |

All-state GitHub search performed on 2027-01-01 for exact `PC-007600` and `PC-7600` returned no solution, review, or challenge issue for this problem. The card's own accepted-contribution data also contains no exact entry.
