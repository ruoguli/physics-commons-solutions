# Proof of the complex Ginibre permanent fourth-moment identity

The proof formalizes Aaronson and Arkhipov’s Lemma 56 for every positive
dimension. Let $S_n$ denote the permutations of $[n]$ and write the permanent
in Mathlib’s convention as $\operatorname{Per}(X)=\sum_{\sigma\in S_n}\prod_j X_{\sigma(j),j}$.
Replacing each permutation by its inverse gives the usual row-indexed sum.

For an entry $Z=A+iB$, both real coordinates have moment generating function
$e^{t^2/4}$. In particular, $\mathbb E[A^2]=1/2$ and $\mathbb E[A^4]=3/4$,
and the same holds for $B$. For exponents $a,b\in\{0,1,2\}$, the resulting
entry moments are

$$
\mathbb E[Z^a\overline{Z}^{\,b}]=\begin{cases}
a!,&a=b,\\
0,&a\ne b.
\end{cases}
$$

Circular symmetry gives the vanishing off the diagonal. The Lean proof
evaluates the finite table by expanding in the independent real coordinates.
Every entry factor is integrable because Gaussian moments are finite. The
finite product integral factors over entries, so each term in the expansion
of $\operatorname{Per}(X)^2\overline{\operatorname{Per}(X)}^{\,2}$ is integrable.

Fix the ordered pair $(\sigma,\rho)$ from $\operatorname{Per}(X)^2$. The moment
table keeps exactly those ordered conjugate pairs $(\tau,\kappa)$ that use each
entry with the same multiplicity as $(\sigma,\rho)$. After relabeling the rows
by $\sigma^{-1}$, the first pair is $(\mathrm{id},q)$ with $q=\sigma^{-1}\rho$.
At a column $j$ with $q(j)\ne j$, the conjugate pair chooses either $(j,q(j))$
or $(q(j),j)$. Each choice must be constant around a cycle of $q$ for the two
maps to remain permutations. Indeed, the first map can hit row $j$ from
columns $j$ or $q^{-1}(j)$, and it hits that row exactly once when the choices
at those columns agree. Such choices correspond to invariant subsets
of the nonfixed points. At each fixed point the conjugate pair has a single
choice with weight $\mathbb E[|Z|^4]=2$. This factor makes the total weighted count
equal to the number of all $q$-invariant subsets, since each fixed point can
be independently included or excluded.

For a fixed subset $S$ of size $k$, exactly $k!(n-k)!$ permutations preserve
$S$. Summing first over subsets, then using that each relative permutation
occurs for each of the $n!$ first permutations, gives

$$
\mathbb E[|\operatorname{Per}(X)|^4]
= n!\sum_{k=0}^n\binom{n}{k}k!(n-k)!
= (n+1)(n!)^2.
$$

Dividing by $(n!)^2$ proves the normalized identity.

In Lean, `gaussian_pair_z_moment_table` and `cellProduct_integral` handle the
probability calculation.
`canonicalInvariantEquiv` and `weighted_invariant_sum` give the weighted finite
count. `complexFourth_integral_value_test` combines the two, and
`ginibre_permanent_fourth_moment` transfers the result to the registered real
coordinate measure, proving both integrability and the normalized expectation.
[Solution.lean](submission/Solution.lean)
