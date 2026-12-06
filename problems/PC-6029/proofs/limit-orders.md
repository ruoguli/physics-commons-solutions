# Limits through distinct inputs

Keep the normalization and ideal recursion in [analysis.md](../analysis.md). In real time the Coulomb operator annihilates the exactly constant spatial mode. All four-vectors below have nonzero spatial components unless a limit is explicitly taken.

**Positive switching rates.** Write the one-body single-input kernel

$$
 A_{\mathbf r,z}(\mathbf p)
 =\frac{f_{\mathbf p}-f_{\mathbf p+\mathbf r}}{z-\Delta_{\mathbf r}(\mathbf p)},
 \qquad \Delta_{\mathbf r}(\mathbf p)=e_{\mathbf p+\mathbf r}-e_{\mathbf p}.
$$

Integrals in this section include $g_s\,d^3p/(2\pi)^3$. At fixed positive imaginary parts every denominator in the ideal recursion is bounded away from zero. Differentiation in momenta through any fixed order is dominated locally by a polynomial times a translated Gaussian. This follows by differentiating $f$, using $f(E)\le e^{(\mu-E)/T}$, and observing that derivatives of each kinetic-energy difference are at most affine in $\mathbf p$. Taylor expansions at zero transfer and limits at fixed positive regulators therefore commute with the momentum integral.

For the linear kernel, translate the second occupation term to write

$$
 L_0(\mathbf P,\nu)=\int f_{\mathbf p}
 \left[\frac{1}{\nu-\mathbf P\cdot\mathbf p/m-P^2/(2m)}
       -\frac{1}{\nu-\mathbf P\cdot\mathbf p/m+P^2/(2m)}\right]\,d\Pi_p .
$$

The leading quadratic term at fixed $\operatorname{Im}\nu>0$ is $nP^2/(m\nu^2)$. The remainder is $O(P^4)$ by the Taylor bounds and inversion symmetry. Hence $W=v/\epsilon$ has expansion (15) for $v=C/P^2$, $C>0$.

For the hard pair $(\mathbf k,z),(-\mathbf k+\mathbf P,w)$ with $\nu=z+w$, the integral of its quadratic numerator in (11) is zero for every $\mathbf P$. Its derivative integrates to zero as well. In the denominator the derivative produces $\mathbf P\cdot\mathbf p/(m\nu^2)$. For any integrable $B$ with finite first moment,
$\int \mathbf p[B(\mathbf p)-B(\mathbf p+\mathbf k)]\,d\Pi_p=\mathbf k\int B\,d\Pi_p$.
This yields the coefficient in (17).

For $Y_0((\mathbf P,\nu),(\mathbf r,z))$ the numerator itself vanishes at $\mathbf P=0$. Its first-order term is

$$
 \mathbf P\cdot\left[
 -\nabla_{\mathbf p} A_{\mathbf r,z}(\mathbf p)
 -\frac{\nabla f_{\mathbf p}-\nabla f_{\mathbf p+\mathbf r}}{\nu}\right].
$$

