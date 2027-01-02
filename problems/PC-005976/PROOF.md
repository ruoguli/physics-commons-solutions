# PC-005976: Q=49 TVZ certificate at exact density 24/49

## Result and scope

At optimizer-code rate $R=1/4$, exact accepted-set density $\rho=24/49$, and target margin $\Delta=1/20$ over the one-completion random-list Prange baseline, a square-field Garcia--Stichtenoth TVZ tower over $\mathbb F_{49}$ with primary one-point Feng--Rao decoding supplies a sufficient asymptotic DQI certificate. Its alphabet is $Q=49$, and each coordinate can use a 24-element subset exactly, at every block length.

The certificate is compared with the pinned catalog's one-point GS-tower candidate over $\mathbb F_{256}$ by evaluating that row's listed rate and radius at the same DQI density parameter $24/49$. The pinned row itself was screened at $\rho=1/2$; because $24/49$ is not an integer multiple of $1/256$, this is a same-density formula-level comparison of its listed radius, not a claim that the row gives an exact-density Q=256 list instance. The present Q=49 construction does give an exact-density instance. The result is scoped to this TVZ certificate and this pinned catalog comparison. It does not prove a globally smallest alphabet over all AG or subfield-subcode families. Reversible decoder gate counts and peak workspace remain open.

## 1. Baseline and required radius

At $R=1/4$ and $\rho=24/49$, the Prange baseline is
\[
 Q_{\rm P}=R+(1-R)\rho=\frac14+\frac34\frac{24}{49}=\frac{121}{196}.
\]
The target score for $\Delta=1/20$ is
\[
 T=Q_{\rm P}+\Delta=\frac{327}{490}.
\]
For licensed relative decoding radius $\lambda$, use the DQI quality law
\[
 Q_{\rm DQI}(\lambda,\rho)=
 \left(\sqrt{\lambda(1-\rho)}+\sqrt{\rho(1-\lambda)}\right)^2.
\]
The smaller solution of $Q_{\rm DQI}(\lambda,24/49)=T$ is
\[
 \lambda_{\rm req}=\left(\sqrt{(1-\rho)T}-\sqrt{\rho(1-T)}\right)^2
 \simeq 0.0323499162366.
\]

For a square-field TVZ tower over $\mathbb F_{q^2}$ and a primary decoder code of limiting rate $1-R=3/4$, the relative Goppa designed-distance certificate is
\[
 \delta_q=1-\frac1{q-1}-\frac34=\frac14-\frac1{q-1}.
\]
Primary one-point Feng--Rao decoding is polynomial time to half its primary order bound. The cited primary bound improves on the Goppa bound, so half the Goppa distance gives a sufficient licensed radius
\[
 \lambda_q=\frac{\delta_q}{2}=\frac12\left(\frac14-\frac1{q-1}\right).
\]
The strict condition $\lambda_q>\lambda_{\rm req}$ is equivalent to
\[
 q>1+\frac1{1/4-2\lambda_{\rm req}}\simeq 6.39664919545.
\]
Among prime powers, $q=7$ is the first value above this cutoff. Its square alphabet $Q=49$ supports exact equal-size 24-element sets and therefore exact $\rho=24/49$. Values $q=2,3,4,5$ have nonpositive TVZ distance at decoder rate $3/4$; $q=6$ is not a prime power. Thus $q=7$ is the first square-field TVZ point satisfying the sufficient margin condition for this specified density. This is not a global alphabet lower bound.

## 2. Tower family and finite parameter sequence

Use the explicit Garcia--Stichtenoth recursive tower over $\mathbb F_{q^2}$, whose recursion can be written
\[
 y^q+y=\frac{x^q}{x^{q-1}+1}.
\]
Let $N_i$ be the number of rational places at tower level $i$, reserve one rational place $Q_i$, and evaluate at the other $M_i=N_i-1$ rational places. Then $M_i\to\infty$ and $g_i/M_i\to1/(q-1)$. For $q=7$, choose
\[
 a_i=\left\lfloor\frac{11}{12}M_i\right\rfloor,
 \qquad C_i=C_L(D_i,a_iQ_i).
\]
Riemann--Roch gives limiting primary code rate
\[
 \frac{11}{12}-\frac16=\frac34,
\]
and the Goppa designed-distance lower bound has relative limit at least $1-11/12=1/12$. Choose
\[
 \ell_i=\left\lfloor\frac{M_i-a_i-1}{2}\right\rfloor,
 \qquad \frac{\ell_i}{M_i}\longrightarrow\frac1{24}.
\]
The primary one-point Feng--Rao decoder is polynomial time up to half its primary bound, and that bound is at least the Goppa designed-distance bound used here. Use $C_i$ as the DQI decoder code and $C_i^\perp$ as the optimizer code; the optimizer rate tends to $1/4$. At every coordinate choose independently and uniformly a 24-element subset of $\mathbb F_{49}$. These public sets have exact common density $24/49$ at every length and can be supplied to both algorithms.

