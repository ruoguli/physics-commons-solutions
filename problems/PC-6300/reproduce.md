# Reproduction

Run commands from this problem directory in a separate working copy, to preserve the archived results.

## Checks available from the compact materials

The original calculation used Python 3.14 and the versions in [requirements.txt](requirements.txt). These checks were also replayed with Python 3.10.12 and the numerical libraries in [requirements-replay.txt](requirements-replay.txt).

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-replay.txt
sha256sum -c SHA256SUMS
.venv/bin/python test_numerics.py
.venv/bin/python check_zero_temperature.py
.venv/bin/python check_mesh_model_error.py
.venv/bin/python check_debye_mesh.py
.venv/bin/python bound_ewald_table.py
.venv/bin/python validate_residual.py
.venv/bin/python analyze_time_convergence.py
.venv/bin/python analyze_size_exponent.py
.venv/bin/python direct_model_sensitivity.py
```

The residual and continuum analyses above start from the archived run-level estimates in `results/direct_validation.json`. The primary prediction records, their original training snapshots, and the corresponding campaign plans are retained with their original bytes. The comparison verifies their hashes and the recorded post-freeze launch chronology. Computed floating-point values may differ slightly between numerical-library versions.

The kernel checks can be built without the Monte Carlo executable:

```sh
mkdir -p build/checks
g++ -O3 -std=c++17 test_ewald_kernel.cpp -o build/checks/test_ewald_kernel
g++ -O3 -std=c++17 test_ewald_table.cpp -o build/checks/test_ewald_table
build/checks/test_ewald_kernel
build/checks/test_ewald_table
```

For additional model-assisted comparisons, run `explore_validation.py`, `explore_small_fit.py`, `explore_strong.py`, `explore_inverse.py`, and `tail_sensitivity.py`. The plotting scripts additionally require Matplotlib.

## Replay from measurements

The [energy-series archive](data/pc-6300-energy-series.tar.gz) is 33,903,537 bytes
and has a [SHA-256 checksum](data/pc-6300-energy-series.tar.gz.sha256).
It preserves the original cumulative sign, signed-energy, and accumulator
arrays for all 26 runs. The [export manifest](results/energy_series_manifest.json)
links the arrays and exact configurations to the original HDF5 history
digests. Run the following from the problem directory. Python 3.12.11
was used for the measurement replay.

```sh
replay_dir=$(mktemp -d)
(cd data && sha256sum -c pc-6300-energy-series.tar.gz.sha256)
tar -xzf data/pc-6300-energy-series.tar.gz -C "$replay_dir"
python3.12 -m venv "$replay_dir/.venv"
"$replay_dir/.venv/bin/python" -m pip install -r "$replay_dir/pc-6300-energy-series/requirements.txt"
"$replay_dir/.venv/bin/python" -I "$replay_dir/pc-6300-energy-series/replay_energy.py" \
    --output "$replay_dir/pc-6300-energy-replay.json"
```

Then run the following from the problem directory, using the analysis
environment described above. This rebuilds the pooled cell estimates and
verifies the frozen fits and comparisons across all four larger-cell tests
from the replayed run statistics.

```sh
.venv/bin/python -B replay_holdouts.py "$replay_dir/pc-6300-energy-replay.json"
```

See the [local replay output](results/energy_series_local_replay.json) and
[larger-cell audit output](results/energy_series_holdout_replay.json).

## Full simulation histories

The [original inventory](review_manifest.json) lists the separate full HDF5
histories under `production_histories`. Their original configurations, source
archives, scripts and pinned environment support byte-for-byte replay of
the original inputs. When the histories are restored at their recorded paths,
the original analysis entry points are `analyze_runs.py`, `chain_diagnostics.py`,
and `validate_direct.py`. The two historical early prediction records in this
compact directory use generic project-relative paths. The archived
direct-validation output preserves the original prediction hashes.

## Repeating simulations

The archived run configurations are in `simulations/*/simulation.cfg`. The named holdout and time-resolution plans are provided in the root directory. New simulations should use fresh output directories and independent seeds.

Obtain [ISHTAR at commit 7ded456da30e2e14896c185f7aff7a4c5c65d213](https://gitlab.com/ishtar_QMC/ishtar/-/tree/7ded456da30e2e14896c185f7aff7a4c5c65d213) in a separate source directory and apply the supplied [table-enabled patch](results/ishtar_table_cached.patch) from that source root. CMake requires GCC/C++17, Boost program_options, GSL and HDF5. For the earlier unmodified-table route use [the 2D patch](results/ishtar_2d.patch). Both patches apply to the pinned upstream source.

Use the source's `src/` directory for the CMake build and point a copy of the campaign plan's `binary` entries to that executable. The campaign driver refuses existing output folders. ISHTAR's successful exit uses code 1 with an explicit success marker. Only analyze completed histories.
