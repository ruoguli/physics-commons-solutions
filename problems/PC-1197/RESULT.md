# Continuous-time extension of the PC-1197 far-field bound

## Result

Let the oscillator, wavefunction, initial density, fixed cell side `ε`, and full-plane non-overlapping square mesh be as in PC-001197 and in the accepted partial result on issue [#10014](https://github.com/OpenRSI-Foundation/physics-commons/issues/10014). Write `M=K²`, with integer `K≥2`, and let

```text
H̄(t) = Σ_B μ_t(B) [u_B(t) log u_B(t) − u_B(t) + 1],
u_B(t) = ρ_t(B)/μ_t(B),  μ_t(B)=∫_B |ψ(q,t)|² dq.
```

There are positive constants `c_ε,C_ε`, independent of `K`, all phases, and `t`, such that, for every `t≥0`,

```text
H̄(t) ≥ c_ε exp{−C_ε [K + √K (t/(2π))^(1/4)]}.
```

In particular, setting `j=floor(t/(2π))`, the sharper statement is

```text
H̄(t) ≥ c_ε exp{−C_ε [K + √K j^(1/4)]}.
```

This extends the accepted issue's return-time bound from `t=2πj` to every intermediate time. In particular, exact cell equilibrium is impossible at any finite time, and no all-time exponential upper tail `H̄(t)≤A exp(−γt)` with `A,γ>0` can hold for all sufficiently large `t`. The lower bound still tends to zero; it proves neither a positive long-time residue nor a typical residue law. It also supplies no new median-in-`M` or saturation-time scaling beyond the lower bound already in issue #10014.

## Derivation

Use the notation of the pinned proof: `l=K−1`, `η=√K/R`, `X=q₁/R`, `Y=q₂/R`, and divide the wavefunction by its highest product mode. On any fixed enlarged far-field square, the resulting factor satisfies `|P−1|≤Cη<1/2`. The scaled Bohmian field is `V=R⁻² Im ∇_(X,Y) log P`, and `d(X,Y)/dt=V`.

The pinned proof decomposes `V=Σ_{n≥1}V_n`, where `V_n` has only temporal frequencies `±n`, `||V_n||_{C²}≤C v η^(n−1)`, and `v=η/R²=√K/R³`. It proves that the displacement of a full period map, in scaled coordinates, is at most `C K²/R⁸`: the first-order integral vanishes, unequal frequencies cancel in the second Picard term, and the same-frequency `V₁,V₁` term vanishes coordinatewise because `V₁` is diagonal in `X,Y`. The inverse full-period map obeys the same bound on an interior square.

Now write `t=2πj+τ`, where `j=floor(t/(2π))` and `0≤τ<2π`. Place one entire mesh cell `B` inside `[R,2R]²` at observation time `t`. Its backward image first traverses the final partial interval of length `τ`; the pointwise field bound gives scaled displacement at most `C v` on this segment. It then traverses `j` complete periods, each with scaled endpoint displacement at most `C K²/R⁸`. Thus, while the path remains in the enlarged square, total scaled endpoint displacement is bounded by

```text
C [√K/R³ + j K²/R⁸].
```

Take

```text
R = C₀ [√K + ε + 1 + (jK²)^(1/8)]
```

with `C₀` sufficiently large. The displayed displacement is then smaller than a fixed interior margin, and the within-period excursion is also smaller than that margin. A bootstrap gives that every backward trajectory from `B` stays inside the enlarged far-field square through time zero. This argument uses no control near central nodes.

The recurrence estimate for Hermite-polynomial ratios in the pinned proof implies, throughout this tube,

```text
u₀(q)=|φ₀(q₁)φ₀(q₂)|²/|ψ(q,0)|² ≤ 1/2.
```

Equivariance preserves this fine-grained likelihood ratio along trajectories. Hence `ρ_t(B)/μ_t(B)≤1/2`. At the fractional time `t`, the exact factorization remains

```text
|ψ(q,t)|² = K⁻² |p_l(q₁)p_l(q₂)|² |P(q/R,t)|² |φ₀(q₁)φ₀(q₂)|².
```

The pinned recurrence estimate gives `|p_l(q_i)|≥(cR/√K)^l` on the enlarged square. Increase `C₀` so that `cR/√K≥1`; then the two polynomial ratios do not decrease the modulus. The remaining normalization is `K⁻²`, and `K⁻²≥e^{-2K}` for `K≥2`. Since `R²≥K`, this loss is absorbed into `e^{-C R²}`. Together with `|P|≥1/2` and the Gaussian ground-state factor, integration over the selected cell gives `μ_t(B)≥c ε² exp(−C R²)`. This estimate is phase-uniform and does not require `t` to be a return time.

For `0≤u≤1/2`, the centered cell entropy satisfies `u log u−u+1≥(1−log 2)/2`. All other cell terms are nonnegative. Therefore

```text
H̄(t) ≥ μ_t(B)(1−log 2)/2 ≥ c_ε exp(−C_ε R²).
```

Finally, `R²≤C_ε[K+√K j^(1/4)]` after absorbing the fixed cell-size terms into constants. This proves the stated bound. Since `j≤t/(2π)`, it also proves the continuous-time form.

## Independent QC

I re-derived the new step separately from the return-time statement: decompose `t` into a single residual interval and complete periods; the residual interval uses only the uniform pointwise far-field speed, and the complete periods use the already stated return-map displacement bound. The two contributions are respectively `O(√K/R³)` and `O(jK²/R⁸)` in scaled coordinates. With the selected `R`, both stay inside the same tube used to bound `u₀`.

I also checked the entropy step independently: the cell likelihood is a `μ_t`-weighted average of the fine-grained likelihood, so its value is at most `1/2`; the centered function `u log u−u+1` is decreasing on `(0,1)` and is therefore at least `(1−log 2)/2` on `[0,1/2]`. The selected cell's Born mass is uniformly positive at each fixed finite `t`.

This is a written analytic proof. The Founding problem has no checking program; no numerical simulation or numerical value is part of the claim.

## Novelty comparison

| Record | Exact scope checked | Relation to this result |
|---|---|---|
| Accepted PC-1197 issue [#10014](https://github.com/OpenRSI-Foundation/physics-commons/issues/10014), pinned proof at commit `78659d0d97689a61802633f5c5722badefeaa8a0`, `proof.md` §§ “Stroboscopic gain” and “A cell that cannot yet equilibrate” | Gives the same lower bound only at `t=2πj` and explicitly phrases the first-hitting-time statement for returns. | The new statement covers every intermediate `t`, via one partial-period tube and a uniform-in-phase tail estimate. It does not improve the exponent or resolve the positive-residue question. |
| Abraham, Colin & Valentini (2014), arXiv:1310.1899, §2 Eq. (8) and numerical setup; §§3–4 | Defines the coarse-grained H-function and reports finite simulations: M=25 for at most five periods and M=4 for up to fifty periods; its computed integral uses 16×16 cells on a box of side 10. | Numerical finite-window results, not a full-plane all-time lower bound. |
| Underwood (2017), arXiv:1705.06757, §3 and Figs. 3–6 | Numerically studies a one-period far-field drift field and 1000-period trajectories for selected states; expressly treats this as indicative long-term drift, not a global entropy theorem. | Qualitative/numerical far-field motivation; no continuous-time lower bound for `H̄`. |
| Lustosa, Colin & Pérez Bergliaffa (2022), arXiv:2205.13701, §§3–5, especially §4.2 | Studies coupled oscillators with nonzero interaction and numerical long-time residues. | Different dynamics and numerical conclusions; no bound for the PC-1197 uncoupled isotropic oscillator. |

The accepted record's own verification report also names Underwood as the closest related work and says it found no prior rigorous H lower bound, while noting its literature search was limited. My novelty claim is therefore narrow: the explicit all-times extension of the already accepted return-time inequality, not a priority claim about every possible far-field argument.

## Reproduction and limits

No machine checker exists for this expert-reviewed Founding problem. The proof is reproducible by checking the indicated formulas in the pinned prior proof and the one-period decomposition above. The exact source artifact is available at the immutable tree URL in `README.md`; all arguments needed for the extension are reproduced here. No computation is required.

The original question's typical-phase positive-residue alternative and median-in-`M` scaling remain unresolved. The inequality is uniform in phases, but tends to zero as `t→∞` and therefore does not determine `H_res(M)`.
