# PC-6300: Ewald-consistent finite-size correction

See the [review report](review_report.md) for the larger-cell results.

## Definitions and exact correction identity

Let A=N/n, u(q)=2πe²/q, and let ξ_A be the Ewald Madelung constant,
including the uniform neutralizing background. With the same Abel regulator on
both sums and integrals,

v = 1/2 ∫d²q/(2π)² u(q)[S(q)−1],
v_N = 1/(2A) Σ_{G≠0} u(G)[S_N(G)−1] + ξ_A/2.

For a trial thermodynamic structure factor S_* with integrable radial S_*(q)-1, define

Δ_N[S_*] = 1/2 ∫d²q/(2π)² u(q)[S_*(q)−1]
            − 1/(2A) Σ_{G≠0} u(G)[S_*(G)−1] − ξ_A/2.

Use v_N^corr = v_N + Δ_N[S_*]. The minus sign on ξ_A/2 is essential.
In 2D, ξ_A is of order N^(-1/2); it cancels the corresponding self/background
quadrature contribution, and must not be counted a second time as a correlation correction.

Write I[f]=1/2∫u f and Q_N[f]=1/(2A)Σ_{G≠0}u f. Then exactly,

v_N^corr−v = Q_N[S_N−S] + (Q_N−I)[S−S_*].

The first term is the intrinsic finite-cell change in correlations. The second
is the error in the model quadrature correction. The supplied small-q law alone
controls neither term for modest N; larger-cell tests are indispensable.

## Leading thermal term and next term

Assume a homogeneous liquid at fixed T>0 and sufficient regularity/decay to use
Poisson summation after the Ewald subtraction. If

S(q)=a q + b q² + o(q²),    a=1/(2πne²β),

then u(q)S(q)=2πe²a+2πe²b|q|+o(|q|). The omitted reciprocal origin
contributes (2πe²a)/(2A)=1/(2βN). In two dimensions the inverse Fourier
transform of |q|, away from the origin, is −1/(2π|R|³). Thus

Δ_N[S] = 1/(2βN) + (e²b/2) Σ_{R≠0}|R|^(-3) + o(A^(-3/2)),

under the indicated additional assumptions on the remainder. This is a
quadrature statement, not a bound on Q_N[S_N−S]. For a square cell of side L,
Σ_{R≠0}|R|^(-3)=Z_square(3/2)/L³, where
Z_square(s)=4 ζ(s) β_D(s) and β_D is the Dirichlet beta function.

The first-order correction is therefore **+k_B T/(2N)**, not a bare Madelung
term. Matching the exact slope in S_* removes this leading model error. Matching
b removes the displayed N^(-3/2) model error as well, subject to the regularity assumptions.

## Why the leading term may fail badly at accessible sizes

The long-wavelength plasmon formula is

S_pl(q)=ℏ q²/[2mω_p(q)] coth[βℏω_p(q)/2],
ω_p(q)²=2πne²q/m.

It gives the required linear law only when βℏω_p(q)≪1. At larger q within the
collective regime, it crosses toward q^(3/2); its T→0 quadrature defect scales
as N^(-5/4). The limits T→0 and N→∞ do not commute.

For spin-unpolarized 2DEG in Hartree atomic units, n=1/(πr_s²), β=r_s²/Θ,
k_F=√2/r_s, and the first square-cell reciprocal point is x_min=√(2π/N),
where x=q/k_F. Requiring βω_p(q_min)≪1 gives

N ≫ N_T = 16π r_s²/Θ⁴.

For (r_s,Θ)=(50,1), N_T≈125664; N=14–70 is far outside this thermal asymptotic
regime. Consequently the proposed practical scheme uses a full trial S(q),
retaining the crossover and the correlation peak.

### A second scale: static screening

The plasmon inequality is necessary for the thermal long-wavelength expansion,
but is not sufficient at high density/high temperature. In the classical
Debye-Hückel limit S(q)≈q/(q+q_D), q_D=2πne²β. Requiring q_min≪q_D gives,
in the same 2DEG units,

