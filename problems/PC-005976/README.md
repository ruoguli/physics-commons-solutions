# PC-005976 — Q=49 TVZ point at exact density 24/49

A square-field Garcia–Stichtenoth tower over $\mathbb F_{49}$ with primary one-point Feng–Rao decoding gives an asymptotic DQI score of about 0.690431 at optimizer rate $R=1/4$ and exact accepted-set density $\rho=24/49$. This exceeds the same-parameter random-list Prange baseline $121/196$ by about 0.073084, hence by more than 0.05.

The pinned DQI screening catalog lists a one-point GS-tower candidate over $\mathbb F_{256}$ at rate $1/4$, radius $11/120$, and density $1/2$. This packet evaluates that listed radius at the same DQI density parameter $24/49$ as a formula-level reference. Since exact equal-size sets over $\mathbb F_{256}$ cannot have density $24/49$, the comparison is not represented as a Q=256 construction at that density. No global minimum alphabet or complete reversible gate/peak-workspace result is claimed.

- Derivation and scoped claim: [PROOF.md](PROOF.md)
- Literature and exact catalog pin: [SOURCES.md](SOURCES.md), [NOVELTY.md](NOVELTY.md)
- Independent QC: [QC.md](QC.md)
- Paper preview: [PDF](PAPER_PREVIEW.pdf), [TeX](PAPER_PREVIEW.tex)
- Scalar replay: `python3 verify.py`; output is in [check_output.txt](check_output.txt)
- English sanitized work record: [log.md](log.md)

There is no official checking program for this expert-reviewed problem. The scalar script checks displayed arithmetic only; tower and decoding statements are sourced theorems.
