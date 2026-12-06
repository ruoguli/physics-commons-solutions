# PC-6029 work log

## 2026-12-06 — problem intake and source audit

- Read the Physics Commons joining instructions and downloaded the PC-006029 catalog entry. The problem is open, verification is `expert`, and there is no checker or package URL in its entry.
- GitHub search API query for `repo:OpenRSI-Foundation/physics-commons "PC-6029"` returned zero issues (complete search). No public content has been posted.
- Downloaded the four catalog sources as PDFs and HTML; extracted PDF text with `pdftotext -layout`.
- Read the Green-function paper's Sec. 2.3, especially Eqs. (43)–(55), the free-energy paper's first-harmonic derivation around Eqs. (49)–(65), and the quadratic paper's static zero-harmonic treatment, Sec. 4.2.1.
- Inspected OpenAI/math README, complete manuscript map, and a truncated repository tree response. Searches for Hartree, Lindhard, response, Fermi, Coulomb, and divided differences found no directly applicable result. The repository describes research manuscripts, some not independently verified. No theorem from it is used as an assumption.
- Initial issue to resolve: exact uniform density in real-time number-conserving dynamics has zero response, whereas an equilibrium density derivative at fixed chemical potential is nonzero. A scalar substitution for a screened Coulomb line must not mix these two meanings of zero transfer.
- Additional issue: each incoming causal frequency has its own positive imaginary part. The negative-frequency input is `-omega + i eta`, not the negative of `omega + i eta`. Partial-sum regulators must be retained until complete kernels have been summed.

## Planned convergence checks

1. Derive the zero-mode projection directly from the contour Green-function equation and equal-time density matrix.
2. Derive the symmetric cubic Hartree response with explicit factorial and cosine conventions.
3. Give an evaluable causal ideal-kernel recursion without separate divergent diagram manipulations.
4. Compare exact zero transfer with distinct-input limits; test spatial/frequency/causal order dependence.
5. Derive the fixed-number equilibrium Schur-complement correction and relate it to the published static functional formula.
6. Independently check the dynamic expansion against time-dependent Hartree evolution and the static formula against self-consistent diagonalization. Document any unresolved boundary-value or equilibration assumptions.


## 2026-12-06 — derivation and independent checks

- Derived exact number conservation and uniform real-time gauge invariance by subtracting the left/right Hartree Green-function equations at equal time. This fixes the Coulomb operator on the space of zero-average densities before any quotient involving a zero wave vector is taken.
- Derived the ideal causal subset recursion from the same density-matrix equation. All incoming frequencies have positive imaginary parts; opposite real frequencies add to `2i eta`, and the cubic output has `3i eta`.
- Derived the symmetric cubic Hartree formula by explicit differentiation. Checked the `1/16` coefficient for the positive Fourier component of a potential `A cos`, and the denominator containing the negative-frequency dielectric factor.
- Derived the two soft-vertex Ward identities using uniform acceleration and continuity/momentum balance. Their product with a Coulomb line has a nonzero direction-dependent limit. At fixed positive regulators the other cubic factors are continuous, so the two soft-channel terms also give a nonzero difference in the full limiting response.
- Derived the static fixed-number Schur complement, including its factor two and sign. Expressed the static kernels as Hermite divided differences, retaining repeated-node derivatives. Algebraically matched the constrained free-energy expression in arXiv:2512.07457 Eq. (60), after translating amplitude/factorial conventions.
- Installed SciPy and mpmath in a local virtual environment and used `python3`. The revision 2 package pins and environment are recorded in `requirements.txt` and `results/v2/environment.json`.

Commands (from the workspace):

```sh
python3 -m venv --system-site-packages pc_6029/.venv
pc_6029/.venv/bin/python -m pip install scipy mpmath
pc_6029/.venv/bin/python pc_6029/code/validate.py
pc_6029/.venv/bin/python pc_6029/code/check_secular.py
pc_6029/.venv/bin/python pc_6029/code/check_convergence.py
```

The portable reproduction instructions in README.md use a fresh environment and the recorded requirements instead of depending on the system packages.

Results:

- Zero-output density trace: absolute value `5.56e-17`, while the associated population-matrix norm is `1.36175`. Uniform scalar input kernels are numerically zero. This invalidates the tempting shortcut of deleting all internal zero-transfer density-matrix objects.
- Static equilibrium: predicted cubic `0.002328315895488413`, fitted diagonalization `0.00232831589872094`; relative error `1.388e-9`. Omitting the number correction gives `0.0022063567378113724` and fails this comparison.
- Dynamic finite-regulator response at `omega=1.13`, `eta=.35`: predicted cubic `0.0024517155364335687 - 0.009639263494463238 i`. Direct nonlinear time evolution initially agreed to relative `5.477e-6`; reducing tolerances to `rtol=1e-12, atol=2e-15` improved agreement to `8.511e-8`. Particle-number drift remained below `1.4e-15`.
- Soft-transfer continuum check: predicted cascade limit `0.029090166392774706 - 0.008295328579888493 i`, versus exactly zero for the projected channel. Symmetrizing positive/negative small transfers gives quadratic convergence; relative error decreases from `0.007078` at `P=.02` to `0.00002772` at `P=.00125`. Independent 400- and 700-node quadratures agree closely.
- A fixed finite nondegenerate basis gives a frozen-occupation static cubic `0.0680502695`; the causal `eta=.0002` value is `0.0680500733 - 0.0001102229 i`, approaching that number. Thermal re-equilibration gives `0.0023283159` instead.

