# PC-009915 audit and bounded partial result

**Verdict: GO-PARTIAL (subject to coordinator novelty review).**

## Exact problem

**PC-009915 — Warming and cooling per unit CO2 in the TIPMIP overshoot experiments.** The card asks, at the 2 C and 4 C branch points, how global-mean surface-air-temperature rise per unit CO2 emitted compares with the fall per unit CO2 removed, and how consistent this departure from equality is across models.

## Result

I independently reprocessed the public GMSAT files attached to the TIPMIP protocol paper (Zenodo record 17055322). For each model and branch:

- use the protocol's centered 31-year GMSAT mean;
- let `t0` be the first ramp-up model year in the public file and `tb` the first year of the corresponding zero-emission branch;
- let `tr` be the first year of the negative-emission branch (the prescribed 50-year zero-emission delay);
- let `te` be the last negative-branch year for which a centered 31-year mean is available;
- compute `S+ = GWL/[X (tb-t0)]` and `S- = [T31(tr)-T31(te)]/[X (te-tr)]`, where `X` is the model's absolute emission rate in GtC yr^-1.

Thus `S-/S+` is an endpoint secant ratio over the public negative branch. The endpoint need not reach the preindustrial baseline, which is necessary for reproducibility because several public files stop before that crossing.

| Model | 2 C ratio | 4 C ratio |
|---|---:|---:|
| GFDL-ESM2M | 0.9223 | 0.9503 |
| UKESM1-2 | 0.9487 | 0.7672 |
| EC-Earth3-ESM-1 | 1.1982 | 1.1768 |
| CESM2 | 0.8424 | 0.7704 |
| MIROC-ES2L | 1.0834 | 1.1095 |
| NorESM2 | 1.0326 | 0.9505 |
| ACCESS-ESM1-5 | 0.9770 | 0.8752 |
| **Range** | **0.8424–1.1982** | **0.7672–1.1768** |
| **Mean (SD)** | **1.0007 (0.1164)** | **0.9428 (0.1569)** |

The seven-model endpoint calculation therefore shows an approximately symmetric ensemble mean at 2 C and a lower mean cooling/warming ratio at 4 C, with substantial inter-model spread. It is a bounded partial result, not a full all-model baseline-crossing analysis.

### ACCESS-ESM1-5 emission-rate correction

The ACCESS-ESM1-5 emission rate is **12.0 GtC yr$^{-1}$**, following Jones et al. (2026), Table 4. The earlier value 15.39 GtC yr$^{-1}$ was erroneous for ACCESS and has been replaced in `analyze.py`, `endpoint_metrics.py`, and `independent_qc.py`. The reported endpoint ratios above are unchanged because the common emission-rate factor cancels algebraically in $S_-/S_+$. The absolute carbon masses and per-carbon slopes do change. With 12.0 GtC yr$^{-1}$, ACCESS 2 C uses 1,116 GtC emitted and 1,188 GtC removed, with $S_+=0.00179211$ and $S_-=0.00181384$ K/GtC. At 4 C it uses 2,172 GtC emitted and 2,676 GtC removed, with $S_+=0.00184162$ and $S_-=0.00163099$ K/GtC. The 2 C and 4 C ratios remain 1.0121 and 0.8856. The source is Jones et al., Table 4 (ACCESS-ESM1-5 emission rate), DOI `10.5194/gmd-19-6941-2026`.


## Literature and novelty map

