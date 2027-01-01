# One-query lower bound for two-sided dense permutations

## Statement

For `N ≥ 2`, choose a nonempty proper subset `S ⊂ [N]`, let `m=|S|`, and draw `P` uniformly from the permutations in `S_N` conditioned on the event

`A = {P(1) ∈ S}`.

Write `D_{N,S}` for this conditional law and set

`δ = log_N(N/m)`,

so the conditioning event has uniform probability `p=m/N=N^{-δ}`.

Then `D_{N,S}` is `δ`-dense for both the forward table `P` and the inverse table `P^{-1}`. Nevertheless, a deterministic one-query algorithm distinguishes `D_{N,S}` from a uniform permutation with acceptance-probability gap

`1-p = 1-N^{-δ}`.

## Density proof

Let `B` be the event that a compatible partial table assignment of size `k` is satisfied. For a uniform permutation `U`, `Pr[U∈B]=1/(N)_k`, where `(N)_k=N(N-1)…(N-k+1)`. Conditioning gives

`Pr[P∈B] = Pr[U∈B and A]/p ≤ Pr[U∈B]/p = 1/(p (N)_k)`.

For `k=0`, the probability is one and the density inequality is exact. For `k≥1`, `(N)_k≥N`, and `1/p=N^δ`, so

`1/(p (N)_k) = N^δ/(N)_k ≤ (N)_k^δ/(N)_k = (N)_k^{-(1-δ)}`.

This is precisely the required `δ`-density inequality. The same argument applies to a partial assignment in the inverse table: under `U`, `U^{-1}` is uniform on `S_N`, and conditioning any event can increase the probability of a table event by at most `1/p`. Thus forward and inverse tables both satisfy the condition.

For `R>1` components, condition only the first uniform permutation in this way and leave the others independent and uniform. A joint partial assignment involving the first component gains at most the factor `1/p=N^δ`, absorbed by its first-component factor `(N_1)_{k_1}^δ` whenever `k_1≥1`. If `k_1=0`, the assignment event is independent of the conditioning and its probability is unchanged. The same reasoning applies to inverse tables. Therefore the construction also embeds into any fixed `R`-component formulation.

## One-query distinguisher

Query the forward oracle once at input `1`, and accept exactly when the returned value belongs to `S`. Under `D_{N,S}`, acceptance is certain. Under a uniform permutation, acceptance probability is `m/N=p`. The absolute gap is therefore

`Adv = 1-p = 1-N^{-δ}`.

The distinguisher is classical, hence also a valid quantum query algorithm.

## Necessary exponent constraints

Suppose a bound of the proposed form holds uniformly in the dimensions for fixed `R`:

`Adv ≤ C_R (1+T+Σ_r log₂N_r)^{a_R} δ^{b_R}`

with finite `C_R` and `b_R>0`. Set `T=1` and take all `N_r=N`.

1. Choose `m=⌊N/e⌋`. Then `p→e^{-1}`, `Adv→1-e^{-1}`, and `δ=log_N(N/m)=Θ(1/log N)`. The proposed right-hand side is `O((log N)^{a_R-b_R})`. If `a_R<b_R`, it tends to zero, contradicting the constant limiting advantage. Hence `a_R≥b_R`.
2. Choose `m=N-1`. Then `Adv=1/N` and `δ=log_N(N/(N-1))=Θ(1/(N log N))`. If `b_R>1`, the ratio of the proposed right-hand side to `Adv` is `O(N^{1-b_R}(log N)^{a_R-b_R})→0`, again a contradiction. Hence `b_R≤1`.

Together, the necessary constraints are

`0 < b_R ≤ 1` and `a_R ≥ b_R`.

They are necessary only. They do not establish that any allowed pair of exponents gives a valid upper bound.
