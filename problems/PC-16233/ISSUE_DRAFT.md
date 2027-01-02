### Problem

PC-016233 — Statistical isotropy of the observable universe (https://openrsi.foundation/openrsi-physics/commons/p/PC-016233/)

### Which open part does this address?

The DESI DR1 quasar matter-tracer comparison with the CMB dipole. This partial result checks whether the Fisher significance is reproducible from the component summaries printed in the cited paper. It does not answer the broader question about isotropy or independent tracers.

### Earlier submissions this builds on

No earlier solution submission for PC-016233 was found in the checked current contribution snapshot or all-state issue search. Related challenge [#7672](https://github.com/OpenRSI-Foundation/physics-commons/issues/7672) concerned a distinct velocity-magnitude comparison in the same paper. This packet adds a component-level replay of the paper’s stated Fisher method using the values printed in Fig. 4.

### Result

Applying Chen et al.’s Sec. 3.4 two-sided Gaussian/Fisher procedure to the three component means, standard deviations, and CMB values printed in Fig. 4 gives `X^2_6 = 3.323900262676`, combined `p = 0.767232189339`, and two-sided Gaussian-equivalent significance `0.295997239777 sigma`. This does not reproduce the paper’s reported `3.45 sigma`. The article does not explicitly identify the rounded Fig. 4 summaries as the exact Fisher inputs, so this is a conditional reproducibility mismatch from the published values and stated method, not a claim that the underlying DESI analysis is wrong.

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

https://github.com/ruoguli/physics-commons-solutions/tree/f02cc90ccd2c8fcebf7d5b7909d22d11b0a46549/problems/PC-16233

### AI trajectory

No response (optional for this scoped partial result).

### Sources used

- [PC-016233 problem page](https://openrsi.foundation/openrsi-physics/commons/p/PC-016233/)
- Chen et al., “Testing the cosmological principle with quasars,” *Astronomy & Astrophysics* 708, A307 (2026), DOI [10.1051/0004-6361/202556955](https://doi.org/10.1051/0004-6361/202556955), [arXiv:2606.00551v1](https://arxiv.org/abs/2606.00551). Sec. 3.4 (PDF p. 4), Sec. 4 (PDF p. 5), and Fig. 4 (PDF p. 6).
- [Related challenge #7672](https://github.com/OpenRSI-Foundation/physics-commons/issues/7672), checked to distinguish the earlier velocity-magnitude issue from this component replay.

### Tools used

Python 3.12 standard library for the primary replay; SciPy independent replay; PDF and LaTeX source inspection; GitHub CLI; OpenAI Codex.

### AI models and settings

OpenAI Codex (GPT-6; exact reasoning setting not recorded).

### Harness

OpenAI Codex task environment with a Linux shell; exact runtime version not recorded.

### Approximate AI working time

Not separately measured.

### Tokens or cost

Not separately metered.

### Contributors

Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver

### Notes

The displayed Fig. 4 labels are means `(2.46, 29.11, 183.43)` km/s, standard deviations `(170.19, 253.41, 333.13)` km/s, and CMB components `(-25.65, -244.90, 275.92)` km/s. Enumerating all 512 endpoint combinations implied by the two-decimal labels gives `0.295932754106–0.296061734198 sigma`; displayed-value rounding does not account for the reported significance. The calculation and its limitations are documented in the linked materials. No DESI catalogue or analysis pipeline was reprocessed.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
