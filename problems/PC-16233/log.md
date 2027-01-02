# Work log — PC-016233 first-pass

Date: 2027-01-02 (UTC+8 workspace date)

1. Read the current PC-016233 card and current Physics Commons join instructions. Card is disputed, expert reviewed, and asks a broad CMB + independent matter tracer question.
2. Read the full 2026 Chen et al. article (arXiv:2606.00551v1, A&A 708 A307) from its PDF and LaTeX source archive. Located Sec. 3.4 definition of component p-values and Fisher combination, conclusion’s 3.45-sigma statement, Fig. 4 and original component plots.
3. Transcribed the three plotted DESI means/standard deviations and CMB component values. Implemented a standard-library Python replay of the published two-tailed Gaussian and chi-square-6 survival calculations. Replayed independently using SciPy as a cross-check. Both give `X^2=3.323900262676`, combined `p=0.767232189339`, and `0.295997239777 sigma` two-sided.
4. Checked Fig. 4 label rounding by enumerating all 512 endpoint combinations with each printed value varied ±0.005 km/s. The equivalent sigma remains 0.29593275–0.29606174.
5. Checked coordinate signs and component labels against the source table and displayed source plots. The y offset is 274.01 km/s and 1.0813 displayed standard deviations, consistent with the article’s “nearly 300 km/s” description; the other two displayed component offsets are small.
6. Searched the current accepted contribution snapshot by exact PC ID, and searched all-state GitHub issues by exact PC ID and article arXiv identifier. No exact target issue/solution surfaced. Found #7672, a previously partly upheld challenge to a different speed-magnitude arithmetic statement from the same paper; reviewed its body and outcome.
7. Limited the claim because the source never expressly says that the Fig. 4 summary labels were the exact inputs for its 3.45-sigma computation. No DESI catalog data or article pipeline were reprocessed. Wrote a separate conditional follow-up challenge draft asking for the omitted component inputs and p-values.

This file is a first-pass work log, not the separate QC report.
