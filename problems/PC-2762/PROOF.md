# Partial result: the cited polytope-161 orientifold is not K3/T4-fibred over a curve

## Claim

For the favourable $h^{1,1}=3$ Calabi–Yau threefold at Caraffi, Carta, and Cicoli, Sec. 4.3, Eq. (4.26), the published cubic intersection form has no nonzero rational divisor class $F$ with $F^2=0$ in numerical codimension-two cohomology. Consequently, this threefold admits no surjective morphism to a smooth complete curve with a positive-dimensional fiber. In particular, this specific orientifold geometry cannot also realize standard Fibre Inflation, whose required K3/T4 fiber over a curve has a nonzero integral divisor class $F$ satisfying $F^2=0$.

This is a partial result about the specific polytope-161 geometry in their Sec. 4.3. It does not rule out another Calabi–Yau orientifold supporting both mechanisms.

## Derivation

The paper gives the intersection cubic in the divisor basis $\{D_3,D_4,D_7\}$ (Eq. 4.26, printed p. 22):

$$
P(t_3,t_4,t_7)=\int_X (t_3D_3+t_4D_4+t_7D_7)^3
=6t_3t_4t_7+3t_3^2t_7-3t_4^2t_7-3t_3t_7^2-3t_4t_7^2+t_7^3.
$$

Let an integral divisor class be $F=aD_3+bD_4+cD_7$, with $a,b,c\in\mathbb Z$. If the numerical class $F^2$ vanishes, then its intersection with each divisor basis class vanishes. Since $P$ is cubic,

$$
\int_X F^2D_i=\frac13\partial_{t_i}P(a,b,c), \qquad i\in\{3,4,7\}.
$$

Setting these three pairings to zero gives

$$
c(2a+2b-c)=0,\qquad c(2a-2b-c)=0,
$$

$$
a^2+2ab-b^2-2ac-2bc+c^2=0.
$$

If $c\ne0$, the first two equations imply $b=0$ and $c=2a$. Substitution in the third gives $a^2=0$, hence $a=c=0$, contradicting $c\ne0$. Thus $c=0$. The final equation reduces to

$$a^2+2ab-b^2=0.$$

If $b\ne0$, the rational number $a/b$ would solve $x^2+2x-1=0$, whose roots are $-1\pm\sqrt2$ and are irrational. If $b=0$, the equation gives $a=0$. Consequently the only rational, and hence the only integral, divisor class with $F^2=0$ is $F=0$.

For a surjective morphism $f:X\to C$ to a smooth complete curve, take a general point $p\in C$. Its fiber $F=f^{-1}(p)$ is an effective divisor, so its integral numerical class is nonzero (it has positive intersection with the square of an ample divisor). For every divisor $H$ on $X$, $F^2\cdot H=f^*([p]^2)\cdot H=0$, because $[p]^2=0$ on a curve. Hence $[F^2]=0$ in $N^2(X)$, and the explicit cubic obstruction rules out such a morphism. The cited Fibre Inflation construction uses a K3-fibred Calabi–Yau, so it is included in this exclusion. The claim is restricted to morphisms on this specified threefold; it does not rule out rational maps or fibrations on birationally related models, a different Calabi–Yau, or other inflation mechanisms.

## Limits

The conclusion is topological and does not depend on the orientifold involution or the Kähler-cone approximation. It applies to the polytope-161 threefold of the cited Sec. 4.3 example. It does not establish that every $h^{1,1}=3$ poly-instanton model lacks a fibration, nor does it test a different geometry, a different inflation mechanism, the consistency of the paper’s quintessence construction, or the full global consistency conditions in the card.
