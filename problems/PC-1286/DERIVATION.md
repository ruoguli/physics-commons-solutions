# Time-normalized bound for PC-001286

## Scope

This is a bounded partial result for the open part of PC-001286. It does not demonstrate a long-distance entangled clock. It gives a necessary rate/dead-time criterion for a precision gain when entanglement generation is serial with each Ramsey interrogation, and applies that criterion to the published 1.2 km ion-link benchmark. The card's same-number-of-interrogations comparison remains open.

## Definitions and assumptions

Let $T_R$ be the useful Ramsey interrogation time. Let $C_u$ and $C_e$ be the differential-parity fringe contrasts for a correlated unentangled pair and an entangled pair. Under projection-noise-limited operation, the single-shot frequency uncertainty is proportional to $1/(C T_R)$. This is the contrast model used by Nichol et al. (2022), Methods §G and Eqs. (2)–(3).

Let $\tau_g$ be the mean time spent generating and heralding one entangled state before the Ramsey shot. Assume generation is serial with no stored-state pipeline. An entangled interrogation then takes $T_R+\tau_g$, while the unentangled comparison takes $T_R$.

## Contrast bound from Bell fidelity

For the target Bell state

$$
|\Psi\rangle=\frac{|\downarrow\uparrow\rangle+e^{i\phi}|\uparrow\downarrow\rangle}{\sqrt 2},
$$

write the relevant populations as $a=\rho_{\downarrow\uparrow,\downarrow\uparrow}$ and $d=\rho_{\uparrow\downarrow,\uparrow\downarrow}$, and the phase-aligned off-diagonal element as $c=\rho_{\downarrow\uparrow,\uparrow\downarrow}$. Then

$$
F_B=\langle\Psi|\rho|\Psi\rangle=\frac{a+d+2\operatorname{Re}c}{2}.
$$

Because $a+d\le 1$ and $\operatorname{Re}c\le |c|$,

$$
F_B\le \frac12+|c|.
$$

The differential-parity contrast is $C_e=2|c|$, so the physical lower bound is

$$
C_e\ge \max(0,2F_B-1).
$$

Nichol et al. give the ideal correlated-unentangled contrast $C_u=1/2$. The fidelity-only shot-gain bound is therefore

$$
g_F=\left(\frac{\max(0,2F_B-1)}{1/2}\right)^2=4\max(0,2F_B-1)^2.
$$

The ideal two-ion upper bound is $g_{\rm shot}\le 4$. The zero floor matters: for $F_B\le 1/2$, fidelity alone guarantees no positive contrast and no positive sufficient-rate threshold.

## Wall-clock gain

For a wall-clock budget $\mathcal T$,

$$
N_u=\frac{\mathcal T}{T_R},\qquad N_e=\frac{\mathcal T}{T_R+\tau_g}.
$$

The precision-squared gain is

$$
G_{\rm wall}=g_{\rm shot}\frac{T_R}{T_R+\tau_g}.
$$

Using $g_{\rm shot}\le 4$, any wall-clock advantage requires

$$
G_{\rm wall}>1\;\Longrightarrow\;\tau_g<3T_R\;\Longrightarrow\;r_g=1/\tau_g>\frac{1}{3T_R}.
$$

If $g_F>1$, the fidelity-only bound supplies a conditional sufficient rate threshold

$$
r_g>\frac{1}{(g_F-1)T_R}.
$$

This threshold assumes that the measured Bell coherence survives mapping to clock states, interrogation, and readout, so the fidelity-derived contrast bound applies during the Ramsey shot. If those steps reduce contrast, a measured post-mapping contrast is needed instead.

## Application to the 1.2 km benchmark

Cui et al. (2026), Fig. 4d–e and main text, report an ion-ion entangling rate $r_g=0.011\,\mathrm{s}^{-1}$ and Bell fidelity $F_B=0.959\pm0.015$ over 1.2 km of total fibre. Thus $\tau_g=90.9091\,\mathrm{s}$. At the central fidelity, $C_e\ge0.918$ and $g_F=3.370896$, conditional on preserving that coherence through mapping, interrogation, and readout.

For $T_R=0.5\,\mathrm{s}$,

$$
G_{\rm wall}^{\rm ideal}\le \frac{4(0.5)}{0.5+90.9091}=0.0218797,
$$

so even a perfect Bell state would deliver at most 2.19% of the unentangled wall-clock precision-squared gain under this serial model. Equivalently, $\sigma_e/\sigma_u\ge6.7605$. The central-fidelity sufficient rate threshold is $r_g>0.84356\,\mathrm{s}^{-1}$, 76.7 times the reported rate. The ideal-state necessary threshold is $r_g>0.66667\,\mathrm{s}^{-1}$.

For comparison, Nichol et al. report a 2 m Sr$^+$ link with mean generation duration about 9.2 ms and fidelity $0.960(2)$. At $T_R=0.5\,\mathrm{s}$, the same model gives ideal and fidelity-bound wall gains 3.9277 and 3.3244, respectively. This is consistent with their observed near-fourfold per-shot enhancement because the generation overhead is small in that comparison.

## Remaining gap

The result is a conditional practical no-go for adopting the reported 1.2 km link rate as a serial entanglement stage under this wall-clock model. It does not rule out frequency conversion, multiplexing, pipelining, quantum memory, or repeaters with a higher effective rate. It does not address the card's same-number-of-interrogations criterion.
