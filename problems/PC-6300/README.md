# PC-6300: Finite-size correction for the finite-temperature 2D electron gas

This is a partial result for [PC-6300](https://openrsi.foundation/openrsi-physics/#commons/p/PC-6300), with a conditional analytical construction and prospective path-integral Monte Carlo (PIMC) comparisons. The problem uses expert review (V6).

**Result.** For a spin-unpolarized gas in a square periodic cell, an Ewald sum-integral correction constructed from a trial thermodynamic structure factor has leading term $+k_BT/(2N)$ under the regularity assumptions in the derivation. An empirical two-cell residual fit supplements the full structure-factor correction.

The archived calculations report 26 independent-seed histories totaling 4,800,000 measurements. At fixed density, temperature, and imaginary-time resolution $P$, the four prospective larger-cell comparisons give the following conservative upper ratios of the absolute prediction residual to the raw size gap:

| $(r_s,\Theta)$ | $P$ | Target $N$ | Upper ratio | Nominal 95% prediction interval includes zero |
| --- | ---: | ---: | ---: | --- |
| (10, 4) | 80 | 74 | 0.312 | Yes |
| (30, 1) | 80 | 98 | 0.477 | Yes |
| (30, 1) | 160 | 70 | 0.669 | Yes |
| (30, 4) | 80 | 54 | 0.467 | No |

The ratios support reduction of the measured size differences under the stated statistical assumptions. The residual model and absolute thermodynamic intercept remain model dependent, and finite-$P$ convergence at strong coupling is incompletely resolved. The report retains the unsuccessful comparisons.

**Materials**

- [Research report](review_report.md), [analytical derivation](derive.md), and [direct validation](direct_validation.md).
- [Validation figure](results/direct_energy_validation.pdf) (vector PDF).
- [Energy and sign data](data/pc-6300-energy-series.tar.gz) (32.3 MiB), [SHA-256](data/pc-6300-energy-series.tar.gz.sha256), and [export manifest](results/energy_series_manifest.json).
- [Reproduction instructions](reproduce.md), [verification record](verification.md), and [source attribution](LICENSE_NOTE.md).
- [Archived inventory](review_manifest.json) and [work log](log.md).

**Availability and verification.** The local review reproduced the numerical and kernel checks, the run-level statistics from all 4,800,000 exported measurements, and the four larger-cell comparisons using those statistics. The companion archive `pc-6300-energy-series.tar.gz` supplies the lossless energy and sign arrays. Its size, SHA-256, and commands are in the [reproduction guide](reproduce.md#replay-from-measurements). The full HDF5 histories, which contain additional simulation observables, are retained separately. Expert review is pending submission.

Repository contact is Ruogu Li (DEEPCURVE), [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com). Research assistance: OpenAI Codex (the original model identifier needs confirmation), ISHTAR, Python, NumPy, SciPy, h5py, Matplotlib, and mpmath.