N ≫ N_D = π Θ²/r_s².

For (r_s,Θ)=(1,4), N_D≈50.3, so N=34 is not yet in the linear-screening
regime even though its plasmon thermal scale N_T is small. The negative
quadratic term of q/(q+q_D) then reduces the correction below k_BT/(2N),
as seen in the full reference-model calculation. In an interacting quantum
liquid the corresponding static scale involves the proper susceptibility K,
not necessarily the classical Debye value. Both comparisons are diagnostics,
not a universal finite-N error bound.

### Exact crossover in the Debye-Hückel mesh model

For the classical trial form $S_{\rm DH}=q/(q+\kappa)$ with
$\kappa=2\pi n e^2\beta$, the Ewald-regulated mesh defect has a simple
positive-mixture representation. With $\lambda=\kappa L$,

$$
\frac{\Delta_N[S_{\rm DH}]}{k_BT/(2N)}
=1-\frac{1}{2\pi}\int_0^\infty e^{-s} H(s/\lambda)\,ds,\qquad
H(y)=\sum_{\mathbf m\in\mathbb Z^2\setminus\{0\}}
\frac{y}{(y^2+|\mathbf m|^2)^{3/2}}.
$$

This benchmark uses the common-regulator defect of $u S_{\rm DH}$.
Taken separately, the integral and sum of $u(S_{\rm DH}-1)$ have a
logarithmic ultraviolet divergence, so the trial form gives a mesh
benchmark rather than a model for the absolute liquid energy.

To derive the formula, write
$uS_{\rm DH}=2\pi e^2\int_0^\infty e^{-\kappa t}e^{-tq}\,dt$.
The transform of $e^{-tq}$ at $R>0$ is
$t/[2\pi(t^2+R^2)^{3/2}]$. Apply the zero-excluded Poisson formula to
each exponential and integrate with $s=\kappa t$. The image sum exists
for every $\kappa>0$ since the integrated images are bounded by
$e^2/(\kappa^2 R^3)$.

For a square, $0<H(y)<2\pi$ at all $y>0$. To see the upper bound,
first use $\sum_{\mathbf m\ne0} e^{-a|\mathbf m|^2}<\pi/a$ for $a>0$.
When $a\ge\pi$, the geometric bound on each one-dimensional sum gives
$4e^{-a}/(1-e^{-a})^2<\pi/a$. For $a<\pi$, apply Gaussian Poisson
summation with dual parameter $\pi^2/a>\pi$. The same comparison then
holds for $e^{-tq}$ by its representation as a positive mixture of
$e^{-w q^2}$ with weight $t e^{-t^2/(4w)}/(2\sqrt\pi\,w^{3/2})$.
Poisson summation of $e^{-tq}$ implies $H(t/L)<2\pi$.
The Gaussian regulator sends $w$ to $w+\eta$. The integral minus the
zero-excluded sum of each normalized Gaussian is between zero and $1/A$,
so the $e^{-\kappa t}$ mixture also justifies removing the regulator by
dominated convergence. The same defect of $e^{-tq}e^{-\eta q^2}$ is bounded
by its integral, which is at most $1/(2\pi t^2)$ in the stated Fourier measure.

Consequently the leading thermal term overestimates the Debye-Hückel
mesh defect for every square-cell size. At small $\kappa$ and fixed $L$,
the bounds $1/A$ and $1/(2\pi t^2)$ allow the $t$ integration with
$\kappa=0$. The regulated defect of $u$ is $-\xi_A/2$, so the ratio
approaches $-C_M\lambda/(2\pi)+o(\lambda)$. At large $\lambda$ it approaches
$1-Z_\square(3/2)/(2\pi\lambda)+O(\lambda^{-3})$.
[Benchmark quadrature](results/debye_mesh_check.json)

## Numerically convenient square-cell form

