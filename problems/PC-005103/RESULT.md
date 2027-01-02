# PC-005103 layout sensitivity extension

## Verdict

**GO, narrow partial result**, subject to the coordinator's final literature/format review. The result is a controlled manufactured-solution experiment, not a physical-source accuracy claim, a general layout prescription, a shift rule, or an answer to the full PC.

## Exact open part addressed

Does the inner v-to-t slicing transition location materially change discretization error for the coupled ten-component Kerr mode operator, when the orbit, central manufactured field and worldtube width are held fixed?

## Result

I extended the accepted 24-layout manufactured benchmark in #12264 by a one-factor comparison for `(a,r0,m)=(0.9,3,1)`. Both layouts use the same Kerr mode operator, exact central field `cos((sigma-r0)/d)+0.3 sin((sigma-r0)/d)`, fixed `d=1/(ru_baseline-rv_baseline)`, fixed worldtube half-width `wt=0.441756833873`, identical angular blocks, identical penalty, V-cycle, Schwarz smoother, and block-tridiagonal coarse solve. Only the inner transition `rv` changes: `rv=2.018318146950` (30% of the light-surface-to-orbit interval) versus `rv=2.439038941114` (60%). Outer `ru=4.862696235110` remains fixed. The matching manufactured RHS is recomputed from the same implemented continuous operator, as in #12264.

At `N_sigma=N_z=8`, baseline vs moved-inner-transition results are:

- GMRES steps: 22 vs 23; true relative residual: `4.29e-11` vs `7.29e-11`.
- In the common, unchanged outgoing three-element domain, relative error is `9.83e-5` vs `2.19e-3` (22.3x). The exact outgoing profile and mesh are identical between these two runs because `ru` is fixed.
- In the common, unchanged central/worldtube element, relative error is `9.89e-5` vs `2.11e-3` (21.3x). The exact profile, coordinates and mesh in this element are identical.
- Each whole-domain relative error is also reported by the program (`1.55e-4` and `3.14e-3`), but the analytic v-region continuation changes with the moved interface, so that ratio is not the primary comparison.

At `N=9`, errors in the same common domains improve but remain different: outgoing `1.21e-5` vs `2.37e-4`, worldtube-element `1.01e-5` vs `2.29e-4`. Thus the measured contrast is not a low-order residual artifact and both layout-dependent sequences converge toward their exact manufactured fields. Moving only the outer `t-to-u` transition from 90% to 60% while holding the inner boundary fixed produces little change in the N=8 common-domain errors (`9.83e-5` to `9.44e-5` outgoing; `9.89e-5` to `9.04e-5` in the worldtube element).

A second, near-extremal high-mode comparison `(0.99,1.6,20)` with the same fixed-profile one-factor design gives essentially unchanged N=8 errors when `rv` moves (global `8.21e-8` to `8.16e-8`, outgoing `5.27e-8` unchanged), but GMRES increases from 9 to 16. This shows the low-m sensitivity is not universal and must not be generalized as a monotonic rule.

## Derivation and definitions

With `M=1`, the exact light surfaces are the two positive roots around `r0` of

`Omega^2 r^3 - (1-a^2 Omega^2) r + 2(1-a Omega)^2 = 0`,

where `Omega=(r0^(3/2)+a)^(-1)`. The code's root finder gives for the low-m case `L1=1.597597352786`, `L2=5.069662483456`. For fraction `f_v`, set `rv=L1+f_v(r0-L1)`. The baseline `f_v=.30` and shifted `.60` values above follow directly. The half-width is frozen at the baseline `0.45 min(r0-rv_baseline, ru_baseline-r0)`, so this is a one-parameter comparison, not a simultaneous worldtube-size change. The radial edges are `[r+,rv,r0-wt,r0+wt,ru,2ru]`, with `z` edges `[-1,-0.5,0.5,1]`.

