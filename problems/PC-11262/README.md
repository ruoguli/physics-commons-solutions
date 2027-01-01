# PC-011262: cold-dispersion asymptotic near 90 degrees

This packet derives a bounded partial result from the exact cold parallel dispersion relation in Yerger et al. Eq. (69). The cyclotron resonance satisfies `u K^3 + beta u K - beta = 0`, so `K ~ (beta/u)^(1/3)` and the resonance Jacobian is asymptotically `3u`. With the measured high-K spectrum `S(K)~K^-4`, the scalar quasi-linear rate scales as `nu_QL~u^(1/3)` and tends to zero.

The result is conditional on the scalar high-K tail and parallel cold branch. It does not calculate warm dispersion, resonance broadening, oblique factors or nonlinear saturation.

## Reproduce

```sh
python3 verify_asymptotic.py
```

See `DERIVATION.md`, `NOVELTY.md`, `QC.md`, `verify_output.txt` and `PAPER_PREVIEW.tex`/`.pdf` for the derivation, comparison and checks. `trace/TRACE.md` is an English sanitized trajectory summary.

Public review issue: pending at the time of this commit.
