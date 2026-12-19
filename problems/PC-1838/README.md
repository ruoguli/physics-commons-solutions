# PC-1838: Kinetic concentration at the Dirac endpoint

An explicit sequence of Slater determinants refutes the low-kinetic endpoint
in the archived registered statement. A companion proof recovers that endpoint
under density-weighted control of the kinetic excess.
[Counterexample](COUNTEREXAMPLE.md) · [Corrected bound](BOUND.md)

Repository contact is Ruogu Li (DEEPCURVE). [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

## Results

- At each fixed spin multiplicity $q\ge 1$, the determinants have $u\to0$
  and $R=1$ on sets whose density weight tends to one. Their normalized
  negative indirect energy tends to the Coulomb self-energy of the unit cube.
  Its analytic lower bound exceeds $0.94$, while $C_D(q)\le C_D(1)<0.9375$.
  This contradicts the registered inequality.
- Controlling $w=\int(\sqrt R-1)_+\,d\mu$ gives a uniform bound
  $E_{\mathrm{ind}}\ge -I F_q(u+w)$ for arbitrary admissible states at fixed $q$.
  The proof gives a continuous nondecreasing $F_q$ with $F_q(0)=C_D(q)$ and
  $F_q(s)=L$ for $s\ge1$, where $L$ is a valid density-only Lieb–Oxford
  constant. It establishes existence without an explicit error rate. Filled
  Dirichlet boxes attain the Dirac limit. The counterexample shows that
  substituting $R^p$ for $\sqrt R$ in $w$ fails for every $0<p<1/2$.

## Notation and scope

The states are normalized antisymmetric $H^1$ wavefunctions for $N\ge1$
particles in three spatial dimensions with $q$ spin states. Write $\rho$ for
the spin-summed one-particle density and $T_\Psi$ for the corresponding kinetic
density, the marginal of the squared first-particle gradient multiplied by
$N$, with unit prefactor. The indirect energy $E_{\mathrm{ind}}$ is the
expectation of $\sum_{i<j}|x_i-x_j|^{-1}$ minus the Hartree energy
$\frac12\iint\rho(x)\rho(y)|x-y|^{-1}\,dx\,dy$. Set

$$
K_q=\frac35\left(\frac{6\pi^2}{q}\right)^{2/3},\qquad
C_D(q)=\frac34\left(\frac6{\pi q}\right)^{1/3},\qquad
R=\frac{T_\Psi}{K_q\rho^{5/3}}\quad(\rho>0),
$$

$$
I=\int\rho^{4/3},\qquad
d\mu=I^{-1}\rho^{4/3}\,dx,\qquad
u=I^{-1}\int |\nabla\rho|.
$$

Take $R=0$ on the zero-density set, which has zero $\mu$ weight. In the
archived statement the second branch of the registered inequality would
imply $-E_{\mathrm{ind}}/I\le\int f(R)\,d\mu+b(u)$, with $f$ bounded,
$f(1)=C_D(q)$, and $b(u)\to0$ as $u\to0$. These properties suffice for
the contradiction. The source record identifies the archived version by its file hashes.
[Physics Commons problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-1838) · [Source record](source_manifest.json)

## Public review

On December 14, 2026, Physics Commons upheld the challenge. The maintainers
confirmed the counterexample to the archived inequality and checked the
companion proof of the Dirac endpoint under square-root kinetic excess
control. [Challenge decision](https://github.com/OpenRSI-Foundation/physics-commons/issues/302#issuecomment-7701985315)

On December 15, 2026, Physics Commons announced that the revised statement was
live, the former Lean checker had been retired, and new submissions would be
judged by expert review. The explicit quantitative lower bound in the revised
problem remains open. [Update announcement](https://github.com/OpenRSI-Foundation/physics-commons/issues/302#issuecomment-7735529693)

## Verification and reproduction

The Slater construction, the Coulomb integral derivation, and the corrected
many-body bound are written proofs. Lean checks five supporting scalar
lemmas, including the strict constant comparison and the limiting
contradiction conditional on the trial-state estimates.
[Lean source](verification/ScalarChecks.lean) · [Lean output](results/scalar_lean_output.txt) · [Verification record](results/scalar_lean_replay.json)

Install [elan](https://github.com/leanprover/elan), then run these commands
from this problem's directory. The project uses Lean 4.35.0 and pins Mathlib
and its dependencies. The first command downloads dependencies and cached
build artifacts as needed. The project uses only public Lean libraries.

```sh
cd verification
lake exe cache get
lake env lean -j 1 ScalarChecks.lean
```

From this problem's directory, reproduce the independent numerical checks
with Python 3. They check orthogonality, density variation, interface kinetic
energy, and the cube integral. The proof uses an analytic lower bound for the
cube energy. [Numerical output](results/counterexample_checks.json)

```sh
python3 -I scripts/verify_counterexample.py
```

Run `sha256sum -c SHA256SUMS` from this problem's directory to check the
publication files. The research used OpenAI Codex with `gpt-6.2-sol`. The work log
records the verification and source access. [Work log](log.md) · [Licensing](LICENSE_NOTE.md) · [Further exploration](extensions.md)
