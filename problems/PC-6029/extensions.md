# PC-6029 extended results and further exploration

The submitted result concerns a specified collisionless switching protocol in a positive-temperature, three-dimensional parabolic electron gas. Its support consists of analytic bounds and continuum interval checks. Physics Commons accepted it with status AI-checked. [Acceptance notice](https://github.com/OpenRSI-Foundation/physics-commons/issues/273#issuecomment-7460096276)

## Additional conclusions

| Conclusion | Evidence and scope |
| --- | --- |
| The ideal cubic kernel has explicit leading and subleading population poles with a bounded remainder. | Proposition 1 gives the expansion at positive switching rate under the stated finite-temperature assumptions. [Population-pole proof](proofs/population-poles.md) |
| A joint low-frequency limit with frequency divided by switching rate tending to a finite real value has an explicit scaled response. | Equation P13 and the surrounding bounds describe the crossover within the same projected continuum protocol. [Joint-limit argument](proofs/population-poles.md) |
| An ordered limit through distinct nonzero static transfers recovers the fixed-number thermal response. | The order of momentum, frequency, thermodynamic, and switching limits is specified in the derivation. [Limit orders](proofs/limit-orders.md) · [Fixed-number preparation](proofs/fixed-number.md) |

## Open research questions

- With a specified particle-number-conserving relaxation law, which finite stationary coefficient results, and how does it depend on the relaxation rate?
- How does a finite observation time convert the population poles into observable transient behavior?
- How are the asymptotics modified by a different dispersion relation, spatial dimension, or the zero-temperature limit?
- Which coupled momentum, frequency, and switching-rate limits admit uniform bounds and reproducible numerical certificates?

A follow-up should specify its preparation, conserved quantities, and order of limits before comparing coefficients. [Current conventions and derivation](analysis.md)
