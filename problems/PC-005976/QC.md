# Independent QC — PC-005976 scoped Q=49 result

Date: 2027-01-02. Verdict: **GO as an exact-density Q=49 sufficient construction at the specified point, with a strictly scoped formula-level reference to the pinned Q=256 catalog row.** This does not establish a global minimum alphabet or the card's full reversible resource comparison. No official checker is registered.

## Independent arithmetic replay

I re-derived the baseline and score directly from the displayed inputs, separately from the verifier implementation. At $R=1/4$ and $\rho=24/49$,
\[
R+(1-R)\rho=\frac14+\frac34\frac{24}{49}=\frac{121}{196},
\qquad T=\frac{121}{196}+\frac1{20}=\frac{327}{490}.
\]
For $\lambda=1/24$, the two terms inside the DQI square are $\sqrt{25/1176}$ and $\sqrt{23/49}$. Expanding their sum squared gives
\[
\frac{25}{1176}+\frac{23}{49}+2\sqrt{\frac{25}{1176}\frac{23}{49}}
=\frac{577+20\sqrt{138}}{1176}.
\]
The margin over $121/196=726/1176$ is $(20\sqrt{138}-149)/1176$. To prove it exceeds $1/20$, reduce to $100\sqrt{138}>1039$ and square positive sides: $1{,}380{,}000>1{,}079{,}521$. The exact inequality passes. Direct high-precision evaluation gives score $0.690430954497801541$ and margin $0.073084015722291337$.

The generic inversion of the quality law gives required radius $0.032349916236582212$. At decoder-code rate $3/4$, the square-field TVZ sufficient radius is $\lambda_q=(1/4-1/(q-1))/2$, so the strict cutoff is $q>6.396649195447585$. The first prime power above it is 7. For q=7 the radius is $1/24$, the decoder code's degree fraction is $11/12$, its limiting rate is $11/12-1/6=3/4$, and its Goppa relative distance bound is $1/12$. A 24-element subset of F49 gives exact density $24/49$ at each length. The prime powers q=2,3,4,5 have nonpositive distance at rate 3/4.

The verifier's separate high-precision Decimal evaluation of the pinned catalog radius $11/120$ at $\rho=24/49$ gives score $0.780161398076735030$ and margin $0.162814459301224826$. This is expressly only the same-density reach-law comparison requested: the pinned Q=256 row was screened at $1/2$, and $24/49$ cannot equal $k/256$ for integer $k$. It is not an exact-density Q=256 construction. The candidate Q=49 margin itself is independently certified by the exact radical inequality above.

## Construction and source audit

The q=7 tower uses $a_i=\lfloor 11M_i/12\rfloor$ and $g_i/M_i\to1/6$. This yields primary code rate 3/4 and Goppa distance at least asymptotically $M_i/12$. Geil–Matsumoto–Ruano, Abstract/Introduction and §6 (Theorem 7, Proposition 18), provides polynomial-time primary one-point decoding through half its primary bound; the source states that this bound improves on Goppa. Therefore the selected sequence $\ell_i=\lfloor(M_i-a_i-1)/2\rfloor$ is within the cited decoding radius. The construction is an asymptotic sufficient certificate; theorem applicability to the precise tower/order-bound convention remains an expert-review item.

The comparator source is `scripts/10_advantage_checklist_sweep.py` in `magic-state-labs/dqi-screening-code`, pinned at commit `abb327e3731f10213f7332fb91667c861256e8d9` and script blob `9c9a7b4a37719531b573a6b2be1634aaabb71816`. It lists “GS tower function intersection (F_256),” alpha 0.25, radius `(0.25-G)/2`, density 0.5, q=256, G=1/15, TVZ, decoder “Farran/dd (not instantiated),” and “screened only.” The exact density caveat is repeated in the proof, novelty audit, issue draft, TeX, and README.

## Limits and final pass

- The published DQI law, TVZ tower result, and Feng–Rao decoding theorem are cited inputs; the scalar verifier does not re-prove them.
- The Q=256 comparison substitutes the pinned row's listed rate/radius at rho=24/49, but this density is not realizable by exact equal-size subsets over F256. No constructive Q=256 point at that density is claimed.
- Q=49 uses 6 qubits per symbol, giving a 7.5M error-plus-syndrome data-register subtotal at rate 1/4. The Q=256 formal subtotal is 10M. These are data registers only, not reversible gate or peak-workspace estimates.
- No alphabet lower bound over all AG/subfield-subcode families is proved.
- Exact challenge/duplicate scan and source pin are documented in `NOVELTY.md` and `SOURCES.md`. The current issue fields and examples were checked. Consent boxes in the issue draft reflect the repository owner’s explicit standing authorization for this submission.
- The TeX/PDF preview is generated from the updated Q=49 proof. The independent reviewer should verify the cited theorem’s applicability to the stated tower/order-bound convention.
