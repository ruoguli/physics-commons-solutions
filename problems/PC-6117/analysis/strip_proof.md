# Optimal four-cycle connectivity for triangular strips of widths at most six

Supporting result for Physics Commons PC-6117, 2026-12-05.
The strips provide base cases for the [arbitrary-dimension induction](../manuscript.md).
Exact finite certificates and a strip-length induction establish these cases.

## 1. Statement

Let T(m,n) be the graph on {0,...,m−1} × {0,...,n−1}, with two vertices adjacent
when their difference is one of ±(1,0), ±(0,1), ±(1,−1). Write F₄(T(m,n)) for the
graph of perfect matchings with adjacency given by a symmetric difference that
is a single cycle of length four. These are the parallelograms in the problem's
triangular lattice convention; m and n count vertices, not faces.

**Theorem 1 (strip classification).** Suppose m,n ≥ 2, mn is even, and
min(m,n) ≤ 6. Then F₄(T(m,n)) is connected if and only if

    (m,n) ∉ {(3,4), (4,3), (4,4)}.

For every connected case, k=4 is the smallest sufficient cycle-length bound.
In particular, this gives infinitely many growing nonbipartite plane graphs
with a bound independent of their number of vertices. For widths 3 through 6,
this improves the cited k=6 upper bound to the optimal value k=4.
The four-cycle graph has three components of sizes 3,3,50 on T(4,4), and two
components of sizes 1,14 on T(3,4). The latter frozen example is already present
in Hartarsky–Lichev–Toninelli [1, Figure 1(c)].

The positive part is proved by the certificate checked by
`scripts/verify_certificate.py`; the small exceptions can additionally be
checked by `scripts/verify_exceptions.py`. The proofs below explain why these
finite checks establish statements for unbounded strip lengths.

## 2. A finite boundary criterion

For width w and window length L, let B be the last column of T(w,L), and let J
consist of the w horizontal edges

    J = { {(r,0),(r,1)} : 0 ≤ r < w }.

Say that (w,L) has the **peeling property** if, for every S ⊆ B, every perfect
matching of T(w,L)−S can be changed, by four-cycle flips in that graph, into a
matching containing J. It suffices to consider |S| ≡ wL (mod 2): the other
vertex-deleted graphs have odd order and have no perfect matching.
This is a finite condition on a window, not a connectivity assumption on the
whole growing graph. Its certificate is described in Section 4.

The boundary-normalization approach is motivated by [1, Section 6]. Here
the finite windows and complete boundary checks supply the stronger four-cycle
step for the specified widths.

**Lemma 2 (peeling).** If (w,L) has the peeling property, then any perfect
matching of T(w,n), n ≥ L, can be changed by four-cycle flips into one
containing the copy of J in its first two columns, while leaving all matching
edges not wholly inside the first L columns unchanged.

**Proof.** Restrict the matching to the first L columns. Let S be the vertices
of this window matched to vertices outside it. Because all graph edges change
the column coordinate by at most one, S is contained in the last column.
The restriction is a perfect matching of T(w,L)−S. Its order is even, so its
boundary case is among those covered by the peeling property. Apply the
certified sequence inside this vertex-deleted graph and keep all external
matching edges fixed. Every intermediate union is a perfect matching of the
full graph; each change remains a single four-cycle flip. At the end the first
two columns are matched entirely to each other. Deleting them leaves exactly
a translated T(w,n−2), with a perfect matching. ∎

**Proposition 3 (induction criterion).** Fix w, L and an integer N ≥ 2 such that
L ≤ N+2. Suppose (w,L) has the peeling property. Suppose also that, for each
b ∈ {N,N+1} with wb even, F₄(T(w,b)) is connected. Then F₄(T(w,n)) is connected
for every n ≥ N with wn even.

**Proof.** Induct on n, separately in the relevant parity classes. The base
cases are assumed. For n ≥ N+2, one has n ≥ L, so Lemma 2 clears the first two
columns of any starting matching. The remaining matching is on T(w,n−2), and
n−2 ≥ N, so induction connects it to a fixed reference matching. Thus every
starting matching reaches the same matching consisting of J and that reference
matching. Flip sequences are reversible, proving connectivity. ∎

This criterion generalizes directly to other fixed-width strip graphs with
edges crossing only adjacent columns, provided deleting the cleared columns
leaves a translated member of the same family. A finite k-flip certificate
then gives a uniform k for the resulting unbounded family.

## 3. Applying the criterion

