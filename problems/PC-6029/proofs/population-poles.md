# Population poles and the screened response

Use $\hbar=k_{\mathrm B}=1$, $k>0$, $m,T>0$, $g_s\in\mathbb N_{>0}$ and $\mu\in\mathbb R$. Take the thermodynamic limit at fixed density and positive common switching rate $\eta$, after taking the amplitude derivatives at zero field. The unperturbed spin occupation is $f_\beta(e-\mu)=(1+e^{(e-\mu)/T})^{-1}$. The density normalization per unit volume and the symmetric derivative conventions are those of [analysis.md](../analysis.md).

Write $q_+=(k,\omega+i\eta)$, $q_-=(-k,-\omega+i\eta)$, $Z_\eta=Z_0(q_+,q_+,q_-)$, $b=m/k$, $a=k^2/m$, and

$$
 F(p)=A_F\log(1+e^{(\mu-p^2/(2m))/T}),\quad A_F=\frac{g_s mT}{4\pi^2},
 \qquad h_\omega(x)=F(b(\omega-x)-k/2)-F(b(\omega-x)+k/2).
$$

All integrals below are Lebesgue integrals at positive $\eta$, or explicitly specified contour integrals. $F$ includes the exact transverse momentum integral and the spin multiplicity.

**Proposition 1.** For real $\omega$, set $c_2=i\pi b\,h_\omega(0)$ and $c_1=-\pi b\,h_\omega'(0)$. Then

$$
 Z_\eta=\frac{c_2}{\eta^2}+\frac{c_1}{\eta}+R_\eta,\qquad |R_\eta|\le C_Z .
\tag{P1}
$$

A cutoff $\eta_0>0$ and $C_Z$ valid for $0<\eta\le\eta_0$ appear below. They depend on $k,m,T,\mu,g_s$ and are independent of real $\omega$. For $\omega\ne0$, $c_2=-i\,\operatorname{Im}L_0^R(k,\omega)\ne0$. For $\omega=0$ one has $c_2=0$ and

$$
 c_1=C_{\rm stat}:=\frac{g_s m^2}{4\pi k} f_\beta(k^2/(8m)-\mu)>0.
\tag{P2}
$$

**Strip and tail estimates.** Define

$$
 \lambda=\frac{1}{2mT},\qquad
 P_0=\sqrt{2m(|\mu|+2T)},\qquad
 s_p=\min\{\sqrt{mT},\,\pi mT/(4P_0)\},\qquad
 \delta=\frac{k s_p}{2m}.
$$

For $p=u+iv$ and $|v|\le s_p$, the argument of the exponential in $F(p)$ has imaginary part $-uv/(mT)$. On $|u|\le P_0$ its magnitude is at most $\pi/4$ in imaginary part. On $|u|\ge P_0$ the exponential has modulus at most $e^{-3/2}$. Thus $1+\exp((\mu-p^2/(2m))/T)$ has strictly positive real part throughout the strip. Use the principal logarithm there. On the tail, $|\log(1+w)|\le 2|w|$ for $|w|\le 1/2$, giving

$$
 |F(u+iv)|\le 2A_F \exp(|\mu|/T+1/2)\exp(-\lambda u^2)
 \quad (|u|\ge P_0).
\tag{P3}
$$

For $|u|\le P_0$, its modulus is bounded by $A_F[\log(1+\exp(|\mu|/T+1/2))+\pi/2]$. The following two constants bound its supremum and the integral of its absolute value along each horizontal line in the strip:

$$
 M_F=A_F[\log(1+\exp(|\mu|/T+1/2))+\pi/2+1],\quad
 B_F=2P_0 M_F+\frac{2A_F e^{|\mu|/T+1/2-\lambda P_0^2}}{\lambda P_0}.
$$

Here and below, $\int_{|u|>R} e^{-\lambda u^2}\,du\le e^{-\lambda R^2}/(\lambda R)$, by the substitution $u\,du$ on each tail. Consequently $H_\infty=2M_F$, $H_1=2B_F/b$ are respective bounds for $h_\omega$ on $|\operatorname{Im}x|\le 2\delta$ and its $L^1$ norm on each horizontal line there. Real shifts of $x$ satisfy the same bounds. In particular, all vertical edges in the contour shifts below tend to zero by (P3). The bounds also apply to sequences of parameters in compact subsets of the specified domain.

