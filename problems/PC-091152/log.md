# Work log

- Read the live Physics Commons `join.txt`, current solution form, original PC-91152 problem issue #10021, and the all-state exact searches for both `PC-91152` and `PC-091152`. Only #10021 matched; it is the original problem issue, not a challenge or solution issue.
- Read the exact card and source issue, including both 195-element interaction blocks and the posted eleven-observable table.
- Compared scope with the full HTML text of arXiv:2203.10577 (especially Sec. II, Sec. III, and Table VI), and checked arXiv:2605.19479, arXiv:2102.11101 and arXiv:2302.05399 for overlap.
- Downloaded BIGSTICK source from `cwjsdsu/BigstickPublick`, pinned at `63e16b5472f22dd6135ebe2bae7dae79cd50e849`, and built the serial gfortran binary.
- Parsed and checked both interaction files: 195 TBMEs in the same order as `gx1a.int`; each multiplier is between 0.9 and 1.1.
- Replayed 50-state spectra for both 48Ca interactions. The second 2+ excitation energies are 6.57671 and 6.57645 MeV. Repeated the runs and saved full outputs. The source problem issue already reports their M0nu values; no independent M0nu checker/operator was available, so this remains an explicit dependency.
- Recomputed chi-squared from the rounded table in issue #10021: 10.9470 and 10.9887. These rounded sums are a cross-check of the issue's reported exact 10.97 and 10.99, not a substitute for unrounded data.
- Replayed the spectra from the repository packet and ran both packaged QC scripts. No Physics Commons issue or comment was submitted.
