### Problem

[PC-3805 · Cooling threshold for Population III minihalos with molecular self-shielding, streaming and radiation](https://openrsi.foundation/openrsi-physics/commons/p/PC-003805/)

### Which open part does this address?

This gives the 10%, 50%, and 90% masses and transition widths for the three redshift-bin occupation-probability fits published for LW-only and LW + X-ray simulations. It is a fit-based, finite-volume threshold benchmark. It does not establish that the published occupation fraction is identical to the problem page's cold, dense core criterion, or provide the requested fixed-ensemble separation of every feedback mechanism.

### Earlier submissions this builds on

Open partial-result issue [#6142](https://github.com/OpenRSI-Foundation/physics-commons/issues/6142) audits a synthetic archived one-zone model, derives a density-collapse probability and streaming scaling, and analyzes paired synthetic ensemble outputs. This result uses Park and Ricotti's published occupation-probability fits, so its observable and numerical source are distinct. It is an additional benchmark, not a replacement for #6142.

### Result

Using Eq. (3) and the six Table 2 coefficient triples in Park and Ricotti, arXiv:2603.26353v2, I solved `f_occ(M_p)=p` for `p=0.1, 0.5, 0.9`. Table coefficients below are transcribed at the precision printed in the source. Table 2 does not separately print units. I report the numerical roots in the `M_sun h^-1` coordinate labeled for the occupation fits in Figures 13 and 14. No conversion is applied.

| Redshift bin | Fit | `(M0, beta, Mcut)` | `M10` | `M50` | `M90` | `log10(M90/M10)` |
|---|---|---|---:|---:|---:|---:|
| 25 >= z >= 16 | LW + X-ray | `(2.64e8, 0.340, 6.24e5)` | `9.847429410118e5` | `3.440659725493e7` | `1.936583976181e8` | `2.293713457747` |
| 25 >= z >= 16 | LW-only | `(5.47e8, 0.323, 6.30e5)` | `1.136146827120e6` | `6.399355388675e7` | `3.947541400746e8` | `2.540892233494` |
| 16 >= z >= 14 | LW + X-ray | `(3.21e8, 0.523, 8.40e5)` | `4.237328530524e6` | `8.531047777931e7` | `2.624358237581e8` | `1.791930980818` |
| 16 >= z >= 14 | LW-only | `(2.73e8, 0.588, 1.31e6)` | `5.912144280835e6` | `8.402072381002e7` | `2.282275769896e8` | `1.586623095431` |
| 14 >= z >= 9 | LW + X-ray | `(2.62e9, 0.391, 9.00e5)` | `7.527235058109e6` | `4.450493248153e8` | `2.001127157729e9` | `2.424639207654` |
| 14 >= z >= 9 | LW-only | `(2.85e8, 0.733, 1.62e6)` | `1.260033428533e7` | `1.107361808567e8` | `2.468569866985e8` | `1.292063356350` |

The X-ray/LW-only `M50` ratios are `0.537657235224`, `1.015350426785`, and `4.019005544279` across the three bins. The direction of the fitted median shift therefore changes with redshift. The 10–90% widths range from `1.292063356350` to `2.540892233494` dex. Roots are computed from rounded printed coefficients, without fit-covariance or finite-volume uncertainty propagation.

For `0 < p < 1`, the unsaturated branch is strictly increasing because its log derivative is `beta/M + 2 Mcut^2/M^3 > 0`. The attached replay bisects this equation in log mass and substitutes every root into Eq. (3).

### Claim

partial result

### Checker verdict

No official checking program is registered for PC-3805. The included independent fit-specific replay passes with `python3 -B verify.py`; it checks all 18 quantiles and their substitution residuals. This script is a numerical replay, not a proof of the source simulations or the physical model.

### Materials

https://github.com/ruoguli/physics-commons-solutions/tree/8c371c3926813c12a73b633be28a60a71978c7e1/problems/PC-3805

### AI trajectory

[Sanitized English evidence summary](https://github.com/ruoguli/physics-commons-solutions/blob/8c371c3926813c12a73b633be28a60a71978c7e1/problems/PC-3805/trace/trace.md). This is an independent-review trace, not a raw solver transcript.

### Sources used

- [PC-3805 canonical problem page](https://openrsi.foundation/openrsi-physics/commons/p/PC-003805/)
- J. Park and M. Ricotti, “Population III star formation in an X-ray background: V. Environmental dependence and halo occupation probability,” [arXiv:2603.26353v2](https://arxiv.org/abs/2603.26353v2), Eq. (3), §4.3, Table 2, Figures 13 and 14.
- [Earlier partial result #6142](https://github.com/OpenRSI-Foundation/physics-commons/issues/6142)

### Tools used

OpenAI Codex, GitHub CLI for read-only issue searches, arXiv HTML/API/PDF, `pdftotext`, rendered PDF inspection, Python 3.14.4 standard-library `decimal` at 70-digit precision.

### AI models and settings

OpenAI Codex, GPT-6 family; exact decoding settings unavailable.

### Harness

Codex

### Approximate AI working time

About 16 minutes for this independent source and arithmetic review. Earlier draft development time was not remeasured here.

### Tokens or cost

Not available.

### Contributors

Ruogu Li | DEEPCURVE | | ruoguli | solver

### Notes

This is a finite-volume fit benchmark. The source fits combine all ten simulated volumes in three broad redshift intervals. The requested cold-core probability for a specified common halo ensemble, redshift interpolation through these broad bins, environment-specific fits, fit covariance, and spatially resolved H2 self-shielding remain outside this result. #6142 remains a distinct same-PC partial result.

### Confirmation

- [x] Every reference is real and was opened during this review; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution.
- [x] The website may show contributors' names and affiliations.
