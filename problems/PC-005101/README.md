# PC-5101: area-density weighted round inverse

**Partial improvement of the published record.** This packet tests the preconditioner `P_+=D Pi* M_(wq) Pi D`, replacing `w/q` in accepted issue #12047. On five same-code axisymmetric Brill–Lindquist cases it reduces mean PCG iterations and M/B operator actions versus that earlier weight. At `a=0.76,L=46`, counts decrease from 2632/2722 to 2281/2371 and mean PCG iterations from 28.244 to 24.344. Dense assembly still uses 2024/2024 action columns, so the full cost target remains open. No claim is made for generic merger horizons or uniform-in-shape convergence.

## Files and reproduction

- `proof.md`: derivation, comparison table, source locators, and scope limits.
- `verify.py`: same solver as the accepted packet with only the `w/q` to `wq` multiplier change and selected cases.
- `check_output.txt`: full saved output for all five variant cases.
- `pinned_replay_output.txt`: local baseline replay of exact accepted commit `9a99dee82c02650afaacb09defec6f4ef0933177`.
- `qc.py`, `qc_output.txt`: independent principal-symbol, action-count, and alternate-seed checks.
- `PAPER_PREVIEW.tex` and `PAPER_PREVIEW.pdf`: paper preview source and rendered PDF.
- `log.md`, `SOURCES.md`, `issue_draft.md`, `trace/TRACE.md`: English research log, opened sources, current form draft, and sanitized trajectory summary.
- `Chaudhary2026.pdf`/`.txt`: opened primary AKV paper. The adjacent Hui–Lin horizon-finding paper is referenced by DOI only and is not needed for reproducing the result.

Run the five cases with Python 3.14.4, NumPy 2.3.5, and SciPy 1.18.1:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -B verify.py > check_output.txt
python3 qc.py > qc_output.txt
```

There is no official checker for this card. The solver script asserts the target eigenpair residual and comparison against dense generalized diagonalization.
