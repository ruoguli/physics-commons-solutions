# PC-001286

{
  "id": "PC-001286",
  "no": 1286,
  "title": "Quantum-enhanced comparison of optical clocks over a long fibre network",
  "summary": "Can entangled clocks in distant laboratories, linked by long optical fibres, compare their frequencies more precisely than the same clocks without entanglement?",
  "statement": "Optical clocks read out frequency as the phase that an atomic superposition accumulates relative to a probe laser, and phase-stabilized optical fibre can give clocks in different laboratories a common probe or frequency reference. If the clock atoms or ions at two or more sites share an entangled state, a joint readout can estimate a non-local quantity, such as the difference of their transition frequencies, with lower uncertainty per interrogation than unentangled clocks allow, approaching the Heisenberg limit. This has so far been shown only for two single-ion Sr+ clocks about 2 m apart in one laboratory, entangled through a short photonic fibre link and probed by one shared laser. As the separation grows, fibre loss at the ions' emission wavelength slows heralded entanglement, and every site needs a phase-coherent probe. How can entanglement be distributed through a fibre network between clocks in separate, distant laboratories and read out so that the frequency comparison keeps a demonstrated precision gain? A solution is an experimental demonstration in which clocks at sites linked by long (kilometre-scale or deployed) fibre measure their frequency difference with smaller statistical uncertainty than the same clocks reach without entanglement for the same number of interrogations, reporting the entanglement rate, fidelity and time overhead.",
  "field": "atomic_molecular",
  "sub": "precision-measurement",
  "also": [
    "quantum_information",
    "optics_photonics"
  ],
  "tags": [
    "optical clocks",
    "frequency transfer",
    "distributed metrology",
    "remote entanglement"
  ],
  "type": "construction",
  "status": "partially_resolved",
  "recently_solved": false,
  "year": 2022,
  "evidence": "E3",
  "tier": "research_frontier",
  "checked": "2026-11-30",
  "sources": [
    {
      "title": "Measuring the stability of fundamental constants with a network of clocks",
      "venue": "EPJ Quantum Technology",
      "year": 2022,
      "url": "https://doi.org/10.1140/epjqt/s40507-022-00130-5",
      "role": "posed"
    },
    {
      "title": "Multiplexed ion-ion entanglement over $1.2$ kilometer fibers",
      "venue": "Phys. Rev. Lett. 137, 020803 (2026)",
      "year": 2026,
      "url": "https://arxiv.org/abs/2510.20392",
      "role": "progress"
    },
    {
      "venue": "Nature",
      "year": 2022,
      "url": "https://arxiv.org/abs/2111.10336",
      "role": "progress"
    },
    {
      "title": "Quantum Protocols for Time Synchronisation and Distribution: A Critical Assessment",
      "venue": "EPJ Quantum Technology",
      "year": 2026,
      "url": "https://arxiv.org/abs/2604.10243",
      "role": "restated as open"
    },
    {
      "venue": "Optica",
      "year": 2026,
      "url": "https://tf.nist.gov/general/pdf/3351.pdf",
      "role": "survey"
    }
  ],
  "verification": "expert",
  "needs_data": true,
  "still_open": "How can entanglement be distributed through a fibre network between clocks in separate, distant laboratories and read out so that the frequency comparison keeps a demonstrated precision gain?",
  "still_open_source": {
    "url": "https://arxiv.org/abs/2604.10243",
    "locator": "Sec. 2.5, Quantum Network of Clocks"
  },
  "settled": [
    {
      "text": "The two-node Sr⁺ experiment measures a nonlocal frequency difference with reduced uncertainty over lab-scale separation. The preprint appeared in 2021 and the journal paper in 2022.",
      "url": "https://arxiv.org/abs/2111.10336",
      "locator": "Discussion, final paragraph"
    }
  ],
  "difficulty": 3,
  "entry_point": "Model the achievable precision gain versus fibre length including loss, entanglement rate, fidelity and dead time for a frequency-converted ion link.",
  "importance": 2,
  "importance_why": "Distributing and using entanglement between distant clocks would enable quantum-enhanced clock networks for geodesy and fundamental physics tests."
}