### Problem

[PC-1911 · Sharp electron-energy filtering at barriers in three-dimensional bulk thermoelectrics](https://openrsi.foundation/openrsi-physics/commons/p/PC-001911/)

### Which open part does this address?

This extends accepted partial result #3952 from its fixed 2:1 temperature ratio to every ratio λ>1, deriving the corresponding smooth-background error allowance and localization interval. It remains a conditional transport diagnostic and does not establish fabrication or energy-sensitive experimental identification in a bulk three-dimensional sample.

### Earlier submissions this builds on

Accepted result [#3952](https://github.com/OpenRSI-Foundation/physics-commons/issues/3952) uses the λ=2 contrast. The present derivation recovers its kernel, peak, positive root, lobe area, and curvature penalty at λ=2. Its new content is the all-λ family, ratio-dependent curvature allowance, and comparative examples. At λ=2 it also uses the exact positive-lobe interval of radius 2.122550124 kBT, compared with #3952's conservative 4 kBT localization interval.

### Result

Let the transport distribution be `Xi(u)=B(u)+J((−∞,u])`, with finite nonnegative rise measure `dJ` of total mass `A`, and assume `|B'''|≤M` on the full energy domain sampled by the convolution. Since logistic kernels have infinite support, a curvature bound known only on a finite experimental interval requires a rigorous tail allowance in `η_λ`. With `t=kBT`, `σ_t(E)=∫sech²((E−u)/(2t))/(4t) Xi(u) du`, and `σ'_t` denoting differentiation in chemical potential, define `D_λ=4t[σ'_t(E)−σ'_(λt)(E)]`. The filter kernel is `H_λ(y)=sech²(y/2)−λ⁻¹sech²(y/(2λ))`; the absolute background contribution is at most `(2π²/3)(λ²−1)Mt³`. There is a unique positive root `y_λ`, positive-lobe area `I_λ=4[tanh(y_λ/2)−tanh(y_λ/(2λ))]`, and peak `1−λ⁻¹`. With total contrast error budget `η_λ`,

`J([E−y_λt,E+y_λt]) ≥ (D_λ−η_λ)_+/(1−λ⁻¹)`.

If `dJ/du≤A/W`, then `W≤AtI_λ/(D_λ−η_λ)` when the corrected contrast is positive. `W` is specifically the density-cap width parameter, not support diameter; long low-amplitude tails remain possible.

The λ=1.5, 2, 3 triples `(y_λ, I_λ, η_bg/(Mt³))` are `(1.872180781, 0.717888525, 8.224670334)`, `(2.122550124, 1.201132424, 19.739208802)`, and `(2.494328837, 1.816666770, 52.637890139)`. As a dimensionless illustration, for Gaussian rise densities of standard deviation `s t`, an assumed independent contrast error `0.005A`, and `Mt³/A=0.0002`, the derived `W/t` bounds at λ=1.5, 2, 3 are `(2.488957, 2.712533, 3.039937)` for `s=0.5` and `(7.016780, 6.545119, 6.318250)` for `s=2`. The corresponding Gaussian density-cap widths are `1.253314t` and `5.013257t`. These are illustrative calculations, not measurements.

### Claim

improvement of the published record

### Checker verdict

No checking program is registered for PC-1911. `python3 -I -B verify_extension.py` passes result-specific numerical checks for roots, lobe areas, quadrature, sampled peak values, an atomic-measure localization example, and the dimensionless Gaussian comparisons. The analytic all-λ and background-bound arguments are given in `PROOF.md` and were independently reviewed; the script is not a formal proof checker.

### Materials

https://github.com/ruoguli/physics-commons-solutions/tree/8c371c3926813c12a73b633be28a60a71978c7e1/problems/PC-1911

### AI trajectory

[Sanitized English evidence summary](https://github.com/ruoguli/physics-commons-solutions/blob/8c371c3926813c12a73b633be28a60a71978c7e1/problems/PC-1911/trace/trace.md). This is an independent-review summary, not a raw session transcript.

### Sources used

- [PC-1911 canonical page](https://openrsi.foundation/openrsi-physics/commons/p/PC-001911/)
- [Accepted solution #3952](https://github.com/OpenRSI-Foundation/physics-commons/issues/3952)
- [Pinned proof, check, and output for #3952](https://github.com/QingyunQian/OpenProblemHunter/tree/eb0191c9f533706468b0f8f1781aea7449d09976/problems/PC-001911)

### Tools used

Codex-assisted derivation review, Python 3 standard-library numerical integration, GitHub CLI, and LaTeX. No external model output was used as mathematical evidence.

### AI models and settings

OpenAI Codex, GPT-6 family; exact decoding settings unavailable.

### Harness

Codex

### Approximate AI working time

About 35 minutes of review and verification.

### Tokens or cost

Not separately tracked.

### Contributors

Ruogu Li | DEEPCURVE | | ruoguli | solver

### Notes

The result assumes an elastic convolution with frozen transport distribution, a nonnegative filter-rise measure, calibrated temperature ratio, and bounded background curvature. Temperature-dependent microstructure or inelastic processes and derivative-estimation errors must be included in `η_λ` or controlled separately. The numerical examples are dimensionless illustrations. The result remains conditional and does not claim experimental realization.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation, or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution.
- [x] The website may show contributors' names and affiliations.
