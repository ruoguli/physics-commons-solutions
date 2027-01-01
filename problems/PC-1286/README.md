# PC-001286 — time-normalized entangled-clock bound

Bounded partial result for the Physics Commons problem [PC-001286](https://openrsi.foundation/openrsi-physics/commons/p/PC-001286/).

## Result

Under a serial model in which an entangled state is generated before each Ramsey interrogation, the ideal two-ion shot gain is at most 4. Therefore a net wall-clock precision-squared gain requires `tau_g < 3*T_R`. Applying the published 1.2 km ion link (`r_g = 0.011 s^-1`, `F = 0.959 +/- 0.015`) gives `tau_g = 90.9091 s`; at `T_R = 0.5 s`, even a perfect Bell state has wall gain at most `0.0218797`, so `sigma_e/sigma_u >= 6.7605`.

The fidelity-only floor `C_e >= max(0, 2F-1)` gives a central conditional rate threshold of `0.84356294 s^-1`, if the reported Bell coherence is preserved through mapping, interrogation and readout. For `F <= 1/2`, that bound supplies no positive threshold.

This is a conditional rate/dead-time result. It does not claim that a future pipelined, frequency-converted or repeater-assisted network is impossible.

## Reproduction

```bash
python3 model.py
python3 qc_independent.py
python3 source_assertions.py
pdflatex -interaction=nonstopmode PAPER_PREVIEW.tex
```

Expected QC lines include `PASS rational formula and direct-cycle replay` and `PASS all 9 packet/source consistency assertions`.

## Files

- `DERIVATION.md` — derivation and exact scope
- `model.py`, `model_output.txt` — numerical replay
- `qc_independent.py`, `qc_output.txt` — independent rational-arithmetic QC
- `source_assertions.py`, `source_assertions_output.txt` — opened-source locator checks
- `PAPER_PREVIEW.tex`, `PAPER_PREVIEW.pdf` — Paper preview
- `SOURCES.md` — source locators and novelty map
- `log.md` — English work log

The maintainer's revision request is in issue #18026. The corrected packet is prepared for that thread's `/recheck` request.
