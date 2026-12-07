# Counterexample to the registered PC-1838 inequality

This note addresses the archived registered statement. The problem overview
defines the kinetic ratio, density weight, and energy convention.
[Notation and scope](README.md#notation-and-scope) · [Registered version](source_manifest.json)

For every fixed integer $q\ge1$ there is a sequence of normalized, antisymmetric, compactly supported $H^1$ Slater determinants for which

$$
u=\frac{\int |\nabla\rho|}{I}\longrightarrow0,\qquad
\frac{\int_{\{R=1\}}\rho^{4/3}}{I}\longrightarrow1,\qquad
\frac{-E_{\rm ind}}{I}\longrightarrow\kappa_\square>\frac{47}{50}>\frac{15}{16}>C_D(q),
$$

where $I=\int\rho^{4/3}$ and $\kappa_\square$ is the Hartree energy of the density-one unit cube. This refutes the registered theorem for each $q$, regardless of the choice of its high-kinetic constant above $C_D(q)$. The determinants use one fixed spin and the problem's squared-gradient convention.

## Orthonormal orbitals and their density

Fix an integer $M\ge 2$ and $0<\varepsilon<1/4$. Let $\theta:[0,1]\to\mathbb R$ be the piecewise linear function with values $0,-\pi/2,0,\pi/2$ at $0,1/4,1/2,1$, respectively. For each integer $j$ define a real orbital $w_j$ by

$$
w_j(t)=
\begin{cases}
\sin\theta((t-j+\varepsilon)/(2\varepsilon)), & j-\varepsilon\le t\le j+\varepsilon,\\
1, & j+\varepsilon\le t\le j+1-\varepsilon,\\
\cos\theta((t-j-1+\varepsilon)/(2\varepsilon)), & j+1-\varepsilon\le t\le j+1+\varepsilon,\\
0, & \text{elsewhere}.
\end{cases}
$$

The endpoint values agree. These functions are Lipschitz and compactly supported. Each linear leg gives the time averages $1/2$ for both $\sin^2\theta$ and $\cos^2\theta$. The time averages of $\sin\theta\cos\theta$ on the three legs are $-1/\pi,-1/\pi,1/\pi$. The leg lengths are $1/4,1/4,1/2$, so the total overlap integral over a transition is zero. Each orbital has norm one, adjacent orbitals have inner product zero, and orbitals separated by two or more cells have disjoint supports.

Write $d(t)=\sum_{j=0}^{M-1}w_j(t)^2$. At an internal transition the two squares add to one. It follows that $0\le d\le1$, $d=1$ on $[\varepsilon,M-\varepsilon]$, and $\int d=M$. Each outer transition contributes total variation 3 because its square traverses $[0,1]$ three times. Thus $\int|d'|=6$.

For $\mathbf j\in\{0,\ldots,M-1\}^3$ use the spin orbitals

$$
\varphi_{\mathbf j}(x,s)=\boldsymbol 1_{s=1}e^{ikx_1}\prod_{i=1}^{3} w_{j_i}(x_i),
\qquad k^2=K_q=\frac35(6\pi^2/q)^{2/3}.
$$

Tensor products and the common phase preserve orthonormality. Their determinant has $N=M^3$ particles and spin-summed density $\rho(x)=\prod_i d(x_i)$. The kinetic density is the sum of the squared orbital gradients. The determinant identities for both marginals follow by expanding the determinant and integrating over the other $N-1$ orthonormal orbitals. The product rule and $|\nabla\rho|\le\sum_i |\partial_i\rho|$ give $\int|\nabla\rho|\le18M^2$. All Coulomb integrals are finite because the orbitals are bounded and compactly supported and the Coulomb singularity is locally integrable.

On the core cube $Q_{\mathbf j}=\prod_i[j_i+\varepsilon,j_i+1-\varepsilon]$, precisely one orbital is present almost everywhere and has modulus one. Here $\rho=1$ and $T_\Psi=k^2$, so $R=1$. Consequently

$$
M^3(1-2\varepsilon)^3\le I\le M^3,\qquad
u\le\frac{18}{M(1-2\varepsilon)^3},\qquad
\frac{1}{I}\int_{\{R=1\}}\rho^{4/3}\ge(1-2\varepsilon)^3.
$$

The upper bound uses $\rho\le1$. Choose, for example, $\varepsilon=1/(4M)$.

## Exchange and the gap

For a Slater determinant the pair density at distinct points is the direct product of densities minus the squared Hilbert-Schmidt norm of the one-body kernel, with a factor $1/2$ for unordered pairs. This follows by integrating over the other $N-2$ particles in the determinant expansion. With $\gamma$ the kernel of the occupied projection, this gives

$$
-E_{\rm ind}=\frac12\iint\frac{\|\gamma(x,y)\|_{\rm HS}^2}{|x-y|}\,dx\,dy.
$$

For $x,y\in Q_{\mathbf j}$ the squared norm is one. The integrand is nonnegative everywhere. Scaling each core to the unit cube and using $I\le M^3$ yields

$$
\frac{-E_{\rm ind}}{I}\ge (1-2\varepsilon)^5\kappa_\square,\qquad
\kappa_\square=\frac12\iint_{[0,1]^3\times[0,1]^3}\frac{dx\,dy}{|x-y|}.
$$

The limit equals $\kappa_\square$. Kernel values between distinct cores vanish, and every other contribution has at least one position in the part of $[-\varepsilon,M+\varepsilon]^3$ outside the cores, of volume $O(M^3\varepsilon)$. By Cauchy–Schwarz $\|\gamma(x,y)\|_{\rm HS}^2\le\rho(x)\rho(y)\le1$. A nonzero kernel also requires at least one orbital supported at both positions, which implies $|x-y|\le\sqrt3(1+2\varepsilon)$. The additional exchange is therefore at most $O(M^3\varepsilon)\int_{|z|\le3}|z|^{-1}dz$. Divide by $I$, use $I/M^3\to1$, and let $\varepsilon\to0$.

For an elementary certificate of the gap, let $Z=X-Y$ for independent unit-cube uniforms. The density of $Z$ is $\prod_i(1-|z_i|)_+$ and $\mathbb E|Z|^2=1/2$. Work in the first octant and let $n=z/|z|$ be a unit direction. The surface integrals of $1,n_i,n_i n_j$ for $i\ne j$, and $n_1n_2n_3$ over that octant are $\pi/2,\pi/4,1/3,1/8$. They follow by integrating $n=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)$ for $0\le\theta,\phi\le\pi/2$ against $\sin\theta\,d\theta\,d\phi$. Expand $\prod_i(1-r n_i)$ and integrate powers of $r$ between 0 and 1. The resulting inside-ball contribution and outside-ball moments are

