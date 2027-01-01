[PC-91152] Partial Result: The second 48Ca 2+ level also fails to pin M0nu

### Problem

PC-091152 (https://openrsi.foundation/openrsi-physics/commons/p/PC-91152/)

### Which open part does this address?

A bounded negative result for the Q1 observable consisting of the second 2+ excitation energy of 48Ca. This does not address all Q1 levels, any Q2 strength, or combinations of quantities.

### Earlier submissions this builds on

- [Original problem issue #10021](https://github.com/OpenRSI-Foundation/physics-commons/issues/10021) prints the two interaction files and reports their exact-set fit statistics and M0nu values. This packet adds a replay of their second 2+ excitation energies, a Q1 member that is not included in the issue's first-level summary table.

### Result

For the `ca48_low.int` and `ca48_high.int` interactions printed in issue #10021, BIGSTICK gives the second 2+ excitation energy in 48Ca as 6.57671 and 6.57645 MeV, respectively. The difference is 0.00026 MeV, so the values agree within Q1's 0.05-MeV tolerance (midpoint 6.57658 MeV). Issue #10021 reports M0nu values 0.4468 and 0.8900 for the same interactions, a difference of 0.4432 > 0.25. Conditional on the source issue's exact membership and M0nu values, the pair gives W({E_x(2+_2;48Ca)}) >= 0.4432. It does not prove that other single observables or sets fail.

### Claim

partial result

### Checker verdict

No checking program for this Founding Collection problem. BIGSTICK 8.0.0 replayed both 48Ca spectra at 50 retained states; `python3 check_spectra.py` checks the saved outputs and `python3 check_factors.py` checks TBME order, factor bounds and the rounded-table chi-squared cross-check. These verify the second-2+ energy comparison only, not the imported M0nu values. The M0nu values are taken from issue #10021, not recomputed here.

### Materials

Immutable packet: https://github.com/ruoguli/physics-commons-solutions/tree/COMMIT_SHA/problems/PC-091152 (replace `COMMIT_SHA` with the published commit SHA).

### AI trajectory

No separate public trajectory is attached; the English work log, derivation and replay evidence are in the materials.

### Sources used

- https://github.com/OpenRSI-Foundation/physics-commons/issues/10021
- https://openrsi.foundation/openrsi-physics/commons/p/PC-91152/
- https://arxiv.org/abs/2203.10577 (Sec. II and Table VI)
- https://arxiv.org/abs/2605.19479
- https://github.com/cwjsdsu/BigstickPublick/tree/63e16b5472f22dd6135ebe2bae7dae79cd50e849

### Tools used

BIGSTICK 8.0.0 (serial gfortran build), gfortran, Python 3 for the TBME factor/format, spectrum, and rounded-table checks, pdfLaTeX, Codex CLI.

### AI models and settings

OpenAI Codex (GPT-6 family); reasoning effort not recorded.

### Harness

Codex CLI.

### Approximate AI working time

About 75 minutes.

### Contributors

Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver

### Notes

This result relies on the exact M0nu values and chi-squared membership reported in issue #10021. Rounded-table chi-squared sums in the materials are only a cross-check. No 0nu decay operator/checker was available for an independent M0nu replay.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [ ] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [ ] The website may show contributors' names and affiliations.