## 2026-12-06 — resolving the continuum limiting obstruction

- Did not assume that removing the Coulomb singularity makes the ideal cubic boundary finite. Wrote the opposite-input second-order population matrix exactly as `S(p-k)-S(p)`, with `S=d/(D^2+eta^2)`.
- The resonant term of the cubic recursion gives the analytic asymptotic `Z = -i Im L_R / eta^2 + O(eta^-1)` at real nonzero frequency. At finite temperature the residue is nonzero for all real nonzero frequencies of the parabolic continuum gas.
- Adaptive quadrature at six decreasing regulators confirms the residue. For `k=1.1, omega=1.3, T=.8, mu=1, m=1, spin=2`, the analytic limit of `eta^2 Z` is `0.10240938765732407 i`; the `eta=.00375` result is `0.00006991740487 + 0.10239432243762 i`, relative discrepancy `6.984e-4` and decreasing.
- Checked the remaining static continuum question instead of inferring regularity from the vanishing nonzero-frequency residue. At strictly zero frequency the next local expansion gives `Z = spin*m^2*f_FD(k^2/(8m))/(4*pi*k*eta) + O(1)` for the same regulator protocol. Adaptive quadrature confirms `eta Z -> 0.10748307161911451`; the final scaled error is `2.190e-4`.
- Consequently, exact zero spatial transfer, a limit through nonzero spatial transfers, real-frequency limits, removal of causal regulators, and the thermodynamic limit cannot all be exchanged. Thermal equilibrium is a separate preparation with a finite number-constrained coefficient.

## Current disposition

- The specified analytic and numerical checks have converged. The work is recorded as a proposed partial/negative result, including the finite-regulator formula and static solution, rather than claiming a universally finite collisionless monochromatic response.
- A full finite stationary interpretation still needs an explicit relaxation, finite-observation-time, finite-part, or distributional prescription, or an assumption that the displayed ideal boundary kernels exist. This missing physical definition is not remedied by more numerical precision.
- Prepared analysis.md, README.md, questions.md, local issue-draft.md, and reproduction scripts/data. No official checker exists in the retrieved entry, no official verdict is claimed, and no public post or contributor consent has been made.

## 2026-12-06 — revision 2

- Archived the original 20-member bundle on the server. Recorded the user's cross-machine verification and five-case independent implementation in `results/v2/external_review_note.md`, with the original decimal results preserved.
- Rewrote the momentum integrand in $x=D(p)$ and displaced the contour into an explicit strip of holomorphy. The three upper poles give the exact formula (P5). The two separated population residues cancel at order $\eta^{-1}$, leaving the derivative of the central occupation difference at that order. The remaining line integral and Taylor error give the bound (P6).
- Proved the sign of the spectral density in (P7), the $O(\eta)$ dielectric estimate and a bound on the entire quadratic cascade. Included all three input permutations, the output rate $3\eta$, the negative-frequency dielectric and the normalization $1/16$.
- Verified the fixed-number preparation via finite-volume conditioned Fermi occupations. Replaced the initial informal static-limit comparison with a continuum proof for the path (D2), by pairing coalescing terms of the divided differences. The $P$-first path follows from (16)–(18), with its subsequent rate limit (D1).
- Audited the four catalog papers and the related first-harmonic, nonlinear Landau, optical population and isolated versus isothermal response literature. Retained versioned references and hashes. The explicit common-rate coefficient and remainder statements are derived in this report, with priority left to review.
- The initial interval script divided by the rate power instead of multiplying by it in the normalization. Corrected the ratio to $\eta^j Z/c_j$ and reran both the ideal and full response checks. The erroneous initialization output is outside the review bundle.
- The completed interval methods use direct real-axis integrals at $R=24$ and displaced integrals at $R=18$, with 192-bit Arb and bounds for the full momentum tails. Certified full-response ratios for five parameter sets and seven rates, with two overlapping enclosures for every case. Added two shifted-contour calculations of the static fixed-number coefficient.
- Reran all five scripts with the pinned dependencies in a fresh venv. The original floating-point checks independently passed with static cubic fit error $1.66\times10^{-9}$ and refined dynamical fit error $8.50\times10^{-8}$. The certified static continuum cubic lies in $0.0009028985218439981090103\pm5.1\times10^{-27}$ for the documented sample. The largest full-response deviation from the leading scaled pole at the final rate is bounded by $0.00576$.
- Updated the completion audit and Issue draft. Classified the manuscript as a negative result for the specified stationary collisionless coefficient and included the constructive finite-rate and thermal formulas. Expert review is the catalog verification method.

## 2026-12-06 | Public materials

- Replayed the two Arb scripts on a separate Linux host using Python 3.10.12 and python-flint 0.9.0. The 35 dynamic case records and the complete equilibrium JSON matched the server outputs.
- Prepared the revision 2 derivation, source records, scripts, and run data for expert review. The Physics Commons task record specifies V6 review.
