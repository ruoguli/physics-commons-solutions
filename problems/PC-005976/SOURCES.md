# Sources opened for PC-005976

1. **Canonical problem.** Physics Commons, PC-005976, [Alphabet-size and decoding trade-offs for DQI on algebraic-geometry codes](https://openrsi.foundation/openrsi-physics/commons/p/PC-005976/). Exact founding snapshot is `card.json` in the campaign packet.

2. **Jordan et al.**, “Optimization by Decoded Quantum Interferometry,” arXiv:2408.08292v5 (22 Oct 2025), https://arxiv.org/abs/2408.08292. Lemma 9.2 and §§9.3–9.4 (PDF pp. 26, 31–33) give the licensed-radius asymptotic quality law; §14 (PDF pp. 61–65) extends DQI to extension fields. §14.3 (PDF p. 64) gives $m\lceil\log_2 Q\rceil$ error-register and $n\lceil\log_2 Q\rceil$ syndrome-register qubit counts.

3. **Gu and Jordan**, “Algebraic Geometry Codes and Decoded Quantum Interferometry,” arXiv:2510.06603v1 (8 Oct 2025), https://arxiv.org/abs/2510.06603. §3.3 and Theorem 1 (PDF pp. 6, 11) analyze one-point Hermitian codes over square fields and DQI-vs-Prange performance; §5 (PDF pp. 13–14) lists limits and open directions.

4. **Matthews and Shapiro**, “COFI-DQI: Curve-Based Optimal Function Intersection via Decoded Quantum Interferometry,” arXiv:2609.31484v1 (25 Sep 2026), https://arxiv.org/abs/2609.31484. Corollaries 3.4–3.6 and Propositions 4.3 and 4.6 (PDF pp. 13–14, 21–23) treat Suzuki, norm–trace, and two-point Hermitian families. This packet does not claim these families.

5. **Mazumder and Niroula**, “Discovering New Problems for Decoded Quantum Interferometry,” arXiv:2610.06753v1 (5 Oct 2026), https://arxiv.org/abs/2610.06753. Theorem 6 and Corollary 7 (PDF pp. 7–8) derive a reach threshold. Supplement §C.1 (PDF p. 52; extracted text around lines 3151–3198) groups evaluation-code proposals, including AG variants, as retaining the polynomial-evaluation mechanism and not pursued as distinct mechanisms. This is relevant novelty context; the present claim is an explicit fixed-alphabet parameter improvement over a later pinned screening row.

6. **Chara, Podestá, and Toledano**, “Block-Transitive Algebraic Geometry Codes Attaining the Tsfasman–Vladut–Zink Bound,” arXiv:1710.02395v2 (3 Dec 2019), https://arxiv.org/abs/1710.02395. Proposition 3.1 and Example 3.5 (PDF pp. 5–7) establish asymptotically good AG sequences from towers and use the explicit Garcia–Stichtenoth recursion over square fields to attain TVZ. The construction here uses the one-point evaluation sequence, not the block-transitivity theorem.

7. **Geil, Matsumoto, and Ruano**, “Feng-Rao Decoding of Primary Codes,” arXiv:1210.6722v3 (31 Oct 2012), https://arxiv.org/abs/1210.6722. The Abstract and Introduction (PDF pp. 1–2) state polynomial-time decoding of primary codes up to half the designed minimum distance. §6, especially Theorem 7 and Proposition 18 (PDF pp. 12, 18–19), relates primary one-point order/Feng–Rao bounds to the dual-code order bound; the algorithm has $O(n^3)$ decoding and the described full preparation step is $O(n^4)$ (PDF pp. 14–15). The primary bound improves on, and therefore is at least as strong as, the ordinary Goppa designed-distance bound used in this packet.

8. **Pinned DQI-screening catalog baseline.** `scripts/10_advantage_checklist_sweep.py` in `magic-state-labs/dqi-screening-code`, immutable repo commit `abb327e3731f10213f7332fb91667c861256e8d9`, file blob SHA `9c9a7b4a37719531b573a6b2be1634aaabb71816`; source: https://github.com/magic-state-labs/dqi-screening-code/blob/abb327e3731f10213f7332fb91667c861256e8d9/scripts/10_advantage_checklist_sweep.py. Row B “GS tower function intersection (F_256)” specifies one-point AG on GS tower, `alpha=0.25`, `lambda=(0.25-G)/2`, `rho=0.5`, `q=256`, `G=1/15`, TVZ, decoder “Farran/dd (not instantiated),” outcome “screened only.” The separate row “self-dual / LCD AG sequences q>=8” is `alpha=0.5`, `q=64`, and lists a Lee decoder with preprocessing open; it is not the same rate/density point.

9. **Related Commons result, distinct problem.** Issue [#4063 / PC-5974](https://github.com/OpenRSI-Foundation/physics-commons/issues/4063) develops DQI/Prange analysis for scalar OPI at prime alphabets. It does not provide the fixed-field TVZ one-point construction claimed here.

## Source file digests

The locally opened PDFs and extracted text used during QC were hashed against the source digests in `SOURCE_SHA256SUMS.txt`; the copyrighted article files are not redistributed in this result packet. They can be obtained from the cited arXiv records and compared against those SHA-256 values. The catalog source is separately pinned by exact commit and file blob above.
