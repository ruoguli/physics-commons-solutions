# PC-3805 audit — published occupation-fit quantiles

Audited 2026-12-31. This packet checks one quantitative partial result based on the published Pop III halo-occupation fits. It does not claim to solve the PC card's full fixed-ensemble, cold-core threshold problem.

## Finding

The six Table 2 coefficient triples in Park and Ricotti, arXiv:2603.26353v2, were checked against both the arXiv HTML and the downloaded v2 PDF. Eq. (3) is

\[
f_{\rm occ}(M)=\min\!\left(1,(M/M_0)^\beta\exp[-(M_{\rm cut}/M)^2]\right).
\]

For each source triple, I solved the unsaturated branch at p = 0.1, 0.5, and 0.9. Its log is

\[
g(M)=\beta\log(M/M_0)-(M_{\rm cut}/M)^2,
\qquad g'(M)=\beta/M+2M_{\rm cut}^2/M^3>0,
\]

so each requested quantile is unique. The six rows and outputs below reproduce with a separate 70-digit Decimal bisection implementation. Table coefficients are transcribed at the precision printed by the paper. Numerical roots are therefore outputs from rounded fit coefficients, not statistical uncertainty intervals.

| Redshift bin | Fit | Transcribed (M0, beta, Mcut) | M10 | M50 | M90 | log10(M90/M10) |
|---|---|---|---:|---:|---:|---:|
| 25 >= z >= 16 | LW + X-ray | (2.64e8, 0.340, 6.24e5) | 9.847429410118e5 | 3.440659725493e7 | 1.936583976181e8 | 2.293713457747 |
| 25 >= z >= 16 | LW-only | (5.47e8, 0.323, 6.30e5) | 1.136146827120e6 | 6.399355388675e7 | 3.947541400746e8 | 2.540892233494 |
| 16 >= z >= 14 | LW + X-ray | (3.21e8, 0.523, 8.40e5) | 4.237328530524e6 | 8.531047777931e7 | 2.624358237581e8 | 1.791930980818 |
| 16 >= z >= 14 | LW-only | (2.73e8, 0.588, 1.31e6) | 5.912144280835e6 | 8.402072381002e7 | 2.282275769896e8 | 1.586623095431 |
| 14 >= z >= 9 | LW + X-ray | (2.62e9, 0.391, 9.00e5) | 7.527235058109e6 | 4.450493248153e8 | 2.001127157729e9 | 2.424639207654 |
| 14 >= z >= 9 | LW-only | (2.85e8, 0.733, 1.62e6) | 1.260033428533e7 | 1.107361808567e8 | 2.468569866985e8 | 1.292063356350 |

The quantity symbols M0, Mcut and Mp have mass dimension. The Table 2 column header itself does not print units. The paper's Figures 13 and 14 use the plotted M_sun h^-1 coordinate for the occupation fits, so I use that coordinate for these roots as an explicit unit-convention inference. No conversion to M_sun is made here.

The X-ray/LW-only median ratios are 0.537657235224, 1.015350426785, and 4.019005544279, respectively. Thus the median shift changes sign across the three bins. The six 10–90% widths range from 1.292063356350 to 2.540892233494 dex.

## Scope and limitations

- This is a calculation from the paper's empirical occupation-probability fits. The paper says these fits combine all ten simulated volumes in each of three broad redshift ranges.
- PC-3805 defines its concrete benchmark through a cold, dense core criterion and asks about a specified ensemble held fixed across runs. The published halo-occupation fit is a useful related threshold diagnostic, but this calculation does not show that its fitted occupation fraction is identical to the card's cold-core probability or isolate the requested feedback mechanisms in a controlled common ensemble.
- The fit coefficients are rounded in Table 2. This packet gives numerical roots for those printed values and does not estimate uncertainty from fit covariance, finite volume, or environment variation.
- It does not assert a continuum limit or resolve spatially resolved H2 self-shielding.

## Existing-issue coverage

Live GitHub search on 2026-12-31 used exact padded and canonical IDs in titles and bodies, plus all states. One exact-target result was found: open solution/partial-result issue [#6142](https://github.com/OpenRSI-Foundation/physics-commons/issues/6142).

Issue #6142 is distinct. Its target is also PC-3805, but its reported result concerns a synthetic archived one-zone model, a density-collapse probability, streaming scaling, and a paired-ensemble audit. This packet instead computes quantiles of Park and Ricotti's published occupation-fit coefficients. It should be described as an additional fit-based benchmark that builds on #6142, not as a replacement or independent full solution.

A search hit for closed issue #11248 was an incidental body mention of a legacy code stub shared with PC-3805. Its title and `### Problem` block target PC-4037, so it is not a PC-3805 submission. The numeric GitHub issue #3805 is also unrelated and targets PC-14092. No exact PC-3805 challenge issue appeared in the search.

## Verification record

- Source: Park & Ricotti, *Population III star formation in an X-ray background: V. Environmental dependence and halo occupation probability*, arXiv:2603.26353v2, Eq. (3), §4.3, Table 2. The arXiv API reports v2 updated 2026-06-09 and accepted for publication in MNRAS.
- Directly checked the six Table 2 values in both HTML and PDF. The PDF's Figure 13/14 mass axes use M_sun/h. Eq. (3) and the source's discussion specify the fitted occupation fraction and interpretation.
- Independent run: `python3 -B verify.py` with Python 3.14.4 and the standard-library Decimal module at precision 70. It checked quantile ordering and substituted every result back into Eq. (3) to error below 1e-50. Output is in `verify_output.txt`.
- Exact-source capture used for local review only: arXiv v2 HTML and PDF. No source PDF or bulk paper text is included in this packet.
- Current live issue form and recent solution examples were checked. The solution draft follows their current section order. At the time of this audit, no GitHub issue or shared repository mutation had been made; issue #15651 was filed after the audit.
The validated issue body is stored as submission_body.md; issue #15651 is under review.
