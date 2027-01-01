# PC-091152 — bounded partial result

## Verdict

**GO as a narrowly bounded partial result, subject to independent public review.** This extends the explicit partial result in original problem issue #10021 by testing one item that issue leaves open: the second 2+ excitation in 48Ca. It does not settle Q1 generally, Q2, or any combinations.

## Claim

Conditional on the two interaction files and their published matrix elements in #10021, the two interactions disprove pinning by the specific additional observable “second 2+ excitation energy of 48Ca.” BIGSTICK gives 6.57671 and 6.57645 MeV, a difference of 0.00026 MeV. They therefore agree under Q1's 0.05-MeV common-value tolerance (midpoint 6.57658 MeV; deviations 0.00013 MeV each). The source issue reports $M^{0\\nu}=0.4468$ and 0.8900 for the same files, a difference of 0.4432 > 0.25. Thus these two listed interactions witness a lower bound $W(\\{E_x(2^+_2;{}^{48}\\mathrm{Ca})\\})\\ge0.4432$, provided the source issue's exact-set membership and $M^{0\\nu}$ values are accepted.

The source issue reports exact $\\chi^2=10.97$ and 10.99. Independently summing its rounded eleven-observable table gives 10.9470 and 10.9887. Both rounded-table sums are at most 11; the high interaction's margin is only 0.0113, so this calculation is a cross-check, not a replacement for the source's unrounded exact audit. Both files contain 195 TBMEs in the GXPF1A order; direct comparison against `gx1a.int` from the pinned BIGSTICK source gives factor ranges [0.9,1.1].

## Independent replay and QC

BIGSTICK source was pinned at `63e16b5472f22dd6135ebe2bae7dae79cd50e849` (repository `cwjsdsu/BigstickPublick`). For each input, the entire 48Ca $J_z=0$ pf-shell spectrum was replayed with `nkeep=50` and up to 600 Lanczos iterations. The low interaction converged in 420 iterations (reported energy-convergence residual 0.00009 MeV); the high interaction in 410 (0.00076 MeV). The output's spin labels identify the second 2+ as state 9 for the low interaction and state 8 for the high interaction. A repeat run produced the same displayed values. Full outputs: `ca48_low_spec.out`, `ca48_high_spec.out`.

The 195-element order and ±10% factor constraint were checked by `check_factors.py`. `check_spectra.py` independently parses the saved runs and confirms both second-$2^+$ values, run lengths, convergence indicators, and their difference against Q1 tolerance. The file copies are the exact `.int` code blocks in #10021. No 0ν operator implementation/checker was present in the issue materials, so I did not independently calculate the 0ν matrix elements; their values remain explicitly attributed premises from #10021.

## Novelty map

| Substantive claim | Comparison | Classification |
|---|---|---|
| Second 2+ energies for the exact low/high input pair | Not listed in #10021's first-level table; arXiv:2203.10577 Sec. II / Table VI analyzes the lowest 2+, 4+, 6+ levels and first GT/E2 transitions, not the second 2+ pair | New, bounded replay |
| The two posted $M^{0\\nu}$ values differ by 0.4432 | Already printed with these inputs in #10021 | Published in Commons; not claimed new |
| Pair lies in $F$ | #10021 reports exact $\\chi^2$; this packet only re-sums its rounded table and verifies interaction-factor bounds | Source premise, partly cross-checked |
| “A single Q1 quantity can fail” | #10021 itself states Q1 is open, and asks for partial answers on uncovered quantities | Narrow extension only for this particular second-2+ observable |

The paper's exact locators are Horoi, Neacsu, Stoica, arXiv:2203.10577, Sec. II (“The Statistical Model”) and Table VI (GXPF1A correlation plots). It lists the 2+, 4+, 6+ levels as the calculated excited-state energies; its Table VI labels only one 2+ energy row for 48Ca. The paper does not report the second 2+ values of the two #10021 interactions or the conditional pairwise width here.

## Scope limit

This is a counterexample for one specified Q1 member, not a statement that every additional level or strength fails to constrain the NME. It depends on reusing #10021's reported exact $M^{0\\nu}$ and $\\chi^2$ values. A reviewer should verify those source premises before accepting the result. No Physics Commons solution issue has been submitted; repository publication of these review materials is separate.
