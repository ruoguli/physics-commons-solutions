# PC-1363 extended results and further exploration

The registered midpoint criterion has a Lean proof. The additional conclusions below are developed in the written derivation, with an exact certificate for the example.

## Additional conclusions

| Conclusion | Evidence and scope |
| --- | --- |
| An allowed opposite-temperature hold initially increases target distance and leaves the switching state farther from the target. | Analytic Gibbs-ordering argument for the baths and positive initial distance specified in Section 6. [Derivation](analysis/solution.md#6-a-thermal-obstruction-and-two-useful-no-go-results) |
| Two-state systems and reset-type target generators cannot accelerate under the specified two-stage protocol. | Analytic no-speedup results under the same ordering and elapsed-time convention. [Section 6](analysis/solution.md#6-a-thermal-obstruction-and-two-useful-no-go-results) |
| A three-state system can accelerate despite the outward preparation. | Exact rational uniformization bounds at tolerance 0.005, auxiliary time 0.04, and total time 1.6. [Certificate](results/exact_certificate.json) |

## Open research questions

- Can certified root isolation give a terminating implementation for a useful, explicitly specified class of input numbers?
- Which assumptions on a continuous family of auxiliary baths permit a finite search or a certified global optimum?
- How do multiple preparation stages, nonreversible generators, or continuous-state dynamics change the deadline criterion and its finite reduction?

These questions invite new proofs and counterexamples. Contributions can build on the current scope discussion and record the assumptions and evidence for each extension. [Scope discussion](analysis/solution.md#8-remaining-tolerances-and-scope)
