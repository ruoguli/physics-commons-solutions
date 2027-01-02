# Uniform SU(3) Wilson character-score gap and a central-label tail bound

## Result and scope

Let $R(g)=\operatorname{ReTr}g$ on $SU(3)$, and use normalized Haar measure. Define the irreducible character coefficients by
\[
 e^{bR(g)}=\sum_{\lambda\in\widehat{SU(3)}}a_\lambda(b)\chi_\lambda(g),
 \qquad r_\lambda(b)=\frac{a_\lambda(b)}{d_\lambda a_0(b)},
 \qquad s_\lambda(b)=\frac{a_\lambda'(b)}{a_\lambda(b)}.
\]
Here $d_\lambda$ is the representation dimension and the label $0$ denotes the trivial representation. Write a Dynkin label as $\lambda=(u,v)$ and set $n=u+v$.

There are constants $B,c,C>0$ such that for every $b\ge B$ and every irreducible $\lambda=(u,v)$,
\[
 c\min\!\left\{\frac{n^2}{b^2},\frac{n}{b}\right\}
 \le s_\lambda(b)-s_0(b)
 \le C\min\!\left\{\frac{n^2}{b^2},\frac{n}{b}\right\}.
\tag{1}
\]
Among nontrivial representations, the minimum score is attained exactly by $(1,0)$ and $(0,1)$, the defining representation and its conjugate. Moreover,
\[
 s_{(1,0)}(b)-s_0(b)=s_{(0,1)}(b)-s_0(b)
 =\frac{4+o(1)}{3b^2}.
\tag{2}
\]
The constants and the threshold are not made effective.

For the diagonal-reflection common-core interpolation described below, keep the central crossing-face coupling fixed at $b\ge B$ while the interpolation parameter $t$ changes the two half-box amplitudes. Let $\pi_{R,t}$ be the resulting posterior distribution on the crossing-face Peter–Weyl labels, and let $\mathbb E_{R,t}$ denote the corresponding finite-volume Wilson expectation. Here $R$ is the box radius. Then
\[
 \pi_{R,t}\{\lambda_0=\lambda\}
 \le k_*(b)^{-1}d_\lambda^2r_\lambda(b),
 \qquad k_*(b)=\frac{e^{-3b}}{a_0(b)}.
\tag{3}
\]
Consequently, for the central score excess $\delta_\lambda=s_\lambda-s_0\ge0$,
\[
 \sup_{R,t}\sum_{u+v>N}\pi_{R,t}\{\lambda_0=(u,v)\}\,\delta_{(u,v)}(b)
 \le \frac{1}{k_*(b)}\sum_{u+v>N}d_{u,v}^2r_{u,v}(b)\delta_{(u,v)}(b)
 \longrightarrow 0
 \quad(N\to\infty).
\tag{4}
\]
The supremum is over the stated common-core family at this fixed $b$. It is uniform in volume and interpolation parameter.
The central plaquette expectation in this representation is
\[
 \mathbb E_{R,t}R_{p_0}
 =\sum_{\boldsymbol\lambda}\pi_{R,t}(\boldsymbol\lambda)
       s_{\lambda_0}(b).
\]
This follows by differentiating the central crossing coefficient in the finite-volume character expansion.

## Proof of the score estimate

### Positive character coefficients and large labels

The identity
\[
 e^{bR(g)}=
 \exp\!\left(\frac b2\chi_{(1,0)}(g)\right)
 \exp\!\left(\frac b2\chi_{(0,1)}(g)\right)
\]
gives
\[
 a_\lambda(b)=\sum_{j\ge0}m_{j,\lambda}\frac{(b/2)^j}{j!},
\tag{5}
\]
where $m_{j,\lambda}$ is the multiplicity of $\lambda$ in
\((\mathbf 3\oplus\overline{\mathbf 3})^{\otimes j}\). These coefficients are nonnegative. Tensoring by either fundamental representation changes $u+v$ by at most one, and the highest-weight path shows $m_{n,\lambda}\ge1$. Also $m_{j,\lambda}\le6^j$.

For $b>0$, the weights in (5), normalized by their sum, define a probability distribution on $j$ whose mean is $b s_\lambda(b)$. Hence $b s_\lambda(b)\ge n$. In addition, $s_0(b)\le3$, since $a_0'(b)/a_0(b)$ is the expectation of $R\le3$ under the one-plaquette Wilson density. If $n\ge4b$,
\[
 s_\lambda-s_0\ge\frac{n}{b}-3\ge\frac{n}{4b}.
\tag{6}
\]

The same positive series gives $s_0(b)\ge0$, since its degree-zero term is constant and it has positive terms of positive degree. For the matching upper bound in this range, use the lower estimate $a_\lambda(b)\ge(b/2)^n/n!$. For $j\ge16n$, the probability of $j$ in the normalized sum (5) is bounded by
\[
 \left(\frac{3eb}{j}\right)^j\left(\frac{2n}{b}\right)^n\le2^{-j},
\]
The product is increasing in $b$ for $j\ge n$, so it is maximized under $b\le n/4$ at $b=n/4$. There it is at most $(3e/64)^j8^n\le(1/4)^j8^n=2^{-2j+3n}\le2^{-j}$, using $e<3$ and $j\ge16n$. The contribution to the mean from $j<16n$ is at most $16n$, and the tail bound gives a contribution less than $2$. Thus $bs_\lambda\le16n+2$. Since $s_0\ge0$, this implies $s_\lambda-s_0\le Cn/b$ for $n\ge4b$. This proves (1) for large labels.

### Uniform saddle estimate for $n\le4b$

Let $E=\{\theta\in\mathbb R^3:\sum_i\theta_i=0\}$, let $P$ be orthogonal projection onto $E$, and set
\[
 \rho=(1,0,-1),\qquad
 k=P(u+v,v,0)+\rho,\qquad z=k/b.
\]
Let $D\subset E$ be the permutation-invariant Voronoi cell of $2\pi(\mathbb Z^3\cap E)$ about the origin. For $h=1$ or $h=R$, Weyl integration and the SU(3) alternant formula reduce the coefficient and its derivative to
\[
 a_\lambda(b)=\int_D e^{bR(\theta)-ik\cdot\theta}
 A_\rho(\theta)\,d\theta,
 \qquad
 a_\lambda'(b)=\int_D e^{bR(\theta)-ik\cdot\theta}
 A_\rho(\theta)R(\theta)\,d\theta.
\tag{7}
\]
Here $R(\theta)=\sum_j\cos\theta_j$ and $A_\rho(\theta)=\det(e^{i\theta_j\rho_\ell})_{j,\ell=1}^3$. The lattice periodicity needed for the contour translation holds at these actual weight points $k$.

For real $z\in E$, let $y(z)\in E$ be the unique solution of $P\sinh y=z$. Existence and uniqueness follow by minimizing the strictly convex coercive function $\sum_j\cosh y_j-z\cdot y$ on $E$. Translate the contour by $-iy(z)$. After removing the common scalar $b^{-1}e^{bF(z)}$, with
\[
 F(z)=\sum_j\cosh y_j(z)-z\cdot y(z),
\]
the remaining integral has the extension
\[
 J_{b,h}(z)=b\int_D
 \exp\!\left\{b\sum_j\left[\cosh y_j(\cos\theta_j-1)
 +i\sinh y_j(\sin\theta_j-\theta_j)\right]\right\}
 A_\rho(\theta-iy)h(\theta-iy)\,d\theta.
\tag{8}
\]
At actual weight points, $a_\lambda(b)=b^{-1}e^{bF(z)}J_{b,1}(z)$ and $a_\lambda'(b)=b^{-1}e^{bF(z)}J_{b,R}(z)$. The extension is made after translation at weight points. No periodicity is assumed for arbitrary real $bz$.

On each fixed compact $z$-ball, $J_{b,h}$ converges in $C^5$ to
\[
 G(y)A_\rho(-iy)h(-iy),\qquad
 G(y)=\int_Ee^{-\frac12\sum_j\cosh(y_j)w_j^2}\,dw>0.
\tag{9}
\]
Indeed, putting $w=\sqrt b\,\theta$ gives Gaussian domination. The real part of the exponent is at most $-c b|\theta|^2$ on $D$, and each $z$-derivative of its exponent through order five is bounded by $Cb|\theta|^2$ on compact parameter sets. Dominated convergence therefore applies to those derivatives.

Both $J_{b,h}$ and their limits are alternating under coordinate permutations. Division by the Vandermonde
\[
 \Delta(z)=\prod_{i<j}(z_i-z_j)
\]
costs three derivatives and maps $C^5$ convergence to $C^2$ convergence. One way to see the division statement is to divide successively by each wall form using the integral of a directional derivative from its orthogonal projection. The remaining quotient still vanishes on each unprocessed wall.

The divided limiting denominator is positive on all walls because
\[
 \frac{A_\rho(-iy)}{\Delta(z)}
 =\prod_{i<j}\frac{1}{\cosh((y_i+y_j)/2)}>0.
\]
It follows that the symmetric score function
\[
 S_b(z)=\frac{J_{b,R}(z)/\Delta(z)}{J_{b,1}(z)/\Delta(z)}
\]
converges in $C^2$ on compact balls to $S(z)=\sum_j\cosh y_j(z)$. At actual weight points, $s_\lambda(b)=S_b(k/b)$.

Permutation symmetry gives $\nabla S_b(0)=0$, and $D y(0)$ is the identity on $E$. Thus $D^2S(0)=I_E$. On a sufficiently small fixed ball and for all sufficiently large $b$,
\[
 \frac9{20}|z|^2\le S_b(z)-S_b(0)\le\frac{11}{20}|z|^2.
\tag{10}
\]
The weight norm is
\[
 |k|^2=2+2n+\frac23(u^2+uv+v^2).
\tag{11}
\]
For $n=1$, this equals $14/3$. For $n\ge2$, it is at least $8$. Write $Q=u^2+uv+v^2$. Subtracting the two bounds in (10), at $z=k/b$ and $z=\rho/b$, gives
\[
 \frac{-1/5+(9/10)n+(3/10)Q}{b^2}
 \le s_\lambda(b)-s_0(b)
 \le \frac{1/5+(11/10)n+(11/30)Q}{b^2}.
\]
Since $3n^2/4\le Q\le n^2$, these bounds are comparable to $n^2/b^2$ on a sufficiently small ball, chosen so that $n\le b$. At $n=1$, the upper coefficient in these bounds is $5/3$. For $n\ge2$, the lower coefficient is at least $5/2$, with its minimum at $n=2$. This gives a strict score separation between $n=1$ and $n\ge2$ in the small-ball regime. The exact leading coefficient for $n=1$ is
\[
 \frac{|k|^2-|\rho|^2}{2b^2}
 =\frac{4}{3b^2}.
\]

On any compact annulus separated from zero, $S(z)>S(0)=3$. The $C^2$ convergence gives a positive score gap there. The fundamental gap tends to zero like $b^{-2}$, so the annular labels have strictly larger scores for large $b$. Since $|k|/b$ is comparable to $n/b$ for $n\ge1$, this proves both sides of (1) for the remaining labels $n\le4b$. Together with (6), the score estimate holds for all irreducibles. The strict small-ball comparison and the annulus gap show that only the two $n=1$ representations minimize the nontrivial score. Conjugation symmetry gives equality of their scores and (2).

## Proof of the central-label tail bound

For precision, let $K_R=[-R,R]^4\cap\mathbb Z^4$ be the common core inside a finite centered free cube or a reflection-symmetric periodic ambient box. Let $X_R$ be the plaquettes with exactly one link in the internal-link set of $K_R$. The finite-volume interpolation is
\[
 d\mu_{R,t}(U)=Z_{R,t}^{-1}\exp\!\left\{b\sum_{p\notin X_R}R_p(U)+tb\sum_{q\in X_R}R_q(U)\right\}\prod_\ell dU_\ell,
 \qquad 0\le t\le1,
\]
where $R_p(U)=\operatorname{ReTr}U_p$. Mark the orientation-$(1,2)$ plaquette $p_0$ based at the origin and reflect by $\theta(x_1,x_2,x_3,x_4)=(x_2,x_1,x_3,x_4)$. The fixed crossing faces are the orientation-$(1,2)$ plaquettes based at $x_1=x_2$. Each has either zero, two, or four links in $K_R$, so none belongs to $X_R$. In particular, the central crossing-face coefficient stays at $b$ while $t$ changes only the reflected half amplitudes. Let $C$ denote the set of these crossing faces, including $p_0$, and label their normalized Wilson kernels by
\[
 k_b(xy^{-1})=\frac{e^{bR(xy^{-1})}}{a_0(b)}
 =\sum_{\lambda}d_\lambda r_\lambda(b)\chi_\lambda(xy^{-1}).
\tag{12}
\]
The pointwise kernel bound is
\[
 k_b(g)\ge k_*(b)=e^{-3b}/a_0(b),
\tag{13}
\]
since $R(g)\ge-3$.

The posterior weights have the form
\[
 \pi_{R,t}(\boldsymbol\lambda)
 =\frac{h_{R,t}(\boldsymbol\lambda)
           \prod_{q\in C}r_{\lambda_q}(b)}
         {\sum_{\boldsymbol\eta}h_{R,t}(\boldsymbol\eta)
           \prod_{q\in C}r_{\eta_q}(b)},
 \qquad h_{R,t}(\boldsymbol\lambda)\ge0.
\]
The nonnegative coefficients $h_{R,t}$ are squared norms of the half-amplitudes projected onto the corresponding Peter–Weyl blocks. Differentiating the central crossing coefficient in the finite-volume character expansion gives the displayed central-plaquette expectation.

Hold fixed the links $w$ on the reflection plane. Integrate the links in each half independently while keeping the crossing path holonomies fixed. Split each plane-face factor into two positive square roots before the half integrations. The resulting real half amplitude $\Psi_{R,t}(w,x_0,\xi)$ is pointwise nonnegative. Here $x_0$ is the central crossing holonomy and $\xi=(x_q)_{q\in C\setminus\{0\}}$ denotes the other crossing coordinates. The second reflected copy uses $\xi'=(y_q)_{q\in C\setminus\{0\}}$. The central crossing coefficient remains $b$ throughout the interpolation.

After summing the noncentral crossing labels, define
\[
 \Phi_{R,t}(x_0,y_0)=\int dw\,d\xi\,d\xi'\,
 \Psi_{R,t}(w,x_0,\xi)\Psi_{R,t}(w,y_0,\xi')
 \prod_{q\in C\setminus\{0\}} k_b(x_qy_q^{-1}).
\tag{14}
\]
Every factor in this integral is pointwise nonnegative, so $\Phi_{R,t}\ge0$. It is independent of the central representation label. Expanding the single central Peter–Weyl projector, whose integral kernel is $d_\lambda\chi_\lambda(x_0y_0^{-1})$, gives the central-label numerator
\[
 N_{R,t}(\lambda)=d_\lambda r_\lambda(b)
 \int dx_0\,dy_0\,\Phi_{R,t}(x_0,y_0)
 \overline{\chi_\lambda(x_0y_0^{-1})}.
\tag{15}
\]
Summing (15) over labels reconstructs the denominator
\[
 Z_{R,t}=\int dx_0\,dy_0\,\Phi_{R,t}(x_0,y_0)k_b(x_0y_0^{-1})
 \ge k_*(b)\int dx_0\,dy_0\,\Phi_{R,t}(x_0,y_0).
\tag{16}
\]
Since $|\chi_\lambda(g)|\le d_\lambda$, equations (15)–(16) imply (3). The integral in (15) is nonnegative because, before the central projector kernel is written out, it is the quadratic form of the orthogonal Peter–Weyl projector $P_\lambda$ against the positive convolution operators on the other crossing coordinates. The absolute-value estimate is used only for its upper bound. This argument uses a pointwise lower bound on the kernel inside a nonnegative integral. It does not assert a lower bound $K_b\ge k_*I$ for the convolution operator.

Finally, character expansion and its derivative evaluated at the identity yield
\[
 \sum_\lambda d_\lambda^2r_\lambda(b)=\frac{e^{3b}}{a_0(b)},\qquad
 \sum_\lambda d_\lambda^2r_\lambda(b)s_\lambda(b)
 =\frac{3e^{3b}}{a_0(b)}.
\tag{17}
\]
Therefore
\[
 \sum_\lambda d_\lambda^2r_\lambda(b)\delta_\lambda(b)
 =\frac{e^{3b}}{a_0(b)}(3-s_0(b))<\infty.
\tag{18}
\]
The score theorem gives $\delta_\lambda\ge0$. Combining (3) with (18) proves (4).

## What remains open

The tail estimate controls only large central labels. It does not prove stability of any finite collection of low-label marginals between the two endpoint profiles. It also does not bound the posterior shell score or its covariance with the central score. Thus this result supplies a high-label integrability input for one YM-C9 comparison route. The fixed-coupling free/periodic central-plaquette equality and the Yang–Mills mass-gap problem remain open.
