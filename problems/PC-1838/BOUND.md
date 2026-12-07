# Dirac exchange under density-weighted control of the kinetic excess

See the problem overview for the definitions of the kinetic ratio, kinetic
density, and indirect energy. [Notation and scope](README.md#notation-and-scope)

Fix an integer $q\ge1$ and use the kinetic convention of PC-1838. For a normalized, antisymmetric $N$-particle $H^1$ state on $\mathbb R^3$ with $q$ spin states, put

$$
I=\int\rho^{4/3},\qquad
d\mu(x)=I^{-1}\rho(x)^{4/3}\,dx,\qquad
u=I^{-1}\int|\nabla\rho|,\qquad
w=\int(\sqrt R-1)_+\,d\mu .
$$

The variables $u,w$ are finite and dimensionless. In particular $I w\le K_q^{-1/2}(\int T_\Psi)^{1/2}N^{1/2}$ by Cauchy–Schwarz. The bound below applies at arbitrary particle number.

**Theorem.** For any valid density-only Lieb–Oxford constant $L$, there is a continuous nondecreasing $F_q:[0,\infty)\to[C_D(q),L]$ with $F_q(0)=C_D(q)$ and $F_q(s)=L$ for $s\ge1$, such that

$$
E_{\rm ind}(\Psi)\ \ge\ -I\,F_q(u+w).
\tag{1}
$$

The proof gives an existence result for the modulus, uniform in $N$. The registered $L=7671/5000$ is the density-only value stated in Ye Li's accepted-paper abstract. The earlier $L=1.5765$ is proved in Eq. (79) and Table 4 of Lewin, Lieb and Seiringer. [Li](https://link.aps.org/doi/10.1103/mqsm-pwgn), [Lewin, Lieb and Seiringer](https://arxiv.org/abs/2203.12473).

The bound is strictly stronger than $-LI$ for sufficiently small $u+w$. Its low-kinetic endpoint applies, in particular, if $u\to0$, $R\to1$ in $\mu$-probability, and the positive tails of $\sqrt R$ are uniformly integrable under $\mu$. A uniform bound on $\int R\,d\mu$ suffices for the last condition by Cauchy–Schwarz. In the high-kinetic regime $R_n\to\infty$ in $\mu_n$-probability, $w_n\to\infty$ by $w_n\ge B\mu_n(R_n>(1+B)^2)$ for each $B>0$. Section 6 gives sharpness at the Dirac endpoint. The counterexample in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) gives $\int(R^p-1)_+\,d\mu\to0$ for every $0<p<1/2$ and rules out a Dirac endpoint with any of these smaller powers.

## 1. A positive Coulomb integral

Let $B_r$ be the ball centered at zero with radius $r$, and write $V_r=|B_r|$. In the configuration probability distribution of the state, denote by $N_{x,r}$ the number of positions in $B_r(x)$, and put $m(x,r)=\mathbb E N_{x,r}=\int_{B_r(x)}\rho$. The Fefferman–de la Llave identity is

$$
\frac1{|y-z|}=\frac1\pi\int_0^\infty\frac{|B_r(y)\cap B_r(z)|}{r^5}\,dr .
$$

Indeed, at separation $d>0$ the overlap is zero for $r<d/2$, and above that radius it is $2\pi\int_{d/2}^r (r^2-t^2)\,dt=4\pi r^3/3-\pi d r^2+\pi d^3/12$. Integrating the three powers gives $\pi/d$. Using the identity in both terms of $E_{\rm ind}$ gives

$$
E_{\rm ind}=\frac{1}{2\pi}\int_{\mathbb R^3}\int_0^\infty
\big[\mathbb E N_{x,r}(N_{x,r}-1)-m(x,r)^2\big]\frac{dr}{r^5}\,dx .
\tag{2}
$$

Both nonnegative terms before subtraction are integrable by the finiteness of the pair and Hartree energies. For $H^1$ states the former follows by Hardy and Cauchy–Schwarz for each pair. For the latter, $\sqrt\rho\in H^1$ by the gradient bound for the Hilbert-space norm of the marginal amplitudes, so $\rho\in L^1\cap L^3$, and Hardy–Littlewood–Sobolev applies. The same norm estimate and Cauchy–Schwarz give $\rho\in W^{1,1}$, and $0<I<\infty$ by interpolation and $N\ge1$.

