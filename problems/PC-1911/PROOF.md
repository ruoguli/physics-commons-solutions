# A continuous family of thermal contrasts for bulk energy filtering

This is a parameterized extension of accepted Physics Commons result [#3952](https://github.com/OpenRSI-Foundation/physics-commons/issues/3952). It is a transport diagnostic under explicit assumptions, not an experimental realization.

## Model and contrast

Let `t = k_B T`. Write the transport distribution as

`Xi(u) = B(u) + J((−∞,u])`,

where `B` is the smooth bypass/background, and `J` is nondecreasing with finite total rise `A = J(+∞) − J(−∞)`. Equivalently, its filter contribution is the finite nonnegative measure `dJ`. Assume `B` is three times differentiable, `|B'''(u)| ≤ M` on the full energy domain sampled by the convolution, and the convolution and integration-by-parts boundary terms are well-defined. Logistic kernels have support on all real energies, so a bound known only on a finite experimental interval needs a rigorous tail allowance in `η_λ`. Define the thermally broadened conductivity

`σ_t(E) = ∫ K_t(E−u) Xi(u) du`,  `K_t(x) = sech²(x/(2t))/(4t)`,

and let `σ'_t` mean differentiation with respect to chemical potential `E`. For any temperature ratio `λ > 1`, set

`D_λ(E) = 4t [σ'_t(E) − σ'_(λt)(E)]`.

Integration by parts gives the filter contribution

`D_λ,filter(E) = ∫ H_λ((u−E)/t) dJ(u)`,

with

`H_λ(y) = sech²(y/2) − λ⁻¹ sech²(y/(2λ))`.

## Background error

Both thermal kernels are normalized and even, so their derivative contrast annihilates every quadratic `B`. Let `X` have the unit logistic density `sech²(x/2)/4`, so `E[X²] = π²/3`. The contrast before the factor `4t` is `E[B'(E+tX) − B'(E+λtX)]`. Odd Taylor terms cancel under symmetry. For the even part of `B'`, the derivative at displacement `s` has magnitude at most `M|s|`, since `|B'''| ≤ M`. Integrating between `t|X|` and `λt|X|` therefore gives

`|D_λ,B(E)| ≤ η_bg = (2π²/3)(λ²−1) M t³`.

Let `η_λ` be this bound plus a separately justified absolute error budget for estimating the conductivity-derivative contrast. The dimensions agree: `D_λ`, `A`, and `η_λ` all have conductivity units.

## Positive lobe and localization

For `y > 0`, `H_λ(y) > 0` exactly when

`cosh(y/2)/cosh(y/(2λ)) < √λ`.

The left side rises strictly from 1 to infinity because its logarithmic derivative is `[tanh(y/2) − λ⁻¹ tanh(y/(2λ))]/2 > 0`. Thus there is a unique positive root `y_λ`; the positive lobe is exactly `|y| < y_λ`. Also

`H_λ(y) = 1−λ⁻¹ − tanh²(y/2) + λ⁻¹ tanh²(y/(2λ)) ≤ 1−λ⁻¹`,

so its global maximum is `H_λ(0)=1−λ⁻¹`. Since `H_λ` is nonpositive off the positive lobe and `dJ` is nonnegative,

`J([E−y_λ t, E+y_λ t]) ≥ (D_λ(E)−η_λ)_+/(1−λ⁻¹)`.

The positive-lobe area is

`I_λ = ∫ H_λ(y)_+ dy = 4[tanh(y_λ/2) − tanh(y_λ/(2λ))]`.

If `dJ/du ≤ A/W` almost everywhere, then

`D_λ(E)−η_λ ≤ (A/W)t I_λ`,

and consequently `W ≤ A t I_λ/(D_λ(E)−η_λ)` whenever the corrected contrast is positive. Here `W` is the density-cap width parameter defined by the assumed rise-density bound. This inequality does not bound the support diameter or rule out an arbitrarily long low-amplitude tail.

## Explicit comparison with accepted #3952

The accepted result uses `λ=2`. Substitution gives exactly its kernel `sech²(y/2) − ½ sech²(y/4)`, peak `1/2`, positive root `y₂=2.122550124…`, lobe area `I₂=1.201132424…`, localization radius `2.12255 k_B T`, and curvature allowance `η_bg=2π² M t³`. Its separate, weaker localization statement uses the full radius `4 k_B T` and the peak bound `1/2`, yielding mass at least `2(D−η)_+`. The present `λ=2` lobe result strengthens that interval bound using the same accepted contrast. The new result is the derivation for every `λ>1`, including the ratio-dependent signal, lobe interval, lobe area, and curvature penalty.

For a concrete dimensionless comparison, take a Gaussian rise density of standard deviation `s t`, normalized to total mass `A`, and evaluate the exact-kernel integral `D_λ/A = ∫ H_λ(y) exp(−y²/(2s²))/(√(2π)s) dy`. For illustrative error budgets set the independent contrast-measurement error to `0.005 A` and `M t³/A = 0.0002`; then `η_λ/A = 0.005 + (2π²/3)(λ²−1)(0.0002)`. Numerical quadrature gives:

| Gaussian `s` | `D₁.₅/A` | `D₂/A` | `D₃/A` | `W/t` upper bound at λ=1.5 | λ=2 | λ=3 | true `W/t = √(2π)s` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.5 | 0.295074 | 0.451756 | 0.613128 | 2.488957 | 2.712533 | 3.039937 | 1.253314 |
| 2.0 | 0.108955 | 0.192464 | 0.303054 | 7.016780 | 6.545119 | 6.318250 | 5.013257 |

This example shows how a larger ratio can tighten the density-cap bound for the broad rise because it raises contrast enough to offset its larger curvature allowance. A smaller ratio gives a tighter bound in the narrower example. The assumed error values and Gaussian profiles are illustrative inputs, not measurements or evidence that a specific material follows this model.

## Numerical constants and scope

| `λ` | `y_λ` | peak `1−1/λ` | `I_λ` | `η_bg/(M t³)` |
|---:|---:|---:|---:|---:|
| 1.5 | 1.872180781 | 0.333333333 | 0.717888525 | 8.224670334 |
| 2 | 2.122550124 | 0.500000000 | 1.201132424 | 19.739208802 |
| 3 | 2.494328837 | 0.666666667 | 1.816666770 | 52.637890139 |

The proof requires an elastic convolution with a frozen transport distribution, nonnegative filter-rise measure, calibrated temperature ratio, and bounded background curvature. Microstructure or inelastic changes with temperature and derivative-estimation error must be included in `η_λ` or controlled separately. The result does not show that a bulk material realizes a sharp threshold and does not infer microscopic scattering directly from conductivity.
