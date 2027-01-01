# PC-010233 — partial result

An explicit injective radius-three automorphism of the full two-sided binary shift is nonpermutive in every one of its seven local coordinates. The result answers the auxiliary existence question in Cuezva (2026), §6; it does not settle the full generation conjecture.

## Reproduce

Run the exact local-rule replay and the separate sequence-level check with Python 3.

```bash
python3 verified_rule.py
python3 independent_qc.py
```

The saved outputs are `verified_rule_output.txt` and `independent_qc_output.txt`. The Paper preview is `paper_preview.pdf`, with source `paper_preview.tex`. The full derivation and scope limits are in `PARTIAL_RESULT.md`; novelty and issue searches are in `novelty_check.txt`.

## Sources

The primary mathematical sources and exact section locators are listed in `PARTIAL_RESULT.md`: Cuezva (2026), §§2–6, and Arai (2016), §4, Proposition 7.