Let $G(t)=2t^2/(1+t)$ for $t\ge0$. It is convex, $2$-Lipschitz, and $G(t)\ge\min(t,t^2)$. Define

$$
S(x,r)=\frac{1}{V_r}\int_{B_r(x)}G(V_r\rho(y))\,dy,\qquad
H(x,r)=\mathbb E N_{x,r}(N_{x,r}-1)-m(x,r)^2+S(x,r).
$$

The expression in brackets in (2) is both at least $-m^2$, since the factorial moment is nonnegative, and at least $-m$, since the variance is nonnegative. Jensen gives $S\ge G(m)$, and hence $H\ge0$ for all windows. In addition,

$$
\frac{1}{2\pi}\iint S(x,r)\,\frac{dr\,dx}{r^5}= B_* I,\qquad
B_*=\frac{1}{2\pi}\int_0^\infty G(V_r)\,\frac{dr}{r^5}<\infty .
\tag{3}
$$

For this equality integrate over the centers first and then scale $r$ by $\rho(y)^{-1/3}$ wherever $\rho(y)>0$. The terms at zero density vanish. The two ends of the integral are finite since $G(V_r)=O(r^6)$ at zero and $O(r^3)$ at infinity. Equations (2)–(3) allow us to discard any centers for the nonnegative integrand $H$. The ball decomposition is Eq. (1) in Hainzl and Seiringer. [Hainzl and Seiringer](https://arxiv.org/pdf/math-ph/0107011).

## 2. Rescaling about a density-weighted center

Consider a sequence of the states in the theorem at fixed $q$, with $u_n+w_n\to0$. Suppress the sequence index in the estimates. All constants $C_A$ below depend at most on the fixed dimensionless radius $A$, and can change between lines.

First rescale using the exact density $a=\rho(x)>0$ of the center. For any $A>0$, the weighted mean

$$
\int d\mu(x)\int_{B_A}\left|\frac{\rho(x+\rho(x)^{-1/3}z)}{\rho(x)}-1\right|dz
\tag{4}
$$

tends to zero. To see this, write $c_j=2^j$, $D_j=\{c_j\le\rho<2c_j\}$, and $r_j=A c_j^{-1/3}$. Changing variables in (4) bounds it by
$$
\frac{2^{4/3}}{I}\sum_j c_j^{4/3}\int_{D_j}\int_{B_{r_j}}
|\rho(x+y)-\rho(x)|\,dy\,dx.
$$
For $M>2$, clamp $\rho$ to the interval $[c_j/M,Mc_j]$ and subtract its left endpoint, obtaining $g_j\in W^{1,1}$. At centers in $D_j$ the clamping changes only the subtracted constant. The contribution of $|g_j(x+y)-g_j(x)|$ is at most $C_Au(1+\log M)$. Indeed the translation estimate is $\int |g_j(x+y)-g_j(x)|dx\le |y|\int|\nabla g_j|$, the integral of $|y|$ over $B_{r_j}$ is $\pi r_j^4$, and each density level belongs to at most $2+2\log_2 M$ gradient bands. The contribution of the low values removed by clamping is bounded directly in (4) by $V_A/M$. For the high values, exchange the center and point integrals and use $|B_{r_j}|=V_A/c_j$ to obtain the bound
$$
\frac{C_A}{I}\int \rho(y)\sum_{j:\,c_j<\rho(y)/M} c_j^{1/3}\,dy
\le C_A M^{-1/3}.
$$
For fixed $M$ the first term tends to zero, and then $M$ can be sent to infinity.

For translation invariance in the limit, choose a spacing $\delta=\delta_n\in(0,1]$ such that $\delta\to0$ and $(u_n+w_n)/\delta\to0$. Use level thresholds $a_j=e^{s+j\delta}$ for a shift $s\in[0,\delta)$, and set $A_j=\{a_j\le\rho<a_{j+1}\}$. By the coarea formula and averaging over $s$, there is a shift for which
$$
\sum_j a_j\,\operatorname{Per}(A_j)
\le\frac{4}{\delta}\int|\nabla\rho|.
\tag{5}
$$
In detail, the shift-average of $\sum_j a_j\operatorname{Per}(\{\rho\ge a_j\})$ is $\delta^{-1}\int_0^\infty\operatorname{Per}(\{\rho>t\})\,dt$. We can choose a shift at which the sum is at most twice its average and avoid threshold values with positive-measure level sets. The perimeter of a band is at most the sum of the two neighboring level-set perimeters, and the weighting differs by at most a factor $1+e^{-\delta}$ after reindexing.

Let $a(x)=a_j$ on $A_j$, $I'=\int_{\rho>0}a(x)^{4/3}dx$, and $d\mu'(x)=a(x)^{4/3}dx/I'$ on $\{\rho>0\}$. Then $e^{-4\delta/3}\le I'/I\le1$ and $d\mu'\le e^{4\delta/3}d\mu$. Denote the rescaled density and kinetic density for a center $x\in A_j$ by

$$
\rho_{j,x}(z)=a_j^{-1}\rho(x+a_j^{-1/3}z),\qquad
\tau_{j,x}(z)=a_j^{-5/3}T_\Psi(x+a_j^{-1/3}z).
\tag{6}
$$

The limit in (4) still holds with $\rho_{j,x}$ and $\mu'$. In the physical variables, the inner integral is the integral of $|\rho(y)-a_j|$ over $B_{A a_j^{-1/3}}(x)$. By the triangle inequality it is at most the corresponding exact-density integral at dimensionless radius $e^{1/3}A$, plus $V_A(e^\delta-1)$. In particular, for each fixed $r>0$, $m(x,a_j^{-1/3}r)\to V_r$ in $L^1(d\mu')$ along the sequence. The $2$-Lipschitz bound for $G$ yields

