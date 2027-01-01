# PC-009915 work log (English)

- Read the current `join.txt` and physics-commons skill on 2027-01-01.
- Fetched the canonical card and found no exact all-state issue or accepted contribution for PC-009915.
- Read the full HTML of Jones et al., *The TIPMIP Earth system model experiment protocol: phase 1*, GMD 19, 6941 (2026), DOI https://doi.org/10.5194/gmd-19-6941-2026. Relevant locators: Section 3/Table 1 (31-year branch rule and 50-year zero-emission delay), Section 3.1 (linearity/ZEC caveats), Section 5 / Figures 2–4 (GFDL example and multi-model context), code/data availability (Zenodo 17055322).
- Read Sanderson et al., *flat10MIP*, GMD 18, 5699 (2025), DOI https://doi.org/10.5194/gmd-18-5699-2025, including its climate reversibility experiment discussion.
- Read Chimuka & Zickfeld, *Asymmetry in carbon cycle feedbacks and transient climate response under positive and negative CO2 emissions*, Biogeosciences 23, 6211 (2026), DOI https://doi.org/10.5194/bg-23-6211-2026. This is a single UVic model and not a TIPMIP multi-model result.
- Downloaded only the 584 KB GMSAT data files from Zenodo record 17055322 (no PDF or large clone). Source record title: “The TIPMIP Earth system model experiment protocol: phase 1 - datasets for Figures 2, 3 and 4”.
- `analyze.py`: applies the protocol's 31-year centered GMSAT means, identifies each zero-emission branch and the 50-year-delayed negative-emission branch, then computes secant slopes in K/GtC and cooling/warming ratios.
- `independent_qc.py`: independently re-parses MIROC and ACCESS source rows and reproduces all four ratios:
  - MIROC-ES2L: 2 C 1.116428399; 4 C 1.117327128.
  - ACCESS-ESM1-5: 2 C 1.012121212; 4 C 0.885624910.
- GFDL values from the same replay are 0.921946 (2 C) and 0.901384 (4 C); the paper already uses GFDL as its illustrative model and describes it as near-symmetric.
- Baseline sensitivity: MIROC ratios remain about 1.109–1.120 under +/-0.1 K baseline shifts. ACCESS ratios range 0.988–1.032 at 2 C and 0.876–0.919 at 4 C under +/-0.1 K shifts, because its public source is rounded to 0.1 K.
- No official checker exists (card verification is expert review). No public issue/repository mutation was made.
- Extended the analysis to all seven source models with a public negative-emission branch, using the last centered 31-year value as a documented endpoint when the preindustrial crossing was not present. Endpoint ratio range/mean: 2 C 0.8424–1.1982 / 1.0007; 4 C 0.7672–1.1768 / 0.9428.
- `endpoint_metrics.py` was independently replayed after final edits; `endpoint_output.txt` and `independent_qc_output.txt` are saved.
- Final packet is GO-PARTIAL for coordinator novelty review; no public issue or repository mutation.


2027-01-02 correction: verified Jones et al. (2026) Table 4 lists ACCESS-ESM1-5 at 12.0 GtC yr^-1, not 15.39. Updated all three scripts and regenerated outputs. Endpoint ratios remain invariant because the rate factor cancels, while ACCESS carbon masses and per-carbon slopes are corrected and summarized in RESULT.md.

2027-01-02 administrator recheck: replaced the cross-model variable-length endpoint comparison with a uniform first-66-year cooling interval for all seven public branches, as requested in the review. The 66-year interval is the shortest complete negative-emission interval in this dataset. `common_interval_metrics.py` computes the updated table and `independent_common_interval_qc.py` independently replays all 14 ratios and both smoothed endpoint temperatures within 5e-13. The updated 2 C mean (sample SD) is 1.0679 (0.0804), range 0.9487–1.1842. The updated 4 C mean (sample SD) is 0.9463 (0.2500), range 0.7096–1.3723. Both sets span unity, and the 4 C spread is wide, so the conclusion is restricted to descriptive finite-window values. The prior variable-length endpoint analysis remains available for audit but is no longer the cross-model result. Rebuilt the paper preview and will update the issue to pin this revision.
