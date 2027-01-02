# PC-012899 — non-highest-weight SU(2) coherent-orbit channels

This partial result adds two arbitrary-fiducial SU(2) orbit cases to the accepted highest-weight results. For every integer spin `j >= 1`, the polar seed `|j,0>` gives an unread channel with spectrum
`lambda_L = (2j+1) ( j j L; 0 0 0 )^2`: every odd multipole is killed, the rank is `(j+1)(2j+1)`, and the channel cannot be a finite-dimensional matrix exponential or a time-homogeneous GKSL sample.

A distinct full-rank case uses `j=3/2`, `|j,m>=|3/2,1/2>`. Its channel spectrum is `(1, 1/15, 1/5, 9/35)`. Twirling any putative GKSL logarithm forces the scalar principal logarithm on each rank. The total-spin-1 Choi sector then has
`20 gamma_1 = log(5^5 7^21 / 3^53) < 0`, violating conditional complete positivity. This is a partial result; arbitrary fiducials and other group families remain open.

## Reproduce

```bash
python3 -B verify_spin1.py
python3 -B verify_fullrank_seed.py
bash build_check_output.sh
pdflatex -interaction=nonstopmode -halt-on-error paper_preview.tex
sha256sum -c SHA256SUMS
```

The proof, independent QC, source/novelty audit, English work log, and selected trajectory summary are in `proof.md`, `QC.md`, `novelty_and_sources.md`, `log.md`, and `trajectory.md`. The two accepted predecessor check replays are retained under `prior_symm/` and `prior_grassmann/`.
