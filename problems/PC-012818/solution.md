# PC-012818: An archived 2024 Venus model puts the published oxygen limit at the 58 km cutoff, not 70 km

**Claim type:** partial result / model-column audit.
**Scope:** a source-reproducibility correction for one published model column only. This does not determine Venus's actual ground-state O2 abundance or its vertical profile.

## Original problem statement

**Ground-state molecular oxygen above Venus’s cloud tops.**

> Ultraviolet photolysis of CO2 (and SO2) in Venus's middle atmosphere releases oxygen atoms, most of which should first recombine into O2, so photochemical models predict a substantial column of ground-state O2 above the clouds. Ground-state O2 has never been detected remotely there. The most restrictive search (1982), a high-resolution search for a Doppler-shifted line of the 762 nm O2 band in reflected sunlight, gave O2/CO2 below 3×10⁻⁷ for uniform mixing. Krasnopolsky (2006) re-expressed it as an O2 column of at most about 8×10¹⁷ cm⁻² above the ~62 km level where that band forms inside the clouds. The other visible searches (1974 and 1995) were less restrictive (about 3 ppm). Standard photochemical models predicted columns roughly 2.5–19 times larger than this limit. Descent-probe reports of tens of ppm of O2 inside the clouds are widely considered questionable and do not constrain the above-cloud gas. What is the actual ground-state O2 abundance (column and vertical profile) above the cloud-top line-formation level, and which loss and transport processes keep it below the photochemical predictions? Candidates include chlorine-catalysed CO oxidation, sulfur-oxide (SO) chemistry near 70 km, heterogeneous chemistry on aerosols and faster vertical mixing. A solution requires a detection or a substantially tighter limit, together with a chemistry-transport model that reproduces it and the other oxygen observables (O2 airglow, O3, atomic O, CO).

## Result

Dai, Shao & Sheng (2024) state that their nominal VULCAN profile has an O2 column of `9.97×10^18 cm^-2 above 70 km` (A&A 689 A55, §3.3, printed p. 6). The paper also states that the 1982-derived `8×10^17 cm^-2` limit is a column above **62 km** (§4.3, printed p. 10, citing Krasnopolsky 2006). I downloaded the version-of-record Zenodo output, verified its manifest MD5, and integrated the archived nominal O2 number-density profile using its own altitude grid and layer widths (`sources/reading_data.py` documents `altitude = zco[1:]`).

The archived finite-volume sum is:

- `9.970951762831×10^18 cm^-2` for `z ≥ 58 km`;
- `9.553939837018×10^18 cm^-2` for `z ≥ 62 km`;
- `8.890116060039×10^18 cm^-2` for `z ≥ 70 km`.

A second, independent point-sample trapezoidal integration gives `9.858680113935×10^18`, `9.460234543015×10^18`, and `8.799670744159×10^18 cm^-2`, respectively. Thus the paper's printed `9.97×10^18` agrees with the archive's native cell sum at 58 km (relative mismatch `9.5×10^-5`), while it is 12.2% above the native cell sum at the stated 70 km cutoff. At the 62 km observational line-formation level, the archived nominal column is `9.55×10^18 cm^-2`, about 11.94 times the historical upper limit. The high-cloud-diffusivity Model A output gives `8.84×10^18 cm^-2` above 62 km (11.04 times the limit). The archived reaction arrays also give `5.22639478×10^10 cm^-2 s^-1` total chemical O2 sink in the 60–70 km layers; `SO+O2` and `S+O2` contribute `4.42220866×10^10` and `8.00516063×10^9 cm^-2 s^-1`, respectively, consistent with the published sulfur-cycle account.

This correction changes the quantitative model-versus-limit comparison and identifies a likely altitude-cutoff inconsistency in the published sentence or figure integration. It does not make the model agree with observation: both correctly cut columns still exceed the historical ceiling by about an order of magnitude. It also does not establish the true observed abundance.

## Independent chemical check (published mechanism, not a novelty claim)

