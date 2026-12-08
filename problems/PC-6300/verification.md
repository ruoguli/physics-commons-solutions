# Local review and reproduction

Date: 2026-12-07. The received archive was 18,441,452 bytes with SHA-256 `7ecc76d55fa8d414a110b01e316ed071b048f12dde5d3e67e39ba5c8978cb6d2`. Gzip integrity, member names, and all 273 listed file digests were checked. The original full inventory identifies a further 26 omitted compressed histories.

## Analytical and numerical checks

The analytical construction distinguishes the Ewald quadrature error from the intrinsic finite-cell change in the structure factor. The $+k_BT/(2N)$ term concerns the former under regularity assumptions. The subsequent $1/N$ residual fit is empirical; the conditional asymptotic argument requires a separate hypothesis on the intrinsic finite-cell correlations.

The following Python scripts ran successfully in a copy of the received archive using Python 3.10.12, NumPy 2.2.6, SciPy 1.15.3, mpmath 1.3.0 and h5py 3.16.0:

- `test_numerics.py` (Madelung normalization, Gaussian asymptotics, small-wavevector slope, interpolation and shell inventories).
- `check_zero_temperature.py`, `check_mesh_model_error.py` (8 test cases), `check_debye_mesh.py` (5 parameter cases), and `bound_ewald_table.py`.

Both C++ kernel programs were compiled locally from the supplied source and run. The normalization and regrouping check tested 160,000 pairs with maximum absolute difference $1.42\times10^{-14}$. The cached-table check tested 100,000 random pairs with maximum absolute difference $2.18\times10^{-11}$. These are numerical kernel comparisons.

Both recorded patches passed application checks against the archived upstream source. Applying the cached-table patch reproduces the supplied header byte for byte.

## Replayed extrapolation

Run configuration digests, completion records, unique seeds, source HDF5 hash references and reported counts were checked for all 26 production runs, totaling 4,800,000 measurements. The underlying HDF5 histories were absent from the compact archive.

Four statistical analyses were rerun from the archived run-level results. All structured numeric fields matched within floating-point tolerance:

| Saved result | Numeric fields compared | Maximum absolute difference |
| --- | ---: | ---: |
| residual_validation.json | 897 | $6.90\times10^{-12}$ |
| time_convergence.json | 1,146 | $1.25\times10^{-11}$ |
| size_exponent_profile.json | 958 | $4.86\times10^{-12}$ |
| direct_model_sensitivity.json | 2,060 | $4.44\times10^{-16}$ |

The four primary larger-cell comparisons yield conservative upper ratios of 0.311332, 0.476106, 0.668698, and 0.466433 for target sizes 74, 98, 70, and 54, respectively. The last residual is inconsistent with zero at the nominal 95% statistical level. The measured strong-coupling time-step sensitivity and the dependence of the intercept on the size exponent remain unresolved systematic effects.

After preparing the compact publication copy, the numerical, residual, size-exponent, time-convergence and reference-model checks were replayed successfully in a fresh copy of that directory.

## Measurement replay, 2026-12-08

The companion energy-series archive was 33,903,537 bytes with SHA-256
`b03d390886e942ea2cdb08ba8ae9eded50811d078f7bc901d2c25a7fe87047bd`.
All 60 listed files passed the size and SHA-256 checks. The archived
validation tables, original inventory and four analysis source identifiers
matched the previously received materials. The run configurations, completion
records, and original HDF5 hash references also matched for all 26 runs.
[Export manifest](results/energy_series_manifest.json)

The supplied replay script was run locally with Python 3.12.11, NumPy 2.5.5,
and SciPy 1.18.1. It decoded all 4,800,000 samples and checked the per-run
energy, mean sign, blocking errors, jackknife intervals, autocorrelation,
and half- and quarter-chain diagnostics. Of 4,472 comparisons, none disagreed
beyond the specified tolerance. The largest absolute difference was
$1.14\times10^{-13}$. The energies, mean signs, and selected standard errors
matched exactly. [Local replay output](results/energy_series_local_replay.json)

Using these statistics, `replay_holdouts.py` rebuilt 22 cell pools and
recomputed the six models for each of the four larger-cell tests. The
24 frozen predictions and comparisons agreed with the archive to a
maximum absolute numerical difference of $6.90\times10^{-12}$, including
checks of the prediction timing recorded in the two campaign records.
[Larger-cell audit output](results/energy_series_holdout_replay.json)

The energy export covers the observables used for these analyses. The full
HDF5 histories contain additional data and were not read on this machine.
The nominal intervals remain conditional on the statistical and
finite-size assumptions described in the report. Physics Commons PC-6300
uses expert review.
