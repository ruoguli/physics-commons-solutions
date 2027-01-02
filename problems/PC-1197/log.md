# Work log — PC-1197

Date: 2027-01-02 (Asia/Singapore).

- Reopened the exact PC-1197 statement and accepted issue #10014 at the pinned OpenProblemHunter commit `78659d0d97689a61802633f5c5722badefeaa8a0`.
- The extension decomposes `t=2πj+τ`; one partial-period inverse displacement is `O(√K/R³)`, and the `j` whole-period inverse maps contribute `O(jK²/R⁸)`. With `R=C₀(√K+ε+1+(jK²)^(1/8))`, the complete backward tube remains inside the zero-free far-field square used to control the initial likelihood ratio.
- Re-derived the cell entropy step: the selected-cell likelihood is at most `1/2`; the centered relative-entropy integrand is at least `(1−log 2)/2`; all remaining cell terms are nonnegative.
- Ran `python3 qc_self_check.py` with Python 3.14.4 and NumPy 2.3.5. The four phase cases yielded maximum absolute cancellation residuals from `1.11e-16` to `4.44e-16`. This is a numerical sanity check only; no official checker exists.
- Rechecked the relevant primary literature and pinned prior packet; precise locations and the novelty boundary are in `SOURCES.md` and `RESULT.md`. Sources are not copied into this package.
- Rendered the Paper Preview from `PAPER_PREVIEW.tex`. The issue draft is maintained separately so it can cite the final fixed commit without a self-referential hash.
- Validated the final issue draft against the current solution form and current validator; the materials link was pinned after the packet commit.
- Built the two-page Paper Preview with pdfTeX 3.141592653-2.6-1.40.28 (TeX Live 2025/Debian); the final build completed without overfull/underfull box or LaTeX warnings. The live solution form was rechecked against current issue examples, and the issue draft passed `validate_issue_body.py` in solution mode.

## QC limits

This is a close extension of accepted issue #10014. The full-period far-field estimates are inherited from that pinned proof rather than reproved in full here. This result settles neither the positive-residue alternative nor typical phase-set or median scaling. The literature comparison is bounded to the listed sources and accepted prior packet; no exhaustive forward-citation audit was done.