All code returns E=r_s v in Hartree atomic units. Define
x_m=√(2π/N)|m|, m∈Z²\{0}, C_M=−3.900264920001956.
Then

E_∞[S_*] = (1/√2) ∫_0^∞[S_*(x)−1]dx,
E_N[S_*] = (1/(√2N)) Σ_{m≠0}[S_*(x_m)−1]/x_m + C_M/(2√(πN)).

For the square cell, ξ_A=e² C_M/L. Splitting the Gaussian representation of
1/r at Ewald parameter α/L gives the dimensionless form

```text
C_M = sum_(m != 0) [ erfc(alpha |m|) + erfc(pi |m|/alpha) ] / |m|
      - 2 alpha/sqrt(pi) - 2 sqrt(pi)/alpha.
```

The real-space sum is the short part and the reciprocal sum is its long-part
complement. The two constant terms remove the long-part self interaction
and the short-part uniform-background mode, respectively. The numerical
check varies α to verify the normalization.

Repeated radii have their exact lattice multiplicities. They must not be
replaced by equally weighted radial samples.

The implementation joins a plasmon reference to tabulated HNC/STLS/RPA curves
by a cubic spline of the residual, with S(0)=0 and the exact derivative
S'(0)=Θ/(√2r_s). The reference uses

S_ref(x) = x²/[w(x)tanh(w(x)/(2Θ))],
w(x)=sqrt(x⁴+2√2 r_s x).

This reference is an interpolation device, not the RPA response. An explicit
x^(-3) tail closes the integrals. Its integral and infinite lattice sum are
analytic; Z_square(2)=4ζ(2)Catalan. Variation of interpolation and tail choices
is required to assess systematic error.

## Present empirical evidence and its limits

The public RODARE datasets provide structure factors, pointwise error bars and
dielectric curves, but no independently tabulated interaction energies or
cross-mode covariance matrices. A finite-window comparison is implemented as

Ehat_N=E_N[S_*]+(1/(√2N))Σ_m d_m W(x_m)[S_N(x_m)−S_*(x_m)]/x_m,

using only measured radial shells and a common smooth window W for each size
pair. Therefore Ehat_N is a model-assisted reconstruction, not a direct energy
measurement. Above the window the model is assumed. Smaller windows and other
reference theories test sensitivity but cannot prove the omitted residual zero.

The diagonal-error estimate assumes independent radial modes. The reported
sum of absolute weighted marginal errors is an upper bound on the standard
deviation under arbitrary within-run mode correlations (if the input bars are
standard errors). Neither quantity bounds unknown systematic error. Between-run
independence is assumed when combining the two cell sizes.

The direct ISHTAR tests at (r_s,Theta)=(10,4) show a reduced size shift at both
P=40 and P=80. At (30,1), the same HNC mesh correction overshoots from the
N=14 anchor to N=54 and N=70. The N=34 anchor still leaves a resolved residual
at N=70 at the nominal 95% level. The 14-to-34 difference persists under
P doubling. The measurements, their covariance treatment and the frozen
predictions are in `direct_validation.md` and `results/direct_validation.json`.

## Sources actually inspected

- Physics Commons join.txt and the current founding catalogue, saved in sources/.
- F. Kalkavouras et al., arXiv:2601.14989v2, especially Eq. (11), Eq. (14), and outlook.
- T. Dornheim et al., arXiv:2607.11406v1, especially Eqs. (2)–(4), Sections III A–B.
- RODARE DOI 10.14278/rodare.4982 (26 August 2026), all deposited files.
- RODARE DOI 10.14278/rodare.5025 (16 September 2026), all deposited files.
- ISHTAR source at GitLab commit 7ded456da30e2e14896c185f7aff7a4c5c65d213,
  including the 2D Ewald Hamiltonian and energy estimator.

The openai/math README and catalogue were inspected. No result from its
unverified manuscripts is needed or assumed here.

## Conditional refinement from compressibility and nonzero Matsubara modes

