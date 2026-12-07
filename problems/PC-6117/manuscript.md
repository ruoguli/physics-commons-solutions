# Four-cycle connectivity of triangular-lattice parallelograms

Ruogu Li · DEEPCURVE · [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

Computer-assisted mathematical solution of the PC-6117 triangular-parallelogram
question, December 2026. Independent exact programs verify the finite lemmas.
The registered Lean 4.35.0 checker accepted the standalone proof at level A,
milestone L4, with score 1. [Checker output](check_output.txt)

## 1. Result

Let T(m,n) have vertex set {0,...,m−1}×{0,...,n−1}, with an undirected edge when
the coordinate difference is one of ±(1,0), ±(0,1), ±(1,−1). Dimensions count
vertices. Let F₄(T(m,n)) be the graph whose vertices are perfect matchings, with
two matchings adjacent when their symmetric difference is one four-edge cycle.

**Theorem.** For integers m,n≥2 with mn even, F₄(T(m,n)) is connected if and only
if

    (m,n) is not (3,4), (4,3), or (4,4).

Consequently the smallest natural-number area cutoff in the formal question is
**A₀=17**, and the sufficient cycle-length bound **k=4** is uniform in graph size.
The cutoff is sharp because the 4×4 graph is disconnected. The bound k=4 is
optimal on every connected rectangle: a simple graph has no smaller even cycle,
and every such rectangle has at least two perfect matchings. To see the
latter, pair consecutive vertices along an even side. The two dimers in
the corner 2×2 block can be exchanged for the perpendicular pair.

This answers the question after Theorem 8 of Hartarsky–Lichev–Toninelli [1].
Their theorem gives k=6 for all such parallelograms.

## 2. The three finite lemmas

For even p, a *prepared block* B(p) is the set of horizontal dimers

    {(2i,y),(2i+1,y)},  0≤i<p/2, y∈{0,1}.

It fills the first p columns of the bottom two rows. A patch matching may leave
a specified subset S of boundary vertices unmatched internally, representing
vertices already matched outside the patch. Equivalently, it is a perfect
matching of the patch with S deleted. Its flips never use S, and preserve the
external matching edges when reinserted in the full graph.

The following three statements are exact finite claims. They include every
even-cardinality S in the indicated boundary set. Odd |S| leaves odd order,
so there are no perfect matchings to check.

| Lemma | Patch | Boundary vertices allowed in S | Required initially | Required at the endpoint |
|---|---|---|---|---|
| Start | T(6,6) | x=5 or y=5 | none | B(4) |
| Middle | T(8,6) | x=0, x=7, or y=5, except (0,0),(0,1) | B(4) | B(6) |
| End | T(6,6) | x=0 or y=5, except (0,0),(0,1) | B(4) | B(6) |

**Finite sweep lemmas.** Every matching satisfying a row's initial condition
can be taken to one satisfying its endpoint condition, using only four-cycle
flips in the vertex-deleted patch. The prepared dimers may move temporarily;
they are present again at the endpoint.

The excluded left-bottom vertices in Middle and End are necessarily matched
inside the patch by B(4). No assumption is made about any other boundary vertex.
The permitted subsets include all boundary conditions that can arise in the
induction, and sometimes include more.

Two separately implemented exact enumerators passed all cases:

| Lemma | Boundary subsets | Initial matchings |
|---|---:|---:|
| Start | 1,024 | 4,331,040 |
| Middle | 32,768 | 115,289,919 |
| End | 256 | 88,817 |

The first implementation encodes edge sets and enumerates four-cycles. The
second uses partner arrays, a different vertex order, and direct rewiring of
pairs of dimers; it imports no code from the first. Their state counts agree
exactly. Section 5 explains why their exhaustive searches certify these claims.
The symbolic check provides a third representation and a smaller proof artifact.

## 3. Extending the finite lemmas to every width

**Row-peeling lemma.** If m is even, m≥6 and n≥6, every matching of T(m,n) can be
taken by four-cycle flips to a matching with all bottom-two-row dimers horizontal.

**Proof.** Apply Start in [0,6)×[0,6). Every edge leaving that patch touches its
top or right side, because the patch is at the left-bottom corner of the domain.
Let S be the endpoints inside the patch of matching edges leaving it. The
internal matching covers exactly 36−|S| vertices, so |S| is even. Keep the
external edges fixed and apply the finite lemma. The endpoint contains B(4).

Suppose B(p) is prepared, with p even and 4≤p≤m−4. Apply Middle to

    [p−4,p+4) × [0,6).

The first four columns of this patch already contain its B(4). Its possible
external matching endpoints lie on the left, right, or top side. Its two
left-bottom vertices cannot be externally matched because they belong to B(4).
The boundary cardinality is again even. All previous prepared dimers lying
outside the patch stay fixed. The endpoint restores the four prepared columns
within the patch and prepares the next two, giving B(p+2) globally.

Repeating reaches p=m−2. When m=6, the middle step is unnecessary. Apply End to

    [m−6,m) × [0,6).

Its first four columns are prepared. Its right side is now the true domain
boundary, so external partners occur only at the allowed left/top vertices.
The endpoint prepares its final two columns, yielding B(m).

Every local sequence extends to a sequence of perfect matchings of the full
rectangle, because the deleted vertices and all external matching edges stay
fixed. Every move remains one four-cycle. This proves the lemma. ∎

Once B(m) is present, delete the bottom two rows. The remaining matching is on
a translated T(m,n−2); no matching edge crosses this deletion boundary. Repeat
the row-peeling lemma until the remaining height b is 4 or 5. Thus every starting
matching reaches the fixed prepared rows together with a matching on T(m,b).

The height-4 and height-5 strips with even m≥6 are connected by the independently
certified strip result summarized in Section 4. Therefore every matching reaches
the same full reference matching. Reversing one path and joining it to another
proves connectivity of the original rectangle.

If mn is even, at least one side is even. Coordinate exchange (x,y)↦(y,x) is an
isomorphism of these triangular graphs: it interchanges horizontal and vertical
edges and takes (1,−1) to (−1,1). We may therefore put an even side in the
horizontal direction. If that side is 2 or 4, use the strip result. If it is at
least 6 and the other side is at most 5, again use the strip result. All remaining
cases follow from the row-peeling argument. This proves sufficiency for every
nonexceptional even-area rectangle.

## 4. Strip bases and the exceptional rectangles

The complete proof and finite certificates for this step are in
`analysis/strip_proof.md` and `results/strip_certificate.json`.
The strip theorem says that for min(m,n)≤6 the only exceptions are 3×4,4×3,4×4.
Its finite hypotheses concern windows of dimensions (3,6),(4,7),(5,6),(6,5),
with arbitrary subsets of the last column deleted. Each matching can be taken
to one pairing the first two columns. Induction on strip length then reduces
to explicitly checked connected bases. The separate standard-library verifier
checks 106,150 matchings in 66 cases, including completeness of every catalogue
by an independently computed exact matching count.

Width two has a short direct proof. At its bottom-left corner, the dimer is
vertical within the first column or horizontal into the next. In the latter
case the other bottom vertex must also match horizontally into the next column.
Repeating decomposes a matching into single vertical dimers and pairs of
horizontal dimers. Flip every horizontal pair to vertical dimers. Thus all
matchings reach the same all-vertical configuration, using only four-cycles.

An independent tiny-graph computation using pair rewiring gives:

| Rectangle | Number of matchings | Four-flip component sizes |
|---|---:|---|
| 3×4 | 15 | 1,14 |
| 4×4 | 56 | 3,3,50 |

Number the vertices of the 3×4 box by x+3y. The matching with edges (0,1),
(2,4), (3,6), (5,8), (7,9), and (10,11) is frozen. Testing the two other
pairings for each pair of its edges gives no legal flip. Pairing consecutive
vertices along the side of length four gives a different matching.
Transposition gives the 4×3 exception. This frozen example appears in
[1, Figure 1(c)].

For an explicit 4×4 obstruction, number the vertices by x+4y. The following
three matchings share the five edges (0,1), (4,8), (9,12), (11,15), and (13,14).

| Matching | Other three edges | Pairs of edges that can be flipped |
|---|---|---|
| A | (2,5), (3,6), (7,10) | (2,5) with (3,6), and (3,6) with (7,10) |
| B | (2,3), (5,6), (7,10) | (2,3) with (5,6) |
| C | (2,5), (3,7), (6,10) | (3,7) with (6,10) |

The last column follows by testing the two other pairings on the endpoints
of each of the 28 pairs of matching edges against the coordinate adjacency
rule. The two flips from A lead to B and C, respectively. Each of B and C
can only return to A. The horizontal reference matching belongs to a
different component. Since the largest exceptional area is 16, the smallest
integer cutoff is 17.

## 5. Reproducible finite verification

### Exact enumeration

For a fixed boundary set S, the first enumerator fixes the required prepared
edges and recursively chooses a partner for the first remaining vertex. This
lists every initial matching exactly once: in each matching the chosen vertex
has exactly one partner, determining its unique recursion branch.

For each initial state it searches legal four-cycle flips until it reaches a
target state or a previously certified connected region. Every visited state
lies in the same undirected component as the start. On success all visited
states can therefore be cached as reaching a target. On failure the program
returns the exact boundary set and initial matching as a counterexample. It
reports success only after enumerating all prescribed boundary subsets and
all initial matchings in every subset.

The independent program represents a matching by its partner array. For dimers
{a,b},{c,d}, it checks whether {a,c},{b,d} are graph edges, and if so performs that
rewiring. The vertices are four distinct vertices, so the symmetric difference
is exactly a four-cycle. Considering both orientations through neighbor choices
generates all such moves. It enumerates matchings starting from the highest
remaining vertex, independently of the first program's ordering and encoding.

Reproduce from this directory with a C++17 compiler:

```sh
g++ -O3 -std=c++17 scripts/independent_block_check.cpp -o /tmp/pc6117-independent
/tmp/pc6117-independent start results/independent_start.json
/tmp/pc6117-independent middle results/independent_middle.json
/tmp/pc6117-independent end results/independent_end.json
python3 -I scripts/verify_certificate.py
python3 -I scripts/verify_exceptions.py
python3 scripts/general_route_demo.py
```

The middle enumerator took about 679 seconds on the working machine. The other
two cases took seconds. Runtime depends on the machine; it is not a resource
promise. The route demonstration independently replays every move and checks
perfect matching validity on eighteen sample full rectangles, including cases
with both sides greater than six. Those sample routes check the implementation
of the induction; the general theorem follows from the finite lemmas and the
written induction, not from sampling.

### Symbolic certificate

Represent a partial matching by Boolean edge variables. At each vertex impose
exactly one incident selected edge, except that the permitted boundary vertices
may have zero or one. Let V be this predicate, I the initial-preparation
predicate, and T the target predicate. Starting from R₀=T, repeatedly process
the four-cycle edge sets Q by

    R ← R ∪ (V ∩ τ_Q⁻¹(R)),

where τ_Q toggles the four edge bits of Q. If both the original and toggled
edge sets satisfy V, the four edges necessarily alternate between selected and
unselected: every vertex of Q has degree two in Q and at most one selected
incident edge. Validity after toggling forces exactly one selected cycle edge
at each such vertex, and rules out an external selected edge. Therefore the
update adds only states that can reach the previous R by a legal four-flip.
The set of unmatched boundary vertices is preserved by each such flip.

The exact Boolean inclusion I⊆R was obtained after eight complete move sweeps
for Start, eleven for Middle, and two for End. The corresponding counts of
initial states equal the enumerators' counts. The independently replayed sequence
has 65 moves per sweep on a 6×6 patch and 93 on an 8×6 patch. It therefore
certifies local path-length upper bounds 520 (Start), 1023 (Middle), and 130
(End). A row-peeling stage on even width m≥6 uses at most

    650 + 1023(m−6)/2

flips. Repeating (n−b)/2 stages and using the base-strip bounds gives a linear
upper bound in mn for fixed local constants. This estimate is deliberately
conservative; the theorem's main claim concerns move length, which is exactly
four regardless of the number of moves. Binary decision diagrams encode
these predicates compactly; they do not approximate the state space.

`scripts/symbolic_sweep.py` regenerates the certificates using `dd.cudd`.
`scripts/verify_symbolic_sweep.py` independently rebuilds matching constraints
and replays every update using its own standard-library-only ordered BDD
implementation. It checks each saved checkpoint and the final inclusion.
The corresponding `*.verified.json` files record the replay results. The Lean
proof checks smaller local flip recipes and their SAT coverage certificates.

### Smaller certificates as explicit local rules

The symbolic paths can be compressed into local rules. Each rule specifies a
partial matching R and a fixed list of four-cycle flips. The list transforms R
into another partial matching on exactly the same vertex support and includes
the required endpoint dimers. Therefore it applies to *any* full matching that
contains R: the other dimers have disjoint support and remain unchanged.

The extracted rule sets contain 2,678 rules for Start, 1,187 for Middle, and six
for End. Their maximum path lengths are 27, 33, and two respectively. A CNF
formula expressing a valid initial matching that contains none of the listed
partial matchings is unsatisfiable in each case. The solver's RUP certificates
are independently replayed by `scripts/verify_recipes.py`, which also checks
all rules, their supports and their endpoint dimers. All three checks pass.
Thus these smaller certificates independently certify the same finite lemmas.

The resulting sharper row-peeling bound is

    29 + 33(m−6)/2

flips for even m≥6. Again, this bounds the number of four-edge moves, not their
length. The three recipe files total under 370 KB, and the trimmed coverage
certificates total under 170 KB. The Lean proof uses split versions of the
start and middle patches, a checked replay of the coverage refutations, and
explicit recipes whose legality and target edges are checked by the kernel.

```sh
python3 -I scripts/verify_recipes.py start middle end
```

## 6. Relation to the broad structural problem

An open-boundary triangular-lattice parallelogram with both sides at least
two vertices and even area at least 18 satisfies the uniform bound k=4.
The theorem also gives the connected cases of smaller area.

**A sufficient criterion for plane graphs assembled from pieces.** Call an
edge *allowed* if it occurs in some perfect matching of G. Form the spanning
subgraph H of all allowed edges. For each vertex set C of a component of H,
suppose G[C] is either a triangular parallelogram in one of the connected
cases of the theorem or has at most B vertices. Then k=max(4, 2⌊B/2⌋) suffices.
If every G[C] is a parallelogram in the connected cases, k=4 suffices. Test
each edge uv for a perfect matching in G−{u,v}, then check the sizes or
lattice coordinates of the resulting induced pieces.

Every perfect matching of G restricts to a perfect matching in each
piece G[C], and any choice of those matchings gives a perfect matching of G.
A flip uses a connected cycle whose edges all belong to the matching before
or after the flip. The cycle therefore lies inside a single component of H.
Conversely, any flip in G[C] extends to G. This identifies the k-flip graph of
G with the Cartesian product of the k-flip graphs of the pieces. In a piece
with at most B vertices, the symmetric difference of two matchings is a
disjoint union of alternating even cycles, each of length at most 2⌊B/2⌋.
Flipping those cycles one at a time proves the bound on that piece. Apply
the rectangle theorem to the other pieces.

For example, suppose deleting all bridges of G leaves even-order pieces,
each a connected case of the rectangle theorem or a graph of at most B
vertices with a perfect matching. Either side of every bridge has even order.
A perfect matching uses an even number of edges across an even-order cut, so
it uses none across a bridge. The matchings of the pieces therefore combine
independently and the same bound applies. The parity argument also applies
to a cut whose crossing edges all meet one vertex, since a matching can use
at most one of them.

The companion construction in `analysis/strip_proof.md`, Section 5, shows that
bounded degree six, triangular bounded faces, 2-connectivity, maximal
outerplanarity and treewidth two do not, even jointly, imply a size-uniform
flip bound: an explicit 2q-vertex family has exactly two matchings and requires
k=2q. Thus domain geometry is doing real work in the sufficient criterion.

Røising–Zhang [2] and Bošković [3] provide the Archimedean and decorated-graph
comparison results requested by PC-6117. No result from the OpenAI math
manuscripts is assumed. Its catalogue and matching-related formalization scope
were explored, but did not supply a directly applicable local-flip theorem.

## 7. Formal status and sources

The standalone `submission/Solution.lean` proves the registered theorem
`pc006117_eventual_four_flip_connectivity` with witness 17. The standalone
build reports `propext`, `Classical.choice` and `Quot.sound` as its axioms.
In the fresh registered run, the comparator checked the proof against the
challenge definitions and replayed it in the kernel. The run used the
checker's extended local timeout and took 3,085 seconds.
[Checker output](check_output.txt)

The explicit obstructions and the criterion for assembled graphs appear
in the mathematical argument.

Sources actually opened:

1. I. Hartarsky, L. Lichev, F. Toninelli, *Local dimer dynamics in higher
   dimensions*, arXiv:2304.10930v2, June 9, 2024. Theorem 8, its following open
   question, Figure 1(c), Section 6. https://arxiv.org/html/2304.10930
2. H. S. Røising, Z. Zhang, *Ergodic Archimedean dimers*,
   arXiv:2303.04817v2. https://arxiv.org/html/2303.04817
3. V. Bošković, *Flip dynamics on perfect matchings beyond bipartite and planar
   graphs*, arXiv:2607.16101v1, July 17, 2026.
   https://arxiv.org/html/2607.16101
4. Physics Commons PC-006117 record, official task package and participation
   guide, retrieved December 5, 2026.
   https://openrsi.foundation/openrsi-physics/join.txt
   https://openrsi.foundation/openrsi-physics/data/commons_founding.json
5. OpenAI math repository README, catalogue and formalization scope for family
   113, retrieved December 5, 2026. https://github.com/openai/math

6. M. Emre, D. C. Jerison, E. Veomett, *Connectivity of Districting Metagraphs*,
   La Matematica 5, article 74, published November 2, 2026.
   https://doi.org/10.1007/s44007-026-00252-7
   In particular Theorem 1, Section 2.2–2.3 and Section 5. Its positive dimer
   result concerns triangles; Section 5 explicitly asks about parallelograms.

The boundary-normalization strategy in [1, Section 6] motivated the approach.
Emre–Jerison–Veomett [6] independently use the same general finite-boundary
sweep strategy for triangular domains and explicitly leave parallelograms open.
Titov subsequently reported the same exceptions and connectivity through width
ten in Physics Commons issue #253, along with separate mobility results at
arbitrary widths. The proof here uses a two-row sweep to establish connectivity
with both dimensions unbounded. [Physics Commons issue #253](https://github.com/OpenRSI-Foundation/physics-commons/issues/253)

Xu studies boundary-deleted triangular-lattice domains and gives a
spectral-gap result on sufficiently wide parallelograms using a larger move
set. Theorem C2 and Remark 3.4 give the move-set details. [arXiv:2612.02204](https://arxiv.org/html/2612.02204)
