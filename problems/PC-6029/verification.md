# Verification and numerical bounds

The analytic conclusions follow from the contour, spectral and divided-difference proofs in [proofs/](proofs/). For independent numerical review the bundle includes the original comparisons against time-dependent Hartree evolution and thermal diagonalization, and new interval enclosures for the continuum coefficients.

**Causal continuum enclosures.** `interval_verify.py` evaluates the explicit momentum integrands (P4), (P7) and (P9) with 192-bit Arb arithmetic. It uses both the real line and a line displaced into the lower half of the complex $p$ plane, corresponding to the upper contour in $x$. It includes the residues on the displaced line. The output reports all four dielectric factors, both quadratic vertices, the cascade, and the complete complex coefficient with its output dielectric and negative-frequency factor. A separate displaced integral at $\eta=0$ encloses $L_0^R$ for the normalized residue comparison. The negative-frequency linear kernel is integrated independently on the real axis.

The finite integrals use `acb.integral`, which encloses quadrature and rounding errors using adaptive subdivision and complex analyticity bounds. Every complex logarithm receives the analytic flag from the quadrature callback. Arithmetic at poles or a crossed logarithm cut returns an indeterminate enclosure, allowing subdivision where analytic bounds cannot be supplied. Decimal inputs are enclosed as exact-decimal targets and integration endpoints are exact integers. Numerical tolerances are goals. The returned interval radii, overlap checks and strict interval comparisons are the acceptance criteria. [Johansson (2018)](https://arxiv.org/abs/1802.07942v1) · [FLINT documentation](https://flintlib.org/doc/acb_calc/index.html)

For real cutoff $R$ and maximum momentum shift $Sk$, set $d_R=R-Sk>0$, $\lambda=(2mT)^{-1}$. Every occupation integral on $|p|>R$ is bounded by

$$
 A_F\,e^{\mu/T-\lambda d_R^2}/(\lambda d_R).
$$

On the displaced contour $p=u-ih$, the corresponding bound has factor $2e^{\lambda h^2}$, using the logarithm bound in (P3) when $e^{\mu/T+\lambda h^2-\lambda d_R^2}<1/2$. For a rational kernel multiply this by its sum of absolute occupation weights and the inverse powers of the distance lower bound for its linear denominators. The distances used are $\eta$ on the real line, and $kh/m-\eta$ on the displaced line. For $L,L_-,L_o$ the triple (maximum shift $S$, weight, denominator count) is $(1,2,1)$. For $L_2,Y_{\rm in},Y_{\rm out},Z$ the triples are $(2,2,1),(2,4,2),(2,8,2),(2,24,3)$, respectively, by expansion of their displayed integrands. Adding the tail bound as an absolute error to each complex component gives a whole-line enclosure. The two runs have cutoffs $R=24$ (real) and $R=18$ (displaced). The JSON records contain the finite-interval quadrature radii, tail upper bounds, and exact outward dyadic endpoints.

For $j=2$ at nonzero $\omega$, and $j=1$ at zero $\omega$, the reported relative errors enclose $|\eta^jZ/c_j-1|$ and $|\eta^j\chi/(c_j/(16D_0))-1|$. At the smallest $\eta=0.0009375$, coarse outward decimal bounds are:

| Parameter set | Ideal error | Full Hartree error | Normalized screened cascade magnitude |
|---|---:|---:|---:|
| Positive frequency | $1.72\times10^{-4}$ | $1.26\times10^{-3}$ | $1.51\times10^{-7}$ |
| Negative frequency | $1.72\times10^{-4}$ | $1.26\times10^{-3}$ | $1.51\times10^{-7}$ |
| Zero frequency | $2.61\times10^{-5}$ | $1.53\times10^{-3}$ | $2.84\times10^{-5}$ |
| Larger mass and spin | $7.82\times10^{-4}$ | $5.76\times10^{-3}$ | $1.74\times10^{-6}$ |
| Lower temperature | $1.63\times10^{-3}$ | $1.59\times10^{-3}$ | $1.74\times10^{-8}$ |

The complex ratio interval radii are below $10^{-15}$ componentwise in all 35 cases. These radii are different from the finite-rate deviations in the table. Signs and nonvanishing of the ideal coefficients and the nonzero screening factors are additionally established analytically for the full parameter domain of the propositions.

**Equilibrium continuum enclosures.** `interval_equilibrium.py` integrates the Hermite divided differences over another pair of displaced lines, for $R=18,24$ and heights $h,h/2$. They are holomorphic in $p$ within the strip from (P3). At repeated energies one can integrate $\mathcal F(\zeta)/\prod_j(\zeta-E_j(p))$ over small contours enclosing each local cluster of energies, which proves removability and yields the Hermite derivative there. This justifies translating the $p$ contour without residues. On the translated line, distinct integer shifts give an energy gap of modulus at least $hk/m$. The numerical recurrence inserts exact derivatives for repeated shifts.

For $|w|\le1/2$, $w=e^{(\mu-E)/T}$, the absolute bounds on $\mathcal F^{(r)}(E)/r!$ for $r=0,1,2,3$ are $A_F|w|$ times $2,\,2/T,\,2/T^2,\,2/T^3$. For example the third derivative divided by $3!$ is $-A_F w(1-w)/(6T^3(1+w)^3)$. The recurrence adds the weights of the two shorter divided differences and divides by the gap lower bound. Combined with the same Gaussian integral this gives an explicit tail error for each static kernel. For the documented values $k=1.1,\ T=0.8,\ \mu=1,\ m=1,\ g_s=2,\ e^2=0.35$, the tighter run encloses the fixed-number thermal coefficient in

$$
 0.0009028985218439981090103\ \pm\ 5.1\times10^{-27}.
$$

The correction to the ideal cubic derivative in (22) is $0.06204918491335501634878$ to the accuracy recorded in the output. The same exercise checks the static identity $Y_0(k,0)=Y_0(k,-k)$. The two contours yield overlapping intervals for all static kernels and for (24).

**Original comparisons.** `validate.py` computes the Taylor coefficients and independently compares with finite-amplitude self-consistent evolution and diagonalization in a finite basis. `check_convergence.py` repeats the time comparison at tighter tolerances and checks the dynamic soft-transfer limit with independent quadrature orders. `check_secular.py` implements the original adaptive quadrature via the subset recursion. The original archived relative errors are about $1.39\times10^{-9}$ for the thermal fit and $8.51\times10^{-8}$ for the refined time evolution. The user-reported replication gave about $2.33\times10^{-10}$ and $8.52\times10^{-8}$ respectively. Their additional implementation and its scope are logged in [external_review_note.md](results/v2/external_review_note.md). The finite-amplitude fits, finite history of the numerical evolution and original floating-point quadratures have no interval error guarantee. Each continuum enclosure in revision 2 includes its entire momentum tail and numerical rounding, discretization and parameter representation errors under the stated decimal inputs.

The fresh venv run in revision 2 gives $1.66\times10^{-9}$ for the thermal fit and $8.50\times10^{-8}$ for refined time evolution. The instructions for reproducing the results and verifying hashes are in [README.md](README.md). The exact package versions and file hashes used for the new runs are in [run-manifest.json](results/v2/run-manifest.json).

A separate Linux replay using Python 3.10.12 and python-flint 0.9.0 reproduced all 35 dynamic case records and the complete equilibrium JSON from the server. [Dynamic enclosures](results/v2/interval_verify.json) · [Equilibrium enclosures](results/v2/interval_equilibrium.json)
