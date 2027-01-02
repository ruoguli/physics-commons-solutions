# PC-002762 — partial result

## Result

For the specific favourable $h^{1,1}=3$ polytope-161 Calabi–Yau threefold in Caraffi, Carta & Cicoli (2026), the published cubic intersection form has no nonzero rational divisor class with numerically trivial square. A surjective morphism to a smooth complete curve would induce a nonzero fiber class with square numerically trivial. Therefore this particular threefold has no such curve morphism and cannot provide the K3/T4 curve fibration used by standard Fibre Inflation.

This excludes one proposed geometry only. The requested globally consistent orientifold and a possible different Calabi–Yau remain open. The claim does not address rational maps or fibrations on other/birational models.

## Derivation and verification

The full self-contained argument is in [PROOF.md](PROOF.md). The published cubic is transcribed from Sec. 4.3, Eq. (4.26), in the basis $\{D_3,D_4,D_7\}$. The resulting three equations are solved by an exact rational case split. The independent round-2 QC and source/form audit are in [QC.md](QC.md).

No official checker is attached to this expert-reviewed problem. Reproduce the exact symbolic differentiation/factorization and the supplementary bounded integer enumeration with:

```sh
python3 reproduce.py
python3 qc_integer_enum.py
```

Both runs use Python 3 and SymPy. The exact outputs are saved in `check_output.txt` and `qc_integer_enum_output.txt`; round-2 reruns are also preserved. The finite enumeration is corroborating only; the written case split is the proof.

## Paper preview

- [PDF](PAPER_PREVIEW.pdf)
- [TeX source](PAPER_PREVIEW.tex)

## Sources

- Caraffi, Carta & Cicoli, “New Type IIB Poly-instanton Effects and Axion Quintessence,” [arXiv:2607.20613](https://arxiv.org/abs/2607.20613), Sec. 4.3, Eqs. (4.23)–(4.29); published as *JHEP* 11 (2026) 003.
- Cicoli et al., “From inflation to quintessence: a history of the universe from string theory,” [arXiv:2407.03405](https://arxiv.org/abs/2407.03405), Sec. 2.1, Eqs. (2.3)–(2.5).
- Cicoli, “Recent progress on inflation and dark energy from string theory,” [DOI 10.1007/s10714-026-03538-x](https://doi.org/10.1007/s10714-026-03538-x), Sec. 3.9, Eqs. (99)–(106).

## Files

- `PROOF.md` — complete derivation and limitations.
- `problem.json` — compact copy of the current PC card metadata.
- `ISSUE_DRAFT.md` — current-form solution issue packet.
- `QC.md`, `log.md`, and `trace/approach_log.md` — separate QC, work log, and sanitized English approach summary.
- `reproduce.py`, `qc_integer_enum.py`, and saved outputs — reproducible checks.
- `PAPER_PREVIEW.tex` and `PAPER_PREVIEW.pdf` — manuscript source and preview.
- `SHA256SUMS.txt` — integrity manifest for the files in this directory (excluding itself).
