# PC-003181 — bounded partial result

**Verdict: GO (partial result), subject to coordinator publication and expert review.**

## Problem and scope

PC-003181 asks whether inflation can produce the blue primordial tensor spectrum needed for the nanohertz pulsar-timing background while satisfying CMB tensor, scalar/non-Gaussianity, reheating, and extra-radiation constraints. This packet addresses only the explicit illustrative spectrum in Tasinato, arXiv:2604.26513, Eq. (3.4), and gives a two-parameter local recalibration. It does **not** establish a self-consistent inflation model or a full PTA likelihood fit.

## Result

Tasinato's Eq. (3.4) is

\[
h^2\Omega_{\rm GW}(f)=2.73\times10^{-7}H^2\left[1+b_0^2\frac{(1+\kappa^2)(\sin\kappa-\kappa\cos\kappa)^2}{\kappa^4}\right],\qquad \kappa=f/f_\star.
\]

Using the paper's stated example \(H=3\times10^{-6}\), \(b_0=10^5\), \(f_\star=3.2\times10^{-9}\,\mathrm{Hz}\), and \(f_{\rm yr}=1/(365.25\,\mathrm d)\), the exact expression gives

- \(\kappa_{\rm yr}=9.902527441884\), already in the post-peak oscillatory regime;
- \(h^2\Omega(f_{\rm yr})=1.758021755347\times10^{-8}\), versus the paper's quoted PTA central normalization \(A_\star=4.25\times10^{-8}\);
- local \(d\ln\Omega/d\ln f=-12.840046420574\), versus the quoted fitted \(n_T=2.08\).

The 15-year Fourier-bin averages at bins 14, 15, and 16 are respectively \(2.414517631075\times10^{-8}\), \(1.723170730411\times10^{-8}\), and \(3.440256177245\times10^{-9}\). The corresponding \(A_\star(n/15)^{2.08}\) values are \(3.681844355697\times10^{-8}\), \(4.25\times10^{-8}\), and \(4.860586486676\times10^{-8}\). Thus bin averaging does not restore a power law.

Solving the same exact Eq. (3.4) on its first growing branch for the two local conditions
\[
\Omega(f_{\rm yr})=A_\star,\qquad
\left.\frac{d\ln\Omega}{d\ln f}\right|_{f_{\rm yr}}=2.08
\]
produces the explicit retuned point

\[
f_\star=1.37121647450\times10^{-7}\,\mathrm{Hz},\qquad
b_0=1.67242481654\times10^6,
\]
with \(\kappa_{\rm yr}=0.231094713368\). At \(0.5,0.67,1,1.5,2\,f_{\rm yr}\), the exact spectrum divided by \(A_\star(f/f_{\rm yr})^{2.08}\) is [1.02501315, 1.00964016, 1, 1.01574566, 1.05544410]. The corresponding 15-year bin ratios for bins 14, 15, 16 are [1.00084176, 1.00044372, 1.00072189]. Across all bins 1–15, the ratio ranges from 1.29125 at bin 1 to 1.00044 at bin 15, so this local calibration is not a full-band or likelihood fit.

Using the extra-radiation integral from Figueroa et al., arXiv:2307.02399, Supplement Eq. (S.8), with the frequency-temperature conversion Eq. (S.9), the retuned point reaches \(\Delta N_{\rm eff}=0.2\) at \(T_{\rm reh}=6.967270901\,\mathrm{GeV}\) (taking \(g_*=g_{*,s}=106.75\)); at 1, 3, and 5 GeV the computed equivalents are 0.00267925, 0.02688502, and 0.08796695. This integral is conditional on applying Eq. (3.4) through the radiation-era cutoff and does not check the spectrum above the reheating scale.

## Exact original statement

See `ORIGINAL_STATEMENT.md` for the verbatim statement captured from the current Founding Collection card. The eligibility row from the live status inventory is preserved in `selection.tsv`.

## What is established and what remains open

Established here is an independently reproducible quantitative correction and a narrow constructive parameter point for the published two-parameter template. The point is not claimed as a full solution. Scalar power, scalar non-Gaussianity, ghost/stability consistency, the reheating transfer function, modes above the cutoff, and the PTA likelihood remain unchecked.

## Reproduction

```bash
python3 reproduce.py
```

The script uses only Python 3 standard-library `math` and performs analytic-slope, finite-difference, bin-average, and log-frequency Simpson checks. Full output is in `verification.txt`.