**Exact integrand and contour shift.** Use $x=\omega-kp/m-a/2$, so $dp$ corresponds to $b\,dx$ after reversing the integration limits. Let

$$
 S(x)=\frac{h_\omega(x)}{x^2+\eta^2},\qquad
 U(x)=\frac{h_\omega(x)/(x+i\eta)-h_\omega(x-a)/(x-a+i\eta)}
                 {x-a/2+i\eta}.
$$

The opposite input pair has an intermediate matrix element $S(x+a)-S(x)$ and the two positive inputs have $U(x)$. The recursion (11) gives

$$
 Z_\eta=b\int_{\mathbb R}
 I(x)\,dx,\qquad
 I(x)=\frac{2[S(x+a)-2S(x)+S(x-a)]+U(x)-U(x+a)}{x+3i\eta}.
\tag{P4}
$$

The factor two reflects the two choices of a positive input in the last commutator. In the opposite pair recursion the difference of the two usual one-body denominators gives $2i\eta/(x^2+\eta^2)$. The pair's zero spatial momentum then gives the divisor $2i\eta$. Thus only the trace of this intermediate matrix vanishes.

Take $\eta_0=\delta/2$. Shift $I$ to $\mathbb R+i\delta$. Its only upper poles are at $x=i\eta,\,-a+i\eta,\,a+i\eta$, with the latter two separated from the central pole by $a$. Every denominator belonging to $U$, including its shift, has its poles below the real axis. The residue theorem gives the exact identity

$$
 Z_\eta=i\pi b\,h_\omega(i\eta)
       \left(\frac{1}{\eta^2}-\frac{16}{a^2+16\eta^2}\right)
       +b\int_{\mathbb R+i\delta} I(x)\,dx .
\tag{P5}
$$

Indeed the central upper pole contributes $i\pi b h_\omega(i\eta)/\eta^2$. The combined residue contribution of the separated peaks is $2\pi b h_\omega(i\eta)\,[(-a+4i\eta)^{-1}+(a+4i\eta)^{-1}]/\eta$, which equals the second term of the prefactor in (P5). The opposite signs of $a$ in this sum remove its potential $1/\eta$ term. This cancellation holds at every real $\omega$. Every factor of the three linear divisors of each term on the shifted contour has modulus at least $\delta/2$. The sum of numerator weights is at most $8+4=12$, so the absolute value of the contour contribution is bounded by $96 b H_1/\delta^3$. This estimate covers both the neighborhoods of all real resonance centers and the integral away from them.

Cauchy's coefficient bound on the circle of radius $\delta$ yields

$$
 |h_\omega(i\eta)-h_\omega(0)-i\eta h_\omega'(0)|
 \le 2H_\infty \eta^2/\delta^2,
$$

which proves (P1) with, for example,

$$
 C_Z=b\left(\frac{96 H_1}{\delta^3}
       +\frac{2\pi H_\infty}{\delta^2}+\frac{16\pi H_\infty}{a^2}\right).
\tag{P6}
$$

To identify the coefficients, put $p_*=m\omega/k-k/2$. The linear retarded boundary has imaginary part $-\pi b\,h_\omega(0)$, since $y/(x^2+y^2)$ is an approximate identity of mass $\pi$. Its real boundary exists by the same upward contour shift used below. The two energies at $p_*$ and $p_*+k$ differ by $\omega$, and $F(p)$ strictly decreases with $p^2/(2m)$. This gives $\operatorname{sgn} h_\omega(0)=\operatorname{sgn}\omega$. At $\omega=0$, $p_*=-k/2$; differentiating $F$ gives $F'(p)=-g_s\,p\,f_\beta(p^2/(2m)-\mu)/(4\pi^2)$, hence $h_0'(0)=-g_s m f_\beta(k^2/(8m)-\mu)/(4\pi^2)$. This proves (P2). The original $O(\eta^{-1})$ and $O(1)$ remainder orders follow, with (P1) also identifying the subleading dynamic term.

**Linear screening.** For any $K>0$, let $b_K=m/K$ and set $w_K(t)=b_K[F(b_Kt-K/2)-F(b_Kt+K/2)]$. It is odd and strictly positive for $t>0$. The spectral representation is