Suppose the static proper response has a finite limit such that
χ(q,0)=−[u(q)+K+o(1)]^(-1), where K=(∂μ/∂n)_T is the inverse
neutral-system density susceptibility (K=1/(n²κ_T) with the usual isothermal
compressibility). At a fixed nonzero Matsubara frequency, the continuity
equation relates the density response to the longitudinal current response,
including the diamagnetic term n/m. In this Galilean-invariant system the
uniform current is proportional to conserved momentum, so its paramagnetic
response at nonzero Matsubara frequency vanishes. If the finite-q response
has this limit, χ(q,iω_l)=−nq²/(mω_l²)+o(q²) for fixed l≠0.
The positive-frequency spectral weight
`w_q(ω) = −Im χ^R(q,ω)/π` is nonnegative. Its f-sum is
`2∫_0^∞ ω w_q(ω) dω = nq²/m`. The spectral representation of
`−χ(q,iω_l)` inserts the denominator `ω²+ω_l²` in that integral,
so `0 ≤ −χ(q,iω_l)/q² ≤ n/(mω_l²)` for l≠0. The bound is summable
at fixed positive temperature. In the fluctuation-dissipation sum
S(q)=−Σ_l χ(q,iω_l)/(nβ), expanding the static denominator and applying
dominated convergence to the nonzero terms gives

b = βℏ²/(12m) − K/[nβ(2πe²)²].

Indeed Σ_{l≠0}1/ω_l²=β²ℏ²/12. The first term is quantum and universal;
the second is the static compressibility term. Consequently a pure plasmon
interpolation cannot generally supply the correct next correction coefficient.
A measured static susceptibility or an independently accurate equation of
state can constrain it. This refinement is conditional on the stated regularity
and response assumptions; it is not inferred from the single asymptotic law in
the problem statement alone.

## A further limitation of the deposited radial data

The current public ISHTAR function create_k_vectors_2D selects one wavevector
for each distinct magnitude. It does not measure every inequivalent direction
at that magnitude. A square finite cell has D4 symmetry, not continuous
rotational symmetry: vectors (0,5) and (3,4) share a length but need not share
S_N. Assigning a full radial-shell multiplicity to one representative therefore
introduces a further isotropy assumption. The public-data comparisons are
useful diagnostics, not exact reconstructions of the total finite-cell energy.
The direct energy estimator avoids this assumption, which is another reason
the independent simulations are part of the required validation.

## Relation to prior work

Dornheim and Vorberger, *Overcoming finite-size effects in electronic structure
simulations at extreme conditions*, J. Chem. Phys. 154, 144103 (2021),
DOI 10.1063/5.0045634, arXiv:2101.11364, distinguish quadrature and intrinsic
structure-factor errors and give a trial-S sum–integral correction in Eq. (20)
for 3D. The construction here applies that established principle to u(q)=2πe²/q
in 2D, supplies the finite-temperature leading term and square-cell implementation,
and tests actual 2D data. The general sum–integral idea is not a novel claim.

The official Hugging Face task was retrieved and read. It confirms that there is
no machine checker, no additional source cutoff, and that all physical validation
must be reproducible for expert review.

### Tail audit caution

Several tabulated HNC/STLS curves approach 1 from above at x=20. A matched
x^-3 continuation then has a negative tail coefficient, incompatible with the
usual nonnegative-contact Coulomb cusp coefficient if interpreted as an exact
physical structure factor. These curves are used only as trial quadrature
models. The sensitivity audit includes truncation at x=10/15/20 and both zero
and nonnegative-coefficient tails. Those choices change Δ_N much less than
the present Monte Carlo uncertainty; this does not establish an exact physical tail.

### Origin and noninteracting limit

