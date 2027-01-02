# Independent QC — PC-012899

## Verdict

**GO — partial result.** The two explicit arbitrary-fiducial SU(2) orbit families below are proved and computationally checked. The broad classification requested by the card remains open. No public artifact was created or changed.

## Scope re-read

The canonical card asks for structural criteria for time-homogeneous system-only GKSL embeddings of coherent-state measure-and-prepare channels. It distinguishes standard highest-weight SU(2) coherent states and other families. Accepted issues #6585 and #11034 cover symmetric and rectangular highest-weight orbits. The live card's spin-1 principal-log example concerns the conventional highest-weight orbit; it is not the polar seed `|1,0>` used below. The arbitrary-fiducial definition and resolution of unity are explicitly given in Matsumoto (2012), Sec. 3.2, Eqs. (16)–(22).

## Independent mathematical checks

1. **POVM normalization.** For either fiducial, Haar averaging its rank-one projector commutes with the irreducible spin representation. Schur's lemma makes the average scalar; its trace is one, so the scalar is `I/(2j+1)`. Therefore the displayed orbit measurement is normalized.
2. **Integer polar seed.** `|j,0>` has zero expectation of every vector component. Covariance gives `Tr(P_n J_a)=0` at every direction, so `Phi(J_a)=0` for each nonzero `J_a` when integer `j>=1`. The channel has a kernel and cannot be a finite-dimensional exponential. Independently, the zonal overlap kernel is `P_j(cos theta)^2`; Funk–Hecke and the DLMF Gaunt formula give `lambda_L=(2j+1)(j j L;0 0 0)^2`. Parity makes every odd L vanish, while the cited factorial expression is strictly positive for all even `L<=2j`. Summing multiplet dimensions gives rank `(j+1)(2j+1)`.
3. **Full-rank `j=3/2,m=1/2` seed.** Exact Wigner-3j coefficients give distinct positive eigenvalues `(1,1/15,1/5,9/35)`. If an embedding generator existed, it would commute with the channel; its SU(2) twirl remains GKSL. The distinct irreducible channel eigenspaces force scalar action after twirling. The real trace of the original generator on each Hermitian block and the determinant of its exponential fix each scalar to `log(lambda_L)`, so there is no logarithm-branch freedom. Exact Choi recoupling gives the K=1 row `(1/4,11/20,1/4,-21/20)`, hence `20 gamma_1=log(5^5 7^21/3^53)<0`; the strict inequality is an integer comparison. The K=1 Choi space is orthogonal to `vec(I)`, so this violates the conditional-positivity requirement for GKSL generators.

## Reproduction

Commands run from the packet directory:

```bash
python3 -B verify_spin1.py
python3 -B verify_fullrank_seed.py
bash build_check_output.sh
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp paper_preview.tex
sha256sum -c SHA256SUMS
```

Both exact prior issue checkers were also re-run: #6585's 16 test rows pass, and #11034 ends `PASS column products, collision tests, 15 radial projections and exact log cancellation`. The current scripts verify exact rational spectrum/rank values for integer `j=1..30`, independent Legendre quadrature for `j=1..12`, direct spin-1 POVM normalization and null vectors, the exact spin-3/2 multiplet spectrum, six-j coefficients against exact projectors, the strict sign witness, and an independent direct conditional-Choi eigenvalue calculation. Finally, a separate spherical quadrature reproduces the full spin-3/2 spectrum within `2.65e-15` resolution error.

Complete commands and outputs are in `check_output.txt`. The regenerated one-page PDF is `paper_preview.pdf`; `SHA256SUMS` covers the exact issue draft and primary result files.

## Novelty boundary

The broad arbitrary-fiducial orbit construction is established prior literature, and the conventional highest-weight channel spectrum is treated in Brody, Graefe, and Melanathuru (2026), Sec. III, Eqs. (17)–(33). The present mathematical claims are the all-integer polar-fiducial unread-channel spectrum/rank/no-go and the distinct, full-rank spin-3/2 `m=1/2` conditional-Choi obstruction. The exact accepted Commons scopes in #6585 and #11034 are highest-weight symmetric/rectangular representations. Canonical phase-space and universal projective-tomography papers (arXiv:2406.19628 and 2511.07369) were read; they do not analyze this arbitrary-fiducial SU(2) channel. No claim of exhaustive literature priority is made.

## Limits and remaining work

There is no official checker. The general arbitrary-fiducial classification, half-integer polar seeds, other `m` values, nonrectangular SU(d) families, SU(1,1), and other phase-space POVMs remain unresolved. Novelty is a partial-family claim bounded by the sources and accepted issue packets listed in `novelty_and_sources.md`.
