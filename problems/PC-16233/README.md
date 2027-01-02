# PC-016233 partial result: DESI QSO Fisher-statistic replay

Chen et al. (2026) report a 3.45-sigma Fisher tension between DESI DR1 quasar dipole components and the CMB dipole. Applying the paper's Sec. 3.4 procedure to the means, standard deviations, and CMB values printed in Fig. 4 gives component p-values 0.86881148, 0.27956761, and 0.78128921; Fisher X^2_6=3.32390026; combined p=0.76723219, or 0.296 sigma (two-sided). Last-digit rounding of the displayed inputs changes this by less than 0.0001 sigma.

The paper does not explicitly identify these figure summaries as its Fisher inputs and does not report its component p-values. This is a conditional reproducibility mismatch, not a claim that the underlying DESI analysis is wrong and not a resolution of PC-016233's broader question.

## Reproduce

Run the primary standard-library replay from this directory:

    python3 verify_fisher.py

Expected output is in check_output.txt. The script uses only the Python standard library. A separate SciPy implementation is in `qc_replay.py`; run it with `python3 qc_replay.py` when SciPy is installed, and compare with `qc_replay.out`. PAPER_PREVIEW.tex and PAPER_PREVIEW.pdf give the short derivation. The primary source is Chen et al., “Testing the cosmological principle with quasars,” Astronomy & Astrophysics 708, A307 (2026), DOI 10.1051/0004-6361/202556955, arXiv:2606.00551v1. The replay uses Sec. 3.4 (PDF p. 4) and Fig. 4 (PDF p. 6); the reported 3.45-sigma claim is in Sec. 4 (PDF p. 5).

Verify the listed artifact hashes with `sha256sum -c SHA256SUMS`.

No Physics Commons issue has been filed yet.