S(0)=0 in the interpolation means the limit of the connected thermodynamic
structure factor at nonzero q approaching zero. It does not replace the actual
canonical density mode ρ_0=N, whose background cancellation excludes it from the
Ewald sum. Likewise the e²-independent thermal correction is an asymptotic result
at fixed nonzero coupling; taking e²→0 first removes the interacting screening
region and does not leave a spurious interaction energy k_BT/(2N).

## Zero-temperature connection and additional prior art

The 2D zero-temperature exponent is established prior work. Drummond, Needs,
Sorouri and Foulkes, *Finite-size errors in continuum quantum Monte Carlo
calculations*, Phys. Rev. B **78**, 125106 (2008), arXiv:0806.0957v2,
Sec. VII A, Eq. (59), derive the Ewald quadrature correction for
`S(q) = gamma q^(3/2) + O(q^2)`. For a square cell, direct Fourier transformation
in our normalization gives

`Delta v = C_square e^2 gamma / A^(5/4) + O(A^(-3/2))`,

`C_square = -sqrt(2) Gamma(5/4)/Gamma(-1/4) Z_square(5/4)
          = 3.985010481627820818...`.

The cited paper prints the approximate square coefficient 3.9852. Its general
Eq. (59), rather than a copied density-specialized expression, is the comparison
made here. In atomic units our plasmon formula has
`gamma = r_s/(2 sqrt(2))`, so the corresponding reduced per-particle correction is

`r_s Delta v = C_square / [2 sqrt(2) pi^(5/4) sqrt(r_s) N^(5/4)]`.

`check_zero_temperature.py` checks the Fourier coefficient against a separate
Gaussian-regulated sum/integral calculation, including the next q^2 term. This
confirms the convention and crossover interpretation; it does not add a
finite-temperature physical validation point.

An erratum is indexed at Phys. Rev. B **90**, 159901 (2014), DOI
10.1103/PhysRevB.90.159901. Its landing page was inspected, but its full text was
not accessible through the attempted publisher routes. No statement about its
specific corrections is relied on here.

A more recent scope check read Azadi et al., *Good-Gamma Numbers: A
Shell-Optimized Route to the Thermodynamic Limit in Quantum Monte Carlo
Calculations of the High-Density Two-Dimensional Electron Gas*,
arXiv:2610.27761v1 (20 October 2026). Its calculations concern HF/VMC/DMC in the
high-density rs=1--4 Fermi-liquid regime and selection of particle numbers.
It supplies relevant ground-state extrapolation context, but not the present
finite-temperature signed-PIMC energy validation. This targeted check is not
an exhaustive search and establishes no novelty claim.

## Regulated derivation of the mesh defect

Here is a derivation that makes the self term cancellation explicit. Write
`u_eta(q)=2*pi*e^2 exp(-eta*q^2)/q`, and use its inverse Fourier transform to
regularize both the periodic pair potential and the infinite-space potential.
The same-convention self/background constant is

`xi_A = lim_(eta->0+) [(1/A) sum_(G!=0) u_eta(G)
                      - integral d^2q/(2*pi)^2 u_eta(q)]`.

Insert this expression into the definition of Delta. The two terms containing
`-1` cancel xi_A/2 exactly; thus, in this regulated sense,

`Delta_N[S] = (1/2) lim_(eta->0+)
  [integral d^2q/(2*pi)^2 u_eta(q)S(q)
   - (1/A) sum_(G!=0) u_eta(G)S(G)]`.

This form is not a prescription to numerically subtract two unregulated
ultraviolet divergences. The implemented formula instead uses the convergent
`S-1` integral, its convergent lattice sum, and the finite Madelung constant.

For a smooth rapidly decreasing radial cutoff chi equal to one near q=0,
separate `F(q)=u(q)S(q)` into `chi F` and its remainder. If the Fourier transform
of the remainder and of the higher-order part of chi F yields an absolutely
summable image remainder of order o(L^-3), Poisson summation gives

`integral F - (1/A) sum_(G!=0) F(G)
 = F(0)/A - sum_(R!=0) Fhat(R)`.

