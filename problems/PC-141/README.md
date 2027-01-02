# YM-C9 partial result: SU(3) character-score gap and central-label tail

This packet proves a uniform large-coupling score gap for every irreducible representation of the one-plaquette SU(3) Wilson weight. It also proves a volume-uniform high-label first-moment tail bound for the central crossing label in the stated diagonal-reflection common-core interpolation.

The result leaves finite low-label endpoint stability open. It does not prove the fixed-coupling free/periodic limit in YM-C9 or a Yang–Mills mass gap.

## Files

- [Detailed proof](PROOF.md)
- [Paper preview source](PAPER_PREVIEW.tex) · [PDF](PAPER_PREVIEW.pdf)
- [Novelty audit](NOVELTY.md)
- [Sources and locators](SOURCES.md)
- [Quality-control record](QC.md)
- [Issue draft](ISSUE_DRAFT.md)
- [Work log](log.md)
- [Checker status](check_output.txt)

## Reproduction

There is no checking program for PC-141. The claim is analytic and is intended for written review. To rebuild the paper preview with a TeX distribution, run:

```sh
pdflatex -interaction=nonstopmode -halt-on-error PAPER_PREVIEW.tex
```

The PDF is a presentation copy of the proof in `PROOF.md`. No numerical experiment is used as evidence for the universal theorem.

## Status

Prepared locally on 2027-01-02. Not submitted. The public materials URL and consent checkboxes remain pending. The bounded novelty audit includes the accepted PC-141 #8985 packet and Park's 2026 preprint. The Osterwalder–Seiler full text was inaccessible, but no novelty claim here depends on it.