$$
\int\left|S(x,a_j^{-1/3}r)-G(V_r)\right|d\mu'(x)\longrightarrow0.
\tag{7}
$$

## 3. The averaged many-body state at these scales

Let $\mathfrak h=L^2(\mathbb R^3;\mathbb C^q)$. For each center, translate and dilate the state as in (6). On its one-body space use the multiplication operator $\vartheta_{j,x}(z)=\vartheta(\rho_{j,x}(z))$, where

$$
\vartheta(t)=
\begin{cases}
8t, & 0\le t<1/8,\\
1, & 1/8\le t\le1,\\
1/t, & t>1.
\end{cases}
$$

Apply the isometry

$$
f\longmapsto(\vartheta_{j,x} f,\sqrt{1-\vartheta_{j,x}^2}\,f)
\quad\text{from }\mathfrak h\text{ to }\mathfrak h\oplus\mathfrak h
$$

to every particle and restrict the state to the CAR algebra of the first copy. The CAR algebra is the norm closure of polynomials in the fermionic creation and annihilation operators. The resulting state $\omega_{j,x}$ can have particle numbers from 0 to $N$. It has one-body matrix $\vartheta_{j,x}\gamma_{j,x}\vartheta_{j,x}$ if $\gamma_{j,x}$ was the original rescaled one-body matrix. This follows by testing against the rank-one operators of the first copy.

