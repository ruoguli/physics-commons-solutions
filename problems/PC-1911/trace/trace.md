# PC-001911 review trace

## Task scope

Independently compare the proposed arbitrary-temperature-ratio extension with accepted solution #3952, verify the all-ratio derivation and reproduce the numerical claims.

## Approach

1. Read the canonical PC-1911 page and accepted #3952 issue, proof, checker, and output at pinned revision `eb0191c9f533706468b0f8f1781aea7449d09976`.
2. Confirm exact issue coverage for `PC-001911` and `PC-1911`, then inspect current live solution examples and the solution form.
3. Re-derive the filter kernel, background-curvature allowance, positive-lobe root and area, mass localization inequality, and density-cap width inequality for arbitrary λ>1.
4. Replay the accepted checker and the extension verifier. Recalculate two dimensionless Gaussian examples across λ=1.5, 2, and 3.
5. Prepare an English comparison, current-form solution draft, audit, and Paper Preview source/PDF.

## Verification observations

- The accepted #3952 checker passed at its pinned revision. Its four reported width examples and positive-lobe area reproduced.
- The extension verifier passed roots, positive-lobe areas, numerical quadrature, a sampled kernel peak check, and a discrete-measure localization example. The revised statement requires a full-domain curvature bound or a rigorous finite-interval tail allowance because the logistic kernels have infinite support.
- The added Gaussian comparison passed. It shows λ=3 gives a tighter illustrative density-cap bound for the broad Gaussian profile, while λ=1.5 does so for the narrower profile under the stated illustrative error budget.
- At λ=2, the extension recovers the accepted kernel, peak, positive root, positive-lobe area, and curvature allowance. Its localization interval uses the exact positive lobe, while #3952's stated `4t` window is conservative.
- Exact all-state search for `PC-001911` found no issue. The `PC-1911` search found #3952 and source-link challenge #4917, which is unrelated to this mathematical extension.

## Limitations

The result assumes frozen transport distribution, nonnegative filter rise, and bounded background curvature. The reported W is defined through a density cap and is not support diameter. The Gaussian/error-budget values are examples, not measurements. Numerical tests support the argument but do not prove its all-λ analytic steps.

## Provenance

This is a sanitized English summary of the independent review and replay, not a raw session transcript.