The integration measure and Fourier convention here are `d^2q/(2*pi)^2`
and `exp(i q.R)`. Since `F(0)=1/(n beta)`, the first term divided by two is
`1/(2 beta N)`. The next nonanalytic radial term is `2*pi*e^2*b*|q|`;
its transform away from R=0 is `-e^2*b/|R|^3`. This proves the stated
`+(e^2*b/2) sum |R|^-3` contribution. Smooth analytic radial terms do not
supply a competing algebraic term at this order under these assumptions.
The small-q slope alone does not imply the remainder condition; it is an
additional liquid-state regularity assumption, not a conclusion about all
possible functions with that slope.

One sufficient regularity condition is that the distribution
`F_rem(q) = F(q) - chi(q)[2*pi*e^2*a + 2*pi*e^2*b*|q|]`
has integrable third weak partial derivatives and the regulated Poisson
identity has the stated Abel limit. Integration by parts in the direction
of R and the Riemann–Lebesgue lemma give
`Fhat_rem(R) = o(|R|^-3)`. The directional bound follows uniformly by
expanding the directional derivative in the finitely many partial
derivatives. Summing over the square images then gives `o(L^-3)`.

For a merely asymptotic linear law with suitable image-sum remainder o(L^-2),
the same argument gives `Delta_N=1/(2 beta N)+o(N^-1)`. Neither version bounds
`Q_N[S_N-S]`.

### A bound on the mesh error from the reference model

Suppose the true and trial structure factors have the same linear coefficient
and respective quadratic coefficients $b$ and $b_*$. Write
$F_d(\mathbf q)=u(q)[S(q)-S_*(q)]$, $d=2\pi e^2(b-b_*)$, and fix any length
$\ell>0$. Subtract $d q e^{-\ell q}$ and define
$G(\mathbf q)=F_d(\mathbf q)-d q e^{-\ell q}$. Assume $F_d$ is continuous
and decays as $O(q^{-2-\varepsilon})$ with $\varepsilon>0$, and $G$ has
integrable weak derivatives of
order four. Define $D_4=\sup_{|\mathbf h|=1}\|\partial_{\mathbf h}^4G\|_{L^1(d^2q)}$.
Then on a square of side $L$,

$$
\left|(Q_N-I)[S-S_*]
      +\frac{e^2(b-b_*)}{2L^3}Z_\square(3/2)\right|
\le \frac{D_4}{8\pi^2 L^4}Z_\square(2)
   +\frac{9e^2 |b-b_*|\ell^2}{4L^5} Z_\square(5/2).
$$

Indeed, $F_d(0)=0$ and the mesh-model error is
$\tfrac12\sum_{\mathbf R\ne0}\widehat F_d(\mathbf R)$ in the Fourier convention
above. The angular integral or Hankel transform gives
$\widehat{e^{-\ell q}}(\mathbf R)=\ell/[2\pi(\ell^2+R^2)^{3/2}]$.
Differentiating with respect to $-\ell$ gives the transform of $q e^{-\ell q}$,
which equals $(2\ell^2-R^2)/[2\pi(\ell^2+R^2)^{5/2}]$.
For $s=(\ell/R)^2\ge0$, the difference from the leading transform after
multiplying by $2\pi R^3$ is
$1-(1+s)^{-5/2}+2s(1+s)^{-5/2}$, between zero and $9s/2$.
Integration by parts along $\mathbf R$ bounds the other transform by
$D_4/[(2\pi)^2R^4]$. Summing the two bounds gives the result.

Matching $b$ as well makes the right side $O(N^{-2})$ under the fourth-derivative
assumption. The bound applies to smooth enough differences between structure
factors. The tabulated splines and their tail joins were used for the direct
sum–integral calculation. The fourth-derivative norm of their difference from
the true structure factor is unmeasured, so the bound does not give a numerical
systematic error for the PIMC estimates.
[Reproducible transform check](check_mesh_model_error.py)

## Operational use and claims that require data