The new density is $\widetilde\rho_{j,x}=\vartheta_{j,x}^2\rho_{j,x}\le1$, with $|\widetilde\rho_{j,x}-1|\le (8/7)|\rho_{j,x}-1|$. For the kinetic density write $U=(\sqrt{\lambda_\ell}\phi_\ell)_\ell$ using the occupations and spin orbitals of the rescaled one-body matrix and put $W=\vartheta(\|U\|^2)U$. We have $\rho_{j,x}=\|U\|^2$, $\tau_{j,x}=\|\nabla U\|^2$, and the new kinetic density is $\|\nabla W\|^2$. The first two identities follow by a Schmidt decomposition in the first particle versus the remaining variables, using Parseval for the amplitudes and their weak gradients. The map $U\mapsto W$ is globally Lipschitz, by its bounded derivatives on the three radial regions and continuity at their boundaries. For $t=\|U\|^2>1$, the two terms beyond the main gradient cancel:
$$
\|\partial_i(\vartheta U)\|^2=t^{-2}\|\partial_i U\|^2+
\vartheta(\partial_i\vartheta)(\partial_i t)+t|\partial_i\vartheta|^2
=t^{-2}\|\partial_i U\|^2.
$$
Here $\partial_i\vartheta=-t^{-2}\partial_i t$. For $t<1/8$, $\nabla W=8t\nabla U+8U\nabla t$, and $|\nabla t|\le2\|U\|\|\nabla U\|$ gives $\|\nabla W\|\le24t\|\nabla U\|$. The gradients of $W$ and $U$ agree on $1/8\le t\le1$ by Sobolev locality, including the two level sets. These Sobolev product rules can also be checked coordinatewise using the chain rule for $t^{1/2}$ and the bound on $|\nabla t|$. Both gradients vanish almost everywhere at $U=0$. If $y=x+a_j^{-1/3}z$, the combined estimate is

$$
\|\nabla W(z)\|\le \sqrt{K_q}\sqrt{R(y)}\,g(t),\qquad
g(t)=
\begin{cases}
24t^{11/6}, & 0\le t<1/8,\\
t^{5/6}, & 1/8\le t\le1,\\
t^{-1/6}, & t>1,
\end{cases}
\quad t=\rho(y)/a_j .
\tag{8}
$$
Thus $g(t)\le1$ and $g(t)\le24\min(t^{11/6},t^{-1/6})$ for $t>0$.