| Claim | Classification | Evidence / locator |
|---|---|---|
| TIPMIP protocol branches at the first 31-year-mean 2 C and 4 C crossings, waits 50 years at zero emissions, then applies the negative of the ramp-up rate | Already published | Jones et al. (2026), GMD 19, 6941, DOI `10.5194/gmd-19-6941-2026`, Section 3 and Table 1. |
| A GFDL single-model path is approximately symmetric | Already published | Jones et al., Section 5, Figure 2 discussion. |
| The multi-model departure from equal warming/cooling rates remains to be established | Already published as the open gap | Jones et al., Section 3.1 and Section 5: the protocol paper says this is an emergent property and that the degree to which it holds for the ensemble will be assessed in forthcoming studies. |
| Exact seven-model endpoint ratios and the range/mean/SD above | **Independent extension** | Recomputed from the paper's small public GMSAT files in Zenodo record `17055322`; these ratios are not tabulated in Jones et al. |
| Carbon-cycle asymmetry can cause non-equal TCRE/TCRR | Already published, but different experiment | Chimuka & Zickfeld (2026), Biogeosciences 23, 6211–6228, DOI `10.5194/bg-23-6211-2026`, Sections 2–3; one UVic model with symmetric concentration-driven experiments, not the TIPMIP multi-model endpoint analysis. |
| Emissions-driven reversibility diagnostics and ZEC context | Already published, different protocol | Sanderson et al. (2025), flat10MIP, GMD 18, 5699, DOI `10.5194/gmd-18-5699-2025`, Sections 2–3. |

No exact `PC-009915` issue or accepted contribution was found in all GitHub issue states, and the local accepted-contribution index has no exact PC entry.

## Independent QC

A separate script, `independent_qc.py`, re-parses the MIROC and ACCESS source rows without importing `analyze.py` and reproduces the branch-start temperatures, endpoints, slopes and ratios. Output:

```text
MIROC-ES2L GWL2 ... ratio=1.116428399  [baseline-crossing replay]
MIROC-ES2L GWL4 ... ratio=1.117327128  [baseline-crossing replay]
ACCESS-ESM1-5 GWL2 ... ratio=1.012121212 [baseline-crossing replay]
ACCESS-ESM1-5 GWL4 ... ratio=0.885624910 [baseline-crossing replay]
```

The endpoint replay in `endpoint_metrics.py` independently yields the seven-model table above. Baseline-crossing and endpoint definitions are deliberately distinguished: the former is available for MIROC and ACCESS (and GFDL), while the latter is needed to include the other public branches that stop above baseline.

ACCESS source temperatures are rounded to 0.1 K. Perturbing its baseline by +/-0.1 K changes the 2 C ratio to 0.988–1.032 and the 4 C ratio to 0.876–0.919, so the qualitative ACCESS result is not robust to the source's rounding at 4 C. The seven-model endpoint ratios do not require a baseline value.

No official checker exists; the card uses expert review. No public issue or repository was mutated.

## Reproduction

```sh
python3 analyze.py > check_output.txt
python3 independent_qc.py
python3 endpoint_metrics.py
```

The scripts use Python 3 standard-library modules only. `metrics.json` contains baseline-crossing calculations where available; `endpoint_metrics.json` contains the seven-model endpoint table. The public source files are under `data/` and are all small ASCII/CSV files from Zenodo record 17055322.

## Sources

1. Problem card: `https://openrsi.foundation/openrsi-physics/commons/p/PC-009915/`.
2. Jones et al. (2026), `https://doi.org/10.5194/gmd-19-6941-2026`.
3. TIPMIP Figure 2–4 data, `https://doi.org/10.5281/zenodo.17055322`.
4. Sanderson et al. (2025), `https://doi.org/10.5194/gmd-18-5699-2025`.
5. Chimuka & Zickfeld (2026), `https://doi.org/10.5194/bg-23-6211-2026`.

## Packet status

- `analyze.py`: baseline-crossing and source parsing replay.
- `endpoint_metrics.py`: independent seven-model endpoint analysis.
- `independent_qc.py`: separate row-level replay for MIROC and ACCESS.
- `metrics.json`, `endpoint_metrics.json`, `check_output.txt`: numerical output.
- `PAPER_PREVIEW.tex`, `PAPER_PREVIEW.pdf`: short manuscript preview.
- `README.md`, `log.md`: reproduction and research log.
- No official checker and no public mutation.

Contributor line for a future solution issue: `Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver`.