For an independent direct run, apply the deterministic Delta_N to its signed
interaction-energy ratio. Keep the reference model, origin and tail conventions
fixed across N. Predict a new cell M from a training cell N using

`v_M^pred = v_N + Delta_N[S_*] - Delta_M[S_*]`.

A weighted constant fit to several corrected training cells is an optional
variance-reducing extrapolation, and its full training weights must be frozen
before a prospective test. A corrected difference between two observed cells
is the raw difference plus a deterministic shift; they are not independent
random variables. Their shared covariance is retained in `validate_direct.py`.

An agreement at finitely many cells establishes empirical accuracy only at the
reported resolution and state points. A common remaining bias is unidentifiable
from those cells alone. The practical scheme therefore reports model and P
sensitivity, larger-cell prediction residuals, and the independent intrinsic
error term instead of asserting an unmeasured absolute thermodynamic error bound.
The direct comparisons and their current status are in `direct_validation.md`.

## Residual size dependence

The error identity permits an empirical second step. Write
`y_N(P) = r_s * (v_N(P) + Delta_N[S_*])` at a common imaginary time resolution
P. Approximate its remaining size dependence by

`y_N(P) = E_inf(P) + b_P/N`.

A sufficient asymptotic hypothesis at fixed temperature in the continuum
path limit is `S_N(G) - S(G) = B(G)/N + r_N(G)` with
`Q_N[B] -> I[B]` and `Q_N[r_N] = o(1/N)`. The intrinsic term then equals
`I[B]/N + o(1/N)`. It gives a reduced-energy residual coefficient
`r_s I[B]` for this fit, distinct from the coefficient of q² in S.
A trial structure factor with the exact slope and the Fourier remainder
conditions above contributes only `o(1/N)` to
the model term. This argument gives the functional form under those
hypotheses. The simulations need to test its relevance over accessible N,
where neither the plasmon expansion nor the asymptotic intrinsic expansion
is guaranteed.

In reduced units, calibrate the residual at two smaller cells of sizes
`N_a < N_b` with the same density, temperature and P:

`b_P = (y_a - y_b)/(1/N_a - 1/N_b)`,

`E_inf(P) = y_b - b_P/N_b`.

The net correction to `r_s v_N(P)` is then `r_s Delta_N[S_*] - b_P/N`.
For a larger cell M the predicted raw energy is
`E_inf(P) + b_P/M - r_s Delta_M[S_*]`. In a prospective comparison, the
same calibration is applied to the larger cell and the training cells.
Propagate the training errors through the linear fit before comparing
predicted and observed energies. Choosing the residual after observing
the first strong-coupling campaign requires fresh larger-cell simulations
to test it. Fits with residual proportional to `N^(-3/2)` and with raw
energies linear in `1/N` measure dependence on the modeling choice.
Agreement over the tested cells leaves the absolute bias of the extrapolated
intercept undetermined.

For $x_M=1/M$, the weights of the two-cell prediction are
$w_a=(x_M-x_b)/(x_a-x_b)$ and $w_b=1-w_a$. Put
$\delta_N=r_s\Delta_N[S_*]$. The additional term compared with linear
extrapolation of the raw energy is $w_a\delta_{N_a}+w_b\delta_{N_b}-\delta_M$.
This term vanishes for every correction affine in $1/N$. In particular the
thermal term plus a fitted $1/N$ residual yields the same raw prediction
as a raw linear fit at a fixed state and $P$. The reference mesh can change
that prediction through its curvature across the three sizes.

