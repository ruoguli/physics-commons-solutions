# PC-1911: Thermal-contrast bounds at arbitrary temperature ratio

## Result

The extension of accepted result #3952 derives the contrast kernel, background-curvature allowance, positive lobe, and density-cap localization bound for every temperature ratio lambda greater than one. It recovers the accepted lambda = 2 case and adds ratio-dependent bounds. The result is conditional on frozen transport distribution, nonnegative filter rise, and the stated curvature control; it is not an experimental realization.

## Files and replay

- PROOF.md contains the derivation and assumptions.
- The PDF and TeX in paper/ are the Paper Preview.
- verify_extension.py reproduces the listed numerical checks; it is not a formal proof checker.
- trace/trace.md is a sanitized English independent-review summary.

Run python3 -I -B verify_extension.py with Python 3.

## Review

Submitted as an improved record in [#15650](https://github.com/OpenRSI-Foundation/physics-commons/issues/15650). The density-cap width parameter is not a support-diameter bound.
