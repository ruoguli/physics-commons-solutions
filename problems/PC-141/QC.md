# Quality-control record

Date 2027-01-02

## Verdict

SUBMITTED for review. The bounded literature novelty review found no exact prior statement of the score and posterior-tail claims in the checked primary sources and public packets. It found close prior ingredients. Accepted #8985 proves a stronger all-label lower bound for the SU(3) character coefficients, and Park (2026) uses the standard positive tensor-character expansion in a strong-coupling transfer-gap theorem. Materials are publicly pinned at commit `57e0df50829a702b2b2acaf0109a1eea4a34a78f`, and the solution issue is [#20820](https://github.com/OpenRSI-Foundation/physics-commons/issues/20820).

There is no official checker for this PC-141 result and no independent expert review yet. The universal statements are supported by the written derivation in `PROOF.md` and remain open to mathematical review. GitHub did not apply the requested labels because the logged-in account lacks `AddLabelsToLabelable` permission. The issue body and material link are intact.

## Mathematical checks

1. **Character normalization.** With $r_\lambda=a_\lambda/(d_\lambda a_0)$, the convolution kernel is $k_b=\sum_\lambda d_\lambda r_\lambda\chi_\lambda$. The Peter–Weyl projector kernel contributes one factor $d_\lambda$. The marginal numerator carries $d_\lambda r_\lambda$, while $|\chi_\lambda|\le d_\lambda$ supplies the second dimension factor in the envelope.
2. **Score identities.** The tensor-power expansion has nonnegative coefficients and support only at tensor degree $j\ge u+v$. Evaluating the character series and its derivative at the identity gives $\sum d_\lambda^2r_\lambda=e^{3b}/a_0(b)$ and $\sum d_\lambda^2r_\lambda s_\lambda=3e^{3b}/a_0(b)$.
3. **Uniform saddle.** The contour shift is used only at actual weight points. The extension in $z$ is formed after this shift. Gaussian domination gives $C^5$ convergence. Division by the three Weyl-wall factors yields $C^2$ convergence, with a strictly positive limiting denominator on the walls.
4. **Small-label scale.** $D^2S(0)=I_E$ gives the $n^2/b^2$ behavior. The identity $|k|^2=2+2n+\frac23(u^2+uv+v^2)$ gives the $4/(3b^2)$ fundamental gap and separates $n=1$ from $n\ge2$.
5. **Large-label scale.** The highest-weight path gives $m_{n,\lambda}\ge1$, hence $bs_\lambda\ge n$. The $m_{j,\lambda}\le6^j$ tail estimate controls the mean degree for $n\ge4b$.
6. **Posterior tail.** The kernel lower bound is pointwise and is used only against $\Phi_{R,t}\ge0$. The label numerator is also nonnegative as a Peter–Weyl projector quadratic form. The argument does not use $K_b\ge k_*I$, which would be false as an operator inequality.
7. **Interpolation scope.** The central crossing-face coefficient stays fixed at $b$. The parameter $t$ changes the common-core shell factors through the reflected half amplitudes. No tail claim is made for a path that changes the central coefficient.

## Novelty and scope checks

- The literature audit and claim-by-claim classifications are in `NOVELTY.md`. The strongest candidate contribution is the all-label two-regime score estimate. The fixed-label fundamental asymptotic and tensor-character positivity are treated as routine or already known. The relevant pinned #8985 proof and full Park preprint were inspected.
- The exact score theorem and tail bound were already recorded in private exploration notes from 2026-12-28 and 2026-12-29. This packet is a cleaned, narrower extraction of that work, not a new result of the 2027-01-02 preparation pass.
- Same-target public issue bodies and relevant pinned files were checked. The accepted #15436 result is a joint-limit Maxwell theorem with $b\ge C N^3$ and leaves the fixed-coupling question open. It does not contain the packet's one-plaquette score estimate or central-label tail.
- The result does not prove finite low-label endpoint stability, the fixed-coupling free/periodic equality, or a Yang–Mills mass gap.
- The threshold and constants in the all-label estimate are existential and non-effective.

## Reproducibility status

There is no checking program for this PC-141 result. `check_output.txt` records that fact. The written proof is in `PROOF.md`. The earlier internal stress test is not an external review or a checker for this packet.


## Submission update

- Public materials commit: `57e0df50829a702b2b2acaf0109a1eea4a34a78f` on `ruoguli/physics-commons-solutions` `main`.
- Issue: [#20820](https://github.com/OpenRSI-Foundation/physics-commons/issues/20820), created 2027-01-02 10:39:20 UTC. The retrieved title and body exactly match the validated local draft.
- Body validation: `OK: solution body; PC-000141`.
- Labels: not applied. GitHub returned `GraphQL: ruoguli does not have the correct permissions to execute AddLabelsToLabelable (addLabelsToLabelable)` when adding `type:solution`, `needs-review`, and `no-checker`.