In the exact time limit, write $y_N=E_\infty+B/N+R_N$. With
$\rho=N_b/N_a>1$, the fitted intercept error is exactly
$(\rho R_{N_b}-R_{N_a})/(\rho-1)$. If the bare energies have a thermodynamic
limit and the trial mesh correction vanishes, then $R_N\to0$. For size
pairs with $\rho$ bounded away from one, the intercept converges because
its extrapolation weights are bounded. Under the integrated intrinsic
expansion and matched-slope mesh conditions above, $R_N=o(1/N)$ and the
intercept error is $o(1/N_a)$. More generally, if $|R_N|\le cN^{-\nu}$ at
both sizes, then the error is bounded by
$c N_a^{-\nu}(1+\rho^{1-\nu})/(\rho-1)$. Using the fixed-cell time limit
below gives an iterated limit, with $P\to\infty$ for each pair before
increasing the sizes. No exchange of limits is required.

## Fixed-cell limit of the primitive time action

At fixed $N$ and $\beta>0$, the primitive path integral for the exact periodic
Hamiltonian converges for the interaction energy, including its Coulomb
singularity. Let $W(X)$ be the total Ewald energy on the configuration torus.
It is bounded below by a finite $W_{min}$, continuous off particle
coincidences, and integrable in absolute value. Each coincidence contributes
a $1/r$ singularity integrated against the two-dimensional relative measure
$r\,dr\,d\varphi$. The Madelung term is constant on this torus.

Let $K_\beta$ denote the periodic free heat kernel for all $N$ particles.
For each permutation $\pi$ within the two spin sectors, the primitive trace
term integrates $K_\beta(X,\pi X)$ over $X$ with a Brownian-bridge weight

$$
\exp\!\left[-\frac{\beta}{P}\sum_{j=0}^{P-1}
 W(X(j\beta/P))\right].
$$

The interaction-energy numerator inserts $W(X)$ by cyclic invariance.
The relative process of each pair before conditioning is two-dimensional
Brownian motion. Starting away from zero, it almost surely avoids each
point of the image lattice. For example, the probability of hitting a
disk of radius $\epsilon$ before exiting a concentric disk of radius $R$,
from radius $r$ between them, is $\log(R/r)/\log(R/\epsilon)$, which tends
to zero. The bridge has the same avoidance on every interval ending strictly
before $\beta$ by absolute continuity. Both endpoints have distinct particle
coordinates for almost every initial configuration. Taking the finite union
over pairs shows that on almost every bridge the interaction is continuous
along the path and its time Riemann sum converges.

The denominator integrand is bounded by $\max K_\beta\,e^{-\beta W_{\min}}$.
For the numerator, multiply that bound by $|W(X)|$. Dominated convergence
therefore applies to each permutation's two integrals. The Feynman–Kac
formula identifies their limits with the exact thermal trace terms. One can
first cap $W$ from above for that identification and use the same dominators
to remove the cap. Summing the finite signed permutation expansion gives a
positive fermionic partition function in the limit, so the ratio converges
to $v_N$ after division by $N$. This fixed-cell argument gives no rate in $P$
or uniformity in $N$. [Feynman–Kac formula on the torus](https://archive.math.arizona.edu/faris/talks/FKac.pdf)

### Image cutoff in the kinetic factors

The simulations use one cell of Gaussian images in each direction on
either side of the central cell (`n_boxes=1`). For the single-slice kinetic
factor, put $a=L^2/(2\tau)$ with $\tau=\beta/P$ in atomic units. In one
direction the displacement $d$ in units of $L$ is in $[-1,1]$. The terms
with $|j|\le 1$ include the nearest image, of weight at least $e^{-a/4}$.
The omitted weights sum to at most
$2\sum_{j\ge2}e^{-a(j-1)^2}\le 2e^{-a}/(1-e^{-3a})$.
Thus the omitted to retained one-dimensional ratio is at most
$\epsilon=2e^{-3a/4}/(1-e^{-3a})$. For each positive path weight the full
to truncated kinetic weight ratio is at most $(1+\epsilon)^{2NP}$.
In these simulations $a=\pi N\Theta P/2\ge 560\pi$, so the one-slice
kernel cutoff is negligible on the scale of the energy comparisons. The
bound concerns the sampled kinetic factors. Longer propagators used in
update proposals are distinct. Fermionic sums also involve cancellations.
