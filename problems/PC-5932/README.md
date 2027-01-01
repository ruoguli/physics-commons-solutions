# PC-005932: exact two-stream Eckart special case

This packet gives an exact local two-stream calculation for the `yz` heat-flow and projected-pressure stresses in a cold monoenergetic counter-stream model. It derives `Q^{yz}/P^{yz}=-(1+delta^2 w^2/(1-v^2))`, hence `1<|Q/P|<2` when both terms are nonzero, and shows cancellation of the leading terms at a smooth symmetric crossing.

It is a modest partial result. It does not solve the kinetic PIC problem, determine a high-magnetization threshold, or identify the orbit-resolved reconnection electric field.

## Reproduce

```sh
python3 -I verify.py
```

Expected checks include 4/4 symbolic identities, 250/250 direct projections, and the symmetric-limit derivative check. See `PARTIAL_RESULT.md` for the derivation and `PAPER_PREVIEW.tex`/`.pdf` for the manuscript preview. `trace/trajectory.md` is an English sanitized trajectory summary.

Public review issue: pending at the time of this commit.