$$
 L_0(K,z)=\int_{\mathbb R}\frac{w_K(t)}{z-t}\,dt
           =\int_0^\infty\frac{2t\,w_K(t)}{z^2-t^2}\,dt.
\tag{P7}
$$

For $\operatorname{Im}z>0$ and $\operatorname{Re}z\ne0$, the imaginary part of $L_0$ has strict sign opposite to $\operatorname{Re}z$, by the sign of $\operatorname{Im}z^2$. For purely imaginary $z$, (P7) is strictly negative and real. On the real boundary the imaginary part is $-\pi w_K(\Omega)$, nonzero at $\Omega\ne0$. At zero real frequency $L_0^R(K,0)=-2\int_0^\infty w_K(t)\,dt/t<0$, a convergent integral since $w_K(t)=O(t)$ at zero. Thus for $0<v(K)<\infty$ there are no zeros of $\epsilon(K,z)=1-v(K)L_0(K,z)$ in the open upper half-plane or on the real retarded boundary at $K>0$ in this finite-temperature model. One has $|\epsilon_R(K,\Omega)|\ge v(K)\pi |w_K(\Omega)|$ when $\Omega\ne0$, and $\epsilon_R(K,0)>1$. For $v(K)=0$ simply use $\epsilon=1$.

There is a quantitative boundary estimate. With $h_{K,\Omega}$, $H_{1,K}$, $\delta_K$ defined by replacing $k,\omega$ by $K,\Omega$, shift $x$ to $\mathbb R+i\delta_K$ in the linear integral $b_K\int h_{K,\Omega}(x)/(x+iy)\,dx$. There are no upper poles for $y>0$, and the integral on the shifted line extends to $y=0$. Subtracting the two fractions gives

$$
 |L_0(K,\Omega+iy)-L_0^R(K,\Omega)|
 \le b_K H_{1,K}y/\delta_K^2,\qquad y\ge0 .
\tag{P8}
$$

This representation is differentiable in $\Omega$, locally with bounded derivative, by the same strip bounds and differentiation under the integral. Alternatively, in $L_0(K,\Omega+iy)$ move the contour for $t$ below the real axis in (P7) before varying the real part of the denominator. Isotropy gives $L_0(-k,-\omega+i\eta)=L_0(k,\omega+i\eta)^*$.

**Quadratic cascade.** Write $Y_{\rm in}=Y_0(q_+,q_+)$ and $Y_{\rm out}=Y_0(2q_+,q_-)$. The former is $b\int U(x)\,dx$. The latter is $b\int J(x)\,dx$, with $h=h_\omega$ and

$$
 J(x)=\frac{1}{x+3i\eta}
 \left[\frac{h(x+a)}{x+a-i\eta}-\frac{h(x-a)}{x-a-i\eta}
       +\frac{h(x)+h(x-a)}{2(x-a/2+i\eta)}
       -\frac{h(x+a)+h(x)}{2(x+a/2+i\eta)}\right].
\tag{P9}
$$

Both formulas follow directly by applying the two-input recursion to the indicated fields. Shifting as in (P5) gives $|Y_{\rm in}|\le M_{\rm in}:=2bH_1/\delta^2$. The two upper poles of $J$ are at $\pm a+i\eta$; the extra denominator at either pole has modulus at least $a$. Thus $|Y_{\rm out}|\le M_{\rm out}:=b(16H_1/\delta^2+4\pi H_\infty/a)$. The shifted integrals and explicit residues have finite limits and are continuous as $\eta\downarrow0$. All estimates here are for $0<\eta\le\delta/2$, including for $\omega=0$.

**Proposition 2.** In the repulsive Hartree model with the exact spatial constant mode projected out, let $\chi_\eta$ be the coefficient of $A^3$ in the positive fundamental Fourier component of $Ae^{\eta t}\cos(kx-\omega t)$, with $e^{3\eta t}$ factored out. Set $D_\eta=\epsilon(2q_++q_-)\epsilon(q_+)^2\epsilon(q_-)$, $D_0=\epsilon_R(k,\omega)^2|\epsilon_R(k,\omega)|^2$. Then

