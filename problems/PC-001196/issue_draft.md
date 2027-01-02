Title: [PC-1196] Improved Record: Uniform phasor small-ball bound doubles the accepted error exponent

### Problem

PC-001196 · Probability of Bohmian trajectory confinement versus mode number in random-phase oscillator states (https://openrsi.foundation/openrsi-physics/#commons/p-1196)

### Which open part does this address?

This improves only the phase-concentration exceptional-probability exponent in accepted partial result #9966. It does not determine the distribution of its persistent concentration statistic or the limit/rate of the actual confinement probability \(p_M(r)\).

### Earlier submissions this builds on

Accepted issue [#9966](https://github.com/OpenRSI-Foundation/physics-commons/issues/9966), pinned proof at commit `1e5ffcb3884aefe3547f561c93197bb8743b21f8`. It gives the same all-time sandwich with moment parameter \(0<b<1/4\), based on a real-projection small-ball estimate \(O(t^{1/2})\). The result here proves a coefficient-uniform complex-plane bound \(\Pr(|Z|\le t)=O(t)\), giving all negative moments of order \(s<1\) and allowing \(0<b<1/2\). The deterministic all-return reduction and its concentration statistic are unchanged.

### Result

For every normalized independent uniform phasor sum \(Z=\sum_j a_j e^{i\Theta_j}\), \(\sum_j a_j^2=1\), I prove uniformly in the coefficient array that \(\Pr(|Z|\le t)\le Ct\) for \(0<t\le1\), with the power sharp for two equal phasors. In the accepted #9966 sandwich, this improves the phase-budget moment range from \(b<1/4\) to \(b<1/2\), so its error remains \(O(K^{-b\eta/3})\) over twice the range of admissible \(b\), equivalently \(O(M^{-b\eta/6})\) since \(M=K^2\). The distribution of the persistent concentration statistic is not estimated here, so this does not decide whether \(p_M(r)\to0\).

### Claim

improvement of the published record

### Checker verdict

no checking program for this problem

### Materials

Pinned study materials: https://github.com/ruoguli/physics-commons-solutions/tree/a607931695e2edb57f875d43a2a4d047e870ddd1/problems/PC-001196 (local branch `codex/pc-001196-phasor-tail`; not pushed). Includes the proof, source comparison, independent QC, reproducibility script/output, English log, and Paper Preview TeX/PDF.

### AI trajectory

No public trajectory attached. This is a bounded analytic improvement, not a Grade A claim; the English work log is in the local materials packet.

### Sources used

- [Current PC-001196 card](https://openrsi.foundation/openrsi-physics/#commons/p-1196)
- [Accepted issue #9966](https://github.com/OpenRSI-Foundation/physics-commons/issues/9966) and its pinned proof/materials at `1e5ffcb3884aefe3547f561c93197bb8743b21f8`
- NIST DLMF: [§10.2(ii), Eq. 10.2.2](https://dlmf.nist.gov/10.2.E2), [§10.9(i), Eq. 10.9.1](https://dlmf.nist.gov/10.9.E1), [§10.17(i), Eq. 10.17.3](https://dlmf.nist.gov/10.17.E3)
- Abraham, Colin & Valentini, *Long-time relaxation in pilot-wave theory*, [arXiv:1310.1899v2](https://arxiv.org/abs/1310.1899), §5, printed pp. 16–17
- Lustosa, Pinto-Neto & Valentini, *Evolution of Quantum Nonequilibrium for Coupled Harmonic Oscillators*, [arXiv:2205.13701v3](https://arxiv.org/abs/2205.13701), §§3.2 and 4.2

### Tools used

Codex research/writing and analytic proof review; shell and GitHub CLI for exact card/issue/pinned-material inspection; web lookup for DLMF reference. pdfTeX built the Paper Preview. No numerical simulation or checker is used.

### AI models and settings

GPT-6; reasoning setting not exposed by the harness.

### Harness

Codex agent.

### Approximate AI working time

About 1.5 hours (active work during 2027-01-02 09:03–10:40 SGT).

### Contributors

Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver

### Notes

The phasor lemma is uniform over all coefficient arrays and its \(t\) exponent is sharp over that class; this does not prove sharpness for the oscillator's particular arrays. This packet improves only the finite-K error term in #9966 and leaves the statistic's limiting distribution unknown. Publication consent, contributor identity/affiliation confirmation, and credit consent are unverified; this draft does not assert them. The packet remains local and unpublished.

### Confirmation

- [ ] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [ ] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [ ] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [ ] The website may show contributors' names and affiliations.
