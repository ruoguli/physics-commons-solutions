# Imaginary-time convergence tests

Use independent canonical fermionic PIMC histories for the same two sizes at
three time resolutions. The campaign was chosen from the completed direct
tests, before any of these finer histories were generated.

| State (rs, Theta) | Sizes | Slices P | Earlier larger-cell target |
| --- | --- | --- | --- |
| (10, 4) | 14, 54 | 40, 80, 160 | N=74 at P=80 |
| (30, 1) | 14, 34 | 80, 160, 320 | N=98 at P=80 and N=70 at P=160 |

Report each signed-ratio energy, the two successive differences, and the
larger-minus-smaller size gap at all three P. Estimate uncertainties using
the completed-chain block and replica convention from the original analysis.
Compare each measured gap with its previous-resolution value. Fit the
constant model and the conditional time-step laws E(P)=E(0)+a P^(-p)
with p=1 and p=2. A Coulomb action is singular at contact, so the analytic
order of a smooth-potential factorization alone does not fix the leading
observable error. Report the third-point contrasts and conditional
extrapolations without selecting a power by the sign of a noisy difference.

For each state's size gap, use the same HNC mesh shift at every P, so it
cancels from changes in the gap. Report the ratio of the time-step difference
to the raw gap with a conservative statistical upper limit. Refit an
infinite-size intercept and residual coefficient from the common two
training cells, and show its change with P and dependence on the assumed
time-step form. The existing frozen larger-cell predictions remain unchanged.