$$
 \chi_\eta=\frac{Z_\eta+Y_{\rm out}\,\dfrac{v(2k)}{\epsilon(2q_+)}\,Y_{\rm in}}{16D_\eta}.
\tag{P10}
$$

Equation (14) of the main analysis is a symmetric third derivative, with three pairings. Two pairings have exactly zero spatial transfer and vanish under the projection. The other pairs the two positive inputs. The three permutations of $+,+,-$ give $3(A/2)^3/3!=A^3/16$. The output rate is $3\eta$ and $\epsilon(q_-)$ has the conjugate boundary value specified above.

In particular, for fixed $\omega\ne0$,

$$
 \chi_\eta=\frac{-i\,\operatorname{Im} L_0^R(k,\omega)}{16D_0\eta^2}
 +O(\eta^{-1}),
\tag{P11}
$$

and at strictly zero real frequency,

$$
 \chi_\eta=\frac{C_{\rm stat}}{16\epsilon_R(k,0)^4\eta}+O(1).
\tag{P12}
$$

For explicit bounds, index the four external factors (including the two repeated factors) and the second harmonic by $j$. Denote their nonzero boundary values by $\epsilon_{j,0}$, their momentum magnitude by $K_j$, and their imaginary frequency by $c_j^{\rm rate}\eta$, with rates $3,1,1,1,2$. Set $s_j=v(K_j)c_j^{\rm rate} b_{K_j} H_{1,K_j}/\delta_{K_j}^2$ and

$$
 \eta_*=\min\!\left\{\delta/2,\ \min_{j:\,s_j>0}\frac{|\epsilon_{j,0}|}{2s_j}\right\},
 \qquad M_D=\prod_{j\ {\rm external}} \frac{2}{|\epsilon_{j,0}|},\qquad
 B_D=M_D\sum_{j\ {\rm external}}\frac{s_j}{|\epsilon_{j,0}|}.
$$

Omit the inner minimum for vanishing interaction. For $0<\eta\le\eta_*$, (P8) gives $|\epsilon_j(\eta)|\ge|\epsilon_{j,0}|/2$. Telescoping the product of reciprocals gives $|D_\eta^{-1}|\le M_D$ and $|D_\eta^{-1}-D_0^{-1}|\le B_D\eta$. Define $M_C=2v(2k)M_{\rm in}M_{\rm out}/|\epsilon_{2,0}|$ for the second-harmonic factor. The difference in (P11) is bounded by

$$
 \frac{|c_2| B_D+M_D[|c_1|+(C_Z+M_C)\eta_*]}{16\eta}.
$$

At zero frequency the difference in (P12) is bounded by $[|c_1|B_D+M_D(C_Z+M_C)]/16$. These constants depend only on the stated gas parameters, the interaction at the two momenta and the indicated boundary dielectric values. They can be chosen uniformly on compact subsets with $k,m,T>0$, finite $\mu,\omega$ and bounded repulsive Coulomb strength, since the dielectric values are continuous and nonzero there. Neither leading term can be canceled by the bounded cascade.

**Joint low-frequency approach.** Since $h_\omega(x)=h_0(x-\omega)$ and $h_0$ is odd, $-\pi b h_\omega'(0)\to C_{\rm stat}$ as $\omega\to0$. The leading dynamic term $c_2/\eta^2$ is purely imaginary for real $\omega$. The bounded remainder in (P1) implies $\operatorname{Re}Z_\eta\ge C_{\rm stat}/(2\eta)-C_Z$ for all sufficiently small $|\omega|$. The cascade stays bounded and $D_\eta$ stays bounded above in that neighborhood. Thus $|\chi_\eta|$ diverges along every joint real $\omega\to0,\eta\downarrow0$ in the same exact spatial projection and continuum protocol. If $\omega/\eta\to s\in\mathbb R$, the more precise limit is

$$
 \eta\chi_\eta\longrightarrow
 \frac{C_{\rm stat}(1+i s)}{16\epsilon_R(k,0)^4}.
\tag{P13}
$$

This uses $h_\omega(0)=-\omega h_0'(0)+O(\omega^3)$. The constants in that expansion depend on the same strip bounds. The theorem concerns an amplitude derivative taken at positive switching rate. Interchanging it with a finite-amplitude evolution for an unlimited time, or with an equilibrium preparation, defines a different response problem.
