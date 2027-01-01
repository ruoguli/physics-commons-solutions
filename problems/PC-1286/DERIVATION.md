# Time-normalized bound for PC-001286

## Scope

This is a bounded partial result for the open part of PC-001286. It does not demonstrate a long-distance entangled clock. It gives a necessary rate/dead-time criterion for a demonstrated precision gain when entanglement generation is serial with each Ramsey interrogation, and applies the criterion to the published 1.2 km ion-link benchmark.

## Definitions and assumptions

Let (T_R) be the useful Ramsey interrogation time. Let (C_u) and (C_e) be the differential-parity fringe contrasts for a correlated unentangled pair and an entangled pair. The projection-noise-limited single-shot frequency uncertainty is proportional to (1/(C T_R)). This is the contrast model used in Nichol et al. (2022), Methods §G and Eqs. (2)--(3).

Let (	au_g) be the mean time spent generating and heralding one entangled state before the Ramsey shot. Assume generation is serial (no stored-state pipeline), so one entangled interrogation takes (T_R+	au_g), while the unentangled comparison takes (T_R). This is the explicit wall-clock model; the original problem's same-number-of-interrogations comparison remains open.

## Contrast bound from Bell fidelity

For the target Bell state (lvertPsiangle=(lvert\downarrow\uparrowangle+e^{i\phi}lvert\uparrow\downarrowangle)/\sqrt 2), write

[
F_B=\langle\Psi\rvert\rho\lvert\Psi\rangle
 = (a+d+2\operatorname{Re}c)/2,
]

where (a=\rho_{\downarrow\uparrow,\downarrow\uparrow}), (d=\rho_{\uparrow\downarrow,\uparrow\downarrow}), and (c) is the corresponding off-diagonal element after phase alignment. Since (a+d\le 1) and (operatorname{Re}c\le |c|),

[
F_B\le\frac12+|c|.
]

The differential parity contrast is (C_e=2|c|), hence

[
C_e\ge \max(0,2F_B-1).
]

Nichol et al. give the ideal correlated-unentangled contrast (C_u=1/2). Thus the fidelity-only shot gain obeys

[
g_F=\left(\frac{2F_B-1}{1/2}\right)^2=4(2F_B-1)^2,
]

while the ideal two-ion upper bound is (g_{\rm shot}\le4).

## Wall-clock gain

For a wall-clock budget (mathcal T),

[
N_u=\frac{\mathcal T}{T_R},
\qquad
N_e=\frac{\mathcal T}{T_R+\tau_g}.
]

The effective variance-reduction (precision-squared) gain is therefore

[
G_{\rm wall}=g_{\rm shot}\frac{T_R}{T_R+\tau_g}.
]

Since (g_{\rm shot}\le4), a necessary condition for any wall-clock advantage is

[
G_{\rm wall}>1\Longrightarrow \tau_g<3T_R
\Longrightarrow r_g=1/\tau_g>\frac{1}{3T_R}.
]

Using the measured Bell fidelity alone, a sufficient threshold based on the guaranteed shot gain is

[
r_g>\frac{1}{(g_F-1)T_R},
]

provided (g_F>1). These are conditional bounds, not a claim that the complete PC problem is solved.

## Application to the 1.2 km benchmark

Cui et al. (2026), Fig. 4d--e and main text, report an ion-ion entangling rate (r_g=0.011\,\mathrm{s}^{-1}) and Bell fidelity (F_B=0.959\pm0.015) over 1.2 km of total fibre. Hence

[
\tau_g=90.9091\,\mathrm{s},\quad
C_e\ge0.918,\quad
g_F\ge3.370896
]

at the central fidelity. For a (T_R=0.5\,\mathrm{s}) optical-clock interrogation (the state-of-the-art comparison scale quoted by Nichol et al. in their conclusion),

[
G_{\rm wall}^{\rm ideal}\le \frac{4(0.5)}{0.5+90.9091}=0.0218797,
]

so even a perfect Bell state would deliver at most 2.19% of the unentangled wall-clock precision-squared gain under the serial model. Equivalently,

[
\frac{\sigma_e}{\sigma_u}\ge6.7605.
]

Using the central fidelity lower bound gives (G_{\rm wall}\ge 0.0184385) only as a shot-gain lower-bound calculation, not as an experimentally guaranteed net gain; the rigorous no-advantage statement uses the ideal upper bound above.

The ideal-state rate threshold at (T_R=0.5\,\mathrm{s}) is (r_g>0.6667\,\mathrm{s}^{-1}), 60.6 times the reported rate. With the central fidelity lower-bound shot gain (g_F), the threshold is (r_g>0.84356\,\mathrm{s}^{-1}), 76.7 times the reported rate. Equivalently, at (r_g=0.011\,\mathrm{s}^{-1}), the Ramsey time would have to exceed 30.30 s even for a perfect Bell state (38.34 s using (g_F)).

For comparison, Nichol et al. report a 2 m Sr+ link with mean generation duration about 9.2 ms and fidelity (0.960(2)). At (T_R=0.5\,\mathrm{s}), the same formula gives an ideal wall gain 3.9277 and a fidelity-bound gain 3.3244, consistent with their observed near-fourfold per-shot enhancement because the generation overhead is negligible there.

## Exact scope and remaining gap

The result is a conditional practical no-go for adopting the reported 1.2 km link rate as the serial entanglement stage of a clock comparison. It does not rule out a future frequency-converted, multiplexed, pipelined or repeater-assisted clock network with a much higher effective rate, nor does it answer the problem's same-number-of-interrogations criterion. It does show that the published 1.2 km transport benchmark, as currently reported, cannot by itself yield a net wall-clock precision gain at ordinary (0.5\,\mathrm{s}) interrogations.
