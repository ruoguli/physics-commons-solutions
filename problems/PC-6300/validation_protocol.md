# PC-6300 validation protocol

Recorded during the second resumption, before inspecting the replacement
N54/P80, N54/N70 strong-coupling, and N34/P160 histories. This is an analysis
protocol for the remaining work, not a retrospective preregistration of the
whole project. Earlier observed results and failures remain part of the report.

## Scientific scope

Construct the Ewald-consistent correction for spin-unpolarized 2DEG at fixed
positive temperature, implement it with the exact long-wavelength slope, and
validate extrapolation to independently simulated larger cells at more than
one coupling and degeneracy. The direct regimes are (rs,Theta)=(10,4) and
(30,1). Evidence from published curves at other states is supporting and
model-assisted. No universal claim for every liquid state or every N follows
from two regimes. In particular the failed rs50/Theta1 small-cell interpolation
must remain visible.

## Required direct comparisons

1. At (10,4), compare N14/N34 P40 training with the frozen independent N54P40
   result. Check N14 and N54 under P doubling. Pool only independent replicas
   at identical N and P. Preserve the original frozen fit and its weights.
2. At (30,1), test the original N14P80 prediction against independent N34,
   N54 and N70 P80 runs. The N34 result has already been observed and is
   disclosed in the follow-up prediction record. Test the newly frozen N34
   anchor against the still-unobserved replacement N54/N70 chains. Neither
   prediction replaces the other.
3. Double P at N14 and N34 in the strong regime. Compare the *difference of
   cell-size gaps* under doubling, including all four independent errors.
   A same-sign common time bias can cancel in a cell gap, so also report
   individual P differences. The two-point difference cannot prove an
   asymptotic 1/P^2 law or bound the remaining P-to-infinity error.
4. Include the independent N14P80 replica. If between-seed disagreement
   exceeds its statistical uncertainty, diagnose it and collect further
   independent data before treating that anchor as reliable.

## Quantitative interpretation

Every correction is a deterministic functional of the stated reference curve;
raw and corrected differences therefore have exactly the same random component.
Report their common uncertainty and maximize |d+c|/|d| over a statistical
interval for raw gap d, with fixed correction difference c. If that interval
contains zero, suppression is unresolved. A maximum below one supports
reduction of that measured size difference. Report its value; do not silently
replace the criterion by overlap of error bars.

For prospective prediction checks, retain the frozen central prediction and
its original error estimate. Also give an interval using the larger of that
error and the current blocked/jackknife training error, with the original
training weights held fixed. Report both the nominal residual and a t interval
using estimated degrees of freedom. An interval that happens to include zero
is not evidence of arbitrary accuracy: its full width is the empirical
resolution. All-cell fits are exploratory and have a separate role.

Quote finite-P uncertainty relative both to the correction at that N and to
the correction removed between the smallest and largest cells. Report any
unresolved check. If the finite-P comparison is too wide to support a claimed
precision, increase statistics or P; do not claim a stricter tolerance based
only on a nonsignificant difference.

## Mixing, identity, and numerical integrity

- Admit a production history only after a successful driver exit, matching
  success log marker, exact intended measurement count, and no live writer.
- Require the canonical, unpolarized, fixed-density/temperature configuration;
  track the binary, input, full history, and reference-curve digests.
- Decode the upstream per-buffer cumulative storage; match decoded signed
  means against the independent accumulation datasets.
- Use correlated signed-ratio blocks and block jackknife; inspect autocorrelation,
  halves, quarters, sign behavior and independent-seed differences.
- Never read a live HDF5 file. Lossless archives retain exact original bytes,
  and analysis verifies the digest after decompression in memory.
- Keep trial-model, origin, tail, Ewald and P effects distinct from Monte Carlo
  statistical errors. Sensitivity ranges are not rigorous physical bias bounds.
- If an observation rejects a frozen prediction, preserve it. A fitted revision
  requires new, independent validation data.

## Follow-up after the HNC-only comparisons

All jobs in `campaign_resume2.json` completed. At (30,1) the N14 HNC
prediction overshoots N54 and N70. At N70 the residual from the original N14
anchor is -0.00083970, with a checked 95% interval [-0.00128041, -0.00039900]
in reduced energy. The N34 anchor also overshoots N70. The N14-to-N34 size
gap persists under doubling P. HNC-only performance at (10,4) and both
strong-coupling failures remain in the direct validation tables.

The follow-up fits the remaining size dependence,
`r_s (v_N + Delta_N) = E_inf(P) + b_P/N`, using two known
cells at each `(r_s,Theta,P)`. Each two-point fit exactly interpolates
its training data. The validation target is a larger cell outside that
pair. The planned cases and their roles are:

| State | P | Training sizes | Target size | Role |
|---|---:|---|---:|---|
| (10,4) | 80 | 14, 54 | 74 | Fresh larger-cell prediction |
| (30,1) | 80 | 14, 34 | 98 | Fresh larger-cell prediction with two new seeds |
| (30,1) | 160 | 14, 34 | 70 | New finer-P prediction and P comparison with measured N70/P80 |

These fits were chosen after reviewing earlier observations, including
N70 at P=80. `results/prospective_residual_predictions.json` froze the
predictions before the named new runs started. Baselines use the same
training cells and include HNC alone, the thermal term alone, an uncorrected
constant and a raw linear fit in 1/N. A residual proportional to N^(-3/2)
tests exponent sensitivity. The fitted coefficient varies by state and P.
The original observations used to motivate this method are development
evidence, even where they agree with the new formula.

The primary empirical check asks whether the corrected extrapolation from
the training cells predicts the substantially different larger cell more
closely than it would be predicted from the smallest raw energy. Report the
raw size gap and the corrected prediction residual. For a conservative ratio
diagnostic, use two marginal 97.5% statistical intervals and their joint
coverage by the union bound. A ratio below one supports a reduction in the
tested difference.

As a supplementary test, let d denote the raw size gap and e the prediction
residual. The inequality |e| < |d| holds when d−e and d+e have the same
strict sign. Use their linear weights on the two training energies and the
target energy to propagate the shared errors, testing the two directions
with two intersection–union tests and a Bonferroni adjustment. Both
diagnostics were specified before any of the larger-cell histories finished.

Also report residuals of the alternatives and their
extrapolated intercepts. Those differences and the measured P comparisons
set the scale for any qualified thermodynamic estimate.

## Completion and deliverables

The final review materials must include the precise supported claim, complete
derivation and normalization, direct results in both regimes, all pending P
and replica checks, preserved adverse results, prior-work attribution, source
and raw-data provenance, reproducible scripts and a local submission draft.
Until the larger-cell and time-discretization evidence is adequate, the full
research goal remains active. No public posting or credit consent is inferred.

Subsequent campaigns add three time resolutions for the two original state
pairs and a fresh third-state larger-cell test. The sign follow-up diagnoses
the comparison of the original N=34 training history with published data.
Each campaign preserves its planned inputs and the original predictions.
[Time protocol](time_convergence_protocol.md) [Third-state protocol](cross_regime_protocol.md)
[Sign diagnostic](sign_check_protocol.md)
