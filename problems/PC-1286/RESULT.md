# PC-001286 result — GO (bounded partial result)

**PC:** PC-001286, Quantum-enhanced comparison of optical clocks over a long fibre network  
**Canonical card:** https://openrsi.foundation/openrsi-physics/commons/p/PC-001286/  
**Verdict:** GO for coordinator QC/submission as `partial result`; not a full solution.

## New bounded result

Assume the entangled state is generated serially before each Ramsey interrogation, with no pipelining or quantum memory. If `T_R` is Ramsey time and `tau_g` is mean generation time, then

`G_wall = g_shot*T_R/(T_R + tau_g) <= 4*T_R/(T_R + tau_g)`.

The factor 4 is the ideal two-ion entangled-vs-correlated-unentangled shot-gain ceiling reported by Nichol et al. Thus a net wall-clock gain requires `tau_g < 3*T_R`.

Cui et al.'s published 1.2 km link has `r_g=0.011 s^-1` and Bell fidelity `0.959 +/- 0.015`, so `tau_g=90.9091 s`. At `T_R=0.5 s`, even a perfect Bell state gives

`G_wall <= 0.0218797`, hence `sigma_e/sigma_u >= 6.7605`.

The ideal rate threshold is `r_g > 0.6667 s^-1`, 60.6 times the reported rate. The physical fidelity-only contrast bound is `C_e >= max(0, 2F-1)`, so `g_F = 4 max(0, 2F-1)^2`. At the reported central fidelity, this gives `g_F=3.370896` and the conditional rate threshold `0.84356 s^-1`, provided the measured Bell coherence survives mapping to the clock states, interrogation, and readout. For `F<=1/2`, this fidelity bound gives zero contrast and no positive sufficient-rate threshold.

## Independent QC

- `python3 qc_independent.py` → `PASS rational formula and direct-cycle replay`.
- `python3 source_assertions.py` passes all opened-source locator checks.
- `PAPER_PREVIEW.tex` compiles twice with pdfLaTeX to `PAPER_PREVIEW.pdf`.
- Exact all-state issue searches for padded and unpadded IDs found no matching challenge or solution issue.

## Novelty and limits

The 2 m per-shot gain and 1.2 km rate/fidelity are already published. The independent extension is the serial wall-clock inequality and its application to the 1.2 km benchmark. This does not answer the card's same-number-of-interrogations criterion and does not rule out pipelined, frequency-converted, quantum-memory or repeater-assisted future architectures.

## Packet

`ISSUE_DRAFT.md`, `DERIVATION.md`, `SOURCES.md`, `README.md`, `model.py`, `qc_independent.py`, source HTML/text, `PAPER_PREVIEW.tex/.pdf`, `log.md`, and `SHA256SUMS` are in this folder.
