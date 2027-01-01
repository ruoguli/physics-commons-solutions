# PC-003181: transient parity-violation spectrum audit

This packet contains a bounded partial result for **PC-003181**, not a full inflationary viability proof.

- `RESULT.md`: precise claim, limitations, and source scope. `ORIGINAL_STATEMENT.md` preserves the exact card statement; `selection.tsv` records the live eligibility row.
- `reproduce.py`: standard-library reproduction of Eq. (3.4), finite-difference QC, PTA-bin averages, retuning, and conditional BBN integral.
- `verification.txt`: captured output.
- `novelty.md`: claim-by-claim comparison against opened papers and exact Commons issue data. `issue_search_padded.json` and `issue_search_unpadded.json` preserve the all-state search results.
- `log.md`: English work log.
- `trace/summary.md`: English redacted procedural trace summary (not a raw transcript).
- `PAPER_PREVIEW.tex` / `PAPER_PREVIEW.pdf`: paper-preview manuscript.
- `ISSUE_DRAFT.md`: current solution-form draft for coordinator review; the materials URL must be replaced by the repository commit after publication.

Run:

```bash
python3 reproduce.py
```

The calculation uses the published Tasinato Eq. (3.4), the PTA central values quoted in Tasinato Eq. (3.5) and Figueroa et al., and the Figueroa Supplement Eqs. (S.8)–(S.9). The retuned pair is a narrow extension and leaves scalar consistency, reheating transfer details, stability, and a full PTA likelihood open.