$$
\frac12\mathbb E[|Z|^{-1}\boldsymbol 1_{|Z|\le1}]=\frac9{10},\qquad
\mathbb P(|Z|>1)=\frac{5\pi-13}{30},\qquad
\mathbb E[|Z|^{2}\boldsymbol 1_{|Z|>1}]=\frac{\pi}{5}-\frac{29}{56}.
$$

The convexity estimate $s^{-1/2}\ge(3-s)/2$ gives

$$
\kappa_\square\ge\frac9{10}+\frac34\frac{5\pi-13}{30}-\frac14\left(\frac\pi5-\frac{29}{56}\right)
=\frac{789}{1120}+\frac{3\pi}{40}>\frac{47}{50}.
$$

The first comparison follows from $\pi>3.1415$. Also $C_D(q)\le C_D(1)<15/16$ because $\pi>384/125$, which gives $6/\pi<(5/4)^3$.

## Contradiction and the kinetic excess

Write $d\mu=\rho^{4/3}dx/I$. If the registered coefficient $f$ existed, its prescribed range and the core estimate would imply

$$
0\le\int f(R)\,d\mu-C_D(q)\le (C_{\rm LO}-C_D(q))\big[1-(1-2\varepsilon)^3\big].
$$

The correction $b(u)$ tends to zero, so the registered inequality would imply $\limsup(-E_{\rm ind}/I)\le C_D(q)$. The cube estimate contradicts it. The proof uses only the value and boundedness of $f$ on $[0,\infty)$ and the vanishing of $b$ at zero.

Take an internal transition in the first coordinate and let the other two coordinates lie in core intervals. In this region $\rho=1$ and the kinetic excess above $K_q$ is $|\theta'|^2/(2\varepsilon)^2$, because the two orbital derivatives contribute $\cos^2\theta+\sin^2\theta=1$ and the common phase adds $K_q\rho$. The integral of the excess in the first coordinate over a single transition is $5\pi^2/(4\varepsilon)$. The density-weighted positive excess in $R$ satisfies

$$
\int (R-1)_+\,d\mu\ \ge\ \frac{5\pi^2}{4K_q\varepsilon}\left(1-\frac1M\right)(1-2\varepsilon)^2.
$$

It diverges while $R=1$ on a set of weight tending to one. On the same slabs,
$\sqrt R-1\ge |\theta'|/(2\varepsilon\sqrt{K_q})-1$, so

$$
\int(\sqrt R-1)_+\,d\mu
\ge\left(\frac{3\pi}{2\sqrt{K_q}}-2\varepsilon\right)
\left(1-\frac1M\right)(1-2\varepsilon)^2 .
$$

This uses $\int_0^1|\theta'|=3\pi/2$. In particular the square-root excess stays bounded away from zero.

For each $0<p<1/2$, the same example has $\int(R^p-1)_+\,d\mu\to0$. The numerator is supported off the cores and bounded pointwise by $K_q^{-p}(T_\Psi)^p\rho^{(4-5p)/3}$. This is at most $C_{p,q}\varepsilon^{-2p}$, since there are at most eight orbitals at any point, all orbital amplitudes are bounded by one, and their derivatives are $O_q(\varepsilon^{-1})$. The part of $[-\varepsilon,M+\varepsilon]^3$ outside the cores has volume $O(M^3\varepsilon)$. Dividing by $I\ge M^3(1-2\varepsilon)^3$ proves the bound $C_{p,q}\varepsilon^{1-2p}$. Thus replacing the square-root excess in the corrected theorem by any smaller positive power would restore the contradiction.

For $q\ge2$ a real version replaces $\boldsymbol1_{s=1}e^{ikx_1}$ by the common real unit spinor $(\cos(kx_1),\sin(kx_1),0,\ldots,0)$. The spinor preserves inner products, adds $K_q\rho$ to the kinetic density, and leaves the Hilbert-Schmidt norm of the one-body kernel unchanged. All the bounds then hold for real determinants with zero particle current.

The registered claim is described in the official task package, and the original physical question is in the final paragraph of Elliott Lieb's section in the 2014 chapter. [Physics Commons PC-1838](https://openrsi.foundation/openrsi-physics/#commons/p/PC-1838), [official verifier statement](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/blob/main/tasks/PC-001838/tests/verifier/statement.md), [Bach and Delle Site](https://arxiv.org/abs/1406.4475).
