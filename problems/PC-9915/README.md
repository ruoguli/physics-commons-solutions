# PC-009915: TIPMIP warming/cooling common-window ratios

This packet reports a bounded seven-model diagnostic from the public TIPMIP overshoot GMSAT data. To address the review request about unequal endpoint durations, every model now uses the same first 66 elapsed years after its negative-emission branch begins, with the protocol's centered 31-year GMSAT mean.

## Result

The cooling-to-warming slope ratio ranges from 0.9487 to 1.1842 at 2°C, with mean 1.0679 and sample SD 0.0804. At 4°C it ranges from 0.7096 to 1.3723, with mean 0.9463 and sample SD 0.2500. Values at both branch points span unity, and the 4°C model spread is wide. These finite-window summaries do not establish a model-independent asymmetry or causal mechanism.

The earlier calculation used the last available negative-branch year for each model, yielding unequal windows. Its script and outputs remain in the packet for audit only and are superseded for cross-model comparison.

## Reproduce

```sh
python3 common_interval_metrics.py > common_interval_66y_output.txt
python3 independent_common_interval_qc.py > independent_common_interval_qc_output.txt
```

See `RESULT.md` for definitions, literature context, limitations and the other audit commands. `PAPER_PREVIEW.tex` and `PAPER_PREVIEW.pdf` are the updated manuscript preview.
