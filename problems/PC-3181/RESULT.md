# PC-003181 — bounded partial result with corrected amplitude convention

**Verdict: bounded partial result.** This revision addresses the maintainer's amplitude-convention comment. It does not establish a self-consistent inflation model or a full PTA likelihood fit.

## Convention and scope

Tasinato, arXiv:2604.26513, Eq. (3.4), is written for $h^2\Omega_{\rm GW}$. Figueroa et al., arXiv:2307.02399, define the power-law amplitude as $\Omega_{\rm GW}^{(0)}=A_*(f/f_{\rm yr})^{n_T}$, without $h^2$. I therefore compare Eq. (3.4) with $h^2A_*$ and explicitly adopt $h=0.674$, corresponding to $H_0=67.4\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$. This gives $h^2A_*=1.9306730\times10^{-8}$. Values involving this conversion depend on that stated $h$.

## Published illustrative benchmark

Using Tasinato's stated $H=3\times10^{-6}$, $b_0=10^5$, and $f_\star=3.2\times10^{-9}\,\mathrm{Hz}$, the exact Eq. (3.4) at $f_{\rm yr}=1/(365.25\,\mathrm{d})$ gives

- $\kappa_{\rm yr}=9.902527441884$, in the oscillatory region,
- $h^2\Omega(f_{\rm yr})=1.758021755347\times10^{-8}$, equal to $0.91057458\,h^2A_*$,
- local slope $d\ln\Omega/d\ln f=-12.84004642$, compared with $n_T=2.08$.

For 15-year bins 14, 15, and 16, the exact bin averages are $2.41451763\times10^{-8}$, $1.72317073\times10^{-8}$, and $3.44025618\times10^{-9}$. Relative to the converted power-law target $h^2A_*(n/15)^{2.08}$, the ratios are 1.44359, 0.89252, and 0.15581. Bin averaging does not restore the target shape.

## Conditional local retuning

Solving Eq. (3.4) on its first growing branch for $h^2\Omega(f_{\rm yr})=h^2A_*$ and local slope 2.08 gives

$$
f_\star=1.37121647450\times10^{-7}\,\mathrm{Hz},\qquad b_0=1.12721432631\times10^6.
$$

At $f/f_{\rm yr}=0.5,0.67,1,1.5,2$, ratios to $h^2A_*(f/f_{\rm yr})^{2.08}$ are 1.02501, 1.00964, 1, 1.01575, and 1.05544. Across 15-year Fourier bins 1–15, the ratio range is 1.00044–1.29125. This is a local calibration, not a global PTA likelihood fit.

Applying the extra-radiation integral and frequency conversion in Figueroa et al., Supplement Eqs. (S.8)–(S.9), conditionally to this retuned spectrum gives $\Delta N_{\rm eff}=0.2$ at $T_{\rm reh}=9.596421752\,\mathrm{GeV}$ for $g_*=g_{*,s}=106.75$. The conditional values at 1, 3, and 5 GeV are 0.00121712, 0.01221322, and 0.03996127. This assumes Eq. (3.4) through the radiation-era cutoff and does not check the spectrum above reheating.

## What remains open and reproduction

Scalar power, scalar non-Gaussianity, ghost/stability consistency, the reheating transfer function, modes above the cutoff, and the full PTA likelihood remain unchecked. The result is not a full solution of PC-003181.

Run `python3 reproduce.py`. The standard-library script checks the analytic slope against finite differences, evaluates Fourier-bin averages, solves the local retuning, and integrates the conditional radiation bound. Full output is in `verification.txt`.
