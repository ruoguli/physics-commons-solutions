# PC-1197: continuous-time pilot-wave entropy bound

This partial result extends the accepted return-time lower bound in Physics Commons issue [#10014](https://github.com/OpenRSI-Foundation/physics-commons/issues/10014) to every observation time. For `M=K²`, `K≥2`, it proves

```text
H̄(t) ≥ cε exp(−Cε [K + √K floor(t/(2π))^(1/4)]),  t ≥ 0,
```

uniformly in phases. It rules out exact cell equilibrium at finite times and an all-time exponential upper tail on the full grid. It does not settle positive long-time residue or typical `M`-scaling.

## Reproduction

This is an analytic result; the problem has no registered checker. `RESULT.md` gives the derivation, limitations, and claim-by-claim novelty comparison. A bounded NumPy sanity check verifies the diagonal first-harmonic cancellation used in the inherited return-map estimate:

```bash
python3 qc_self_check.py | tee qc_output.txt
```

Dependencies: Python 3 and NumPy. The recorded environment and output are in `qc_output.txt`. This numerical check is not the proof. `check_output.txt` records that no official checker exists.

## Files

- `RESULT.md` — full proof extension and literature comparison with exact locators.
- `PAPER_PREVIEW.tex`, `PAPER_PREVIEW.pdf` — review preview source and rendered PDF.
- `qc_self_check.py`, `qc_output.txt` — bounded independent cancellation sanity check and output.
- `check_output.txt` — official-checker status.
- `SOURCES.md` — source scope, exact locators, and novelty map.
- `log.md` — English work log and independent QC summary.
- `SHA256SUMS.txt` — checksums for all packet files except this manifest.

The accepted predecessor is pinned at OpenProblemHunter commit `78659d0d97689a61802633f5c5722badefeaa8a0`; no source PDFs or copied source extracts are included here.
