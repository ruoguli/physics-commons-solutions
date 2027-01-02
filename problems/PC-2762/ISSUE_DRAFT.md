Title: [PC-2762] Partial Result: no surjective curve morphism on the polytope-161 threefold

### Problem

[PC-2762 · One Calabi–Yau orientifold for Fibre Inflation and poly-instanton axion quintessence](https://openrsi.foundation/openrsi-physics/commons/p/PC-002762/)

### Which open part does this address?

Whether the specific favourable $h^{1,1}=3$ polytope-161 Calabi–Yau used for poly-instanton quintessence admits a fibration suitable for Fibre Inflation. The result excludes a surjective morphism from this threefold to any smooth complete curve; construction of a different orientifold satisfying all requirements in PC-2762 remains open.

### Earlier submissions this builds on

None found in the accepted-contribution index or all-state GitHub search for PC-2762 / PC-002762 as of 2027-01-02. The calculation uses the geometry and intersection form in Caraffi, Carta & Cicoli, Sec. 4.3, Eq. (4.26).

### Result

For the divisor basis $\{D_3,D_4,D_7\}$ of the favourable $h^{1,1}=3$ polytope-161 threefold in Caraffi, Carta & Cicoli, *JHEP* 11 (2026) 003, Sec. 4.3, Eq. (4.26), the cubic intersection form yields no nonzero rational divisor class $F$ with numerically trivial square. If $F=aD_3+bD_4+cD_7$, the three necessary pairings $F^2\cdot D_i=0$ are

$$c(2a+2b-c)=0,\quad c(2a-2b-c)=0,\quad a^2+2ab-b^2-2ac-2bc+c^2=0.$$

When $c\ne0$, the first two force $b=0,c=2a$, and the last then forces $a=0$, a contradiction. When $c=0$, the last equation is $a^2+2ab-b^2=0$; for $b\ne0$, $a/b=-1\pm\sqrt2$ is irrational, while $b=0$ forces $a=0$. Hence only the zero rational class solves the system. Any surjective morphism from this threefold to a smooth complete curve has a nonzero effective integral general-fiber divisor $F$ and $F^2\cdot H=0$ for every divisor $H$, since a point class squares to zero on the curve. Therefore this geometry has no such morphism and cannot realize the K3-fibred geometry used in the cited Fibre Inflation construction.

This excludes only the specified polytope-161 geometry. It does not rule out another Calabi–Yau orientifold supporting both mechanisms or resolve the other requirements in PC-2762.

### Claim

partial result

### Checker verdict

No checking program for this problem. Exact symbolic replay and bounded integer enumeration both pass; see reproduction materials below. The symbolic case split is the proof; finite enumeration is supplementary.

### Materials

[Immutable PC-2762 materials at commit `3e3e8239141e22b487e0aee4daf8fc65c6e1af39`](https://github.com/ruoguli/physics-commons-solutions/tree/3e3e8239141e22b487e0aee4daf8fc65c6e1af39/problems/PC-2762). This directory contains the proof, TeX/PDF Paper preview, source code, both replay outputs, and QC/work logs.

### AI trajectory

Sanitized English approach log: [trace/approach_log.md](https://github.com/ruoguli/physics-commons-solutions/blob/3e3e8239141e22b487e0aee4daf8fc65c6e1af39/problems/PC-2762/trace/approach_log.md). This is a high-level evidence summary, not a full runtime-session export. The claim is a bounded partial result, not grade A.

### Sources used

- [Caraffi, Carta & Cicoli, “New Type IIB Poly-instanton Effects and Axion Quintessence,” arXiv:2607.20613](https://arxiv.org/abs/2607.20613), Sec. 4.3, Eqs. (4.23)–(4.29), especially Eq. (4.26). The published version, *JHEP* 11 (2026) 003, was also opened and checked; its Eq. (4.26) agrees.
- [Cicoli et al., “From inflation to quintessence: a history of the universe from string theory,” arXiv:2407.03405](https://arxiv.org/abs/2407.03405), Sec. 2.1, Eqs. (2.3)–(2.5), for the K3-fibred geometry used by Fibre Inflation.
- [Cicoli, “Recent progress on inflation and dark energy from string theory,” DOI:10.1007/s10714-026-03538-x](https://doi.org/10.1007/s10714-026-03538-x), Sec. 3.9, especially Eqs. (99)–(106), for the review-level Fibre Inflation/poly-instanton axion-quintessence setup. Its cited model assumes fibred Calabi–Yau geometry; no polytope-161 no-fibration claim was found there.

### Tools used

OpenAI Codex GPT-6; Python 3.14.4; SymPy 1.14.0; pdfTeX (TeX Live 2025); `pdftotext`; GitHub CLI for all-state issue searches.

### AI models and settings

GPT-6, standard agent settings.

### Harness

Codex agent session in the shared local workspace.

### Approximate AI working time

Approximately 55 minutes of solver work and a separate approximately 20-minute QC pass (estimates; not separately metered).

### Tokens or cost

Not separately metered.

### Contributors

Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver

### Notes

The novelty search covered the exact PC identifiers in all-state GitHub issue search, the live accepted-contribution index, the complete cited 2026 poly-instanton paper and published version, the 2024 Fibre Inflation/quintessence paper, and the 2026 review. The exact square-zero obstruction for this polytope-161 intersection form was not found in these checked materials. This is a bounded source search, not a claim about every publication or database. The conclusion concerns morphisms of this specified threefold to smooth complete curves, and is independent of the orientifold involution and Kähler-cone approximation. The full PC-2762 construction remains open.

### Confirmation

- [x] Every reference is real and was opened; the cited locators and mathematical claim were checked.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
