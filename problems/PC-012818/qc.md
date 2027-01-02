# Independent QC — PC-012818

**Date:** 2027-01-02
**Verdict:** GO as a narrow, bounded partial result / improvement of the published model-column record. Not a solution of the observation-and-chemistry problem.

## 1. Statement and scope

- Reopened the current founding inventory: confirmed canonical ID `PC-012818`, title, full statement, `status=open`, `needs_data=true`, and `verification=expert`.
- The reported result addresses only the published-model column/cutoff comparison. It does not claim the actual Venusian O2 abundance, a new observation, or a new loss mechanism.

## 2. Independent data-integrity check

The Zenodo record 12696879 manifest gives:

- `Nominal_Bkzz_SO2.vul`: MD5 `daa2072e9226e3aecf22fd44a5799c85`.
- `A_Dkzz_SO2.vul`: MD5 `bf5e6d916b79c701fb0978f8b9665810`.
- `Nominal.txt`: MD5 `96beddefb656a6b8a14bd5634dbd6df7`.
- `Supplemental_Tables_for_Dai_et_al_2024.pdf`: MD5 `77e00a382330bfbca297b7ed0d178c37`.

The files in `sources/` match these hashes. One initial HTTP response for `A_Dkzz_SO2.vul` was truncated; it was discarded and redownloaded before any deserialization. The final complete file loads as a pickle and matches the manifest.

## 3. Independent numerical replay

`analysis.py` checks each pickle MD5 before loading and computes two methods:

1. Native finite-volume sum `sum(n_O2 * dz)`, using `zco[1:]` and `dz` exactly as documented by the authors' `reading_data.py`.
2. Trapezoidal quadrature on the archived node values and `zco[1:]` altitude coordinates.

Nominal output:

```text
sum z >= 58 km: 9.970951762831e+18 cm^-2
sum z >= 62 km: 9.553939837018e+18 cm^-2
sum z >= 70 km: 8.890116060039e+18 cm^-2
trapz z >= 58 km: 9.858680113935e+18 cm^-2
trapz z >= 62 km: 9.460234543015e+18 cm^-2
trapz z >= 70 km: 8.799670744159e+18 cm^-2
```

The paper's printed `9.97e18` agrees with the native 58 km sum (relative difference `9.5e-5`) and not with the 70 km sum. The 62 km native column is `9.55394e18 / 8e17 = 11.9424` times the historical limit. The 70 km native column is `11.1126` times the limit.

The separately downloaded high-cloud-diffusivity output gives `8.835071e18 cm^-2` above 62 km and `8.404638e18 cm^-2` above 70 km. This model-to-limit comparison remains above a factor of ten.

## 4. Independent chemical consistency check

Using the authors' `reading_data.py::reac_rate('O2')` on the nominal archive, the integrated O2 sink in the 60–70 km finite-volume cells is `5.22639478e10 cm^-2 s^-1`. The two sulfur reactions reported by Dai et al. (§4.3, p. 10) contribute:

```text
S + O2 -> SO + O:      8.00516063e9 cm^-2 s^-1
SO + O2 -> SO2 + O:    4.42220866e10 cm^-2 s^-1
```

This agrees with the paper's statement that the sulfur cycle dominates the local sink. It is a reproduction of an already published mechanism, not a novelty claim.

## 5. Literature and Commons checks

- Read the full saved PDFs/texts for Krasnopolsky (2006), Dai et al. (2024), and Calder et al. (2025), including the Dai supplement and Zenodo data/helper.
- Read the accessible Crossref abstract for Aoki et al. (2026) EPSC2026-294. It announces a Subaru/HDS observation but reports no numerical upper limit in the abstract, so no unreported value is inferred.
- `gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search '"PC-012818"' --limit 100 --json number,title,state,url` returned `[]`; the unpadded `PC-12818` search also returned `[]`.
- The cached accepted-contribution inventory contains no exact `PC-012818` or `PC-12818` solution.

## 6. QC limits

- The cutoff finding is reproducible from author-archived data and is materially useful for comparing the model to the historical limit.
- It does not establish which physical process sets the true abundance, because the model still exceeds the limit and the observational abundance has not been updated here.
- No official checker exists for this expert-reviewed Founding problem.
- Read back `solution.md`, `issue.md`, `README.md`, `analysis.py`, `check_output.txt`, and the Paper-preview source/PDF after writing; IDs, cutoffs, numbers, source locators, scope, and verdict agree.