The same archived nominal profile reproduces the published helper's chemical O2 sink over the 60–70 km finite-volume cells. The helper `sources/reading_data.py::reac_rate('O2')` returns `5.22639478×10^10 cm^-2 s^-1`, with `SO + O2 -> SO2 + O` contributing `4.42220866×10^10` and `S + O2 -> SO + O` contributing `8.00516063×10^9`. These are precisely the sulfur sink routes identified by Dai et al. (2024), §4.3, p. 10. This is a reproduction of a published mechanism, not an independent discovery.

The column correction is important for cutoff accounting but does not create a quantitative loss/transport solution for the atmosphere. Dai et al. themselves state that many sulfur rate coefficients are empirical and unverified (§5, p. 11). The unknown actual profile, observational update, and jointly constrained chemistry remain open.

## Derivation and assumptions

For each archived model level `i`, `n_i` is the number density of ground-state O2 in `cm^-3`, and `Δz_i` is the archived layer width in `cm`. The layer-sum column above a cutoff `z_c` is

\[
N_{O_2}(z\ge z_c)=\sum_{z_i\ge z_c} n_i\,\Delta z_i.
\]

For the reported cutoffs, the included finite-volume layers are 2 km wide (`Δz=2×10^5 cm`). The model's native cell sum is the primary integration. As a separate quadrature check on the tabulated node values, we also calculate

\[
N_{\rm trap}(z\ge z_c)=\operatorname{trapz}(n_i,z_i),
\]

which differs by less than 1.2% for these coarse 2 km grids. No interpolation or physical assumptions about unobserved levels are used. The result depends only on the archived nominal state and the specified lower altitude cutoff.

The 2006 observational bound is not a pointwise mixing-ratio limit at every altitude: it is a radiative-transfer-weighted column whose line-formation region is near 62 km. We therefore compare the model column starting at 62 km with that bound, while separately reporting the paper's 70 km cutoff.

## Novelty and source map

| Claim | Classification | Exact source locator and comparison |
|---|---|---|
| O2 production versus a historical non-detection; `8×10^17 cm^-2` upper limit above a line-formation altitude near 62 km | Already published | Krasnopolsky (2006), §2, pp. 2–3. Trauger & Lunine (1983) original limit is described there. |
| Sulfur-cycle loss of O2 by `S+O2` and `SO+O2` near 70 km | Already published | Dai et al. (2024), §4.3, p. 10; their nominal model reports `1.96×10^11 cm^-2 s^-1` loss over 60–70 km. |
| SO2 cloud dissolution/release increases SO near 70 km and regulates oxygen | Already published | Dai et al. (2024), §§2.2, 4.2–4.3, pp. 2, 9–10; Supplementary Table S.1 and Zenodo output. |
| Archived native cell sum at 58, 62 and 70 km; identification that the printed `9.97×10^18` equals the 58 km native sum, not the 70 km sum | Independent reproducibility audit / exact numerical comparison | Reproduced here from Zenodo record 12696879; `analysis.py` and `check_output.txt`. We found no prior exact-cutoff calculation in the searched public PC issues/contribution snapshot. This is a narrow source audit, not a new atmospheric mechanism. |
| A model/loss parameter set that yields the true observed O2 profile while fitting O3, atomic O, CO and airglow | Unresolved | No atmospheric retrieval or newly validated network is supplied by the present computation. Calder et al. (2025), §5, pp. 8–10, still calls for an unknown O3 pathway and direct O2 observations. |

The source check covered the full version-of-record papers and available supplements/data for Dai et al. (2024), Calder et al. (2025), and Krasnopolsky (2006); the Physics Commons exact-ID issue search and cached accepted-contribution inventory were also checked on 2027-01-02. The 2026 Subaru/HDS conference abstract announces a new observation and says its constraint will be reported, but its accessible abstract gives no numerical result; consequently it cannot update the abundance here.

## Reproduction

Requirements: Python 3.10+ and NumPy. The local run used Python 3.14.4 and the available NumPy installation.

```bash
python3 analysis.py
```

The script checks each archived pickle's MD5 against the Zenodo file manifest before deserializing, computes the native finite-volume column and an independent trapezoidal check, and prints all full-precision results. Complete output is saved in `check_output.txt`. The original archive's own helper `sources/reading_data.py` independently confirms the relevant grid convention and is used in the saved chemical sink check. There is no official Physics Commons checker for this expert-reviewed Founding problem.