## 3. Score and exact strict margin

At $q=7$, the certified limiting radius is $\lambda_7=1/24$. Substitution in the DQI law gives
\[
 Q_{\rm DQI}(1/24,24/49)=\frac{577+20\sqrt{138}}{1176}
 \simeq0.6904309544978015.
\]
The margin over Prange is exactly
\[
 \frac{577+20\sqrt{138}}{1176}-\frac{121}{196}
 =\frac{20\sqrt{138}-149}{1176}
 \simeq0.0730840157222913>\frac1{20}.
\]
For an exact check of the last inequality, it is enough to show $100\sqrt{138}>1039$. Both sides are positive, and squaring reduces it to $1{,}380{,}000>1{,}079{,}521$.

## 4. Density-matched catalog parameter comparison and resources

The pinned DQI-screening script identifies a row named “GS tower function intersection ($F_{256}$)” with optimizer rate $R=1/4$, listed radius $\lambda=(1/4-G)/2$ for $G=1/15$, alphabet $Q=256$, the TVZ bound, and catalog density $1/2$. Its listed radius is $11/120$. Re-evaluating that listed radius through the same DQI law at $\rho=24/49$ gives $\left(\sqrt{55/1176}+\sqrt{109/245}\right)^2\simeq0.7801613980767350$ and margin about $0.1628144593012248$ over the same Prange baseline. The Q=49 point has a smaller score and radius but already clears the specified $0.05$ target with a smaller alphabet.

This comparison is deliberately limited to the pinned row's listed $(R,\lambda)$ values evaluated at the same density argument. Since a Q=256 set has size $k/256$ for integer $k$, the value $24/49$ cannot be realized exactly by equal-size subsets over $\mathbb F_{256}$. The catalog row was in fact screened at $1/2$. Therefore the Q=256 number above is not presented as an exact-density Q=256 construction or as a strict feasible-instance comparison; it is a density-matched reach-law reference against the pinned listed candidate.

At Q=49 each symbol takes $\lceil\log_2 49\rceil=6$ qubits. The error and syndrome data registers use asymptotically $6M_i+6(M_i/4)=7.5M_i$ qubits before decoder and other ancillary workspace. The Q=256 row's corresponding formal subtotal is $8M_i+8(M_i/4)=10M_i$, a 25% reduction for the Q=49 construction's data registers at the stated optimizer rate. These counts do not establish reversible decoder gate counts or peak workspace.

For comparison, Hermitian codes at length $M=q_H^3$ over $\mathbb F_{q_H^2}$ use $(2/3)M\log_2 M$ error-register qubits and $(1/6)M\log_2 M$ syndrome-register qubits at optimizer rate $1/4$, totaling $(5/6)M\log_2 M$. This is a data-register scaling comparison only.

## 5. Novelty boundary

The TVZ tower, primary one-point Feng--Rao decoding result, and DQI quality law are published. The result offered for review is the explicit Q=49, $R=1/4$, exact-$\rho=24/49$ instantiation and its strict $0.05$ DQI-over-Prange margin, alongside the density-matched reach-law evaluation of the pinned Q=256 catalog row. The row itself was catalogued at $\rho=1/2$, and its Q=256 exact-set density is not $24/49$; see the limitation above. No global smallest-alphabet result, exact same-density Q=256 construction, larger-radius claim, or full reversible-resource optimum is claimed.

## Sources and replay

Full bibliographic locators and local-source digests are in `SOURCES.md` and `SOURCE_SHA256SUMS.txt`. The exact catalog source is pinned to repository commit `abb327e3731f10213f7332fb91667c861256e8d9` and script blob `9c9a7b4a37719531b573a6b2be1634aaabb71816`. `verify.py` checks the rational and decimal arithmetic shown here; it does not certify the cited coding-theory theorems. There is no official checker for this expert-reviewed problem.
