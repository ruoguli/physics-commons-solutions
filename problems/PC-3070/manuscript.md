# A flux-law obstruction to a thermodynamic formula for static discrete squared Wasserstein distance

Ruogu Li · DEEPCURVE · [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

Research note for Physics Commons PC-3070. Prepared 2026-12-05.

**Claim.** We prove the negative alternative in the public problem statement for a specified control and cost class. On the unit-edge path with three vertices, no endpoint-independent cost determined solely by the joint time distribution of the one-way probability fluxes can have optimized value equal to the static Kantorovich squared distance for every strictly positive endpoint pair. The proof identifies the entire set of attainable costs, so it applies to infima even when no optimizer exists. It does not exclude thermodynamic formulas outside this class.

**Verification status.** The original registered checker accepted `no_flux_law_representation`: `valid=true`, `score=1`, `milestone=L4`, using Lean 4.35.0, exact-type comparison, permitted-axiom checking, and kernel replay. See `check_output.txt` and `submission/Solution.lean`. The formal proof establishes the complete registered obstruction using the shorter two-copy argument in Section 5; the stronger equality-of-law-sets theorem in Sections 2–3 remains a written proof. Physics Commons accepted the submission with Machine-verified status on December 6, 2026. [Acceptance notice](https://github.com/OpenRSI-Foundation/physics-commons/issues/236#issuecomment-7454900394)

## 1. The question and the specified physical class

Write the vertices of the path as $0,1,2$, with edges $\{0,1\}$ and $\{1,2\}$, each of fixed length one. Consequently $d(i,j)=|i-j|$ independently of the transition rates. The target functional is

$$
K(p,q)=W_2(p,q)^2
=\min_{\pi\geq0}\left\{\sum_{i,j=0}^{2}(i-j)^2\pi_{ij}:
\sum_j\pi_{ij}=p_i,\quad\sum_i\pi_{ij}=q_j\right\}.
\tag{1}
$$

Fix an arbitrary prescribed duration $\tau>0$. Our admissible controls are deterministic, time-dependent Markov jump rates $k_{ij}(t)$ on the four oriented edges, positive almost everywhere and integrable on $[0,\tau]$. The controlled probability vector $\rho(t)$ is absolutely continuous, strictly positive on this closed interval, and satisfies

$$
\dot\rho_i(t)=\sum_{j\sim i}\bigl(\rho_j(t)k_{ji}(t)-\rho_i(t)k_{ij}(t)\bigr),
\qquad \rho(0)=p,\quad\rho(\tau)=q.
\tag{2}
$$

There is no uniform bound, shared across controls, on rate magnitude, energy differences, variation, or number of switches. No energy landscape, attempt frequency, or endpoint Hamiltonian is prescribed. This is the freely controlled class in which the following theorem is asserted. The theorem also holds if the class is restricted to positive, bounded, piecewise continuous rates with finitely many pieces, since the construction below preserves that class. The number of pieces is not fixed in advance.

The admissible set is nonempty for every positive endpoint pair. Take the straight population path $\rho(t)=p+(t/\tau)(q-p)$, constant net currents $J_{01}=(p_0-q_0)/\tau$ and $J_{12}=(q_2-p_2)/\tau$, and choose positive constant one-way fluxes with these differences by adding a positive background to both directions of each edge. Dividing by the positive populations gives bounded rates. Conversely, positive initial probabilities and integrable outgoing rates imply $\rho_i(t)\geq p_i\exp[-\int_0^t\sum_{j\sim i}k_{ij}(v)\,dv]>0$; the strict population condition is therefore consistent with the usual finite-rate Markov control class.

The rates obey local detailed balance with a single bath at any fixed inverse temperature $\beta>0$: both the energies and symmetric kinetic prefactors are free controls. On a tree this imposes no additional constraint on positive rates. Section 4 gives the explicit energies and prefactors and verifies instantaneous global detailed balance.

Define the full vector of one-way probability fluxes by

$$
f(t)=(f_{01},f_{10},f_{12},f_{21})(t),\qquad
f_{ij}(t)=\rho_i(t)k_{ij}(t).
\tag{3}
$$

Thus $k_{ij}$ denotes a rate **from** $i$ **to** $j$. The normalized joint time distribution of these four labeled fluxes is the measure

$$
\mu_f(B)=\frac1\tau\int_0^\tau\mathbf1_B(f(t))\,dt,
\qquad B\subset(0,\infty)^4\text{ Borel}.
\tag{4}
$$

This is a deterministic time distribution of ensemble probability fluxes, not the stochastic path law of individual jumps. It retains the joint instantaneous distribution, including correlations between edges, but does not retain the order in which values are visited. It is not the joint distribution at multiple times, and it does not include the time coordinate itself.

A cost in the class has the form

$$
\mathcal C_\tau[\rho,k]=\Phi_{G,d,\tau}(\mu_f),
\tag{5}
$$

where the same functional $\Phi_{G,d,\tau}$ is used for all endpoint pairs. It may be nonlinear, discontinuous, and extended-real-valued; no convexity, homogeneity, additivity, or existence of an optimizer is assumed. The fixed graph, fixed metric, and duration are allowed parameters. Explicit dependence on $p$, $q$, or the population path is excluded. The optimized value is

$$
V_\Phi(p,q)=\inf_{(\rho,k):p\to q}\Phi_{G,d,\tau}(\mu_f).
\tag{6}
$$

This includes costs formed from arbitrarily many integrals of functions of the full flux vector. For example, with one summand per undirected edge,

$$
\sigma(f)=\sum_{i<j,\ i\sim j}(f_{ij}-f_{ji})\log\frac{f_{ij}}{f_{ji}},
\qquad
 a(f)=\sum_{i<j,\ i\sim j}(f_{ij}+f_{ji}),
\tag{7}
$$

$$
 m(f)=\sum_{i<j,\ i\sim j}L(f_{ij},f_{ji}),\qquad
 L(x,y)=\begin{cases}(x-y)/(\log x-\log y),&x\ne y,\\x,&x=y.
 \end{cases}
\tag{8}
$$

Here $\sigma$ is the total irreversible entropy-production rate, $a$ is the dynamical activity, and $m$ is the dynamical state mobility used by Vu and Saito [1]. Thus the class includes arbitrary functions of $\int\sigma\,dt$, $\int a\,dt$, $\int m\,dt$, integrals such as $\int\sqrt{\sigma m}\,dt$, and their products and powers. Finiteness requirements or budgets expressed solely in terms of $\mu_f$ may also be imposed without changing the argument.

Medium entropy flow or heat alone need not be a flux-only observable: its rate involves $\log(k_{ij}/k_{ji})$, which depends additionally on $\rho$. Control work, population-dependent mobilities, multi-time statistics, and explicit time weights also lie outside the asserted class.

## 2. Main theorem

**Theorem.** For the controls above, let $p,q,r,s$ be strictly positive probability vectors with

$$q-p=s-r=: \delta.$$

Then the sets of attainable joint time distributions of the one-way flux vector are identical:

$$
\{\mu_f:(\rho,k)\text{ admissible from }p\text{ to }q\}
=
\{\mu_g:(\eta,\ell)\text{ admissible from }r\text{ to }s\}.
\tag{9}
$$

In particular, for **every** cost of form (5), the entire attainable cost sets are equal and

$$V_\Phi(p,q)=V_\Phi(r,s).\tag{10}$$

There is no cost of this form satisfying $V_\Phi(p,q)=W_2(p,q)^2$ for all strictly positive $p,q$ on the three-vertex path.

The first assertion is a statement about all admissible protocols, not a comparison between specially selected protocols. The last assertion follows from the exact endpoint examples in Section 5.

## 3. Proof: finite repetition preserves the law and permits a change of baseline

Take any admissible protocol $(\rho,k)$ from $p$ to $q$ and its flux vector $f$. Let $D$ be the fixed linear divergence map

$$D(f)=(-f_{01}+f_{10},\ f_{01}-f_{10}-f_{12}+f_{21},\ f_{12}-f_{21}).$$

Thus $\dot\rho=D(f)$ and $\int_0^\tau D(f(u))\,du=\delta$. Define

$$m_* = \min_{i}\{r_i,s_i\}>0,$$

and choose **one finite integer** $N$ with $1/N<m_*$. For $k=0,\ldots,N-1$ and $0\leq u\leq\tau$, set

$$t=\frac{k\tau+u}{N},\qquad
f^{(N)}(t)=f(u),
\tag{11}
$$

$$
\eta^{(N)}(t)=r+\frac{k}{N}\delta+\frac{\rho(u)-p}{N}.
\tag{12}
$$

The flux definition may be fixed arbitrarily at finitely many joining times; these values affect neither its law nor the dynamics almost everywhere. In words, repeat the whole original flux protocol $N$ times, each over an interval of length $\tau/N$, **without multiplying its flux amplitudes**.

**Endpoints and continuity.** Formula (12) gives $\eta^{(N)}(0)=r$ and $\eta^{(N)}(\tau)=r+\delta=s$. The two state formulas agree at every joining time because $\rho(\tau)-p=\delta$ and $\rho(0)-p=0$. Hence $\eta^{(N)}$ is absolutely continuous. Its coordinates sum to one.

**Strict positivity.** Since $u/\tau\in[0,1]$, both $\rho(u)$ and $p+(u/\tau)\delta$ are probability vectors. Consequently each coordinate of

$$\rho(u)-p-\frac u\tau\delta$$

lies in $[-1,1]$. Moreover,

$$
\eta^{(N)}(t)
=\underbrace{r+\frac t\tau\delta}_{(1-t/\tau)r+(t/\tau)s}
+\frac1N\left(\rho(u)-p-\frac u\tau\delta\right).
\tag{13}
$$

It follows, uniformly in $t$ and in the original protocol, that

$$\eta^{(N)}_i(t)\geq m_*-\frac1N>0.\tag{14}$$

This is the key reason for repeating the protocol. Simply translating the original population path can violate positivity.

**Dynamics and rates.** Away from joining times, differentiation uses $du/dt=N$ and gives

$$\dot\eta^{(N)}(t)=\dot\rho(u)=D(f(u))=D(f^{(N)}(t)).$$

Set

$$\ell_{ij}(t)=\frac{f^{(N)}_{ij}(t)}{\eta^{(N)}_i(t)}.\tag{15}$$

These rates are positive almost everywhere. By (14) and $f\in L^1$, they are integrable. They therefore define a valid finite-state time-inhomogeneous Markov jump process with state distribution $\eta^{(N)}$. More explicitly, the sum of all outgoing rates is dominated by an integrable deterministic function, ensuring nonexplosion; (2) is a linear ODE with integrable coefficients and a unique solution. For piecewise continuous original controls, the new rates are bounded and piecewise continuous with finitely many pieces. Section 4 verifies their detailed balance.

**Exact preservation of the joint time distribution.** For every bounded Borel function $H:(0,\infty)^4\to\mathbb R$,

$$
\begin{aligned}
\int_0^\tau H(f^{(N)}(t))\,dt
&=\sum_{k=0}^{N-1}\frac1N\int_0^\tau H(f(u))\,du\\
&=\int_0^\tau H(f(u))\,du.
\end{aligned}
\tag{16}
$$

Taking indicator functions proves $\mu_{f^{(N)}}=\mu_f$. The same integral identity holds for nonnegative measurable $H$, including infinite integrals.

We have transferred **every** feasible flux law from $(p,q)$ to $(r,s)$. Reversing the roles of the endpoint pairs gives the other inclusion in (9). Applying $\Phi$ gives equality of cost sets and hence of their infima in the extended real line. There is no limiting argument, interchange of an infimum with a limit, or assumption that an optimizer is attained. This proves (9) and (10). $\square$

The same proof permits an edge to be switched off in both directions: allow $f_{ij}=f_{ji}=0$ on measurable time sets, use the flux-law space $[0,\infty)^4$, and impose detailed balance on active edges. Repetition preserves the inactive edge sets in the time distribution. Since active edges still form a forest, energies exist on each active component; choose arbitrary constants between components and zero prefactors on inactive edges. With $\sigma(0,0)=L(0,0)=0$, the thermodynamic examples remain well defined. No claim about one-direction-only jumps with infinite affinities is needed.

For the two witnesses in Section 5, one can uniformly choose $N=9$ to transfer any protocol from A to B and $N=5$ to transfer any protocol from B to A.

## 4. Explicit local detailed balance

This argument applies to any strictly positive rates on the path, including (15). For the fixed bath inverse temperature $\beta>0$, choose

$$
E_0(t)=0,\qquad
E_1(t)=-\beta^{-1}\log\frac{\ell_{01}(t)}{\ell_{10}(t)},\qquad
E_2(t)=E_1(t)-\beta^{-1}\log\frac{\ell_{12}(t)}{\ell_{21}(t)}.
\tag{17}
$$

Then on each edge

$$\log\frac{\ell_{ij}}{\ell_{ji}}=-\beta(E_j-E_i).\tag{18}$$

With symmetric positive prefactors $\gamma_{ij}=\sqrt{\ell_{ij}\ell_{ji}}$,

$$\ell_{ij}=\gamma_{ij}\exp\!\left[-\frac\beta2(E_j-E_i)\right].\tag{19}$$

The instantaneous Gibbs distribution $\varpi_i=e^{-\beta E_i}/\sum_j e^{-\beta E_j}$ obeys

$$\varpi_i\ell_{ij}=\varpi_j\ell_{ji}.$$

Thus even instantaneous **global** detailed balance is satisfied. The actual driven distribution $\eta^{(N)}$ need not equal $\varpi$; irreversible entropy production can be positive. All controls are predetermined functions of time, so the construction uses no feedback or extra hidden states.

The ability to choose both $E_i(t)$ and $\gamma_{ij}(t)$ matters. Prescribing a common energy landscape, bounded switching frequency, fixed kinetic prefactors, or specified endpoint energies can invalidate the transfer operation. The theorem makes no claim for those classes. On a graph with cycles, arbitrary edge ratios need not arise from one scalar energy landscape; the path avoids this issue entirely.

## 5. Static transport distinguishes the same-increment endpoint pairs

Let

$$p=(u,b,v),\quad q=(u-a,b,v+a),\quad
u+b+v=1,\quad u,b,v>0,\quad0<a<u.$$

Then

$$\boxed{\quad W_2(p,q)^2=2a+2(a-b)_+=\max\{2a,4a-2b\}.\quad}\tag{20}$$

Here $x_+=\max(x,0)$. We prove (20) directly by a feasible coupling and feasible Kantorovich dual potentials; no transport theorem beyond the elementary primal-dual inequality is needed.

Set $h=\min(a,b)$ and use the coupling

$$
\pi=\begin{pmatrix}
u-a&h&a-h\\
0&b-h&h\\
0&0&v
\end{pmatrix}.
\tag{21}
$$

Its row and column sums are $p$ and $q$. Its cost is $2h+4(a-h)=2a+2(a-b)_+$.

For a lower bound, if vectors $\alpha,\zeta$ satisfy $\alpha_i+\zeta_j\leq(i-j)^2$ for all $i,j$, then every coupling has cost at least $\alpha\cdot p+\zeta\cdot q$, by summing those nine inequalities against its nonnegative entries. The following two pairs are feasible:

$$
\alpha=(2,1,0),\quad\zeta=(-2,-1,0),\qquad
\alpha\cdot p+\zeta\cdot q=2a;
\tag{22}
$$

$$
\alpha=(4,1,0),\quad\zeta=(-4,-3,0),\qquad
\alpha\cdot p+\zeta\cdot q=4a-2b.
\tag{23}
$$

The larger of these two lower bounds matches (21), proving the formula exactly.

Now take the following strictly positive endpoint pairs:

| Pair | Initial distribution | Final distribution | Increment | $W_2^2$ |
|---|---|---|---|---|
| A | $(1/2,1/4,1/4)$ | $(1/4,1/4,1/2)$ | $(-1/4,0,1/4)$ | $1/2$ |
| B | $(1/2,1/8,3/8)$ | $(1/4,1/8,5/8)$ | $(-1/4,0,1/4)$ | $3/4$ |

For clarity, their exact optimal couplings are

$$
\pi^A=\begin{pmatrix}1/4&1/4&0\\0&0&1/4\\0&0&1/4\end{pmatrix},\qquad
\pi^B=\begin{pmatrix}1/4&1/8&1/8\\0&0&1/8\\0&0&3/8\end{pmatrix}.
\tag{24}
$$

By (10), every flux-law cost has $V_\Phi(A)=V_\Phi(B)$. By (24), $K(A)\ne K(B)$. Therefore it is impossible that $V_\Phi=K$ for all positive endpoint pairs. This finishes the obstruction proof. $\square$

An immediate quantitative consequence is that, if the common optimized value at these pairs is finite, then

$$\max\bigl\{|V_\Phi(A)-1/2|,\ |V_\Phi(B)-3/4|\bigr\}\geq1/8.\tag{25}$$

The distinction has a direct transport meaning. A has enough mass at the middle vertex to realize the transfer using only distance-one assignments in a static coupling. B does not, so a positive amount must be assigned from vertex 0 directly to vertex 2 at squared distance four. Freely controlled jump dynamics can repeatedly refill and empty the middle vertex. Time-order-independent flux statistics cannot detect the resulting difference in the availability of middle-vertex mass in a static coupling.

### A shorter transfer sufficient for the registered theorem

Although the general theorem above is stronger, these witnesses admit a particularly short proof. Let $f$ be **any** admissible protocol from A's initial to A's final distribution, and let $\rho$ be its state path. Define

$$g(t)=\begin{cases}f(2t),&0\leq t\leq\tau/2,\\f(2t-\tau),&\tau/2<t\leq\tau.\end{cases}$$

Starting from $p^B$, its state path is exactly

$$\eta(t)=\begin{cases}
(1/4,0,1/4)+\tfrac12\rho(2t),&0\leq t\leq\tau/2,\\
(1/8,0,3/8)+\tfrac12\rho(2t-\tau),&\tau/2<t\leq\tau.
\end{cases}$$

Both formulas are strictly positive because $\rho$ is strictly positive. They agree at the midpoint, start at $p^B$, and end at $q^B$. Boundedness, Borel measurability, and the condition that both edge directions are positive or both zero are preserved. Each half contributes exactly half the original pushforward time measure. Therefore $\mu_g=\mu_f$ and, for every nonnegative extended-real penalty, $V_\Phi(B)\leq V_\Phi(A)$. The supposed equality with static squared transport would imply $3/4\leq1/2$, an immediate contradiction.

This two-copy construction supplies the exact registered Lean theorem without requiring formalization of the stronger general endpoint-transfer result. The official measure is unnormalized Lebesgue time measure, whereas (4) is normalized by $\tau$; because $\tau>0$ is fixed, the two measures determine one another and define the same class of endpoint-independent cost functionals.

## 6. Checks, scope, and relation to prior work

The proof of the obstruction is Sections 2–5. The program `scripts/verify.py` independently checks exact primal/dual certificates with rational arithmetic, audits positivity and detailed balance for repeated finite protocols, compares full joint flux laws exactly, and cross-checks transport values with a generic linear-programming solver. These computations exercise the construction and guard against arithmetic mistakes; they do not replace the universal proof in Section 3.

The same coupling argument extends to static $W_r^r$ on this path for $r>1$:

$$W_r(p,q)^r=2a+(2^r-2)(a-b)_+.$$

For $a\leq b$, use dual potentials $(2,1,0)$ and $(-2,-1,0)$. For $a>b$, use $(2^r,1,0)$ and $(-2^r,1-2^r,0)$. All nine inequalities hold for $2^r\geq2$. Thus the same obstruction holds for every $r>1$. For $r=1$, the middle-mass term disappears; this is consistent with the known flux-based variational formulas for $W_1$.

Vu and Saito [1, Sec. IV and Sec. VIII, item (4)] give variational formulas for discrete $W_1$ using entropy production and dynamical state mobility, and pose the thermodynamic interpretation of discrete $W_2$ as a further question. Their formulas motivate precisely the flux observables in (7)–(8). Our result rules out obtaining the *static* squared distance on the fixed path from any endpoint-independent functional of their full joint time distribution under the stated free controls. It neither disputes their $W_1$ result nor addresses every possible thermodynamic interpretation. Rate-dependent transport geometries, costs using populations or memory, and constrained protocols are different questions.

Sawchuk and Sivak [4, Eq. (16)] describe an equilibrium-path-restricted dynamical transport action in linear response. That action depends on the controlled graph Laplacian and equilibrium weights; it is distinct from the fixed shortest-path-squared static Kantorovich value in (1). The official task cites it as a related benchmark, and the present obstruction does not contradict it.

The public PC-3070 statement [2] explicitly permits an obstruction for a specified physically motivated class. Its advertised checker scope describes flux-law costs on this path. The written result matches that public scope in mathematical substance; the exact registered statement has now passed the original Lean comparator and kernel replay.

We inspected the `openai/math` README, manuscript catalogue, and Lean-library README [3]. The catalogue contains transport-related manuscripts, but no result from that repository is used in this elementary proof. The catalogue alone was not treated as verification of its research claims. A GitHub search of the Physics Commons repository for `3070` returned no issue on 2026-12-05; this is not a comprehensive literature or priority claim.

## Sources actually opened

1. Tan Van Vu and Keiji Saito, *Thermodynamic Unification of Optimal Transport: Thermodynamic Uncertainty Relation, Minimum Dissipation, and Thermodynamic Speed Limits*, *Physical Review X* **13**, 011013 (2023), arXiv:2206.02684v4, DOI: 10.1103/PhysRevX.13.011013. Source URLs: `https://arxiv.org/abs/2206.02684` and `https://arxiv.org/html/2206.02684v4`. Relevant parts: Eqs. (28)–(39), Theorem 1, and Sec. VIII items (4)–(5). Locally archived as `sources/paper.html`, `sources/paper.txt`, and `sources/arxiv_abs.html`.
2. OpenRSI Physics Commons, PC-003070 entry in `https://openrsi.foundation/openrsi-physics/data/commons_founding.json`; participation guide `https://openrsi.foundation/openrsi-physics/join.txt`. Locally archived, with the selected problem at `problem.json`.
3. OpenAI `math` repository: `https://github.com/openai/math`; opened its raw `README.md`, `CONTENTS.md`, and `lean/README.md` and archived them in `sources/`. No theorem from it is invoked.

4. Jordan R. Sawchuk and David A. Sivak, *Thermodynamic geometry of friction on graphs: Resistance, commute times, and optimal transport*, arXiv:2601.01273v3 (30 July 2026). Opened `https://arxiv.org/html/2601.01273`; relevant Eq. (16) and its immediately following discussion. Archived as `sources/sawchuk_sivak_2601.01273.html` and `.txt`.

The official gated task is `tasks/PC-003070/` in `OpenPhysics-Bench/physics-commons-tasks` on Hugging Face. Public metadata and file listings are archived. The source manifest records retrieval times and hashes. The official rules and submission format have now been inspected: the required file is `Solution.lean`, and its exact theorem is checked by `lake comparator` with kernel replay and only the standard permitted axioms.
