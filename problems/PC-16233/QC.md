# Independent QC — PC-016233 partial result

**Date:** 2027-01-02

**Verdict:** GO for the narrowly scoped, conditional reproducibility result below; this does not solve the broader PC-016233 question.

The checked source is Chen et al., “Testing the cosmological principle with quasars,” *Astronomy & Astrophysics* 708, A307 (2026), DOI `10.1051/0004-6361/202556955`, arXiv `2606.00551v1`. Section 3.4 (PDF p. 4) defines the two-sided component p-values and Fisher combination. Section 4 (PDF p. 5) reports 3.45 sigma. Figure 4 (PDF p. 6) prints the three component means, standard deviations, and CMB values used in the replay.

An independent implementation using `scipy.stats.norm` and `scipy.stats.chi2` reproduces the component z-scores `0.165168341266, 1.081291188193, 0.277639360010`, Fisher statistic `X^2_6 = 3.323900262676`, combined p-value `0.767232189339`, and two-sided Gaussian-equivalent significance `0.295997239777 sigma`. The exact chi-square-6 survival expression agrees with SciPy to `1.1e-16`. The separate standard-library implementation is provided in `verify_fisher.py`; the independent SciPy implementation is `qc_replay.py`.

Enumeration of all 512 endpoint choices from the displayed two-decimal labels gives `0.295932754106–0.296061734198 sigma`, so the mismatch is not explained by the final displayed digit rounding. The reported 3.45 sigma corresponds to two-sided p-value `0.000560586554`.

**Scope limitation:** the article does not explicitly say that the rounded Figure 4 summaries are the exact inputs to its reported Fisher calculation, and it does not publish the three component p-values. The supported statement is therefore that the reported result is not reproducible from the article’s printed Figure 4 values and stated method. This does not establish that the underlying DESI analysis is wrong, nor does it settle the wider question about isotropy or independent tracers.

The earlier challenge [#7672](https://github.com/OpenRSI-Foundation/physics-commons/issues/7672) concerns a distinct velocity-magnitude comparison. This packet adds the component-level Fisher replay from Figure 4.
