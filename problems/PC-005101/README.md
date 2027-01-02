# PC-5101: area-density weighted round inverse

**Improvement of the published partial record.** This packet tests
`P_+=D Pi* M_(wq) Pi D`, replacing the `w/q` multiplier in accepted issue
#12047. On five paired tests from the same axisymmetric, equal-mass,
time-symmetric Brill–Lindquist horizon family, it reduces mean inner PCG
iterations and counted `M/B` action columns. At `a=0.76,L=46`, the counts
fall from 2632/2722 to 2281/2371 (13.3% and 12.9% fewer M and B columns), and
mean PCG iterations fall from 28.244 to 24.344. Dense assembly still uses 2024/2024 columns, so the full cost target
remains open. No claim is made for generic merger horizons or uniform-in-shape
convergence.

## Reproduction

Use Python 3.14.4, NumPy 2.3.5, and SciPy 1.18.1:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -B verify.py
python3 qc.py
python3 qc_altseed.py
```

The first command reruns all five variant cases. The second independently checks
the principal-symbol endpoint arithmetic and saved count identities. The third
tests the hardest case with a distinct starting-block seed. Recorded outputs
are included. There is no official checker for this Founding Collection card;
the verifier compares the three target eigenpairs with dense
generalized diagonalization and asserts the residual tolerance.

## Packet files

- `proof.md`: derivation, comparison table, novelty boundary, and limits.
- `BASELINE_SOURCE.md`: immutable upstream verifier identity, replay command, and exact modification summary.
- `verify.py`, `check_output.txt`: variant implementation and complete output.
- `pinned_replay_output.txt`: replay of accepted issue #12047's exact upstream
  source commit, whose ten-file SHA-256 manifest was verified before this
  packet was assembled.
- `qc.py`, `qc_output.txt`: independent symbol and action-count audit.
- `qc_altseed.py`, `alternate_seed_output.txt`: different-seed replay.
- `QC.md`: separate self-QC and explicit limits.
- `SOURCES.md`: opened sources, exact locators, and bounded novelty search.
- `duplicate_scan.txt`: exact all-state padded and unpadded issue searches.
- `PAPER_PREVIEW.tex`, `PAPER_PREVIEW.pdf`: Paper Preview source and rendering.
- `log.md`, `trace/TRACE.md`: English work log and sanitized evidence summary.
- `ORIGINAL_STATEMENT.md`: the exact problem statement used for this work.
- `issue_title.txt`: exact proposed title for the solution issue.

No copied papers or copied prior solution tree are included. The exact prior verifier
identity and source locators are recorded in [`SOURCES.md`](SOURCES.md).
