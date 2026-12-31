# Scope and review notes

The PC-002443 card was marked open and its listed literature check was dated 1 December 2026. The cited arXiv v1 appeared on 16 December 2026. The card asks for a criterion classifying nonlinear stability under small spherical perturbations, including families with multiple transitions.

The cited monograph proves narrower linear results. Its Theorem 8.2 gives coercivity and boundedness of radial linearized evolution on the dynamically accessible subspace, through and a short interval beyond a first binding-energy maximum, for a sufficient analytic-profile class. Its Theorem 10.1 gives a fixed-$a$ King example with a later finite onset of growing radial modes. The result does not imply nonlinear stability or classify all transitions for general profiles.

Exact padded and unpadded ID searches across issue states found no PC-002443 or PC-2443 solution/challenge issue. Unpadded search hits #4122 and #5034 are distinct problem records about the wider fixed-number conjecture; they are cited only as context. The accepted PC-90561 and PC-90634 records are related and are not used to establish the result here.

Ancillary source checks were replayed under Python 3.14.4 and g++ 15.2.0. Main and fine King mesh outputs matched archived CSVs; selected scalar, bound, separator, and probe checks passed. The source's combined wrapper merges a GCC diagnostic into separator input and fails to parse it; running components with compiler stderr separated succeeds. None of these finite checks verifies the monograph's analytic theorems.