Write $u=\mathbf r/m$, $H=z-\Delta_{\mathbf r}$ and $H'=H+\nu$. Integration by parts with $1/H'$ gives an integral of $(\mathbf P\cdot u) (f_{\mathbf p}-f_{\mathbf p+\mathbf r})(1/H+1/\nu)/(H')^2$. The identity $(1/H+1/\nu)/(H')^2=(1/H-1/H')/\nu^2$ gives (16). In the screened cascade the two linear terms in $\mathbf P$ multiply the $P^{-2}$ in $W$, yielding (18). Its directional dependence excludes an order-independent continuation from $P>0$ to the exact projected mode.

There is also an explicit comparison after subsequently removing the common $\eta$. In (18), set $\nu=2i\eta$, $z_r=z=\omega+i\eta$, $w=-\omega+i\eta$, $\mathbf r=\mathbf k$ and choose the direction of the spatial approach. Let $B_\eta$ be (18) with these arguments. By the boundary regularity in (P8),

$$
 \lim_{\eta\downarrow0}\eta B_\eta
 = -\frac{C(\hat{\mathbf e}\cdot\mathbf k)^2}{m^2\omega_p^2}
    \operatorname{Im} L_0^R(k,\omega)\,\partial_\omega L_0^R(k,\omega).
\tag{D1}
$$

Indeed, $\nu^4(1-\omega_p^2/\nu^2)=\nu^2(\nu^2-\omega_p^2)$, the first bracket in (18) is $-2i\eta\,\partial_\omega L_0^R+O(\eta^2)$, and the second is $-2i\,\operatorname{Im}L_0^R+O(\eta)$. This ordered change in the cascade is at most $O(\eta^{-1})$ at fixed nonzero real $\omega$. It preserves the leading $\eta^{-2}$ pole in the full coefficient. At $\omega=0$, the second bracket vanishes for every $\eta>0$, by (P7), so $B_\eta=0$ in this spatial-first path. In particular, taking the spatial limit first at zero real frequency leaves the $\eta^{-1}$ pole.

**The static real-frequency path through nonzero transfers.** Fix a small positive $P$ and use collinear input momenta

$$
 k_1=k,\qquad k_2=k+P^2/k,\qquad k_3=-k+P .
\tag{D2}
$$

For $0<P<k/10$, each nonempty subset has nonzero total momentum. Set all their real frequencies to zero and use $z_j=i\eta$. The proof below shows that at fixed $P$, the continuum retarded limit equals the static equilibrium derivative at these distinct momenta through cubic order. The limit $P\downarrow0$ is taken last.

For a permutation of $n$ input labels, let $\sigma_0=0,\ \sigma_j=\sum_{\ell=1}^j k_{\pi_\ell}$, $E_j=(p+\sigma_j)^2/(2m)$, $w_j=E_j-ij\eta$. Define $\mathcal F(E)=A_F\log(1+e^{(\mu-E)/T})$. The contribution of this ordered momentum chain to the $n$-th ideal density derivative is

$$
 \int_{\mathbb R}\sum_{j=0}^n
 \frac{\mathcal F(E_j)}{\prod_{\ell\ne j}(w_j-w_\ell)}\,dp .
\tag{D3}
$$

To derive (D3), view the finite sum at fixed $p$ as the divided difference at $w_0,\ldots,w_n$ of the interpolation data $\mathcal F(E_j)$. Its recurrence subtracts the divided difference on $w_1,\ldots,w_n$ from the one on $w_0,\ldots,w_{n-1}$, then divides by $w_0-w_n$. The first slice omits the first input and starts at its shifted momentum. The second omits the last input and starts at $p$. In the sum over permutations these give the shifted and unshifted terms of (11), since $w_0-w_n=i n\eta-E_n+E_0$. The base case is the occupation $\mathcal F(E_0)$. Mixed positive rates use their accumulated sum in $w_j$ instead of $j\eta$. This covers the induced-field input with rate $2\eta$ in the quadratic cascade.

All $\sigma_j$ in each chain are distinct, since their differences are subset sums. A degeneracy $E_j=E_\ell$ occurs only at $p=-(\sigma_j+\sigma_\ell)/2$. At a fixed $p$, each degenerate cluster is at most a pair, because $p+\sigma$ has at most two distinct values with a given squared modulus on the line. Simultaneous disjoint pairs are allowed. Use disjoint neighborhoods of the finite set of crossing locations. In each neighborhood, noncoincident gaps at the center stay bounded below, including their complex counterparts for $\eta>0$ since their real parts are bounded below in absolute value. For a coincident pair write $P_j=\prod_{r\notin\{j,\ell\}}(w_j-w_r)^{-1}$. Their sum is

$$
 \frac{(\mathcal F(E_j)-\mathcal F(E_\ell))P_j+
                 \mathcal F(E_\ell)(P_j-P_\ell)}{w_j-w_\ell}.
$$

The first numerator has an absolute bound proportional to $|E_j-E_\ell|\le |w_j-w_\ell|$, by the mean value theorem. The second has a bound proportional to $|w_j-w_\ell|$ by telescoping the reciprocals in the products. Dividing gives a bound uniform in $p,\eta$ in the neighborhood for this fixed list of shifts. Outside these neighborhoods the real gaps bound the denominators directly. For large $|p|$, each gap has absolute value bounded below by a positive constant times $|p|$, and each occupation has a translated Gaussian bound. This gives an integrable dominator. Dominated convergence in (D3) therefore yields the divided difference of $\mathcal F$ with the real nodes $E_0,\dots,E_n$.

The equilibrium divided difference is continuous under coalescence of real nodes. Its simplex integral is the average of $\mathcal F^{(n)}$ at the convex combination of the nodes divided by $n!$, as follows from the fundamental theorem of calculus iterated in the divided difference. For momenta from a bounded set, all nodes at sufficiently large $|p|$ have energy at least $(|p|-\max_j|\sigma_j|)^2/(2m)$. The derivatives of $\mathcal F$ through cubic order decay exponentially in that energy. This proves continuity of the integrated equilibrium kernels under $P\downarrow0$ including repeated momenta and energies.

All static dielectrics are strictly positive by (P7). At each nonzero intermediate momentum the static expression is the equilibrium one, by (D3). As $P\downarrow0$, $L_0(P,0)\to L_{00}^{\rm eq}=-\kappa$, so $W(P,0)\to1/\kappa$. Each soft cascade tends to $Y_0^{\rm eq}(k,0)Y_0^{\rm eq}(k,-k)/\kappa$. With both soft pairs, (14) tends to the numerator and external factors in (24), after the $1/16$ normalization of the eventual monochromatic response. Thus two successive limits through (D2), first $\eta\downarrow0$ at fixed $P$ and static real frequencies and then $P\downarrow0$, recover the re-equilibrated fixed-density result. The estimates in the crossing proof are at fixed $P$ and do not claim uniformity in $P,\eta$. They also explain why setting $P=0$ in (D3) before discarding the regulator invalidates the pair cancellation whenever the chain has repeated spatial nodes.
