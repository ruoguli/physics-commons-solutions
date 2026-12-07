# PC-3070 extended results and further exploration

The registered obstruction has a Lean proof. The manuscript also develops stronger analytic consequences for the freely controlled flux-law setting.

## Additional conclusions

| Conclusion | Evidence and scope |
| --- | --- |
| Positive endpoint pairs with the same increment have identical attainable joint flux-law sets. | The finite-repetition argument proves equality for the control class in Sections 1–3. [Manuscript](manuscript.md#2-main-theorem) |
| Every cost in the class with finite optimized values incurs absolute error at least 1/8 on one of the two explicit endpoint pairs. | The target values are 1/2 and 3/4, while the optimized flux-law cost is equal at both pairs. [Section 5](manuscript.md#5-static-transport-distinguishes-the-same-increment-endpoint-pairs) |
| The same obstruction extends to static transport costs with distance raised to any power r greater than 1. | Explicit primal and dual transport formulas on the three-vertex path. [Section 6](manuscript.md#6-checks-scope-and-relation-to-prior-work) |

## Open research questions

- What information about populations or temporal order is sufficient for a thermodynamic representation of the static quadratic transport cost?
- Which bounds on rates, switching frequency, energy variation, or kinetic prefactors obstruct the repetition construction?
- On graphs with cycles, when do detailed-balance constraints permit a comparable transfer of flux laws?
- Can the stronger flux-law equality and its quantitative consequences be formalized and independently checked in Lean?

Each proposed extension needs an explicit control class and observable. The manuscript identifies where the current argument depends on these choices. [Control assumptions](manuscript.md#1-the-question-and-the-specified-physical-class)
