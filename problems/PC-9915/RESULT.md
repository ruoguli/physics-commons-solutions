# PC-009915 common-window partial result

**Verdict: GO-PARTIAL, limited to a common 66-year diagnostic.**

## Question

PC-009915 asks how global-mean surface-air-temperature change per unit emitted carbon compares with the cooling change per unit removed carbon in the TIPMIP overshoot experiments, at the 2°C and 4°C branch points, and how consistent the comparison is across models.

## Revised result using one cooling interval for every model

The earlier packet compared the final available negative-emission endpoints. Those endpoints span different durations, so their ratios are retained only as an audit trail in `endpoint_metrics.py` and `endpoint_metrics.json`. They are not used for the cross-model conclusion here.

I reprocessed the public annual GMSAT data for all seven models with a public negative-emission branch. Every cooling slope now uses the first 66 elapsed years after the negative-emission branch begins. This is the shortest complete interval among the seven published branches. For each branch I apply the protocol's centered 31-year mean and set `t_e = t_r + 66`, where `t_r` is the first negative-emission year. The warming slope uses the duration from the first ramp-up year `t_0` to the corresponding zero-emission branch year `t_b`:

`S+ = GWL / [X (t_b - t_0)]`

`S- = [T31(t_r) - T31(t_r + 66)] / (66 X)`

Here `X` is the magnitude of the model's prescribed emission rate in GtC yr^-1. The reported ratio is `S-/S+`. The common interval is a finite-window diagnostic. It does not estimate a complete return to the preindustrial baseline.

| Model | 2°C ratio | 4°C ratio |
|---|---:|---:|
| GFDL-ESM2M | 1.0028 | 0.7146 |
| UKESM1-2 | 0.9487 | 0.7096 |
| EC-Earth3-ESM-1 | 1.1842 | 1.0710 |
| CESM2 | 1.0482 | 1.0528 |
| MIROC-ES2L | 1.1264 | 0.9921 |
| NorESM2 | 1.0466 | 1.3723 |
| ACCESS-ESM1-5 | 1.1182 | 0.7121 |
| **Range** | **0.9487–1.1842** | **0.7096–1.3723** |
| **Mean (sample SD)** | **1.0679 (0.0804)** | **0.9463 (0.2500)** |

The 2°C mean is 1.0679 across these seven models, with values on both sides of unity. The 4°C mean is 0.9463, and its wider spread includes values substantially above and below unity. These descriptive summaries do not establish a consistent model-independent asymmetry, statistical significance, or a causal mechanism. The result is limited to the first common 66-year cooling window and the seven available model branches.

## Literature and novelty map

| Claim | Classification | Evidence / locator |
|---|---|---|
| TIPMIP branches at the first centered-31-year-mean 2°C and 4°C crossings, has a 50-year zero-emission delay, then applies negative emissions | Published protocol | Jones et al. (2026), GMD 19, 6941, DOI `10.5194/gmd-19-6941-2026`, Section 3 and Table 1. |
| A GFDL single-model path is approximately symmetric | Published example | Jones et al. (2026), Section 5 and Figure 2 discussion. |
| Exact seven-model ratios over a uniform first 66-year cooling window | Independent extension | Recomputed from the public GMSAT files in Zenodo record `17055322`; not tabulated in the protocol paper. |
| Carbon-cycle asymmetry can cause non-equal TCRE/TCRR | Published, different experiment | Chimuka & Zickfeld (2026), Biogeosciences 23, 6211–6228, DOI `10.5194/bg-23-6211-2026`, Sections 2–3. This is a one-model concentration-driven study, not this TIPMIP multi-model window calculation. |
| Emissions-driven reversibility diagnostics and ZEC context | Published, different protocol | Sanderson et al. (2025), flat10MIP, GMD 18, 5699, DOI `10.5194/gmd-18-5699-2025`, Sections 2–3. |

No exact `PC-009915` issue or accepted contribution was found in the searched GitHub issue states or the local accepted-contribution index.

## Independent replay

`common_interval_metrics.py` parses the seven source datasets and calculates all 14 ratios. `independent_common_interval_qc.py` uses a separately written parser and direct 31-year averaging, then checks both smoothed endpoints and all ratios against the primary results within `5e-13`. Its saved output reports a pass for all 14 branch ratios.

The packet also retains the earlier baseline-crossing calculations where the available data support them. Those calculations have different endpoints and do not define the common-window table above. The older variable-length endpoint table is retained for traceability only and is superseded for this comparison.

## Reproduction

```sh
python3 common_interval_metrics.py > common_interval_66y_output.txt
python3 independent_common_interval_qc.py > independent_common_interval_qc_output.txt
python3 analyze.py > check_output.txt
python3 independent_qc.py > independent_qc_output.txt
python3 endpoint_metrics.py > endpoint_output.txt
```

The scripts use Python 3 standard-library modules only. Source files are small ASCII/CSV GMSAT files from Zenodo record `17055322`.

## Sources

1. Problem card: `https://openrsi.foundation/openrsi-physics/commons/p/PC-009915/`.
2. Jones et al. (2026), `https://doi.org/10.5194/gmd-19-6941-2026`.
3. TIPMIP Figure 2–4 data, `https://doi.org/10.5281/zenodo.17055322`.
4. Sanderson et al. (2025), `https://doi.org/10.5194/gmd-18-5699-2025`.
5. Chimuka & Zickfeld (2026), `https://doi.org/10.5194/bg-23-6211-2026`.

## Packet status

- `common_interval_metrics.py` and `common_interval_66y_metrics.json` contain the primary uniform-window calculation.
- `independent_common_interval_qc.py` independently replays all 14 ratios and endpoint temperatures.
- `endpoint_metrics.py` and its output preserve the earlier variable-length endpoint calculation for audit only.
- `analyze.py`, `independent_qc.py`, and their outputs preserve baseline-crossing calculations where available.
- `PAPER_PREVIEW.tex` and `PAPER_PREVIEW.pdf` summarize the common-window result.
- No official checker exists. No public issue or repository was mutated by the calculation itself.

Contributor line for the solution issue: `Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver`.
