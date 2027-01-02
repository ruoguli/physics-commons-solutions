# Independent round-2 QC — PC-002762

Date: 2027-01-02. This is a distinct re-check of the drafted result, not a repetition of the original discovery notes.

## Exact task and source checks

- Re-fetched the live Founding Collection entry (`problem_statement.json`). It asks for one globally consistent Type IIB orientifold realizing both Fibre Inflation and poly-instanton axion quintessence, including branes/planes, tadpoles, flux, zero modes, scales and quantum-diffusion conditions. This result is explicitly only a negative result for the suggested polytope-161 candidate; it does not claim to solve the construction problem.
- Re-opened the full arXiv and JHEP published versions of Caraffi, Carta & Cicoli. Sec. 4.3 identifies polytope 161 as favourable with $h^{1,1}=3$ and says only three toric divisor classes are independent. It explicitly states that Eq. (4.26) is in the basis $\{D_3,D_4,D_7\}$. The printed cubic, transcribed into the convention $P=\int_X(t_3D_3+t_4D_4+t_7D_7)^3$, is
  $P=6t_3t_4t_7+3t_3^2t_7-3t_4^2t_7-3t_3t_7^2-3t_4t_7^2+t_7^3$.
  ArXiv v1 p. 21, Eqs. (4.26)-(4.29); published JHEP version p. 20, same Eq. (4.26). The versions agree.
- Re-opened Cicoli et al., arXiv:2407.03405, Sec. 2.1, Eqs. (2.3)-(2.5): the stated Fibre Inflation geometry is K3/T4 fibred over a $\mathbb P^1$ base. Re-opened Cicoli’s 2026 review, Sec. 3.9, Eqs. (99)-(106), describing the joint fibred-CY/Fibre Inflation/poly-instanton model. Neither the exact candidate obstruction nor this calculation appears in these checked passages.

## Manual proof check

For $F=aD_3+bD_4+cD_7$, pairing $F^2$ against the basis divisors is equivalent to one third of the gradient of the cubic:

- $F^2\cdot D_3=c(2a+2b-c)$;
- $F^2\cdot D_4=c(2a-2b-c)$;
- $F^2\cdot D_7=a^2+2ab-b^2-2ac-2bc+c^2$.

If $c\ne0$, subtracting the first pairings gives $4bc=0$, so $b=0$; adding them gives $4ac-2c^2=0$, hence $c=2a$. The final pairing then reduces to $a^2=0$, contradicting $c\ne0$. If $c=0$, the remaining equation is $a^2+2ab-b^2=0$. For $b\ne0$, its rational ratio $a/b$ would be one of $-1\pm\sqrt2$, impossible; for $b=0$, it forces $a=0$. Thus there is no nonzero rational class satisfying all three pairings. This establishes no nonzero rational class with numerical square zero, which is stronger than the integral obstruction needed for a fiber.

## Independent check of the geometric implication

Let $f:X\to C$ be a surjective morphism to a smooth complete curve, and let $p$ be a general point of $C$. Since $C$ is smooth, $p$ is Cartier and its pullback is the effective Cartier divisor $F=f^*[p]$. It is nonzero numerically: if $A$ is ample on the threefold, then $F\cdot A^2>0$. For every divisor $H$, the projection formula gives

$$F^2\cdot H=f^*([p]^2)\cdot H=0,$$

because $[p]^2=0$ on a curve. On a threefold, testing a codimension-two class against all divisor classes is precisely numerical triviality. Therefore every curve morphism would produce a nonzero rational square-zero divisor class, contrary to the calculation. The implication is sufficient for excluding a morphism to a curve. It says nothing about rational maps to curves or a fibration on a different/birational model.

## Exact replay

Environment: Python 3.14.4, SymPy 1.14.0.

Commands rerun from the packet directory:

```text
python3 reproduce.py
python3 qc_integer_enum.py
```

`reproduce.py` again prints the exact cubic and the three pairing expressions, the two case conclusions, and `VERDICT: no nonzero integral square-zero divisor class; this geometry cannot fiber over a curve`. `qc_integer_enum.py` again reports `number of simultaneous solutions: 1`, `solutions: [(0, 0, 0)]`, and `PASS (finite-box QC only; the exact symbolic proof is in solution.md)`. The enumeration over $[-30,30]^3$ is corroborating only; the manual case split is the proof.

## Scope and novelty check

The claim has been tightened to: **the specified polytope-161 threefold admits no surjective morphism to a smooth complete curve**. It does not assert that PC-2762 as a whole is resolved or that all candidate geometries fail. The exact PC-2762/PC-002762 all-state GitHub issue search returned no matching submission; the live accepted-contribution index returned no accepted item for the ID. The checked primary source, its published version, and the 2026 review do not state this exact obstruction. This is a bounded novelty audit; it is not a universal literature-priority claim.

## Packet/form checks and limitations

- Replaced the old unpadded-heading draft with the current issue body form seen on recent solution issues: Problem; Which open part does this address?; Earlier submissions this builds on; Result; Claim; Checker verdict; Materials; AI trajectory; Sources used; Tools used; AI models and settings; Harness; Approximate AI working time; Contributors; Notes; Confirmation; Credit consent.
- Replaced the placeholder with the authorized standard contributor line and included the standing-authorized credit consent boxes.
- The issue draft has a coordinator insertion point for the immutable public materials URL. No repository commit/permalink was made by this solver; the parent coordinator is handling the authorized publication step.
- No Commons checker exists for this Founding Collection expert-review problem. The local scripts are exact symbolic replay and supplementary finite enumeration, not an official checker.
- The final title/result/limitations and Paper Preview now use the same no-curve-morphism scope. The PDF was regenerated from the updated TeX.
