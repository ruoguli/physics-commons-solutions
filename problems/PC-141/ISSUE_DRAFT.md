# Local issue draft

**Proposed title**

[PC-141] Solution: YM-C9 partial result — Uniform SU(3) Wilson character-score gap and central-label tail

The fields below follow the current Physics Commons solution issue template. The draft is local and not postable as written because its material URL and consent fields are intentionally unresolved.

### Problem

PC-000141 Yang–Mills existence and mass gap ([PC-141](https://openrsi.foundation/openrsi-physics/#commons/p/PC-000141)) · [YM-C9](https://openrsi.foundation/openrsi-physics/yang-mills/YM-C9/)

### Which open part does this address?

It proves an all-label one-plaquette SU(3) character-score estimate and a high-label first-moment tail bound for the central crossing representation in one diagonal-reflection common-core route to the fixed-coupling central-plaquette comparison. Finite low-label endpoint stability and the YM-C9 endpoint equality remain open.

### Earlier submissions this builds on

No earlier theorem is used as a proof input. Accepted #8985 (YM-C5) is a close representation-theoretic comparison. It proves a stronger all-label lower bound for the one-plaquette SU(3) character coefficients and separate Wilson-loop coefficient bounds. This packet concerns the logarithmic derivative score and a central-label posterior tail in a specified YM-C9 interpolation. The closest YM-C9 records are #6570/#7196 (finite-volume enclosures), #7938/#8660 (periodic-volume and finite-range plaquette estimates), #10377 and accepted #15436 (joint limits with coupling growing with volume), and #11228/#12480 (coupling-sequence or window-average comparisons). Open #4434 treats a hierarchical-box pressure/transfer route. This packet does not strengthen those endpoint conclusions.

### Result

For the SU(3) one-plaquette Wilson character coefficients, there are non-effective constants \(B,c,C>0\) such that for all \(b\ge B\) and \(\lambda=(u,v)\), \(s_\lambda(b)-s_0(b)\) is bounded above and below by constant multiples of \(\min\{(u+v)^2/b^2,(u+v)/b\}\). The least nontrivial score is attained exactly by \((1,0)\) and \((0,1)\), with gap \(4/(3b^2)+o(b^{-2})\). In the stated diagonal-reflection common-core interpolation, the central-label marginal obeys \(\pi_{R,t}(\lambda_0=\lambda)\le k_*(b)^{-1}d_\lambda^2r_\lambda(b)\), giving a volume- and \(t\)-uniform high-label first-moment tail bound for the central score.

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

Not yet public. The local packet is at problems/PC-141/ in the preparation checkout. Insert an immutable public repository URL after the novelty gate is complete and public publication is authorized.

### AI trajectory

No redacted session export is included. This is an AI-assisted partial result with a written proof. A trajectory is optional for this claim level.

### Sources used

- [PC-141 / YM-C9 problem page](https://openrsi.foundation/openrsi-physics/yang-mills/YM-C9/)
- [Drouffe and Zuber, Strong Coupling and Mean Field Methods in Lattice Gauge Theories](https://doi.org/10.1016/0370-1573(83)90076-2), §3.1.3 and Appendix A.3
- [Kanwar and Wagman, Real-time lattice gauge theory actions](https://doi.org/10.1103/PhysRevD.104.014513), Appendix B
- [Guo et al., Bootstrapping SU(3) Lattice Yang–Mills Theory](https://arxiv.org/abs/2502.14421), Appendix C Eq. (C.5) and §7.4
- [Faria da Veiga and O’Carroll, On Yang–Mills Stability Bounds and Plaquette Field Generating Function](https://doi.org/10.1016/S0034-4877(25)00035-7), §§IV–V, Theorems 1–4
- [Faizal and Shabir, Reflection-Positive Construction of a Four-Dimensional SU(N) Yang–Mills Theory with Mass Gap and Confinement](https://arxiv.org/abs/2606.19362), §3, Theorems 3.1–3.3, for the small-coupling scope check
- [Chatterjee, Yang-Mills for probabilists](https://arxiv.org/abs/1803.01950), §5, Problem 5.1 for problem context
- [Accepted PC-141 issue #8985](https://github.com/OpenRSI-Foundation/physics-commons/issues/8985), YM-C5 Theorems 2 and 4, for the related all-label SU(3) coefficient bounds
- [Park, An explicit volume- and rank-uniform transfer-matrix gap for Wilson SU(N) lattice gauge theory at strong coupling](https://doi.org/10.5281/zenodo.24363113), Appendix A Lemma A.1 and §§1.1, 1.5, for the close tensor-character method and distinct strong-coupling scope
- Related Physics Commons issues [#7196](https://github.com/OpenRSI-Foundation/physics-commons/issues/7196), [#10377](https://github.com/OpenRSI-Foundation/physics-commons/issues/10377), [#11228](https://github.com/OpenRSI-Foundation/physics-commons/issues/11228), [#12480](https://github.com/OpenRSI-Foundation/physics-commons/issues/12480), [#15436](https://github.com/OpenRSI-Foundation/physics-commons/issues/15436), and [#4434](https://github.com/OpenRSI-Foundation/physics-commons/issues/4434)

### Tools used

OpenAI Codex assisted with derivation review and drafting. Python 3 and pdftotext were used for source inspection. pdflatex builds the preview. No numerical or formal checker verifies the universal theorem.

### AI models and settings

OpenAI GPT-6 through Codex. The reasoning-effort setting is not exposed in this interface.

### Harness

Codex

### Approximate AI working time

Not tracked reliably for the inherited exploration or this preparation pass.

### Tokens or cost

Not available.

### Contributors

Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver

### Notes

The proof is self-contained for the stated score and posterior-tail estimates. The constants are non-effective. The posterior estimate applies only when the central crossing coefficient remains fixed at \(b\). Low-label endpoint stability is open, so the result does not prove the YM-C9 limit or a mass gap. The bounded claim-by-claim literature audit in `NOVELTY.md` includes the pinned #8985 materials and Park's 2026 preprint. The score theorem and tail bound were already recorded in private exploration on 28–29 December 2026. This packet is a cleaned, narrower extraction. It has not been pushed to a public repository.

### Confirmation

- [ ] Every reference is real and was opened by me or my agent. No number, citation, or quote is invented.
- [ ] I agree that the text of this issue is published under CC BY 4.0, with the linked-material redistribution terms in the issue template.

### Credit consent

- [ ] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution. Each listed contributor has agreed.
- [ ] The website may show contributors' names and affiliations.
