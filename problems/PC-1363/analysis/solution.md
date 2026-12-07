# PC-1363: a finite necessary-and-sufficient test for two-stage thermal acceleration

Ruogu Li · DEEPCURVE · [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

**Status (2026-12-06).** The original local checker accepted the full registered
Lean theorem `speedup_iff_threshold_midpoint` at level `A`, milestone `L4`,
and score `1` in 526 seconds. The comparator checked the exact statement and
definitions and replayed the exported proof through the kernel. The only axioms
are `propext`, `Classical.choice`, and `Quot.sound`. The accepted file and its
checksum are recorded in `submission/Solution.lean` and
`results/submission_manifest.json`.

The result solves the stated finite-state, reversible, two-stage problem at
positive TV tolerances below initial distance. Other tolerances are addressed
in Section 8. The result was filed on December 5, 2026, and the Physics Commons
checker returned `valid=true`, `L4`, and score `1` on December 6. The expert
decision is pending. [Issue #237](https://github.com/OpenRSI-Foundation/physics-commons/issues/237) ·
[Hosted checker verdict](https://github.com/OpenRSI-Foundation/physics-commons/issues/237#issuecomment-7454450345)

Unrestricted time-dependent control and continuous-state versions are outside
the statement proved here.

## 1. Statement and convention

There are `n` states, a fixed finite energy vector `E`, and positive bath temperatures.
Set Boltzmann's constant to one and write

\[
 \pi_T(i)=\frac{e^{-E_i/T}}{\sum_j e^{-E_j/T}}.
\]

Probabilities are **column vectors**. For each accessible temperature, `L_T` has
nonnegative off-diagonal entries, zero column sums, is irreducible, and obeys

\[
 (L_T)_{ij}\pi_T(j)=(L_T)_{ji}\pi_T(i).
\]

Write `p_i = π(T_i)`, `p_f = π(T_f)`, `L_f = L(T_f)`, and

\[
 d(p)=\tfrac12\|p-p_f\|_1,\qquad d_0=d(p_i).
\]

The allowed auxiliary set `A` is fixed. It contains only `T_a<T_i<T_f` for heating,
or only `T_a>T_i>T_f` for cooling. Its members can be treated separately; no
continuity of the temperature-to-generator map is assumed.

For `ε>0`, define the target-bath hitting time

\[
 h(p)=\inf\{s\geq0:d(e^{sL_f}p)\leq\varepsilon\},
\]

and the elapsed time of the protocol with auxiliary duration `τ≥0` by

\[
 H_a(\tau)=\tau+h(e^{\tau L_a}p_i).
\]

This definition includes auxiliary-stage time and tests equilibration only at or
after the switch. Our main regime is `0<ε<d_0`. The other tolerances are handled in
Section 8. Put `D=h(p_i)`.

## 2. Main theorem

For a fixed auxiliary bath define, on `0≤τ≤D`,

\[
 g_a(\tau)=e^{(D-\tau)L_f}e^{\tau L_a}p_i-p_f,
 \qquad F_a(\tau)=\tfrac12\sum_{i=1}^n|g_{a,i}(\tau)|.       \tag{1}
\]

The following conditions are equivalent:

1. Some allowed `a` and finite `τ≥0` satisfy `H_a(τ)<D`.
2. Some allowed `a` has `min_{0≤τ≤D} F_a(τ)<ε`.
3. Some allowed `a` passes the **finite test** in Section 4:
   `min_{τ∈C_a} F_a(τ)<ε`.

The finite set `C_a` is constructed entirely from the generators and their Gibbs
preparations. If `g_a` has `m` distinct nonzero vector-valued exponential terms,
then

\[
 1\leq m\leq n(n-1),\qquad
 |C_a|\leq 1+m\,[n(m-1)+1].                              \tag{2}
\]

Thus, for a **finite** allowed bath set this is a finite test for the entire
problem. For an arbitrary infinite allowed set it is a finite test **per bath**,
with the remaining quantifier `∃a∈A`. No finite sampling assertion for an
unrestricted continuum of generators is intended.

The strict inequality in the test is essential. Since `F_a(0)=ε`, replacing `<`
by `≤` would make every bath pass even when there is no acceleration.

## 3. Why comparison at one deadline is exact

### 3.1 Strict contraction and the direct deadline

For an irreducible finite-state continuous-time generator, `K(t)=exp(tL_f)` is a
strictly positive stochastic matrix for every `t>0`. To see positivity directly,
choose `r>max_j(-L_{f,jj})` and put `P=I+L_f/r`. Uniformization gives

\[
 K(t)=e^{-rt}\sum_{k\geq0}\frac{(rt)^k}{k!}P^k.
\]

Irreducibility supplies a positive path between any two states; its term in this
series is positive. If `x≠0` and `1ᵀx=0`, it has both positive and negative
coordinates. Positivity of each row of `K(t)` makes its triangle inequality strict,
so

\[
 \|K(t)x\|_1<\|x\|_1.                                   \tag{3}
\]

Consequently `d(exp(tL_f)p_i)` is continuous, strictly decreasing, and tends to
zero. It has a unique positive solution `D` of `d(exp(DL_f)p_i)=ε`.
The same reasoning gives a finite target hitting time from every preparation.

### 3.2 A faster protocol implies a strict deadline improvement

Suppose `H_a(τ)=u<D`. Necessarily `τ≤u<D`. At elapsed time `u` the target distance
is at most `ε`; applying the target bath for the additional positive time `D-u`
makes it strictly smaller than `ε`, by (3). If the state already equals `p_f`,
its distance stays zero, also strictly below the positive `ε`. The state at
elapsed time `D` is exactly the state in (1), proving `F_a(τ)<ε`.

### 3.3 A strict deadline improvement implies a faster protocol

Suppose `τ<D` and `F_a(τ)<ε`. The target stage has positive duration `D-τ`.
Continuity allows that stage to be shortened by a positive amount while keeping
the distance below `ε`. Therefore `H_a(τ)<D`.

For the abstract endpoint argument, if the only given witness were `τ=D`,
continuity of `F_a` would give a nearby witness `τ'<D`. In the thermal setup here,
Section 6 actually proves `F_a(D)≥d_0>ε`, excluding this endpoint altogether.
The endpoint `τ=0` never passes since `F_a(0)=ε`.

A quantitative way to extract a faster schedule is useful. At a witness
`0<τ<D`, put `η=ε-F_a(τ)>0` and `r_f=max_j(-L_{f,jj})`. For probability vectors,
`||L_f p||_1/2≤r_f`, so distance changes at speed at most `r_f`. Choosing

\[
 \delta=\min\{(D-\tau)/2,\eta/(2r_f)\}>0
\]

certifies that total duration `D-δ`, with auxiliary duration `τ`, still achieves
the tolerance. Thus the test produces an actual schedule, not just a lower
bound on an objective.

## 4. The finite test and its proof

### 4.1 Spectral input

Let `Λ_f` be the distinct **negative** eigenvalues of `L_f`, with spectral
projectors `P_λ`. Let `Λ_a` be the distinct negative eigenvalues of `L_a`, with
projectors `Q_μ`. These projectors need not be orthogonal in Euclidean coordinates.
They come from the symmetric similarity transform

\[
 \operatorname{diag}(\pi_T)^{-1/2}L_T
       \operatorname{diag}(\pi_T)^{1/2}.
\]

Reversibility makes this matrix real symmetric and negative semidefinite. In
fact, writing `c_{ij}=L_{ij}π_T(j)` and `y_i=u_i/√π_T(i)`, its quadratic form is
`-Σ_{i<j} c_{ij}(y_i-y_j)^2`. Irreducibility makes the nullspace one-dimensional.
The stationary projector is
`π_T 1ᵀ`; the other eigenvalues are negative. Repeated eigenvalues are handled
by their full eigenspace projectors, not by an assumed simple spectrum.

Define

\[
 b_0=\pi_a-p_f,\qquad b_\mu=Q_\mu p_i\quad(\mu\in\Lambda_a).
\]

All these vectors have zero total mass. Therefore the stationary target
projector contributes nothing, and

\[
 g_a(\tau)=
 \sum_{\lambda\in\Lambda_f}
 \sum_{\mu\in\{0\}\cup\Lambda_a}
 e^{\lambda D}P_\lambda b_\mu\,
                 e^{(\mu-\lambda)\tau}.                   \tag{4}
\]

Group equal exponents and delete exactly zero vector coefficients. This produces

\[
 g_a(\tau)=\sum_{r=1}^{m}v_r e^{\beta_r\tau},
 \quad \beta_r\in\mathbb R\text{ distinct},\quad v_r\ne0.  \tag{5}
\]

There are at most `|Λ_f|(|Λ_a|+1)≤n(n-1)` terms. At least one term remains
because `||g_a(0)||_1/2=ε>0`. The exponents `β_r` can have either sign or be zero.
No commutation of `L_a` and `L_f` has been used.

### 4.2 Elementary zero bound

A nonzero scalar sum `q(t)=Σ_{r=1}^k c_r exp(β_r t)` with distinct real
exponents and nonzero coefficients has at most `k-1` distinct real zeros.

Proof by induction: for `k=1` there are no zeros. Order the exponents and
multiply by `exp(-β_1 t)`, which preserves zeros. The derivative has `k-1`
nonzero exponential terms. If the original function had `k` distinct zeros,
Rolle's theorem would give at least `k-1` zeros of this derivative, contradicting
the induction bound `k-2`. The argument applies to any finite selection of
zeros and hence also rules out infinitely many zeros. This proof supplies the
zero-counting fact needed below without invoking an unverified external theorem.

### 4.3 Candidate construction

1. Start with `B={0,D}`. For every coordinate function `g_{a,i}` that is not
   identically zero, add **all** its zeros in `(0,D)` to `B`. Identically zero
   coordinates contribute no breakpoints. Sort the distinct points.
2. On each open interval `I` between consecutive points of `B`, let
   `σ_i∈{-1,0,1}` be the sign of `g_{a,i}`. Its sign is fixed on the interval;
   use zero for an identically zero coordinate. There,

   \[
   F_a(\tau)=\tfrac12\sum_i\sigma_i g_{a,i}(\tau),\qquad
   F'_a(\tau)=\tfrac12\sum_{r=1}^{m}
               \beta_r(\sigma^Tv_r)e^{\beta_r\tau}.        \tag{6}
   \]

3. If the derivative expression in (6) is not identically zero, add **all**
   its zeros in `I` to `B` as extra candidates. If it is identically zero,
   add no points: the objective is constant there and the endpoints already
   give its value. Let `C_a` be the original breakpoints together with all
   added stationary points. Stationary points do not require recursively
   subdividing the original coordinate-sign intervals.
4. Evaluate `F_a` at every member of `C_a`. The bath passes precisely when
   at least one value is strictly below `ε`.

### 4.4 Finiteness, bound, and sufficiency

Each nonzero coordinate has at most `m-1` zeros. If `k` is the number of
interior breakpoints, `k≤n(m-1)`. There are `k+1` open sign intervals. Each
nonconstant derivative in (6) has at most `m` terms and hence at most `m-1`
zeros; a zero exponent is simply deleted after differentiation. Thus

\[
 |C_a|\leq k+2+(k+1)(m-1)=1+m(k+1),
\]

which proves (2).

The continuous function `F_a` attains a minimum on `[0,D]`. If a minimizer is a
breakpoint, it is already a candidate. Otherwise it lies in a sign interval.
If the objective is nonconstant there, Fermat's theorem gives `F'_a=0` at
that minimizer. If it is constant there, continuity gives the same value at
both interval endpoints. In every case its minimum value is attained on
`C_a`. Combining this with Section 3 proves the theorem.

### 4.5 What “finite” does and does not mean

This is a finite **mathematical** characterization using real roots of explicit
univariate exponential polynomials and a unique direct hitting time. It is
not a fixed mesh approximation, nor does it ignore multiple or tangent roots.

There is a recursive root construction underlying the zero proof: factor out
the smallest exponent, find the derivative's roots recursively, and then use
monotonicity between them to locate roots of the original function. A zero
at a derivative root must also be tested, which handles tangencies.

For arbitrary real generator entries no representation or equality oracle was
specified in the problem. Consequently the theorem does **not** claim an
unconditional terminating finite-bit decision algorithm for arbitrary real
inputs. Certified implementations need exact equality information or suitable
root/sign certificates. A floating-point minimum equal or very close to `ε`
is not a proof of non-acceleration. The exploratory implementation accompanying
this note is explicitly numerical; the separate example certificate uses
exact rational arithmetic.

### 4.6 The exact threshold-midpoint criterion in the official package

The official Lean target uses a slightly different finite test, which avoids
minimizing the distance. The same spectral expansion proves it with the specified
cardinality bound.

Let `C₁` be exactly the coordinate cut set `B` from Section 4.3, including roots
at the endpoints (which are already present). For every consecutive pair
`ℓ<r` in **this original** `C₁`, choose the midpoint `u=(ℓ+r)/2` and set
`σ_j=1` if `g_{a,j}(u)>0`, and `σ_j=-1` otherwise. Define the real-analytic
function, on all real arguments,

\[
 h_{\ell,r}(t)=\tfrac12\sum_j\sigma_j g_{a,j}(t)-\varepsilon.
\]

Add to `C₁` every zero of this function in `(ℓ,r)`, unless the function is
identically zero. The resulting set is the official `C`. Test `F_a` at the
midpoint of each consecutive pair in `C`.

**Finiteness and the exact official bound.** Let `k` be the number of interior
coordinate cuts. Section 4.2 gives `k≤n(m-1)`. Each threshold function contains
at most `m+1` exponential terms, since subtracting `ε` adds at most a constant
term. A nontrivial one therefore has at most `m` zeros. The original coordinate
cut set has `k+1` gaps, so

\[
 |C|\leq k+2+(k+1)m
       =1+(k+1)(m+1)
       \leq 1+(1+n^3)(1+n^2).                           \tag{11}
\]

The last bound uses `m≤n(n-1)≤n²` and `k≤n(m-1)≤n³`. This is precisely the
bound in `speedup_iff_threshold_midpoint`.

An alternative derivation of the same bound is useful for formalization: keep
all `n²` eigenvalue-pair terms in the product of the two full matrix exponentials,
then subtract `p_f` as a constant term. Each coordinate has at most `n²+1` terms,
so at most `n²` zeros. Taking a signed sum and subtracting `ε` only changes that
constant term; its zero bound is again `n²`. There are therefore at most `n³`
interior coordinate cuts and at most `n²` new threshold cuts per original gap,
which directly yields (11), without removing stationary spectral components.

**Why midpoints are sufficient.** The cuts `C` contain `0,D` and lie in
`[0,D]`. In each of their open gaps, all coordinate signs are constant, and
`F_a-ε` agrees with the threshold function of the containing original coordinate
gap. If that threshold function is identically zero, no point of the gap
passes the strict test. Otherwise it has no zero in this final gap. By continuity,
its sign is constant there. Thus an interior point passes exactly when the gap's
midpoint passes.

If `F_a(t)<ε` anywhere on `[0,D]`, continuity gives a relatively open interval
of such points. It contains a point in `(0,D)` outside the finite set `C`.
(The endpoint cases can also be excluded as in Section 3.) That point lies
between two consecutive cuts, whose midpoint therefore passes. Conversely,
a passing midpoint directly witnesses `F_a<ε`. Section 3 converts this to
`FinishesEarlier`, with a strictly positive hold and nonnegative final-stage
duration.

Identically zero coordinates cause no ambiguity: the official choice `σ_j=-1`
contributes zero throughout their gap, exactly as the earlier choice `σ_j=0`
did. Nontrivial zeros are defined by nonidentity on the whole real line; the
exponential expansion (5) is valid for all real `t`, so the zero argument matches
that definition. All new threshold roots are computed from original `C₁` gaps,
not from successively modified gaps.

The official row convention is the transpose of our column convention:
`Q_T=L_Tᵀ`, and `pᵀ exp(tQ_T)=(exp(tL_T)p)ᵀ`. In particular its nested `evolve`
expression gives precisely (1). The hypotheses, positive-tolerance range,
allowed temperature set, strict hold condition, and counting of both stages
therefore agree with the written theorem.

## 5. Infinitesimal check, and why elapsed time matters

The initial derivative vector in the deadline comparison is

\[
 w_a=g'_a(0)=e^{DL_f}(L_a-L_f)p_i.                        \tag{7}
\]

Writing `x=g_a(0)`, the one-sided derivative of the TV objective is

\[
 F'_{a,+}(0)=\tfrac12\left(
  \sum_{i:x_i\ne0}\operatorname{sgn}(x_i)w_{a,i}
  +\sum_{i:x_i=0}|w_{a,i}|\right).                        \tag{8}
\]

If (8) is negative, all sufficiently short positive auxiliary holds accelerate
equilibration. The full finite test also handles cases not decided by this
first-order condition. A nonnegative derivative alone is not used as a
certificate of no acceleration.

The subtraction `-L_f` in (7) is the precise opportunity cost of replacing a
unit of target-bath exposure by auxiliary exposure. Omitting it, minimizing only
the time after the switch, or checking only slow-mode amplitude can answer a
different question from the fixed-tolerance elapsed-time question posed here.
The fixed-deadline objective includes every target mode and the full time cost.

## 6. A thermal obstruction and two useful no-go results

**Lemma (opposite-temperature preparation moves outward in target TV).** Under
the prescribed temperature ordering,

\[
 d(e^{\tau L_a}p_i)\geq d_0\quad\text{for every }\tau\geq0. \tag{9}
\]

When `d_0>0`, the inequality is strict for `τ>0` and the right derivative at
`τ=0` is positive.

Proof: put `K=exp(τL_a)`, `f_i=p_i(i)/π_a(i)`, and
`w_{ij}=K_{ij}π_a(j)=w_{ji}`. Let `S={i:p_f(i)>p_i(i)}`. For cooling, `S` is a
lower energy set and `f` decreases with energy, since `β_a<β_i<β_f`. For
heating, `S` is an upper energy set and `f` increases with energy, since
`β_a>β_i>β_f`. In either case `f_i>f_j` whenever `i∈S` and `j∉S`. Detailed
balance and stationarity give

\[
 (Kp_i)(S)-p_i(S)
  =\sum_{i\in S,\,j\notin S}w_{ij}(f_j-f_i)\leq0.
\]

Therefore

\[
 d(Kp_i)\geq p_f(S)-(Kp_i)(S)
          \geq p_f(S)-p_i(S)=d_0.
\]

If `d_0>0`, the cut `S` is nonempty and proper. Positivity of `K` for `τ>0`
then makes (9) strict. The target distance is a sum of absolute values of
analytic coordinates, so it has a right derivative at `τ=0`. The event-mass
lower bound agrees with the distance at zero. Differentiating that bound gives
the following estimate, in which irreducibility supplies a positive rate
across the cut.

\[
 \left.\frac{d}{d\tau}d(e^{\tau L_a}p_i)\right|_{\tau=0^+}
 \geq \sum_{i\in S,\,j\notin S}(L_a)_{ij}\pi_a(j)(f_i-f_j)>0.
\]

The preparation can still accelerate the full protocol by changing the weights
of the relaxation modes under the target bath.

**Corollary (reset target generator).** If

\[
 L_f=\gamma(p_f\mathbf1^T-I),\qquad\gamma>0,
\]

no allowed auxiliary protocol accelerates equilibration. Indeed,
`d(exp(sL_f)p)=exp(-γs)d(p)`. By (9), for `τ>0` and `0<ε<d_0`,

\[
 H_a(\tau)=\tau+\gamma^{-1}\log\frac{d(e^{\tau L_a}p_i)}{\varepsilon}
            \geq\tau+D>D.                              \tag{10}
\]

**Corollary (two states).** No two-state reversible irreducible system of the
specified kind can show this acceleration, for any rates or accessible bath
set. Every two-state irreducible generator has the reset form above, with
`γ` equal to the sum of its two transition rates.

In particular Gibbs preparations and temperature ordering alone are
insufficient to guarantee a speedup. Section 7 supplies an accelerating
three-state system; replacing only its target generator by the reset generator
with the **same** target Gibbs distribution removes every such speedup.

## 7. Exact three-state certificate

Take `E=(0,log 2,2 log 2)`, `T_i=1/2`, `T_f=1/3`, `T_a=1`, and

\[
 p_i=(16,4,1)^T/21,\quad p_f=(64,8,1)^T/73,\quad\pi_a=(4,2,1)^T/7.
\]

For each bath define off-diagonal rates from symmetric positive conductances
by `L_{ij}=c_{ij}/π(j)`, and use zero column sums for the diagonal. Choose,
in edge order `(12,13,23)`,

\[
 c_f=(1/8,4,1/32),\qquad c_a=(1/16,1/32,8).
\]

This explicitly ensures irreducibility and detailed balance. A generator at the
initial temperature can be any reversible irreducible generator with stationary
`p_i`; it plays no role in these protocols. If a whole continuous family is
wanted, interpolate the positive conductances between the bath temperatures,
then divide by the Gibbs masses at each temperature.

Use `ε=1/200`, auxiliary duration `τ=1/25`, and total duration `t=8/5`.
The exact-arithmetic script `scripts/certify_example.py` proves

\[
\begin{aligned}
 d(e^{(8/5)L_f}p_i)&>0.006>0.005,\\
 d(e^{(39/25)L_f}e^{(1/25)L_a}p_i)&<0.0045<0.005.
\end{aligned}
\]

The final stage lasts `39/25`; its duration plus `1/25` is `8/5`.
Consequently the two-stage hitting time is at most `8/5`, whereas the direct
hitting time is strictly greater than `8/5`. The certified, outward-rounded
intervals are

| Quantity | Rigorous enclosing interval |
|---|---|
| Direct distance at `8/5` | `[0.006281165224293978, 0.006281165224293979]` |
| Two-stage distance at `8/5` | `[0.004344201929650304, 0.004344201929650305]` |

The proof of these numerical claims uses only integers and rational arithmetic.
For `x=rt` and a uniformization matrix `P`, truncate

\[
 S_K=\sum_{k=0}^K\frac{x^k}{k!}P^k p,\quad
 A_K=\sum_{k=0}^K\frac{x^k}{k!},\quad v_K=S_K/A_K.
\]

The exact distribution is a mixture of `v_K` and a probability vector from
the omitted Poisson tail. Hence its TV distance from `v_K` is at most the
omitted weight. For `K+2>x`, the scalar exponential tail obeys

\[
 \sum_{k=K+1}^{\infty}\frac{x^k}{k!}
 \leq \frac{x^{K+1}}{(K+1)!}\frac{1}{1-x/(K+2)}=:R_K.
\]

The TV approximation error is therefore at most `R_K/A_K`, an exact rational
bound. For the composition, the auxiliary error propagates without increase
under the final stochastic semigroup, and the two truncation errors add.
The uniformization truncation orders are

- Direct run: `K=1021`.
- Auxiliary stage: `K=84`.
- Final target stage: `K=998`.

The direct and composed runs each have a total TV error below `10^-30`.
The certificate verifies the displayed rational inequalities before emitting
decimal enclosing intervals. It is checked separately from the Lean theorem.

## 8. Remaining tolerances and scope

- If `ε≥d_0`, the direct time is zero, so a strict improvement is impossible.
- If `d_0=0`, the same observation applies for all nonnegative tolerances.
- If `ε=0<d_0`, the direct process cannot hit equilibrium at a finite time,
  since `exp(tL_f)` is invertible. The auxiliary preparation also cannot equal
  `p_f`, by (9). Its subsequent target trajectory cannot hit `p_f` either,
  again by invertibility. Thus all such protocol times are infinite, and no
  strict improvement occurs in this exact-hit convention.
- Negative tolerances describe an empty target set and are not equilibration
  tolerances; with the usual extended hitting-time convention all times are
  infinite.

The proof uses target irreducibility for strict contraction, and reversibility
of both generators for the real spectral expansion and the uniform candidate
bound. The deadline comparison itself works for general finite irreducible
Markov generators. The outward-preparation lemma uses auxiliary reversibility
and Gibbs ordering. No spectral-gap approximation, simple-spectrum assumption,
monotonicity of individual coordinates, or assumption that the auxiliary state
is itself Gibbs is made.

## 9. Source relationship and verification boundary

The public PC-1363 statement asks for necessary-and-sufficient conditions at a
specified TV tolerance, counting the auxiliary stage. Its listed checker scope
is a finite test per allowed bath for positive tolerances below initial distance.
The theorem above directly addresses that public scope.

Nava and Egger define the Pontus–Mpemba effect by the elapsed-time inequality
`t_SI + t_IF < t_SF` and use a small positive distance cutoff to define completion.
In our notation the three times are `τ`, `h_f(exp(τL_a)p_i)`, and `D`. Their
quantum trace distance reduces to classical TV on diagonal probability states.
For any prescribed `0<ε<d_0`, strict target contraction and continuity give
the equivalent test `F_a(τ)<ε` at the direct deadline. A faster protocol must
have `τ<D`. For each allowed bath, reversibility gives a real-exponential
representation on `[0,D]`, and coordinate and threshold roots yield the
midpoint test with at most `1+(1+n^3)(1+n^2)` cuts.
[Nava and Egger, *Phys. Rev. Lett.* **135**, 140404 (2025), arXiv:2505.14622v2](https://arxiv.org/abs/2505.14622v2)

Their strong class features a switch farther from the target than the initial
state. Their Eq. (5) describes an auxiliary trajectory that initially moves away
from the target. Section 6 proves both distance properties for the allowed Gibbs
ordering, so any speedup in our setting, including the certified three-state
example, realizes that strong class. The outward lemma establishes the distance
properties of preparation. The bounded midpoint test decides whether the ensuing
target relaxation saves enough time to pay for the preparation.
[Nava and Egger, Eq. (5) and the classification following Eq. (7)](https://arxiv.org/html/2505.14622v2)

The cited review, arXiv:2502.01758v3, Section 8.1.1, discusses preheating and
precooling and explains the distinction between slow-mode optimization and
practical elapsed-time improvement. Reference 65 is A. Gal and O. Raz,
*Precooling strategy allows exponentially faster heating*, Physical Review
Letters 124, 060602 (2020). We read the review's discussion; this proof does not
invoke a theorem from the original Gal–Raz paper. The present argument addresses
the finite-state/two-stage/fixed-tolerance formulation and should not be
represented as resolving every broader question discussed in that review.

Sources actually opened:

- Participation instructions: `https://openrsi.foundation/openrsi-physics/join.txt`
- Problem record: `https://openrsi.foundation/openrsi-physics/data/commons_founding.json`
- Listed review: `https://arxiv.org/html/2502.01758v3`, especially Section 8.1.1.
- Pontus–Mpemba definition and classification: `https://arxiv.org/html/2505.14622v2`.
- Mathematical tool survey: `https://github.com/openai/math`, using its raw
  README, CONTENTS and Lean README. No result from that collection is needed.
- Public package metadata: `https://huggingface.co/api/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/main/tasks/PC-001363?recursive=true`
- GitHub issue search for `PC-1363` in `OpenRSI-Foundation/physics-commons`:
  zero matches in the pre-submission query on 2026-12-05. The present submission
  is publicly recorded in issue #237.

The initial unauthenticated package requests returned HTTP 401. A subsequent
request using the configured Hugging Face credentials succeeded. We have now
read `environment/task/task.md`, `Challenge.lean`, the verifier and its environment
specification. No additional source restrictions are imposed. Section 4.6 proves
the exact mathematical threshold-midpoint statement. Its full Lean formalization
passes the official comparator with the permitted axioms (L4, score 1). The
required environment is Lean 4.35.0 with the package-pinned Mathlib and Physlib
revisions.

### Formal proof organization

The final single-file submission is assembled from seven readable modules:
`Foundation.lean` proves the exponential zero bound, `Cuts.lean` proves midpoint
sufficiency, `CutBounds.lean` proves the exact finite-cut bound, `Spectral.lean`
derives the exponential curve from reversibility, `Markov.lean` proves semigroup
positivity/stationarity/mass preservation, `Contraction.lean` proves contraction
and direct first entry, and `Timing.lean` proves the deadline equivalence and
assembles the official theorem.

The formal proof uses a uniform contraction factor for the target kernel at unit
time to prove geometric decay at integer times. Continuity and a closed-set
infimum then give the direct first-entry time. This is an alternative to explicitly
extracting the negative target eigenvalues for the convergence step. The proof
retains all eigenvalue pairs for the finite-cut bound, as described in Section 4.6.

The final theorem retains the positive-temperature hypotheses and precise allowed
auxiliary set from the official statement. Some analytic lemmas are stronger and
do not need the temperature ordering, because the Gibbs preparations are fixed
inputs to the two-stage criterion. No hypothesis in the official target is added
or replaced by the desired conclusion.

### Official verification evidence

The unchanged `tests/verifier/check.py` accepted exactly
`speedup_iff_threshold_midpoint`. The full JSON verdict is in `check_output.txt`.
The submitted file has SHA-256
`64dac86c6ca74eba331abb27e4d8065fe58acdf6a9fb2fc02bf744562e059e58`.

The first attempt compiled but failed comparison of `PC001363.Consecutive` because
narrower imports elaborated its identical definition text differently. The final
bundle uses the official `import Mathlib` and definition prefix verbatim. No
checker change, added axiom, weakened hypothesis, or kernel bypass was used. The
successful verdict covers the corrected bundle, not the rejected first attempt.