The following are the actual finite checks in the submitted certificate.
`D` is the largest recorded number of four-cycle flips needed to reach *some*
matching containing J. The target set may have many members; the induction
does not require choosing the same residual matching at the peeling step.

| Width w | Window L | Threshold N | Boundary subsets | Window matchings, summed over boundary cases | D |
|---:|---:|---:|---:|---:|---:|
| 3 | 6 | 6 | 4 | 204 | 7 |
| 4 | 7 | 5 | 8 | 10,293 | 13 |
| 5 | 6 | 4 | 16 | 37,011 | 17 |
| 6 | 5 | 3 | 32 | 56,568 | 18 |

In each row L ≤ N+2. The required connected base cases are:

| w | b | Perfect matchings | Maximum distance R to the chosen base matching |
|---:|---:|---:|---:|
| 3 | 6 | 85 | 15 |
| 4 | 5 | 203 | 17 |
| 4 | 6 | 749 | 16 |
| 5 | 4 | 203 | 17 |
| 6 | 3 | 85 | 15 |
| 6 | 4 | 749 | 18 |

These give all the positive width-3-through-6 claims except n=2, which is
covered by the following elementary observation. Coordinate exchange is a
graph isomorphism T(m,n) ≅ T(n,m), so transposed cases follow too.

**Width two.** At the corner (0,0) of T(2,n), its dimer is either the edge to
(1,0), or the edge to (0,1). In the second case, (1,0) must be matched to (1,1):
its other neighbors are already occupied. Removing the first column in the
first case, or the first two columns in the second, repeats this argument.
Thus every matching is a succession of single vertical dimers and pairs of
horizontal dimers; no diagonal dimer occurs. Flip each horizontal pair into
two vertical dimers. This reaches the same all-vertical matching from every
state, using only four-cycles.

For width 3, the only remaining even length below N=6 is 4, the first
exception. For width 4, lengths 3 and 4 are the two exceptions. For width 5,
the only smaller admissible length is 2. For width 6, the only smaller length
is 2. This proves the stated classification once the finite certificates and
exception checks have been verified.

**Optimality of k.** The graphs are simple, so they have no even cycle shorter
than four. Every admissible rectangle with both sides at least two has at
least two perfect matchings: take a grid matching containing two parallel
dimers on a 2×2 square and flip that square. Consequently k≤3 cannot connect
its matching graph. Hence k=4 is optimal whenever the four-cycle graph is
connected.

**Explicit diameter bounds.** If b is the terminal base length of the same
parity as n, every matching reaches the reference matching in at most
D(n−b)/2+R flips. Therefore the diameter is at most D(n−b)+2R. Concretely:

| Strip | Sufficient diameter upper bound |
|---|---:|
| T(3,n), even n≥6 | 7n−12 |
| T(4,n), odd n≥5 | 13n−31 |
| T(4,n), even n≥6 | 13n−46 |
| T(5,n), even n≥4 | 17n−34 |
| T(6,n), odd n≥3 | 18n−24 |
| T(6,n), even n≥4 | 18n−36 |

These are constructive upper bounds, not claims of exact diameters.

## 4. What the independent certificate verifies

`results/strip_certificate.json` contains 60 boundary cases and 6 base
cases, with 106,150 perfect matchings in total. For each case it lists:

1. Every matching as a bit set in the lexicographically ordered edge list.
2. A parent index and a nonnegative integer rank for every listed matching.
3. The target matching or required target edges.

The independent verifier imports no generator/search code. It builds the
triangular graph directly from the coordinate adjacency formula and checks:

- Every listed bit set is a perfect matching on exactly the required vertices.
- The bit sets are distinct.
- Their number equals an independently computed exact matching count. This
  count uses the recurrence
  P(U)=Σ_{v∈N(u)∩U} P(U\{u,v}), with P(∅)=1, where u is any vertex of U.
  Thus distinctness, validity, and equality of cardinalities prove exhaustive
  coverage; a list of conveniently reachable matchings would not pass.
- Every non-root parent differs by exactly four edges on four vertices, each
  of degree two in the difference. In a simple graph this is one 4-cycle.
  Since both endpoint states are matchings, it is alternating.
- Every parent decreases the integer rank by exactly one. Hence every path
  terminates at a root; cycles or dangling parent chains cannot be accepted.
- Every root has the required cleared columns, or is the designated full base
  matching. It also checks the complete expected set of boundary cases.

The verifier uses exact Python integers only, with no floating-point solver.
The MILP exploration in the work log is not part of this proof.

Reproduce the proof check with:

```sh
python3 -I scripts/verify_certificate.py
python3 -I scripts/verify_exceptions.py
```