The field in the central t-sliced region is fixed across comparisons. On the v/u regions the same code constructs smooth continuation profiles matching its value and the appropriate slicing-transformed first derivative at the interfaces; consequently the exact field is analytic, satisfies the coded interface construction, and is sampled against the DG solution at identical nodes. The source vector is the mass-weighted continuous ten-component operator applied with analytic derivatives. Errors are unweighted relative nodal norms. The result therefore measures layout sensitivity in the same outgoing and central subdomains for these manufactured tests and discrete/operator implementation; the complete domain-wide analytic field changes in the v continuation when the interface moves, so whole-domain error ratios are secondary. This is not an independent physical-particle-source validation. A shared coefficient error in the original assembled operator can persist in this manufactured test, as the accepted predecessor already notes.

## Literature search scope

I checked the complete HTML/source text (not just abstracts) for the problem's two named sources, arXiv:2611.05259v2 and arXiv:2611.16106v1, plus the prior solution's listed sources arXiv:2606.04998v2, arXiv:2608.07934v1, arXiv:2405.06120v2 and arXiv:2111.06767v2. The search focused on domain decomposition, transition locations, worldtube, layout, complex shift and exact-reference/error comparisons. The precise section-level findings are recorded in `SOURCE_LOCATORS.md`. The posing paper itself publishes the qualitative physical-solution sensitivity to worldtube and transition locations (Sec. V.4); the claim below is only the specific controlled fixed-source comparison and its values. This search cannot prove global novelty beyond the sources/issues named.

## Novelty comparison

| Claim | Literature / prior result | Classification |
|---|---|---|
| For fixed central manufactured profile and worldtube width, changing only the inner slicing interface from `f_v=.30` to `.60` raises same-domain outgoing and worldtube errors about 21–22x for `(a,r0,m)=(.9,3,1)`, and raises N=9 error about 21x. | Nishimura et al., arXiv:2611.05259v2, Sec. IV.1.1 describes their 5x3 decomposition and says boundaries depend on `(a,r0)`; Sec. V.4 (paragraph immediately before Fig. 10) reports physical energy-flux convergence sensitivity to worldtube size and vtu transition locations, irregular across parameter points, and explicitly leaves systematic understanding/generalization for future work. It does not give this fixed-source/fixed-width one-factor error comparison or these numerical values. | Independent extension relative to checked source text; the qualitative fact “layout sensitivity exists” is already published. |
| Moving only the outer transition changes the outgoing-element and unchanged worldtube-cell error by less than 10% in the control run. | Same paper, Sec. V.4 gives no one-factor manufactured comparison; no such values found in the checked source or exact-ID Commons issue. Outgoing integration regions differ because the start interface moves. | Independent control; no common-domain claim for the outgoing errors. |
| The same inner-transition perturbation changes high-m discretization errors little but raises GMRES iterations in the `(0.99,1.6,20)` run. | Same paper Sec. V.4 reports a different, physical-source high-m shift/layout narrative; it does not report this manufactured controlled case. | Independent bounded comparison; no broad trend claimed. |
| Manufactured exact-source and N=8 numerical solutions on the specific baseline layout. | #12264 already reports these baseline results. | Already published / accepted; cited only as baseline and not claimed as new. |
| General optimal layout, complex-shift rule, physical source error bound. | PC card and arXiv:2611.05259v2 leave these open. This packet does not solve them. | Unresolved. |

## Sources and precise locators

