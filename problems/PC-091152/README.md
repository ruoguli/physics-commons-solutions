# PC-091152: a second-2+ counterexample

The low and high interaction files printed in Physics Commons issue #10021 have second 2+ excitation energies in 48Ca of 6.57671 and 6.57645 MeV in a replay with BIGSTICK, only 0.00026 MeV apart. The source issue reports corresponding neutrinoless matrix elements 0.4468 and 0.8900, a gap 0.4432. Thus the pair is a counterexample for this one additional Q1 observable, conditional on the source issue's matrix-element and fit claims. It does not resolve all listed observables or sets.

## Reproduce

1. Build BIGSTICK from `cwjsdsu/BigstickPublick` at commit `63e16b5472f22dd6135ebe2bae7dae79cd50e849` (`make -C make gfortran`, with gfortran and a Fortran linker available).
2. Run `python3 replay.sh /path/to/bigstick.x` from this directory. The replay uses a temporary RAM-backed work directory and copies back only the spectra.
3. Run `python3 check_spectra.py` to confirm the second J=2,T=4 levels, iteration counts, convergence indicators and Q1-tolerance comparison against the saved BIGSTICK outputs.
4. Run `python3 check_factors.py` to validate TBME order/count and the 0.9–1.1 multiplicative box against the pinned repository's `gx1a.int` (copy included with its upstream license notice).

The original interaction and M0nu claims are in [issue #10021](https://github.com/OpenRSI-Foundation/physics-commons/issues/10021). This packet independently replays only the energy result; it does not contain the original M0nu operator/checker. See `RESULT.md` for exact limits and the novelty comparison.
