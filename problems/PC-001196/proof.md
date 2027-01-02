# A sharper uniform phase-tail bound for the PC-001196 sandwich

**Claim type:** analytic improvement of the accepted partial result in Physics Commons issue [#9966](https://github.com/OpenRSI-Foundation/physics-commons/issues/9966). The card's asymptotic confinement question remains open.

## Result

Let \(Z=\sum_{j=1}^N a_j e^{i\Theta_j}\), where the phases are independent and uniform on \([0,2\pi)\), \(a_j\geq0\), and \(\sum_j a_j^2=1\). There is an absolute constant \(C\), independent of \(N\) and of the coefficient array, such that
\[
  \Pr(|Z|\leq t)\leq Ct,\qquad 0<t\leq1.
\]
Consequently, for every \(0<s<1\),
\[
  \sup_{N,(a_j)}\mathbb E|Z|^{-s}<\infty.
\]
The exponent 1 in the uniform small-ball estimate is sharp: two equal coefficients give a probability proportional to \(t\) near zero.

In the accepted #9966 argument, the normalized oscillator field at each fixed configuration point is exactly such a sum: its squared coefficients sum to one and its phases remain independent uniform phases. Replacing the old one-dimensional projection estimate \(\Pr(|Z|\leq t)\leq C t^{1/2}\) by this two-dimensional complex estimate gives
\[
 \mathbb E e^{bY}\leq C_b\quad(0<b<1/2),
\]
for the phase budget \(Y\) defined below. Every other step of #9966 is unchanged. In its probability sandwich, the admissible range therefore improves from \(0<b<1/4\) to \(0<b<1/2\):
\[
 \Pr(R_K\geq r+\eta)-O(K^{-b\eta/3})\leq p_M(r)
 \leq \Pr(R_K\geq r-\eta)+O(K^{-b\eta/3}),
 \qquad 0<b<1/2,
\]
where \(M=K^2\), \(0<r<1\), and \(0<\eta<1\). To state the inherited statistic, let \(\mu(C)\) be the initial Born mass of a mesh cell, let \(p_j(C)\) be the transported nonequilibrium mass at return \(2\pi j\), and set \(u_j(C)=p_j(C)/\mu(C)\), \(A_j(a)=\sum_{u_j(C)>K^a}p_j(C)\), and \(R_K=\liminf_{j\to\infty}\int_0^1 A_j(a)\,da\). The probabilities in the sandwich are over the IID uniform phases. Equivalently, the error is \(O(M^{-b\eta/6})\). This improves the available polynomial exponent by a factor of two. It does **not** estimate either probability involving \(R_K\), and does not determine whether \(p_M(r)\) vanishes.

## Proof of the uniform complex small-ball estimate

The signs of real coefficients can be absorbed into the uniform phases, so take nonnegative \(a_j\). Put \(\delta=1/8\), and let \(a_* = \max_j a_j\).

**Case 1: \(a_*^2\geq\delta\).** Condition on all phases except one attaining \(a_*\). The remaining vector is uniform on a circle of radius \(a=a_*\), translated by a fixed vector of length \(d\). If \(t\geq a/2\), the trivial probability bound 1 is at most \(2t/a\). If \(t<a/2\), a nonempty intersection with the radius-\(t\) disk implies \(a-t\leq d\leq a+t\), hence \(d>a/2\). Let \(\alpha\in[-\pi,\pi]\) be angular displacement from the circle point closest to the origin. Every point in the disk obeys
\[
 t^2\geq(d-a)^2+2ad(1-\cos\alpha)\geq 2ad\,2\alpha^2/\pi^2\geq 2a^2\alpha^2/\pi^2,
\]
using \(1-\cos\alpha\geq2\alpha^2/\pi^2\) on this interval. The allowed arc therefore has angular length at most \(Ct/a\), so its conditional probability is at most \(Ct/a\leq C\delta^{-1/2}t\). This also covers near-tangency because the allowed arc shrinks as the closest distance approaches \(t\). Averaging gives the unconditional bound.

**Case 2: \(a_*^2<\delta\).** The characteristic function on \(\mathbb R^2\) is radial:
\[
 \chi(\xi)=\mathbb E e^{i\xi\cdot (\Re Z,\Im Z)}
   =\prod_j J_0(a_j|\xi|).
\]
There is an absolute \(c_0>0\) with \(|J_0(u)|\leq(1+c_0u^2)^{-1/4}\) for all \(u\geq0\). To see existence of such a constant, use the power series at zero (NIST DLMF §10.2(ii), Eq. 10.2.2), \(|J_0(u)|<1\) for every \(u>0\) from its integral representation (DLMF §10.9(i), Eq. 10.9.1), and the fixed-order large-argument estimate (DLMF §10.17(i), Eq. 10.17.3); compactness fills the interval between the two asymptotic regions. Since \(x\mapsto\log(1+A x)/x\) decreases for \(x>0\), for \(0\leq x\leq\delta\)
\[
 \log(1+A x)\geq\frac{x}{\delta}\log(1+A\delta).
\]
With \(A=c_0|\xi|^2\), \(\sum_j a_j^2=1\), and \(a_j^2<\delta\), this yields
\[
 |\chi(\xi)|\leq(1+c_0\delta|\xi|^2)^{-1/(4\delta)}
                 =(1+c_0\delta|\xi|^2)^{-2}.
\]
The right side is integrable on \(\mathbb R^2\), with integral \(\pi/(c_0\delta)\). Fourier inversion therefore gives a density bounded by \(1/(4\pi c_0\delta)\). A disk of radius \(t\) has area \(\pi t^2\), so its probability is at most a constant times \(t^2\), and hence at most a constant times \(t\) for \(0<t\leq1\).

Writing the negative moment as a tail integral, the contribution from \(|Z|\ge1\) is at most one, while the part below one is \(s\int_0^1\Pr(|Z|<t)t^{-s-1}dt\). The small-ball bound therefore gives, for \(0<s<1\), \(\mathbb E|Z|^{-s}\leq 1+sC\int_0^1t^{-s}dt=1+sC/(1-s)\).

To see sharpness of the uniform exponent, take \(a_1=a_2=1/\sqrt2\). Then
\[
 |Z|=\sqrt2\,\big|\cos((\Theta_1-\Theta_2)/2)\big|,
 \quad \Pr(|Z|\leq t)=\frac2\pi\arcsin(t/\sqrt2)\sim\frac{\sqrt2}{\pi}t.
\]

## Transfer to #9966

For the wave field \(\psi(q)\), set \(m(q)=\mathbb E_\Theta|\psi(q)|^2\) and \(Z(q)=\psi(q)/\sqrt{m(q)}\). At each fixed \(q\), the coefficients of \(Z(q)\) have squared sum one; the lemma is uniform in those coefficients and so in \(q\) and \(K\). The proof of #9966 defines
\[
 Y=\int p(q)\left[\log\frac{p(q)}{K|\psi(q)|^2}\right]_+dq.
\]
Its Mehler estimate gives \(p(q)/(K m(q))\leq C e^{|q|^2}\). Jensen with respect to \(p(q)dq\), followed by \(e^{b[\log x]_+}\leq1+x^b\), bounds \(\mathbb E e^{bY}\) by a finite Gaussian integral times \(\sup_q\mathbb E|Z(q)|^{-2b}\). The lemma supplies this for every \(2b<1\), i.e. \(b<1/2\). The initial-entropy tail in #9966 already has an exponential moment of order 1. The final union bound and all deterministic all-return inequalities in #9966 therefore retain their stated form with the larger admissible range \(b<1/2\).

## Scope

This is an improvement to the quantitative error term in #9966, not a new dynamical estimate. The universal complex-phasor lemma is sharp in its small-ball power, but that does not prove sharpness for the specific oscillator coefficient arrays. No conclusion is drawn about the limiting value or decay rate of \(p_M(r)\); the distribution of \(R_K\) remains the open dynamical/statistical part.
