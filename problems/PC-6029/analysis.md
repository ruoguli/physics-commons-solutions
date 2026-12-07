# PC-6029: neutral projection, causal limits, and the equilibrium constraint

Ruogu Li · DEEPCURVE · [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

Revision 2, 6 December 2026. **Submission category: negative result about the stationary collisionless coefficient in the specified protocol.** The derivation also gives the finite-switching-rate coefficient, the distinct-transfer limits and the fixed-number static RPA formula. Physics Commons lists expert review.

The problem asks about a neutral finite-temperature homogeneous electron gas, at fixed particle number, with an external potential energy

$$
u_{\rm ext}(\mathbf x,t)=A\cos(\mathbf k\cdot\mathbf x-\omega t),\qquad \mathbf k\ne0.
$$

Projecting out the exact spatial zero mode removes two Hartree cascades. In the thermodynamic gas the remaining response has a population pole as the common switching rate tends to zero. At fixed nonzero real frequency the leading order is $\eta^{-2}$. At zero real frequency the leading order is $\eta^{-1}$. The finite equilibrium result is recovered by a different order through distinct spatial transfers.

The estimates and assumptions for these claims are in the [population-pole proof](proofs/population-poles.md), [distinct-input limit proof](proofs/limit-orders.md) and [fixed-number preparation](proofs/fixed-number.md). The [literature audit](literature.md) records the scope of prior work and the [completion audit](completion-audit.md) maps the results to PC-6029.

**1. Conventions and conserved-number response.** Set $\hbar=k_{\mathrm B}=1$, take the perturbation to be a potential *energy*, and use Fourier factors $e^{i\mathbf k\cdot\mathbf x-izt}$. The density $n_+(A)$ is the positive fundamental Fourier coefficient. For the real cosine drive, at $t=0$,

$$
n_+(A)=\frac A2\chi^{(1)}(q)+A^3\chi^{(1,3)}(q)+O(A^5).
\tag{1}
$$

A convention using $2a\cos$, with the cubic coefficient of $a^3$, gives eight times the coefficient in (1). A convention reporting the density's cosine amplitude gives an additional factor of two in a static real response.

Define ideal response kernels by the Taylor expansion in the total scalar field $\phi$, with momentum/frequency matching implicit:

$$
\delta n=L_0\phi+\frac12Y_0[\phi,\phi]
                    +\frac16Z_0[\phi,\phi,\phi]+\cdots.
\tag{2}
$$

Thus $Y_0,Z_0$ are symmetric functional derivatives, not kernels with the factorial already absorbed.

For a switched-on real drive take

$$
 q_+=(\mathbf k,\omega+i\eta),\quad
 q_-=(-\mathbf k,-\omega+i\eta),\quad \eta>0,
$$
$$
 Q_2=2q_+=(2\mathbf k,2\omega+2i\eta),\qquad
 Q_o=2q_++q_-=(\mathbf k,\omega+3i\eta).
\tag{3}
$$

In particular, $q_-\ne-q_+$ at finite regulator. An intermediate opposite-sign pair has frequency $2i\eta$. Equation (3) implements a common exponential switching envelope for the real drive. At order one and three the envelopes are $e^{\eta t}$ and $e^{3\eta t}$. The coefficients are compared at $t=0$, or after factoring out those envelopes.

For nonzero spatial momentum let

$$
 \epsilon(Q)=1-v(\mathbf Q)L_0^R(Q),\qquad
 W(Q)=\frac{v(\mathbf Q)}{\epsilon(Q)}.
\tag{4}
$$

With the exact spatial zero mode projected out as derived below, the finite-$\eta$ result is

$$
\boxed{
 \chi^{(1,3)}_{N,\eta}
 =\frac{
 Z_0^R(q_+,q_+,q_-)
 +Y_0^R(Q_2,q_-)W(Q_2)Y_0^R(q_+,q_+)
 }{16\,\epsilon(Q_o)\epsilon(q_+)^2\epsilon(q_-)} .
}
\tag{5}
$$

For the three-dimensional finite-temperature parabolic gas and repulsive Hartree interaction, all the displayed dielectric factors are invertible at positive $\eta$ by (P7). Their retarded boundary product, including the normalization, is

$$
16\epsilon_R(\mathbf k,\omega)^2
          |\epsilon_R(\mathbf k,\omega)|^2.
\tag{6}
$$

Equation (6) uses the real-time reality identity $\epsilon_R(-\mathbf k,-\omega)=\epsilon_R(\mathbf k,\omega)^*$. Even with finite nonzero dielectric factors the numerator can diverge, as proved in Section 7.

**2. Derivation of the neutral prescription from Green functions.** Start in a finite periodic box. The neutral-background Coulomb energy is

$$
 E_H=\frac{\mathcal V}{2}\sum_{\mathbf K\ne0}
          v(\mathbf K)\delta n_{\mathbf K}\delta n_{-\mathbf K}.
\tag{7}
$$

The spatially constant density is constrained to be $N/\mathcal V$. Define a projected Coulomb operator $v_N$ by its action on Fourier components:

$$
(v_N f)_{\mathbf K}=v(\mathbf K)f_{\mathbf K}
\quad(\mathbf K\ne0),\qquad (v_Nf)_0=0.
\tag{8}
$$

The zero in (8) selects the constant-potential gauge. It is an operator definition on a constrained space, not the value of a continuous function $4\pi e^2/K^2$ at $K=0$.

The contour Hartree equation is

$$
 [i\partial_t-h_0-u_{\rm ext}-v_N\delta n]G=\delta_C,
 \qquad n(\mathbf x,t)=-iG^<(\mathbf x t,\mathbf x t).
\tag{9}
$$

Subtract its left and right equations at equal time. The one-body density matrix $\rho=-iG^<(t,t)$ obeys

$$
 i\dot\rho=[h_0+u_{\rm ext}+v_N\delta n,\rho],
 \qquad \frac{d}{dt}\operatorname{Tr}\rho=0.
\tag{10}
$$

A spatially constant real-time scalar $c(t)$ transforms $G$ by
$e^{-i\int_{t'}^t c(s)ds}$. Its equal-time density is unchanged. This transformation holds with the initial density operator fixed; it does not change the imaginary-time preparation of that operator.

Consequently:

- A density response whose **output spatial momentum is exactly zero** vanishes at every perturbative order in this real-time problem.
- A density response with a **spatially uniform scalar input** vanishes, at any input frequency.
- The Hartree operator does not act on the constant mode. Its screened counterpart is
  $W_N=(1-v_NL_0^R)^{-1}v_N$, which is exactly zero on that mode.

These statements are imposed before Fourier limits and before any quotient involving $v$ is written. They also hold for a canonical initial state: no reservoir can change its particle number.

The second-order density matrix at zero spatial transfer can still redistribute the momentum populations. Its trace vanishes, and the redistribution contributes to the ideal cubic kernel in (5). The finite-basis check illustrates this distinction with a matrix norm of about $1.36$ and a trace magnitude below $6\times10^{-17}$.

**3. A directly evaluable regularization of the ideal kernels.** For a parabolic free gas, let $e_{\mathbf p}=p^2/(2m)$. Let $f_{\mathbf p}$ be its initial one-body occupation. Start with exact finite-volume canonical occupations and take the amplitude derivatives at zero field at fixed $\eta>0$. Their thermodynamic limit uses the Fermi function at the chemical potential giving the prescribed density. The conditioning argument and the causal preparation are detailed in [fixed-number.md](proofs/fixed-number.md). The real-time recursion follows from one-body propagation under the self-consistent Hartree Hamiltonian.

Label the incoming fields by a finite set $S$, and write

$$
 \mathbf K_S=\sum_{j\in S}\mathbf k_j,\qquad
 z_S=\sum_{j\in S}z_j,\qquad \operatorname{Im}z_j>0.
$$

The differentiated version of (10), without the Hartree field, gives

$$
 R_\varnothing(\mathbf p)=f_{\mathbf p},\qquad
 R_S(\mathbf p)=
 \frac{\displaystyle\sum_{j\in S}
       [R_{S\setminus\{j\}}(\mathbf p)
        -R_{S\setminus\{j\}}(\mathbf p+\mathbf k_j)]}
      {z_S-e_{\mathbf p+\mathbf K_S}+e_{\mathbf p}}.
\tag{11}
$$

This follows because the first term of $[\phi,\rho]_{\mathbf p+\mathbf K_S,\mathbf p}$ is $R_{S-j}(\mathbf p)$, while the second is $R_{S-j}(\mathbf p+\mathbf k_j)$. The sum over labels supplies all permutations, including when two inputs happen to be equal. The density derivatives are

$$
 \mathcal K_{0,S}^R=g_s\int\frac{d^3p}{(2\pi)^3}R_S(\mathbf p),
 \qquad |S|=1,2,3\longleftrightarrow L_0^R,Y_0^R,Z_0^R.
\tag{12}
$$

Every denominator in (11) has positive imaginary part. At fixed positive regulators the Fermi tail makes these integrals absolutely convergent. If $\mathbf K_S=0$, integration of the numerator is zero by translation of $\mathbf p$. If any input $\mathbf k_j=0$, induction in (11) gives zero for the whole derivative matrix. This proves both density Ward identities directly.

For the collinear momenta in PC-6029, the transverse momentum integral can be done exactly. In (11) replace $f_p$ by

$$
 F(p)=\frac{g_s mT}{4\pi^2}
       \log\left[1+e^{(\mu-p^2/(2m))/T}\right],
\tag{13}
$$

use longitudinal kinetic energies, and integrate $dp$ with no additional measure factor. Thus the regularized first-harmonic ideal kernels are one-dimensional integrals.

**4. Hartree combinatorics.** Insert $\phi=u+v_N\delta n$ into (2). For three labeled inputs $q_1,q_2,q_3$, with $Q_o=\sum q_i$, direct differentiation gives

$$
 Z_H(1,2,3)=\frac{
 Z_0(1,2,3)+
 \sum_{\{i,j\}|l}
 Y_0(q_i+q_j,q_l)W_N(q_i+q_j)Y_0(q_i,q_j)
 }{\epsilon(Q_o)\epsilon(q_1)\epsilon(q_2)\epsilon(q_3)}.
\tag{14}
$$

The sum has the three unordered choices of the paired labels. This identity can also be obtained by first solving the linear field $\phi^{(1)}=u/\epsilon$, then the quadratic field $\phi^{(2)}=W_NY_0[\phi^{(1)},\phi^{(1)}]/2$, and substituting into the cubic density.

For $(q_+,q_+,q_-)$, two pairs have exactly zero spatial momentum and their Hartree lines vanish by (8). The remaining pair is $Q_2$. The three permutations in the density expansion multiply $(1/6)(A/2)^3$, yielding $A^3/16$, which proves (5).

**5. Distinct input transfers are a different limit.** This comparison must be made for the complete product of vertices and screened line. The line alone is insufficient. In three dimensions set $v(P)=C/P^2$, $C=4\pi e^2$, and $\omega_p^2=Cn/m$. Fix a nonzero complex intermediate frequency $\nu$, keep positive input regulators, and take $\mathbf P=P\hat{\mathbf e}\to0$. For the parabolic gas,

$$
 L_0(\mathbf P,\nu)=\frac{nP^2}{m\nu^2}+O(P^4),\qquad
 W(\mathbf P,\nu)=\frac{C}{P^2(1-\omega_p^2/\nu^2)}+O(1).
\tag{15}
$$

For a spectator $(\mathbf r,z_r)$ and a hard pair $(\mathbf k,z),(-\mathbf k+\mathbf P,w)$, with $z+w=\nu$, the two ideal vertices have leading terms

$$
 Y_0((\mathbf P,\nu),(\mathbf r,z_r))
 =\frac{\mathbf P\cdot\mathbf r}{m\nu^2}
     [L_0(\mathbf r,z_r)-L_0(\mathbf r,z_r+\nu)]+O(P^2),
\tag{16}
$$
$$
 Y_0((\mathbf k,z),(-\mathbf k+\mathbf P,w))
 =\frac{\mathbf P\cdot\mathbf k}{m\nu^2}
     [L_0(\mathbf k,w)-L_0(\mathbf k,z)]+O(P^2).
\tag{17}
$$

To derive (16), retain the term linear in $\mathbf P$ in the soft potential. It is a spatially uniform force and produces a displacement $\boldsymbol\xi=i\mathbf P\phi_P/(m\nu^2)$. The hard response transforms as
$e^{-i\mathbf r\cdot\boldsymbol\xi(t)}\int dt' L_0(\mathbf r,t-t')e^{i\mathbf r\cdot\boldsymbol\xi(t')}\phi_r(t')$.
Its term linear in $\boldsymbol\xi$ is (16).

For (17), use continuity $\nu\delta n_{\mathbf P}=\mathbf P\cdot\mathbf j_{\mathbf P}$. The momentum equation at quadratic order gives
$m\nu\mathbf j_{\mathbf P}=\mathbf k[L_0(\mathbf k,w)-L_0(\mathbf k,z)]\phi_1\phi_2+O(P)$; the stress divergence only enters the $O(P)$ remainder at this fixed frequency. Combining the equations proves (17). These two identities can alternatively be obtained by expanding (11).

Equations (15)–(17) give the complete soft-cascade limit

$$
\boxed{
 \lim_{P\to0}Y_{\rm out}W(\mathbf P,\nu)Y_{\rm in}
 =\frac{C(\hat{\mathbf e}\cdot\mathbf r)(\hat{\mathbf e}\cdot\mathbf k)}
 {m^2\nu^4(1-\omega_p^2/\nu^2)}
 [L_0(\mathbf r,z_r)-L_0(\mathbf r,z_r+\nu)]
 [L_0(\mathbf k,w)-L_0(\mathbf k,z)] .
}
\tag{18}
$$

This is generically nonzero and direction dependent. Hence even **taking spatial momentum to zero first, while the positive regulators are still fixed**, does not in general reproduce the exact projected channel. A generated scalar potential can grow as $P^{-1}$ while its electric field stays finite. At exactly $P=0$ it is a pure gauge. There is no contradiction with the Ward identities.

For the triplet in question use $\mathbf r=\mathbf k$, $z_r=z=\omega+i\eta$, $w=-\omega+i\eta$, and $\nu=2i\eta$. A small additional difference of order $P^2$ between the two positive inputs makes all three four-vectors distinct without changing (18). The comparison is therefore applicable to distinct inputs, rather than relying on an accidental equality of the two positive ones. At fixed positive regulators, the ideal cubic integral and every external nonzero-momentum dielectric factor are continuous in these small momentum changes. If both almost-opposite pairs approach along the same direction, both soft cascades have the same limit $B$ given by (18). The limiting full cubic derivative (14) therefore differs from the exact projected derivative by $2B/[\epsilon(Q_o)\epsilon(q_+)^2\epsilon(q_-)]$. This establishes a difference in the complete response, not merely in an isolated screened line.

The orders of limits are now explicit:

- **Exactly neutral dynamics.** Project in finite volume, differentiate at zero amplitude and take the thermodynamic limit at positive input regulators. The exactly zero Hartree line stays zero as the boundary is approached. The ideal kernel keeps the population term.
- **Spatial limit through nonzero transfers at fixed regulators.** Take $P\to0$ at fixed complex $\nu$, obtaining (18). For the common switching rates, (D1) gives the subsequent scaled $\eta\downarrow0$ limit of that cascade at fixed real $\omega$. Its growth is at most $\eta^{-1}$. At strictly zero real frequency this ordered soft cascade vanishes. The expansion at fixed complex $\nu$ is not uniform for finite $\nu/P$.
- **Static limit through nonzero transfers.** Set all real frequencies to zero, take $\eta\downarrow0$ at distinct nonzero collinear spatial transfers, then take $P\downarrow0$. The path (D2) has a continuum proof using cancellation in divided differences at each free-energy crossing. The vertices tend to their static values and $W(P,0)\to1/\kappa$, giving the fixed-number result in Section 6. $P=0$ at the outset gives the distinct collisionless limit.

These orders already establish nonuniqueness of a continuation through nonzero four-transfers. They leave general coupled soft momentum and frequency scalings outside the comparison. See [limit-orders.md](proofs/limit-orders.md).

**6. Fixed-number thermal equilibrium and the published static result.** Use superscript `eq` for grand-canonical ideal *static* derivatives. This is a different preparation from (10). In the thermodynamic number-constrained ideal gas the density matrix is

$$
 \rho=f_\beta(h_0+\phi-\mu-\delta\mu),\qquad
 \operatorname{Tr}\rho=N.
\tag{19}
$$

This Fermi-function formulation fixes the mean number and is the thermodynamic canonical prescription; it is not an assertion of exact finite-size canonical equivalence.

The ideal kernels in (19) have a regular formula. For each ordering of scalar-potential insertions, sum the Hermite divided difference

$$
 f_\beta[e_{\mathbf p}-\mu,
 e_{\mathbf p+\mathbf k_{\pi_1}}-\mu,\ldots,
 e_{\mathbf p+\sum_j\mathbf k_j}-\mu]
\tag{20}
$$

over momentum and all input permutations. Repeated energies are replaced by derivatives: $f[x,\ldots,x]=f^{(r)}(x)/r!$ for $r+1$ equal arguments. Thus the static ideal cubic kernel is evaluable without treating repeated denominators as separate infinities. Formula (20) is the expansion of the contour resolvent representation of $f(h)$, or equivalently its Fréchet derivative; for finite matrices it follows by expanding $(\zeta-h_0-\phi)^{-1}$ under the Cauchy integral. The repeated-node limits follow by differentiation.

Write $\phi_0=-\delta\mu$, and let $b=\phi_{\mathbf k}$, $b^*=\phi_{-\mathbf k}$. Number conservation to second order is

$$
 0=L_{00}^{\rm eq}\phi_0+
       Y_0^{\rm eq}(\mathbf k,-\mathbf k)|b|^2,
 \qquad L_{00}^{\rm eq}=-\kappa.
\tag{21}
$$

The constant effective field changes the fundamental by
$Y_0^{\rm eq}(\mathbf k,0)b\phi_0$. Therefore the constrained ideal cubic derivative relevant to this harmonic is

$$
\boxed{
 Z_{0,N}^{\rm eq}(\mathbf k,\mathbf k,-\mathbf k)
 =Z_{0,\mu}^{\rm eq}(\mathbf k,\mathbf k,-\mathbf k)
 -\frac{2Y_0^{\rm eq}(\mathbf k,0)
             Y_0^{\rm eq}(\mathbf k,-\mathbf k)}{L_{00}^{\rm eq}}.
}
\tag{22}
$$

There are two zero-transfer pairings, which explains the factor two. Constant energy shift and thermodynamic permutation symmetry imply

$$
 Y_0^{\rm eq}(\mathbf k,0)
 =Y_0^{\rm eq}(\mathbf k,-\mathbf k)
 =-\partial_\mu L_0^{\rm eq}(\mathbf k),
\tag{23}
$$

so the correction to $Z$ is $+2(\partial_\mu L_0)^2/\kappa$. In the collinear continuum integral, $\partial_\mu L_0^{\rm eq}(k)$ is the integral of the first divided difference of $\partial_\mu\mathcal F(E)=A_F f_\beta(E-\mu)/T$. This function is strictly decreasing in $E$, so the derivative of $L_0^{\rm eq}$ is strictly negative. In particular $\delta\mu=-Y_0^{\rm eq}(k,-k)|b|^2/\kappa<0$ at this order.

The resulting static Hartree coefficient, in convention (1), is

$$
\boxed{
 \chi_{N,\rm eq}^{(1,3)}(\mathbf k)
 =\frac{
 Z_{0,N}^{\rm eq}(\mathbf k,\mathbf k,-\mathbf k)
 +Y_0^{\rm eq}(2\mathbf k,-\mathbf k)
   \dfrac{v(2\mathbf k)}{\epsilon(2\mathbf k,0)}
   Y_0^{\rm eq}(\mathbf k,\mathbf k)
 }{16\epsilon(\mathbf k,0)^4}.
}
\tag{24}
$$

If instead the static calculation approaches zero transfer from distinct nonzero momenta, each of the two cascades tends to $Y_0^{\rm eq}(\mathbf k,0)Y_0^{\rm eq}(\mathbf k,-\mathbf k)/\kappa$. Their sum changes $Z_{0,\mu}^{\rm eq}$ into (22). This explains the agreement between the properly constrained equilibrium calculation and that particular ordered static Coulomb limit. Simply dropping the two lines while retaining the grand-canonical $Z$ fails this comparison.

For a direct comparison with the free-energy paper, let $\Gamma_3,\Gamma_4$ denote derivatives of the ideal density free energy **restricted to zero-average density variations**, in the convention where the Euler equation contains $\Gamma_3\delta n^2/2+\Gamma_4\delta n^3/6$. Inverting that equation gives

$$
 Y_0(\mathbf k,\mathbf k)=L_0(2\mathbf k)L_0(\mathbf k)^2
                         \Gamma_3(2\mathbf k|\mathbf k,\mathbf k),
$$
$$
 Z_{0,N}=L_0(\mathbf k)^4
 [\Gamma_4(\mathbf k|\mathbf k,\mathbf k,-\mathbf k)
  +\Gamma_3(\mathbf k|2\mathbf k,-\mathbf k)
   \Gamma_3(2\mathbf k|\mathbf k,\mathbf k)L_0(2\mathbf k)].
\tag{25}
$$

The Hartree free energy is quadratic, so it does not change $\Gamma_3$ or $\Gamma_4$. Combining (24)–(25) yields

$$
 \chi_{N,\rm eq}^{(1,3)}
 =\frac{\chi_H^{(1)}(\mathbf k)^4}{16}
 [\Gamma_4+
  \Gamma_3(\mathbf k|2\mathbf k,-\mathbf k)
  \Gamma_3(2\mathbf k|\mathbf k,\mathbf k)
  \chi_H^{(1)}(2\mathbf k)].
\tag{26}
$$

With the source's potential $2a\cos$, multiply (26) by eight. Its reduced kernels have $K^{(3)}=\Gamma_3/2$ and $K^{(4)}=\Gamma_4/6$. This gives exactly the RPA specialization of the structure in Eq. (60) of arXiv:2512.07457: $\chi_H^4[3K^{(4)}+2K^{(3)}K^{(3)}\chi_H(2k)]$.

As a sign and normalization check, the classical ideal equilibrium density is proportional to $e^{-\beta A\cos}/I_0(\beta A)$. Its fundamental is $-n\beta A/2+n\beta^3A^3/16+\cdots$. Here $L_{00}=-n\beta$, $Y=n\beta^2$, $Z_{\mu}=-n\beta^3$, so (22) gives $Z_N=+n\beta^3$, as required.

**7. Population poles in the complete response.** For $k>0$, $\omega\in\mathbb R$ and the common input rates (3), write

$$
 D(p)=\omega-\frac{kp}{m}-\frac{k^2}{2m},\qquad
 d(p)=F(p)-F(p+k),\qquad
 S_\eta(p)=\frac{d(p)}{D(p)^2+\eta^2}.
$$

The exact opposite-input second-order density matrix is

$$
 R_{+-}(p)=S_\eta(p-k)-S_\eta(p).
\tag{27}
$$

Its integral is zero, but it contains a resonant population redistribution. The third-order recursion is

$$
 R_{++-}(p)=
 \frac{2[S_\eta(p-k)-2S_\eta(p)+S_\eta(p+k)]
       +R_{++}(p)-R_{++}(p-k)}{D(p)+3i\eta},
\tag{28}
$$
$$
 R_{++}(p)=
 \frac{2\left[d(p)/(D(p)+i\eta)
              -d(p+k)/(D(p+k)+i\eta)\right]}
      {2\omega+2i\eta-e_{p+2k}+e_p}.
\tag{29}
$$

Let $p_*=m\omega/k-k/2$, $b=m/k$, and $h_\omega(x)=d(p_*-bx)$. In the variable $x=D(p)$, shift the complete integration contour upwards by a positive displacement independent of $\eta$. The only upper poles are at $i\eta$ and $\pm k^2/m+i\eta$. Adding the two separated residues cancels their potential $\eta^{-1}$ contributions. The remaining contour integral is bounded uniformly in $\eta$. The resulting expansion, proved with explicit constants in (P1)–(P6), is

$$
 \boxed{Z_0^R(q_+,q_+,q_-)
   =-\frac{i\operatorname{Im}L_0^R(k,\omega)}{\eta^2}
       -\frac{\pi b h_\omega'(0)}{\eta}+O(1).}
\tag{31}
$$

The leading coefficient uses the linear boundary value

$$
 \operatorname{Im}L_0^R(k,\omega)
 =-\frac{\pi m}{k}[F(p_*)-F(p_*+k)].
\tag{32}
$$

For fixed $k>0$ and finite $T>0$, the two energies at the resonance differ by $\omega$, and $F$ strictly decreases with energy. Thus (32) is nonzero for every nonzero real frequency. Equation (P7) proves nonvanishing of each dielectric in the upper half-plane and on the real retarded boundary of this repulsive continuum model. Equations (P8)–(P9) bound their variation by $O(\eta)$ and give a bounded second-harmonic cascade. Consequently

$$
 \chi^{(1,3)}_{N,\eta}(k,\omega)
 = -\frac{i\,\operatorname{Im}L_0^R(k,\omega)}
 {16\,\epsilon_R(k,\omega)^2|\epsilon_R(k,\omega)|^2\eta^2}
 +O(\eta^{-1})\qquad(\omega\ne0).
$$

The closed formula (5) gives the coefficient at positive switching rate. “Away from independent response resonances” could exclude dielectric zeros or stipulate the existence of the needed ideal boundary kernels. The former condition holds here and leaves the population pole. If the individual ideal boundary values exist, (5) can be evaluated at them. The theorem shows that this condition fails on the monochromatic real-frequency slice in the finite-temperature continuum considered here. Finite observation time or specified broadening already defines a regulated response. A finite stationary coefficient for the same drive would require specifying a different quantity or dynamics, such as population relaxation. The Abel limit alone supplies no finite-part prescription.

**8. The zero-frequency pole and the static comparison.** At $\omega=0$ the occupation difference at the resonance vanishes. Its derivative with respect to $x$ is $h_0'(0)=-g_sm f_\beta(k^2/(8m)-\mu)/(4\pi^2)$. Thus (P1) gives

$$
 \boxed{
 Z_0^R((k,i\eta),(k,i\eta),(-k,i\eta))
 =\frac{g_sm^2}{4\pi k\eta}
       f_\beta\left(\frac{k^2}{8m}-\mu\right)+O(1).
 }
\tag{33}
$$

The full leading term is $C_{\rm stat}/[16\epsilon_R(k,0)^4\eta]$, with a bounded remainder and positive residue. The estimate (P1) is uniform in real frequency for fixed gas parameters. As $\omega\to0$ and $\eta\downarrow0$, the magnitude of the complete coefficient diverges along every joint approach with the exact spatial projection in place. If $\omega/\eta\to s\in\mathbb R$, the scaled limit is $C_{\rm stat}(1+i s)/[16\epsilon_R(k,0)^4]$.

For a complementary check, the finite-basis calculation holds the dimension fixed and compares adiabatic following with frozen occupations to thermal readjustment at fixed mean particle number. The causal small-rate sequence and frozen-occupation diagonalization approach $0.06805027$. Thermal diagonalization gives $0.0023283159$. The continuum divergence in (33) uses the opposite order between the thermodynamic and rate limits.

Equation (24) describes re-equilibrated occupations. The distinct-transfer static path in Section 5 reaches (24) from the causal formula by removing the regulators first. With the exact spatial projection in place the zero-frequency causal protocol gives (33) and its Hartree counterpart. A dynamics for re-equilibration at fixed number would need a separate specification.

**9. Reproducible checks.** The original independent time evolution, finite-basis thermal diagonalization, Ward identities, frozen-occupation calculation and soft-transfer convergence checks remain in the bundle. Revision 2 also encloses the full continuum kernels, their dielectric factors and the reported residues by Arb quadrature with analytic Gaussian tail bounds. Two contours and different cutoffs give overlapping enclosures for all five parameter sets and seven switching rates. A separate interval calculation evaluates the constrained equilibrium continuum coefficient using Hermite divided differences. The algorithm, precise bounds and run records are described in [verification.md](verification.md). The analytic theorems use no numerical hypothesis.

The [literature audit](literature.md) gives versioned references and equation-level comparisons with the four catalog papers and additional work. The original OpenAI/math search is recorded in the [work log](log.md).
