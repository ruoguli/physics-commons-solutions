# PC-009915: TIPMIP warming/cooling endpoint ratios

This packet contains a bounded seven-model endpoint analysis of the TIPMIP overshoot experiment. It computes cooling-per-removed-CO2 divided by warming-per-emitted-CO2 at the 2 C and 4 C branches using the public Zenodo GMSAT files. Several branches end above the preindustrial baseline, so the endpoint secant is reported explicitly and is not called a baseline-crossing estimate.

## Result

The ACCESS-ESM1-5 emission rate is 12.0 GtC/yr from Jones et al. (2026), Table 4. Its corrected carbon masses and per-carbon slopes are reported in `RESULT.md`. The seven-model endpoint ratios have range 0.8424–1.1982, mean 1.0007 (SD 0.1164) at 2 C, and range 0.7672–1.1768, mean 0.9428 (SD 0.1569) at 4 C. This is a partial result; it does not establish a universal ratio or causal mechanism.

## Reproduce

```sh
python3 analyze.py > check_output.txt
python3 independent_qc.py
python3 endpoint_metrics.py
```

See `RESULT.md` for exact definitions, source locators, novelty comparison and limitations. `PAPER_PREVIEW.tex` and `PAPER_PREVIEW.pdf` are the manuscript preview.

Public review issue: pending at the time of this commit.
