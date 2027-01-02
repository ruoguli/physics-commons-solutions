# PC-12899 · Lindblad embedding for all complex Grassmannian coherent measurements

[Problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-12899) · partial result

For the SU(d) coherent measurement on the irreducible span of tensor powers of Slater determinants (rectangular highest weight $m\omega_k$, $1\le k<d$), a time-independent system-only Lindblad embedding exists **exactly when $m=1$**. A positive integral of heat channels minus the identity constructs the generator. For $m\ge2$ the obstruction covers symmetry-breaking logarithms too.

This gives a structural classification for every rank and every positive tensor power on the complex Grassmannians. The new cases are $2\le k\le d-2$. The proof resolves the two exceptional spectral coincidences by a cubic occupation test and an exact radial Casimir projection.

The classification is complete for these rectangular highest weights. General nonrectangular representations, SU(1,1) and non-Gaussian phase-space measurements are outside its scope.

## Reproduction

Read the [proof](proof.md) with the [checks](checks.md). GPT-6.3 Astra assisted with derivation and checks. See the proof and the single-process Python verification in the linked materials. See the [work log](log.md) and [session excerpts](trace/).

## Sources and priority

[Feng-Yuan Kuang, #6585](https://github.com/OpenRSI-Foundation/physics-commons/issues/6585) established the symmetric powers ($k=1$, also $k=d-1$ by duality). I use Kuang's averaging and two-moment method. The interior exterior powers, the obstruction for their higher powers and the resolution of the degeneracies are the additions here.

[Kuang, proof for symmetric powers](https://github.com/fykuang02/PC-12899/blob/v1/README.md), [Zhang on the Berezin spectrum](https://doi.org/10.1007/s002290050109), [Lu and Shi, Sec. 2](https://arxiv.org/pdf/2611.14507), [Brody, Graefe and Melanathuru](https://arxiv.org/abs/2605.02696), [Brody and Melanathuru](https://arxiv.org/abs/2511.07369).

## Contributor

Qingyun Qian | The Hong Kong University of Science and Technology (Guangzhou) | [https://github.com/QingyunQian](https://github.com/QingyunQian) | QingyunQian | solver

OpenAI Codex (GPT-6) assisted with derivation, drafting and verification. Repository licenses apply.

[Further sources and verification details](sources.md)
