# Source and numerical authority audit

Sources accessed 6 December 2026. The empirical scope and results are in
the [review report](review_report.md).

## Task requirements

The official task requires a finite-size correction and validation of its
extrapolation at fixed density and temperature against larger-cell data across
multiple liquid coupling and degeneracy regimes. It specifies expert review,
not a machine-checkable numerical threshold. We must establish the actual
simulation ensemble, accuracy and extrapolation; successful code tests alone
cannot establish the physics result.

## What the implemented checks establish

- The exact square-cell Ewald normalization and sign are verified against split
  parameter invariance and an analytic Gaussian structure-factor model.
- The interpolated smooth Ewald kernel has a stated derivative-bound argument
  and original-kernel comparisons. This bounds a Hamiltonian perturbation, not
  Monte Carlo mixing or finite-size extrapolation.
- Known source parameters are preserved: unpolarized N_up=N_down, density
  n=1/(pi*r_s^2), beta=r_s^2/theta, periodic square cell, canonical ensemble,
  fermionic sign reweighting without a nodal restriction.
- A shared seed compares original and optimized trajectories only. It is not
  an independent physics replicate.
- Each physical cell-size or imaginary-time check uses a separate random seed.
  Completed-chain analysis decodes the upstream cumulative-buffer format and
  compares its reconstructed means against independently stored accumulates.
- Error estimates must account for the covariance between signed energy and
  sign, their autocorrelations, and run-to-run variation. Jackknife ratios and
  long independent blocks are implemented in chain_diagnostics.py.
- Half/quarter stability tests expose drift but cannot prove ergodicity.
  Published average signs and structure factors are independent benchmarks.

## Sources of residual uncertainty

1. Finite imaginary-time error. The two original states now use three time
   resolutions for the training pairs. The step shifts can be compared with
   the size gap. The continuum estimates use conditional time laws.
2. Intrinsic finite-cell correlations. A continuum trial-S quadrature correction
   does not remove this term. Corrected cell-size agreement must be shown,
   including genuinely larger cells reserved for checking predictions.
3. Model sensitivity. HNC/STLS or PIMC-anchored alternatives change the missing
   low-q contribution. Matching the exact leading slope is necessary, but its
   presence alone gives no finite-N accuracy guarantee.
4. Long-run sign mixing. Short pilot sign estimates can be biased by rare
   exchange cycles. Production trajectories and independent replicas are needed.
5. The published structure-factor tables are not direct energy measurements.
   They lack covariance matrices and full finite-cell directional inventories.
   Their apparent agreement is supporting evidence only.
6. Fits developed after viewing a holdout are exploratory. They need a new
   holdout or new independent larger-cell data before being called validation.

## Preserved adverse evidence

- rs=50,theta=1 small-cell spline corrections fail a larger-cell comparison.
- Initial noncanonical and poorly tuned pilots are explicitly excluded.
- One N=34 chain was interrupted by HDF5 lock contention from live inspection.
  It is marked incomplete and replaced by an independent chain.
- Public-data high-q assumptions change reconstructed absolute energies more
  than they change the finite-size corrections. We use direct energies for
  the physical conclusion.

The scope is not reduced to any of these easier checks. Completion requires
combined evidence for the correction and multi-regime extrapolation.

## Follow-up literature audit

On 6 December 2026, opened the full text and source of Drummond et al.,
arXiv:0806.0957v2, especially Sec. VII A Eq. (59), and the full HTML of
Azadi et al., arXiv:2610.27761v1, especially its explicit scope discussion.
The general 2D zero-temperature N^(-5/4) law is already established. The
square-cell coefficient and physical units were independently recomputed,
rather than copying the older paper's density-specialized formula.
The indexed 2014 erratum was located, but its full text remained unavailable;
its specific content is not asserted. The 2026 Good-Gamma work concerns
high-density HF/VMC/DMC, and does not provide the finite-temperature PIMC
validation requested in PC-6300. No comprehensive absence or novelty claim
follows from these targeted reads.

The source of the second state's HNC reference also tabulates a $\Theta=4$
curve at $r_s=30$. It supplies the reference for the third state's independent
direct tests. Section II.3 of the associated article describes the primitive
time factorization and its asymptotic order. The three-resolution analysis
compares first- and second-order time fits to the interaction energy.
[Dornheim et al.](https://arxiv.org/html/2607.11406v1) [Deposited curves](https://doi.org/10.14278/rodare.5025)

The openai/math catalogue includes a triangular-lattice Coulomb/Riesz
ground-state problem (family 090). Its optimization and geometry differ
from the finite-temperature square-cell mesh problem here. The mesh
calculation uses Poisson summation and the square Epstein zeta function.
[Catalogue](https://github.com/openai/math/blob/main/CONTENTS.md)