1. N. Nishimura et al., “Kerr metric perturbations in Lorenz gauge via numerical relativity methods,” arXiv:2611.05259v2, [HTML](https://arxiv.org/html/2611.05259v2), [record](https://arxiv.org/abs/2611.05259). Sec. IV.1.1: 5x3 decomposition, v/t/worldtube/t/u regions, coordinate mapping; Sec. V.4: paragraph before Fig. 10 on physical-flux sensitivity to worldtube and transition locations and open systematic understanding. The full v2 HTML was opened on 2027-01-02.
2. T. Osburn and N. Vu, “Machine learning and high accuracy: Neural preconditioners for computational gravity,” arXiv:2611.16106v1, [HTML](https://arxiv.org/html/2611.16106v1), [record](https://arxiv.org/abs/2611.16106). Secs. II.2 and V.1 describe finite-difference Schwarzschild m-mode and learned off-diagonal corrections, not a Kerr hyperboloidal DG one-factor layout experiment. Full v1 HTML opened.
3. Accepted predecessor: [Physics Commons #12264](https://github.com/OpenRSI-Foundation/physics-commons/issues/12264), and its pinned materials at [`9a99dee82c02650afaacb09defec6f4ef0933177`](https://github.com/QingyunQian/OpenProblemHunter/tree/9a99dee82c02650afaacb09defec6f4ef0933177/problems/PC-005103-kerr-lorenz-mmode-preconditioning). This result varies 24 configurations on one prescribed layout, and does not isolate a transition-location variation at fixed orbit/profile/worldtube width.
4. E. Zhang et al., arXiv:2606.04998v2, Secs. IV.1.1, IV.2 and V; describes physical Kerr m-mode vtu/layout and complex-shift implementation. It contains no same fixed-profile one-factor error table; complex-shift passage states shifts can reduce or be disabled with null slicing for that solver.
5. K. Osburn and N. Nishimura, arXiv:2608.07934v1, Secs. III–IV; Schwarzschild finite-difference Lorenz-gauge m-modes, not this Kerr DG layout comparison.
6. W. D. Macedo et al., arXiv:2405.06120v2; stretched-grid DG initial-data methods, not a Kerr m-mode interface sensitivity test. N. Vu et al., arXiv:2111.06767v2, §§III–IV; SpECTRE scalable elliptic solver and test problems, not this manufactured Kerr one-factor result.
7. Exact current statement/data: PC-005103 card in `card.json`; `join_current_20270102.txt` gives current submission workflow.

## Independent QC

The main cases were replayed with the prior package's custom right-preconditioned GMRES, which recomputes and tests the true residual after each restart. Separate QC reran the baseline and moved-inner N=8 matrices with `scipy.sparse.linalg.gmres` and the same preconditioner; it returned the same-domain outgoing errors `9.83e-5` and `2.19e-3` and steps 26 and 27, with residuals `3.38e-11` and `3.42e-11`. Step counts differ because the SciPy implementation uses a separate Arnoldi loop; the solution error contrast reproduces. Exact profile and layout distances were independently recomputed with NumPy polynomial roots in `layout_arithmetic_qc.py`. Both N=8 cases are below the 60-step cap and meet `1e-10` true residual. At N=9 the common-domain outgoing/worldtube errors decrease for each layout while retaining roughly a twentyfold difference. The high-m case is a cross-check against claiming universal low-m behavior.

Reproduction command (from the materials directory):

```sh
python3 -Bu run_reference.py
```

`run_reference.py` runs each solver with `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, and `MKL_NUM_THREADS=1`, saving and printing the complete low-m, high-m and independent SciPy-GMRES outputs.

Prior package pinned revision: `9a99dee82c02650afaacb09defec6f4ef0933177`; prior `verify_all.py` SHA-256 `01885a9b15e9b9bb6871b517ba8a3bb406d7aae7e70685e32eb37071d249c2ec`. The independent extension and outputs are hashed in `SHA256SUMS`. The extension runner resolves its included prior operator source relative to this directory, so the packet does not depend on a machine-specific path.

## Limitations

- The source is manufactured. There is no claim about the physical circular-orbit point source or its puncture/worldtube accuracy.
- Only one low-m and one near-extremal high-m parameter tuple are compared; the observed sensitivity is configuration-dependent. No optimization rule or asymptotic order claim follows.
- The high-m test shows small error changes despite a larger iteration count, which argues against claiming a uniform layout effect.
- The manufactured right-hand side is evaluated using the same coefficient routine as the matrix; shared continuum-operator mistakes are not independently excluded.
- No official checker exists. This is a transparent numerical experiment; expert review remains needed.