Rebuild the certificate from scratch with:

```sh
python3 scripts/build_certificate.py
python3 -I scripts/verify_certificate.py
```

The finite certificate proves only the local/base statements. The mathematical
induction in Sections 2–3 is the additional step extending those statements to
infinitely many graphs. No enumeration of finitely many *whole* rectangles is
being used as evidence of an unproved infinite extrapolation.

## 5. Why local face sizes and degrees alone cannot suffice

**Theorem 4 (obstruction).** For every integer q≥3 there is a simple,
2-connected, nonbipartite maximal outerplanar graph G_q with 2q vertices,
maximum degree at most 6, and all bounded faces triangles, whose minimum
sufficient flip length is exactly 2q. These graphs also have treewidth 2.

**Construction.** Start with the square of a path H_q=P_q²: vertices
0,...,q−1, edges joining vertices at distance one or two in the path. This is
a maximal outerplanar graph of maximum degree at most 4. One outer boundary
order is

    0, 1, 3, 5, ... (increasing odd vertices),
    ... (decreasing positive even vertices), 0.

One can verify the embedding inductively: adding vertex j attaches a triangle
to the current outer edge {j−2,j−1}. For each of the q outer boundary edges,
add a new vertex adjacent to its two endpoints, embedding its triangle outside
that edge. Keep all edges of H_q. This gives G_q, another maximal outerplanar
graph, with each old vertex gaining exactly two new neighbors. Hence Δ(G_q)≤6.
Its new outer boundary is a cycle C of length 2q, alternating old and new
vertices. The outer boundary proves 2-connectivity, and its triangles prove
nonbipartiteness. The same successive triangle construction gives a tree
decomposition by triangle bags of width two.

**Matching argument.** The q new vertices form an independent set and each
must be matched to an old vertex. There are exactly q old vertices, so all of
them are consumed by these q matching edges. No old-to-old edge can occur in
any perfect matching. Thus the allowed edges are exactly the outer cycle C,
and G_q has exactly the two alternating perfect matchings of C. Their symmetric
difference is all of C. A flip graph with k<2q has two isolated vertices; with
k≥2q it has one edge. This proves the claim. ∎

Consequently, bounded degree, triangular bounded faces, 2-connectivity,
outerplanarity, and bounded treewidth, even taken together, do not imply any
uniform cycle-length bound. The regular domain and boundary conditions in
Theorem 1 provide information that those parameters do not.

`scripts/obstruction.py` implements this family and checks instances q=3,...,30.
The all-q conclusion follows from the proof, not from those finite checks.

## 6. Relation to the problem and remaining scope

Hartarsky, Lichev, and Toninelli prove k=6 and diameter at most 2mn for *all*
triangular parallelograms [1, Theorem 8]. They ask whether four-cycles suffice
for sufficiently large mn. This strip result supplies the base cases for
the induction on arbitrary dimensions in [the full proof](../manuscript.md).

Røising and Zhang [2] give sufficient local moves for Archimedean domains;
these are comparison results, not new claims here. Bošković [3] gives bounds
for decorated graphs, including the planar Fisher bound max(4f,2Δ), where f
bounds bounded face sizes of the underlying graph and Δ its maximum degree.
Theorem 4 explains why a completely unrestricted bound from triangular faces
and bounded degree of the *dimer graph* is impossible.

The OpenAI math repository README, catalogue, and Lean-library overview were
also inspected. No result from its manuscripts is assumed in these proofs,
and no independent validation of those manuscripts is claimed.

### Sources opened

[1] I. Hartarsky, L. Lichev, F. Toninelli, *Local dimer dynamics in higher
    dimensions*, arXiv:2304.10930v2, June 9, 2024. In particular Figure 1(c),
    Theorem 8, and Section 6. https://arxiv.org/html/2304.10930

[2] H. S. Røising, Z. Zhang, *Ergodic Archimedean dimers*, arXiv:2303.04817v2.
    https://arxiv.org/html/2303.04817

[3] V. Bošković, *Flip dynamics on perfect matchings beyond bipartite and planar
    graphs*, arXiv:2607.16101v1, July 17, 2026. In particular Theorem 2 and
    Section 3. https://arxiv.org/html/2607.16101

[4] Physics Commons PC-006117 record and participation instructions, retrieved
    December 5, 2026. https://openrsi.foundation/openrsi-physics/join.txt
    https://openrsi.foundation/openrsi-physics/data/commons_founding.json

[5] OpenAI math repository README and catalogue, retrieved December 5, 2026.
    https://github.com/openai/math
