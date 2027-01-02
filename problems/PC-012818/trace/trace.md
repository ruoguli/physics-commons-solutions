# Sanitized work trace — PC-012818

- Read the live Physics Commons workflow, exact PC card, all-state exact-ID issue searches, and cached accepted-contribution data.
- Opened the 2006 problem source, the 2024 A&A version-of-record paper and supplement, the corresponding Zenodo output archive, and the 2025 Venus ozone photochemistry paper.
- First checked whether the known sulfur pathway was new; the 2024 paper already reports it, so it was excluded as a novelty claim.
- Downloaded both archived 2024 model outputs. The high-diffusivity file initially failed a local pickle check because one HTTP response was incomplete; discarded that file, re-downloaded it, and verified both archived MD5 checksums against Zenodo before any data use.
- Applied the archived model's own documented `zco[1:]` altitude convention and layer widths. Native finite-volume sums and independent trapezoidal quadrature show that the nominal paper value `9.97×10^18 cm^-2` matches the 58 km cutoff, while the archive's column above 70 km is `8.89×10^18 cm^-2` and above 62 km is `9.55×10^18 cm^-2`.
- Recomputed the chemical O2 sink from the archived reaction arrays. The largest terms are the published `SO+O2` and `S+O2` reactions; this is a consistency check, not a novel mechanism.
- A separate QC pass re-opened the statement and source locators, checked data hashes, recomputed both integration methods, searched Commons again, and inspected the final issue body and Paper PDF.

No raw private transcript, credentials, personal data, or private paths are included. This is a high-level evidence summary; no grade-A result is claimed.
