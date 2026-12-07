# PC-6029 | First-harmonic cubic density response

[PDF](paper/PC-6029_cubic_response.pdf) · [LaTeX](paper/PC-6029_cubic_response.tex) · [Markdown](analysis.md) · [Source bundle](paper/PC-6029_source_bundle.zip) · [Further exploration — not started](extensions.md)

Contact Ruogu Li at DEEPCURVE. [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

**Result.** The exactly uniform Coulomb channels vanish in time-dependent Hartree at fixed particle number. Momentum populations still redistribute at zero spatial transfer. That redistribution makes the collisionless cubic coefficient diverge in the thermodynamic gas when the common exponential switching rate $\eta$ is removed. The submission category is **negative result** for that stationary protocol.

Take the amplitude derivative at zero field and at positive $\eta$, then the thermodynamic limit at fixed density. For $q_\pm=(\pm k,\pm\omega+i\eta)$, let $Z_\eta=Z_0(q_+,q_+,q_-)$ in the symmetric derivative convention. The analytic bounds give

$$
 Z_\eta=
 \begin{cases}
 -i\,\operatorname{Im}L_0^R(k,\omega)\,\eta^{-2}+O(\eta^{-1}),&\omega\ne0,\\[4pt]
 \dfrac{g_s m^2}{4\pi k} f_\beta(k^2/(8m)-\mu)\,\eta^{-1}+O(1),&\omega=0 .
 \end{cases}
$$

The full Hartree coefficient has the same orders. Its residues include the factor $1/[16\epsilon_R(k,\omega)^2|\epsilon_R(k,\omega)|^2]$ for a potential $A\cos(kx-\omega t)$. The proof gives explicit remainder bounds, including the subleading ideal term at nonzero frequency.

There is a finite thermal fixed-number RPA coefficient. The derivation obtains it by taking the static retarded limit through distinct nonzero collinear transfers before bringing those transfers to zero. The correction from fixing the equilibrium particle number is $2(\partial_\mu L_0^{\rm eq})^2/\kappa$ in the ideal cubic derivative, where $\kappa=\partial_\mu n$. The exact spatial projection at the outset gives the singular real-time limit above.

| Review material | Content |
|---|---|
| [Analysis](analysis.md) | Green-function derivation, switching convention, screened coefficient, equilibrium comparison |
| [Population poles](proofs/population-poles.md) | Explicit bounds, signs, dielectric estimates and joint low-frequency limit |
| [Limit orders](proofs/limit-orders.md) and [fixed number](proofs/fixed-number.md) | Distinct-input limits, canonical preparation and thermodynamic order |
| [Verification](verification.md) | Interval method, analytic tail bounds and numerical results |
| [Literature](literature.md) and [completion audit](completion-audit.md) | Prior results, scope of claims and requirements |
| [Reproduction output](check_output.txt) | Output of the five research scripts |

**Reproduce.** Run `sha256sum -c SHA256SUMS` from this directory to verify the published files. Use a separate copy for the commands below so that the recorded outputs are retained. The recorded environment uses Python 3.14 and the package versions in `requirements.txt`. The two interval scripts need only `python-flint`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python code/validate.py
.venv/bin/python code/check_secular.py
.venv/bin/python code/check_convergence.py
.venv/bin/python code/interval_verify.py
.venv/bin/python code/interval_equilibrium.py
```

The interval checks integrate the complete causal response on two contours for five parameter sets and seven switching rates. They also enclose the equilibrium coefficient on two displaced contours. The nonlinear time evolution and equilibrium diagonalization provide floating-point comparisons. The [run manifest](results/v2/run-manifest.json) records the scripts, outputs, environment, and hashes for the server runs.

The result was filed as issue #273 on December 6, 2026. Physics Commons
accepted it that day with status **AI-checked**, following its literature and
reproduction check. The problem uses review in place of an automatic checker.
[Issue #273](https://github.com/OpenRSI-Foundation/physics-commons/issues/273) ·
[Acceptance notice](https://github.com/OpenRSI-Foundation/physics-commons/issues/273#issuecomment-7460096276)

A relaxation law or a finite-part prescription would define a separate response
quantity. [PC-6029](https://openrsi.foundation/openrsi-physics/#commons/p/PC-6029)

Contributor: Ruogu Li (DEEPCURVE, GitHub `ruoguli`), solver. OpenAI Codex assisted with the derivation, implementation, and reproduction.

## Paper files

The formal English manuscript and editable LaTeX source are in `paper/`.
From that directory, run `python3 build_pc6029.py` with pdfLaTeX and BibTeX
installed. The source bundle also includes the bibliography, figure generator,
and public supplementary materials. Broader follow-up research is recorded
as not started in [Further exploration](extensions.md).
