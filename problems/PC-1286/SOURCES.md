# Sources and novelty map

1. **Physics Commons PC-001286 card** — https://openrsi.foundation/openrsi-physics/commons/p/PC-001286/ . Open part: demonstrate a kilometre-scale/deployed-fibre entangled clock comparison with a precision gain, reporting rate, fidelity and overhead.
2. **Nichol et al., A quantum network of entangled optical atomic clocks**, arXiv:2111.10336 / Nature 609 (2022), full HTML https://ar5iv.labs.arxiv.org/html/2111.10336 . Main text: 2 m network and near-factor-4 shot enhancement; Methods §G gives the uncertainty model; Methods §F reports mean entanglement generation about 9 ms; conclusion compares to ~500 ms clock probes.
3. **Cui et al., Multiplexed ion-ion entanglement over 1.2 kilometer fibers**, arXiv:2510.20392 / PRL 137, 020803 (2026), full HTML https://ar5iv.labs.arxiv.org/html/2510.20392 . Main text Fig. 4 and paragraph: 1.2 km, rate 0.011 s^-1, fidelity 95.9 +/- 1.5%, 4.59-fold multiplexing efficiency.
4. **Krelina et al., Quantum Protocols for Time Synchronisation and Distribution: A Critical Assessment**, arXiv:2604.10243v2, full HTML https://ar5iv.labs.arxiv.org/html/2604.10243 . §2.5 states that long-distance entangled clock-network scaling beyond proof of principle remains a goal.

## Novelty gate

- `already published`: the 2 m per-shot enhancement and the 1.2 km transport rate/fidelity are published in items 2 and 3.
- `independent extension`: the serial wall-clock inequality `G_wall <= 4*T_R/(T_R+tau_g)` and its application to the 1.2 km rate are derived here; the checked papers report shot enhancement or link generation, but do not state this combined time-normalized no-advantage bound for the clock comparison.
- `routine recalculation`: numerical values `tau_g=90.9091 s`, `G_wall<=0.0218797` at `T_R=0.5 s`, and threshold `r_g>2/3 s^-1` follow directly from the new inequality and published numbers.
- `unresolved`: any pipelined, stored-state, frequency-converted or repeater-assisted architecture; same-number-of-interrogations comparison requested by the card.
