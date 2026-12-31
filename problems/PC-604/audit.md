# PC-000604 independent audit

**Audit date:** 2026-12-31

**Decision:** RETAIN as a partial result, with the sector and observable-state limitations stated prominently.

## Mathematical review

Use the normalization
\[
H=\sum_{\langle x,y\rangle}(1-P_{xy})
\]
on \(\mathbb Z^d\), where \(P_{xy}\) swaps the spin states. Let \(\Omega\) be the all-down product vector and \(|x\rangle=S_x^+|\Omega\rangle\). Every bond term annihilates \(\Omega\). In the one-magnon sector, a bond incident to \(x\) contributes \(|x\rangle-|y\rangle\), so
\[
H_1|x\rangle=2d|x\rangle-\sum_{j=1}^d(|x+e_j\rangle+|x-e_j\rangle).
\]
Fourier transform gives \(\epsilon(k)=2d-2\sum_j\cos k_j\).

For \(r\in\mathbb Z^d\), the exact Fourier integral factorizes:
\[
K_t(r)=\langle r|e^{-itH_1}|0\rangle
=e^{-2dit}\prod_{j=1}^d i^{r_j}J_{r_j}(2t).
\]
This follows from \((2\pi)^{-1}\int_{-\pi}^{\pi}e^{ikr}e^{iz\cos k}\,dk=i^rJ_r(z)\). For every fixed integer order \(n\),
\[
J_n(2t)=\frac{\cos(2t-n\pi/2-\pi/4)}{\sqrt{\pi t}}+O_n(t^{-3/2})
\]
as \(t\to+\infty\). Therefore, for each fixed displacement \(r\), \(K_t(r)=O_r(t^{-d/2})\). The constant depends on the fixed displacement; this is not a uniform-in-\(r\) estimate. The return formula \(K_t(0)=e^{-2dit}J_0(2t)^d\) is a special case.

With the Heisenberg convention \(\tau_t(A)=e^{itH}Ae^{-itH}\), one has \(S_b^-|\Omega\rangle=0\), \(e^{-itH}|\Omega\rangle=|\Omega\rangle\), and
\[
\langle\Omega|[\tau_t(S_a^+),S_b^-]|\Omega\rangle
=-\langle b|e^{itH}|a\rangle=-\overline{K_t(b-a)}.
\]
The kernel is even in displacement, so the draft's use of \(a-b\) is equivalent. This matrix element decays at rate \(O_{a-b}(t^{-d/2})\), including for the problem's \(d\ge2\).

The statement is only about one invariant sector and one expectation in the all-down state. Since a single state's expectation is bounded by, but does not control, the operator norm, this does not prove \(\|[\tau_t(A),B]\|\to0\). The full problem remains open in this result.

The normalization is equivalent to the ferromagnetic Pauli exchange up to a positive time rescaling and an additive scalar. Specifically, \(1-P=(I-\boldsymbol\sigma_x\cdot\boldsymbol\sigma_y)/2\). A coupling coefficient changes the time variable, and the additive scalar contributes only a phase to the propagator.

## Numerical checks and their limits

`python3 verify.py` was run from the staged folder. It passes the existing Bessel-versus-Brillouin-zone return-kernel comparisons for \(d=2,3\), \(t=0.25,1,3,10\), and the three scaled-envelope samples. This script is numerical support for the return formula. It does not prove the analytic identity or stationary-phase estimate.

`python3 check_fixed_displacements.py` independently compares the factorized Bessel expression with direct one-dimensional Fourier quadrature factors for selected fixed displacements in dimensions 1, 2, and 3. It passes. This finite numerical check does not prove the asymptotic estimate; the fixed-order Bessel asymptotic in the written proof supplies that step.

## Existing challenge scope

- **#6805**, closed, labels `type:challenge` and `challenge-upheld`: the body identifies the malformed title metadata for arXiv:2405.19696 in PC-000604's source record and asks for that catalog title to be repaired. It is a metadata challenge. It does not address the one-magnon calculation.
- **#14463**, open, labels `type:challenge` and `challenge-upheld`: the body challenges `settled[1]`'s reliance on Theorem 2 of arXiv:2405.19696v1 and its locator to §4, Example 1. The issue body alleges that the cited Theorem 2 has an invalid proof and that §4, Example 1 does not establish the claimed asymptotic-abelianness conclusion. Its scope is the disputed source-backed catalog claim and its locator. This audit checked the live issue body and classification, but did not independently reproduce the challenge's proof objections or finite-dimensional calculations. The one-magnon derivation here is self-contained and does not rely on Theorem 2.

## Duplicate search

On 2026-12-31, GitHub issue search in all states was queried for both `PC-000604` and `PC-604`. Exact title and `### Problem`-block matches were inspected. The exact matches were #6805 and #14463, both challenges. No exact solution issue was found. Search hits for neighboring identifiers such as PC-6041 or PC-6049 were excluded because neither the title nor the `### Problem` value is exactly PC-604/PC-000604. The result should be rechecked immediately before any future issue creation.

## Live form

The live `.github/ISSUE_TEMPLATE/submit-solution.yml` was inspected on 2026-12-31, together with recent challenge and solution issues. The staged draft follows the current fields and labels the result as partial. Its materials location is not yet a public immutable URL. No issue was created or edited.
