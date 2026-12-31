# PC-001911 independent review

Review date 2026-12-31.

## Scope

I independently reviewed the proposed arbitrary-temperature-ratio extension against accepted Physics Commons solution [#3952](https://github.com/OpenRSI-Foundation/physics-commons/issues/3952), replayed its pinned numerical check, derived the all-ratio background and kernel bounds, and recalculated the reported numerical examples. The result is a valid moderate extension under the assumptions stated in `PROOF.md`. It is not an experimental construction or a direct microscopic-scattering inversion.

## Current card and accepted submission

The canonical [PC-1911 page](https://openrsi.foundation/openrsi-physics/commons/p/PC-001911/) asks whether sharp energy filtering can be realized in a three-dimensional bulk sample and distinguished by energy-sensitive measurements. It lists accepted #3952 as the sole community solution and keeps realization and measurement open.

Accepted #3952 defines `D=4t[σ'_t(E)−σ'_(2t)(E)]`, kernel `H₂(y)=sech²(y/2)−½sech²(y/4)`, and a conservative bound on rise mass in radius `4t`. It also derives the positive-lobe area and a width inequality under a density cap. Its proof notes that the width inequality controls `A/ess sup(dJ/du)`, not support width, since an arbitrarily long tail can coexist with a sharp local rise. The extension preserves that limitation and explicitly defines its width parameter by the assumed density cap.

The extension recovers the accepted λ=2 kernel, peak `1/2`, positive root `y₂=2.122550124…`, area `I₂=1.201132424…`, and curvature bound `2π²Mt³`. It also gives the exact positive-lobe interval for λ=2, which is tighter than #3952’s conservative radius `4t` interval. The substantive new content is the derivation for arbitrary λ>1, its ratio-dependent curvature allowance, and explicit comparison across ratios.

## Independent derivation

For logistic thermal broadening `K_t(x)=sech²(x/(2t))/(4t)`, the contrast of derivatives against `K_(λt)` has filter kernel `Hλ(y)=sech²(y/2)−λ⁻¹sech²(y/(2λ))`. With `dJ≥0` as the finite rise measure, the filter contribution is exactly `∫Hλ((u−E)/t)dJ(u)`. The curvature bound must hold across the full convolution domain, because the logistic kernel has infinite support. If it is known only on a finite experimental interval, a rigorous tail allowance must be added to `ηλ`; the revised materials say this explicitly.

Writing the background contrast before multiplying by `4t` as `E[B'(E+tX)−B'(E+λtX)]` for a unit logistic random variable `X`, odd Taylor terms cancel. Under `|B'''|≤M`, the derivative of the even part of `B'` at displacement `s` is bounded by `M|s|`. Integrating over the displacement interval and using `E[X²]=π²/3` gives `η_bg=(2π²/3)(λ²−1)Mt³`. Units match the contrast: `Dλ`, `A`, and `ηλ` are conductivity units.

For positive `y`, the sign of `Hλ` is the sign of `sqrt(λ)−cosh(y/2)/cosh(y/(2λ))`. The ratio increases strictly from 1 to infinity because its logarithmic derivative is `[tanh(y/2)−λ⁻¹tanh(y/(2λ))]/2>0`. Thus there is one positive root `yλ` and the positive lobe is exactly `|y|<yλ`. The identity `Hλ(y)=1−λ⁻¹−tanh²(y/2)+λ⁻¹tanh²(y/(2λ))` proves `Hλ≤1−λ⁻¹`. Nonnegativity of `dJ` then gives the stated localization inequality. Integrating the positive lobe gives `Iλ=4[tanh(yλ/2)−tanh(yλ/(2λ))]`. The density cap `dJ/du≤A/W` gives `Dλ−ηλ≤(A/W)tIλ`, hence the width bound when the corrected contrast is positive.

## Numerical and checker review

The exact pinned #3952 checker at repository `QingyunQian/OpenProblemHunter`, commit `eb0191c9f533706468b0f8f1781aea7449d09976`, passes. Its outputs are `D/A=0.48226264252845175, 0.2994769986957551, 0.05533226327756696, 0.0026589812222329754` for widths over t of `1, 4, 10, 20`; positive kernel area is `1.2011324240031107`.

The extension verifier passes for λ=1.5, 2, and 3, including endpoint roots, positive-lobe quadrature, a sampled peak check, and an atomic-measure localization example. This is a regression and numerical sanity check. It does not prove the all-λ calculus or the background remainder bound; those were checked analytically in this review. I independently recomputed the Gaussian examples with Simpson quadrature. At `s=0.5`, λ=1.5 yields the smallest illustrative width upper bound. At `s=2`, λ=3 yields the smallest. These are dimensionless model calculations, not experimental data. The explicit budget is `ηλ/A=0.005+(2π²/3)(λ²−1)(0.0002)`.

## Issue coverage and form

Fresh all-state GitHub searches on 2026-12-31 for `PC-001911` returned no result. The search for `PC-1911` returned accepted solution #3952 and challenge #4917. Challenge #4917 concerns the expired source link and metadata, and does not overlap this derivation. Recent live solution examples confirm the current solution headings and labels. The improved record was later submitted as issue #15650.

## Findings and limitations

- **Verdict:** Retain as a mathematically supported partial-result extension. The all-temperature-ratio family and background tradeoff go beyond #3952, while the fixed-ratio method and the width-by-density-cap idea are inherited.
- The transport distribution is explicitly defined as `Xi(u)=B(u)+J((−∞,u])`, with finite nonnegative rise measure `dJ`; `σ'_t` is derivative with respect to chemical potential. This makes the convolution and regularity assumptions explicit.
- The bound on `W` is only for a density-cap width parameter. It does not bound support diameter or exclude long low-amplitude tails.
- The numerical comparison is explicitly illustrative. It does not suggest experimental realization.
- Issue #15650 was created after this audit and carries type:solution, needs-review, and no-checker labels.

## Public packet files

- PROOF.md — revised derivation and quantitative comparison.
- submission_body.md — validated improved-record issue body for #15650.
- trace/trace.md — sanitized English independent-review summary.
- verify_extension.py and verify_extension_output.txt — result-specific numerical checks and replay output.
- paper/PAPER_PREVIEW.tex and paper/PAPER_PREVIEW.pdf — Paper Preview.
