# Novelty and literature comparison (PC-003181)

Search date: 2027-01-01 (UTC/Singapore working date). Exact all-state `gh issue list` query `PC-003181` returned zero issues. The unpadded query `PC-3181` returned five search matches; each was inspected and all were false positives (e.g., #4252 mentions prior issue #3181 while discussing PC-3815; #4097 cites #3181/PC-3815; #4678 contains the integer 3181). No body names PC-003181 or PC-3181 as the target. `data/commons_contributions.json` also has no exact PC-003181 contribution.

| Claim in this packet | Status against opened literature | Locator and scope |
|---|---|---|
| Transient parity violation gives `Pi_I(kappa)=1+b0^2(1+kappa^2)(sin kappa-kappa cos kappa)^2/kappa^4` | Already published | Tasinato, arXiv:2604.26513, Eq. (2.31), full HTML source opened. |
| Tasinato's illustrative values `H=3e-6`, `b0=1e5`, `f*=3.2e-9 Hz` | Already published | arXiv:2604.26513, Sec. 3.1 immediately after Eq. (3.5), lines around the explicit example. |
| PTA central PL values `A*=4.25e-8`, `nT=2.08` | Already published | Figueroa et al., arXiv:2307.02399, main text Power Law paragraph; repeated in Tasinato Eq. (3.5). |
| BBN/extra-radiation integral and `f(T)` conversion | Already published | Figueroa et al., arXiv:2307.02399, Supplement Eqs. (S.8)–(S.10). |
| Exact evaluation of Tasinato's stated benchmark at `f_yr` and the resulting oscillatory mismatch | Independent extension | No matching number or calculation found in the opened Tasinato paper, its full HTML text, Figueroa's supplement, or the exact-ID Commons search. Tasinato explicitly says a quantitative fit is future work (Sec. 3.1 and Outlook). |
| The retuned pair `(b0,f*)=(1.12721432631e6,1.37121647450e-7 Hz)` satisfying the two local conditions, with bin checks | Independent extension | Algebraic/numerical calculation in `reproduce.py`; no exact pair or equivalent calculation found in opened sources or Commons records. |
| Conditional BBN integral for the retuned pair and `Treh=9.596421752 GeV` at `Delta Neff=0.2` | Independent extension | Direct Simpson integration of the published Eq. (3.4) with Figueroa S.8/S.9; no matching result found in opened sources. It is conditional and not a full viability claim. |

Relevant opened primary sources included arXiv:2604.26513, arXiv:2307.02399 (including its HTML-rendered supplement), arXiv:2306.16912, arXiv:2307.01192, arXiv:2307.02322, arXiv:2307.15547, and arXiv:2312.10685. The latter works were searched for overlapping model/constraint claims; none contained the exact benchmark evaluation or retuned pair.


Amplitude-convention correction (2027-01-02): Figueroa et al. define the power-law amplitude for $\Omega_{\rm GW}$, while Tasinato Eq. (3.4) gives $h^2\Omega_{\rm GW}$. The comparison therefore uses $h^2 A_*$ with the stated $h=0.674$. This updates the retuned $b_0$ and conditional integral threshold; see `RESULT.md` and `log.md`.
