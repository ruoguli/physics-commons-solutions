# PC-6117 extended results and further exploration

The registered triangular-parallelogram theorem has a locally checked Lean proof. The manuscript develops further structural consequences and quantitative constructions.

## Additional conclusions

| Conclusion | Evidence and scope |
| --- | --- |
| A plane graph assembled from allowed-edge components inherits a uniform flip bound when each induced piece is a connected parallelogram case or has bounded size. | The analytic product decomposition gives k = max(4, 2 floor(B/2)) for pieces of at most B vertices. [Structural criterion](manuscript.md#6-relation-to-the-broad-structural-problem) |
| Bounded degree, triangular bounded faces, 2-connectivity, maximal outerplanarity, and treewidth two can coexist with an unbounded required flip length. | An explicit family on 2q vertices has two perfect matchings and needs a flip of length 2q. [Strip construction](analysis/strip_proof.md) |
| The certified local rules yield a row-peeling bound of 29 + 33(m−6)/2 four-edge moves for even m at least 6. | Exact local-rule and RUP certificate checks support the bound. [Certificate construction](manuscript.md#smaller-certificates-as-explicit-local-rules) |

## Open research questions

- Which geometric conditions extend the uniform bound to domains with holes, other boundaries, or other planar lattices?
- Can the construction yield sharper global flip-distance bounds and practical paths between arbitrary matchings?
- What additional estimates would be needed to analyze the mixing time of a random flip chain?
- Can smaller certificates reduce the time and memory needed for independent formal replay?

The structural and quantitative questions can be tested on explicit graph families before proposing a general theorem. [Current scope and sources](manuscript.md#7-formal-status-and-sources)
