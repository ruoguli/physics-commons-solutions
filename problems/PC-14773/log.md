# PC-014773 audit log (English)

Date: 2027-01-01 (Asia/Singapore)

1. Read the live Physics Commons workflow at `https://openrsi.foundation/openrsi-physics/join.txt` and the local physics-commons skill.
2. Retrieved `https://openrsi.foundation/openrsi-physics/data/commons_founding.json`; confirmed exact record `PC-014773`, title, statement, three ALICE selections, sources, `partially_resolved`, expert verification, and no checker.
3. Retrieved `commons_contributions.json`; no accepted solution, review, or activity entry contained `014773`.
4. Ran all-state GitHub searches for exact ID, number, title fragments, `piK`/femtoscopy/ALICE/dispersive phrases. No exact solution/challenge for `PC-014773` was found.
5. Opened arXiv HTML for `2503.19746` (the dispersive paper), `2310.07509` (ALICE identical pion/charged-kaon source radii), `2312.12830` (ALICE pi-K data), `2311.14527` (ALICE common source/resonance effects), and `2609.35133` (restated open context). No PDF downloads were used.
6. Verified source locators: dispersive Eq. (2)–(4), Table 1, Sec. 3 and conclusion; ALICE source Eq. (5), Fig. 10 and Table 5; ALICE pi-K selections and Table 2 in `2312.12830`. Re-read the full HTML of `2310.07509`: Table 5 explicitly uses Gaussian-converted pion radii and labels the low multiplicity bin `3(1)–18` (pions/charged kaons), and its measured kaons are K± rather than K_S^0. This is a material proxy limitation. The transverse mass is evaluated with the PDG 2025 K_S^0 mass (497.611 MeV) while the radius coefficients remain the measured K± line.
7. Derived the independent Gaussian source identity `R_piK^2=(R_pipi^2+R_KK^2)/2` from Cartesian variances.
8. Implemented exact numerical reproduction in `check.py`; ran it with Python 3 standard library. Output is in `check_output.txt` and reports `PASS` for the identity and all three cases.
9. Performed self-QC: re-derived the identity, checked units and limiting cases, evaluated source-bin mismatch, and checked the conclusion with uncorrected Table 4 coefficients. The central-value comparison persists. Downgraded scope to a conditional Gaussian-null partial result because event partitions differ, Table 5 uses K± rather than K_S^0, and realistic resonance/core–halo sources are non-Gaussian.
10. Opened the PDG 2025 K0 mass listing and set the target transverse mass to 497.611 MeV.
11. Added a direct neutral-kaon cross-check from arXiv:2111.06611 Table 3: 13 TeV minimum-bias K_S^0K_S^0 Gaussian source radius 1.039±0.089 fm at k_T=0.5–0.7 GeV/c. Combining it with selection-I pion source line gives 1.066 fm (ratio 2.96 to the 0.36 fm fit); event partition remains mismatched.
12. Created only compact local materials; no GitHub issue/repository mutation.
