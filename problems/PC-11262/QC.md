# Independent QC — PC-011262

## Verdict

**GO for a bounded partial result**, subject to the scope limits in `DERIVATION.md`. The result is an analytic consequence of the exact cold relation printed in the primary source, independently re-derived and numerically checked. It does not claim completion of the thermal-correction problem.

## QC steps

1. Re-opened the canonical card and current `join.txt`; confirmed that the card asks for the near-90-degree process/scaling and lists the large-K thermally corrected dispersion as an entry point.
2. Re-read the full Yerger HTML/text around §§4.3, 5.2.1-5.2.2 and 6.4.3-6.4.5. Verified Eq. (39a), the measured high-K index approximately `-4`, and exact Eq. (69). The paper does not provide the cubic, the `u^(1/3)` scaling, or a thermal calculation.
3. Re-derived the resonance equation, cubic, small-u scaling, Jacobian, and delta-function rate independently from the displayed equations. Checked the limiting condition `u << beta^(-1/2)` where `K >> sqrt(beta)`.
4. Checked the nearest accepted packet (#8673 / PC-014710) at pinned commit `a3de63229081385bf4865c00365472431e96e454`. Its implementation multiplies the numerator by the empirical `alpha_w=0.23`; that is distinct from the unscaled Eq. (69) printed in Yerger and has a different small-u exponent.
5. Ran:

```text
python3 /opt/solution_campaign_20270101/round7/PC-011262/verify_asymptotic.py
```

The saved output reports, at beta=100 and u=1e-7, exact Eq. (69) `K=999.966666667`, `K/Kasy=0.999966667`, `|D'|/u=2.99980001`, cubic residual `1.35e-10`; the alpha=4 fitted exponent approaches `1/3`. The c=0.23 rescaled comparison approaches exponent `3`.

## What remains unchecked

- No official checker exists for this card.
- No warm Vlasov-Maxwell thermal dispersion solve was attempted; that remains open.
- No nonlinear PIC or resonance-broadening simulation was attempted.
- The scalar tail assumption `S(K)~K^-4` abstracts away oblique polarization/Bessel factors; the result is conditional on that tail.