Average $\omega_{j,x}$ with $d\mu'$ to obtain $\bar\omega_n$. For fixed $j$, varying $x$ translates a fixed dilated state with the multiplication performed in physical coordinates by the fixed function $\vartheta(\rho/a_j)$. It follows that expectations of bounded CAR elements are measurable and that for any CAR element $X$, translation $\alpha_h$ by $h$ changes its expectation by at most
$$
\left|\bar\omega_n(\alpha_h X)-\bar\omega_n(X)\right|
\le \frac{\|X\|}{I'}\sum_j a_j^{4/3}\,
|A_j\mathbin{\triangle}(A_j+a_j^{-1/3}h)|
\le C\|X\||h|\,u_n/\delta_n .
\tag{9}
$$
The last estimate is the translation bound for sets of finite perimeter and (5).

The averaged density $\bar\rho_n$ is bounded by one and tends to one in $L^1_{\rm loc}$ by (4) and (6). For the gradients, (8) bounds $(\|\nabla W\|-\sqrt{K_q})_+$ by $\sqrt{K_q}(\sqrt{R(y)}-1)_+g(t)$. Its average integrated over $B_A$ is at most
$$
\begin{aligned}
&\frac{24\sqrt{K_q} V_A}{I'}\int_{\rho>0}(\sqrt{R(y)}-1)_+\rho(y)^{4/3}
\sum_j \min\left\{(\rho(y)/a_j)^{1/2},(a_j/\rho(y))^{3/2}\right\}dy\\
&\hspace{2cm}\le C_A\sqrt{K_q}\,w_n/\delta_n .
\end{aligned}
\tag{10}
$$
The first estimate changes variables from $z$ to $y$, uses $|A_j\cap B_{A a_j^{-1/3}}(y)|\le V_A/a_j$, and bounds $t^{-4/3}g(t)$ using (8). The sum is at most $(1-e^{-\delta/2})^{-1}+(1-e^{-3\delta/2})^{-1}$. In particular, write $\nabla W=D+B$, where $D=\nabla W\min(1,\sqrt{K_q}/\|\nabla W\|)$ with $D=0$ at zero gradient. Then $\|D\|\le\sqrt{K_q}$ pointwise and the center average of $\int_{B_A}\|B\|$ tends to zero at every fixed $A$.

## 4. Identification of the limiting state

The state space is weak-* compact and sequentially compact here because the CAR algebra over the separable $\mathfrak h$ is separable. Pass to any weak-* convergent subsequence. Equation (9) gives translation invariance of the limit $\omega$. The one-body matrices $\gamma_n$ of $\bar\omega_n$ converge to the matrix $\gamma$ of $\omega$ in the weak operator topology by testing $a^*(f)a(g)$. The CAR imply $0\le\gamma_n,\gamma\le1$. In momentum space the translation-invariant $\gamma$ is multiplication by a measurable matrix $\Gamma(p)$ with $0\le\Gamma(p)\le \mathbf 1_q$. This is the spectral representation of the commuting translation operators with spin multiplicity $q$.

For real $\chi\in C_c^\infty$, the localized matrices satisfy
$$
\operatorname{Tr}(\chi\gamma\chi)=\lim_n\int\chi^2\bar\rho_n=\int\chi^2 .
\tag{11}
$$
To see why trace passes to the limit, partition a cube containing $\operatorname{supp}\chi$ into equal subcubes of side $s$. Let $Q_s$ be the finite-rank projection onto piecewise constants on these subcubes, for each spin. Writing $U_\chi=\chi W$, the trace omitted by $Q_s$ is the center average of $\|U_\chi-Q_s U_\chi\|_2^2$, with $Q_s$ acting on each orbital component. Both $U_\chi$ and its averages have pointwise norm at most $\|\chi\|_\infty$. The cube $L^1$ Poincaré estimate gives
$$
\|U_\chi-Q_s U_\chi\|_2^2
\le 2\|\chi\|_\infty\|U_\chi-Q_s U_\chi\|_1
\le C s\|\chi\|_\infty\int \|\nabla U_\chi\|.
$$
All integrals here are over the cube. The Poincaré inequality holds for Hilbert-space-valued functions by the fundamental theorem on lines, averaging, and the triangle inequality. The center averages of $\int\|\nabla U_\chi\|$ are bounded uniformly by (10) and the pointwise bounds on $D,W$. Finite-rank traces pass to the limit in weak operator topology, and positivity gives lower semicontinuity of the full trace by increasing finite-rank projections. The $O(s)$ estimate then gives equality in (11).

For the kinetic trace, let $e_1,\ldots,e_m$ be any finite orthonormal family of smooth compactly supported spin orbitals. Weak integration by parts gives, for each Cartesian component $i$,
$$
\left\|\int (\chi e_k)^*(z)\partial_i W(z)\,dz\right\|^2
=\left\|\int \big(\partial_i(\chi e_k)\big)^*(z)W(z)\,dz\right\|^2 .
$$
Here the two norms are over the orbital components of $W$, with spin contracted inside the integral. The left-hand vector is bounded uniformly over centers by $\|\partial_i(\chi e_k)\|_1$ since $\|W\|\le1$. Its counterpart with $D_i$ in place of $\partial_i W$ is also bounded uniformly by $\sqrt{K_q}\|\chi\|_2$. By (10), the center average of the norm of their difference is at most $\|\chi e_k\|_\infty\int d\mu'\int_{\operatorname{supp}\chi}\|B\|\to0$. Their averaged squared norms therefore differ by a quantity tending to zero. Summing the finitely many terms and using Bessel's inequality on $\chi D_i$ yields
$$
\sum_{i=1}^3\sum_{k=1}^{m}
\big\langle \partial_i(\chi e_k),\gamma\,\partial_i(\chi e_k)\big\rangle
\le K_q\int \chi^2 .
\tag{12}
$$
Weak operator convergence is applied to the right-hand side of the integration by parts identity.

Use an orthonormal basis of smooth compactly supported spin orbitals in (12), chosen by Gram–Schmidt from a dense sequence, and sum in momentum space. Parseval gives $\sum_k\widehat{\chi e_k}(p)\widehat{\chi e_k}(p)^*=(2\pi)^{-3}\|\chi\|_2^2\mathbf1_q$ for each $p$ under the unitary Fourier convention. The trace in (11) uses this sum, and the derivative trace in (12) inserts $|p|^2$. The exchanges of sums and integrals follow by positivity. Taking a nonzero $\chi$ and dividing by $\|\chi\|_2^2$ yields
$$
(2\pi)^{-3}\int \mathrm{tr}\Gamma(p)\,dp=1,\qquad
(2\pi)^{-3}\int |p|^2\mathrm{tr}\Gamma(p)\,dp\le K_q.
$$
Let $k_F=(6\pi^2/q)^{1/3}$. The multiplier $P=\mathbf 1_{|p|\le k_F}\mathbf 1_q$ has density one and kinetic density $K_q$. Subtract the density identities multiplied by $k_F^2$ from the difference of kinetic integrals. The resulting integrand $(|p|^2-k_F^2)(\mathrm{tr}\Gamma(p)-q\mathbf 1_{|p|\le k_F})$ is nonnegative almost everywhere and its integral is at most zero. Therefore the occupation trace is $q$ inside and zero outside the momentum ball, almost everywhere. The operator bounds imply $\gamma=P$.

In this regime, $R\to1$ in $\mu$-probability follows as well. From (8) the truncated gradient obeys $\|D(z)\|^2\le K_q[1-(1-R(y))_+]$. The center average of $(1-R(x+a_j^{-1/3}z))_+$ differs from $\int(1-R(x))_+d\mu'$ by at most $C|z|u_n/\delta_n$ by the same band translation bound as (9), since the quantity takes values in $[0,1]$. If the latter integral had a positive limit along a subsequence, the Bessel bound in (12) for that subsequence would be strictly less than $K_q\int\chi^2$, contradicting the saturated kinetic trace of $P$. Since $\mu'/\mu$ is bounded above and below by $e^{\pm4\delta/3}$, the integral of $(1-R)_+$ against $\mu$ tends to zero. Together with $w_n\to0$ this gives $\int|\sqrt{R}-1|\,d\mu\to0$.

A projection covariance fixes the state on polynomials in the CAR generators. In the cyclic representation with vector $\Omega$, $a(f)\Omega=0$ for $f\in\ker P$ and $a^*(f)\Omega=0$ for $f\in\operatorname{Ran}P$, from the squared norms given by $P,1-P$. Decompose each generator using $P,1-P$ and move the operators annihilating $\Omega$ to the right by the CAR. The resulting pair contractions give the Fermi sea expectations, in particular
$$
\omega\big(d\Gamma(Q)(d\Gamma(Q)-1)\big)
=(\operatorname{Tr} QP)^2-\operatorname{Tr}(QPQP)
\tag{14}
$$
for a finite-rank orthogonal projection $Q$. For (14), sum the identity $\omega(a_i^*a_j^*a_j a_i)=\langle e_i,P e_i\rangle\langle e_j,P e_j\rangle-|\langle e_i,P e_j\rangle|^2$ over an orthonormal basis of the range of $Q$, including the zero contributions at $i=j$. This also proves the needed expectations along every convergent subsequence of $\bar\omega_n$.

## 5. Indirect energy and the universal modulus

Fix $r>0$ and take a finite-rank orthogonal projection $Q$ onto modes supported in $B_r$, including spin. Write $X_Q=d\Gamma(Q)(d\Gamma(Q)-1)$, a positive bounded CAR element with norm at most $(\operatorname{rank}Q)^2$. In the first-copy state, its expectation is at most the original factorial moment $\mathbb E N_{x,a_j^{-1/3}r}(N_{x,a_j^{-1/3}r}-1)$. To see this, the first-copy factorial moment consists of ordered pairs of $Q$ acting on distinct coordinates. Under the one-body isometry each $Q$ becomes $\vartheta_{j,x}Q\vartheta_{j,x}$ in the rescaled state, which lies between 0 and $\mathbf 1_{B_r}$ in operator order. Tensor products on distinct coordinates preserve this inequality for these positive factors. The comparison follows by summing over ordered pairs.

Along a subsequence with the limit found in Section 4, restrict the average of $H(x,a_j^{-1/3}r)$ to the centers where $|m(x,a_j^{-1/3}r)-V_r|\le\epsilon$. They have $\mu'$-probability tending to one. The discarded centers cost at most $\|X_Q\|$ times their probability in the bounded factorial-moment test, and their $H$ contribution is nonnegative. Equation (7) gives the limit of the retained $S$-integral. Thus
$$
\liminf_n\int H(x,a_j^{-1/3}r)\,d\mu'_n(x)
\ \ge\ \omega(X_Q)-(V_r+\epsilon)^2+G(V_r).
$$
Send $\epsilon\downarrow0$ and take $Q$ through finite-rank projections increasing to $C_r=\mathbf1_{B_r}$ in the strong operator topology. The operator $C_r P C_r$ is positive trace class with trace $V_r$, so its finite-rank compressions converge in trace norm to it, and the squared traces in (14) converge as well. The resulting lower bound on the last liminf is $G(V_r)-\operatorname{Tr}[(C_r P C_r)^2]$.

By (2)–(3), omit centers in the vacuum from the integral of $H$ and use the substitution $r\mapsto a_j^{-1/3}r$ on $A_j$ to obtain
$$
\frac{E_{\rm ind}}{I}+B_*
\ge\frac{I'}{2\pi I}\int_0^\infty
\left(\int H(x,a_j^{-1/3}r)\,d\mu'(x)\right)\frac{dr}{r^5}.
$$
Since $I'/I\to1$, Fatou gives
$$
\liminf_n\frac{E_{{\rm ind},n}}{I_n}
\ \ge\ -\frac{1}{2\pi}\int_0^\infty \operatorname{Tr}[(C_r P C_r)^2]\,\frac{dr}{r^5}.
\tag{15}
$$
To obtain (15) for the original sequence one can first take a subsequence attaining its lower limit, then a convergent subsequence of the states in Section 4. The calculation is finite because $\operatorname{Tr}[(C_r P C_r)^2]\le \min(V_r,V_r^2)$ by positivity and contraction.

For one spin write $p_F(z)=(2\pi)^{-3}\int_{|p|\le k_F}e^{ip\cdot z}dp$. The trace in (15) is $q\int |p_F(z)|^2|B_r\cap(B_r+z)|dz$. The ball identity reduces the integral in (15) to $q\int |p_F(z)|^2/ (2|z|)\,dz$. Fourier transforming the Coulomb kernel, the latter is
$$
\frac{q}{2(2\pi)^6}\int_{B_{k_F}}\int_{B_{k_F}}\frac{4\pi}{|p-p'|^2}\,dp\,dp'
=\frac{q k_F^4}{8\pi^3}
=\frac34\left(\frac6{\pi q}\right)^{1/3}.
\tag{16}
$$
For the Fourier step one may first use $e^{-\eta |z|}/|z|$, whose Fourier integral is $4\pi/(|p-p'|^2+\eta^2)$, and let $\eta\downarrow0$ by monotone convergence. In the double integral the radial $4\pi s^2$ cancels $s^{-2}$. The overlap formula from Section 1 gives $\int_0^{2k_F}|B_{k_F}\cap(B_{k_F}+se_1)|\,ds=\pi k_F^4$. This proves (16).

The sequential lower bound proves that the supremum
$$
\omega_q(s)=\sup\{(-E_{\rm ind}/I-C_D(q))_+:\ u+w\le s,\ \Psi\text{ admissible at spin multiplicity }q\}
$$
with empty supremum set to zero, tends to zero as $s\downarrow0$. Otherwise one could select a violating sequence. The density-only input bounds it by $L-C_D(q)$. It is nondecreasing, and for $s>0$ it has a continuous nondecreasing majorant $\int_1^2\omega_q(st)\,dt$, by monotonicity and the continuity of the integral of a bounded function in its endpoints. Set
$$
F_q(s)=C_D(q)+\min\left\{L-C_D(q),\ (L-C_D(q))s+
\int_1^2\omega_q(st)\,dt\right\},\quad F_q(0)=C_D(q).
$$
This gives (1) and all the stated endpoint properties. One can also write $w=\int \min((\sqrt R-1)_+,1)\,d\mu+\int(\sqrt R-2)_+\,d\mu$. The first integral is an average of a bounded local function, and the second is the additional kinetic-tail control. If an integral of a bounded pointwise interpolation is desired, let $f_q(r)=C_D(q)+(L-C_D(q))\min((\sqrt r-1)_+,1)$ and $b_q(u,w)=F_q(u+w)-C_D(q)$. Equation (1) implies
$$
E_{\rm ind}\ge-\min\left\{LI,\ \int f_q(R)\rho^{4/3}+I b_q(u,w)\right\}.
\tag{17}
$$
Here $b_q$ is continuous at $(0,0)$ and vanishes there. Inequality (1) has the stronger right-hand side, and (17) displays the endpoint structure of the registered question with the additional kinetic correction.

For an alternative with an additive local kinetic term, for each $\epsilon>0$ choose $s_{\epsilon,q}>0$ with $F_q(s_{\epsilon,q})\le C_D(q)+\epsilon$. Then $A_{\epsilon,q}=(L-C_D(q))/s_{\epsilon,q}$ gives

$$
E_{\rm ind}\ge-\min\left\{LI,\,
(C_D(q)+\epsilon)I+
A_{\epsilon,q}\int\Big[|\nabla\rho|+
\big(\sqrt{\rho T_\Psi/K_q}-\rho^{4/3}\big)_+\Big]\,dx\right\}.
\tag{18}
$$

Apply (1) when $u+w\le s_{\epsilon,q}$, and the density-only inequality when $u+w>s_{\epsilon,q}$. The last term under the integral is precisely $(\sqrt R-1)_+\rho^{4/3}$. One may take the supremum of the right-hand side over $\epsilon>0$ to recover the same Dirac and Lieb–Oxford endpoints.

## 6. Sharpness in a sequence of finite boxes

Use a cube $[0,\ell]^3$ and fill, in all $q$ spin states, the real Dirichlet orbitals
$$
\phi_m(x)=(2/\ell)^{3/2}\prod_{i=1}^3\sin(\pi m_i x_i/\ell),\qquad
m\in\mathbb N^3,\quad m_i\ge1,\quad |\pi m/\ell|\le k_F ,
$$
extended by zero. The orbitals are orthonormal and the extensions are in $H^1$. Riemann sums give $N_\ell/\ell^3\to1$ and $\int T_{\Psi_\ell}/\ell^3\to K_q$.

The density and kinetic density are uniformly bounded inside the cube. Expand products of $2\sin^2 p_i x_i=1-\cos(2p_i x_i)$ and $2\cos^2 p_i x_i=1+\cos(2p_i x_i)$. For the Fourier-cosine terms with nonempty set $J$ of coordinates, there are $O(\ell^{|J|})$ different frequency tuples and each coefficient is $O(\ell^{-|J|})$. This is because fixing the $m_i$ for $i\in J$ leaves $O(\ell^{3-|J|})$ terms, with bounded kinetic weights $(\pi m_i/\ell)^2$. By orthogonality their squared $L^2$ norms divided by $\ell^3$ are $O(\ell^{-|J|})$. The same bound holds for the density gradient since the frequencies are bounded independently of $\ell$. Consequently $\rho\to1$ and $T_\Psi\to K_q$ in mean square on the cube with normalized cube volume, $I/\ell^3\to1$, and $u\to0$.

To verify $w\to0$, use
$$
I w=\int\left(\sqrt{T_\Psi/K_q}\,\rho^{1/2}-\rho^{4/3}\right)_+.
$$
The integrand is zero outside the cube. It is uniformly bounded inside and tends to zero in probability under normalized cube volume by the mean-square convergence. Its average therefore tends to zero, and $I/\ell^3\to1$ gives $w\to0$.

For fixed displacement $z$, the one-spin occupied projection kernel at $(x,x+z)$ has mean-square limit $p_F(z)$ under normalized cube volume. Use $2\sin(p_i x_i)\sin(p_i(x_i+z_i))=\cos(p_i z_i)-\cos(2p_i x_i+p_i z_i)$ and the same frequency counting and orthogonality on the cube. The constant term is a Riemann sum for $p_F(z)$, using reflection symmetry in all three momentum coordinates. Restricting to $x+z$ in the cube changes the limit by zero since the omitted fraction tends to zero and the trigonometric sum is uniformly bounded. The Slater exchange formula and Fatou over $z$ give $\liminf_\ell (-E_{{\rm ind},\ell}/I_\ell)\ge q\int|p_F(z)|^2/(2|z|)\,dz=C_D(q)$. Equation (15) gives the reverse bound on the limsup. This proves sharpness of (1) at $u+w\to0$.
