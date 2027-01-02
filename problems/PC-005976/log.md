# Work and correction log — PC-005976

Date: 2027-01-02. This packet was prepared locally for expert review. No issue was filed and no repository commit was created or pushed.

The initial Q=64, rho=1/2 candidate imposed an unnecessary exact-half-density restriction. At q=7 the TVZ radius already clears the target, and Q=49 supports exact 24-element sets, so the card's specified density can be rho=24/49. The final packet therefore uses R=1/4, rho=24/49, Q=49, lambda=1/24. Its exact DQI score is `(577+20 sqrt(138))/1176`, and its exact margin over Prange is `(20 sqrt(138)-149)/1176 > 1/20`.

The q=7 tower uses degree fraction 11/12 because its genus-to-length ratio tends to 1/6 and the desired primary decoder-code rate is 3/4. This yields a Goppa distance lower bound 1/12 and a primary one-point Feng–Rao decoding radius 1/24. `verify.py` checks the score, margin, and sufficient q cutoff with exact rational inputs and high-precision Decimal operations.

The pinned catalog row is fixed at Q=256, R=1/4, lambda=11/120 and catalog density rho=1/2. It is evaluated at rho=24/49 for a formula-level reach-law comparison only; because 24/49 is not k/256 for integer k, the row cannot be an exact-density equal-set instance over F256. This caveat appears in PROOF, NOVELTY, QC, README, and ISSUE_DRAFT. No same-density constructive Q=256 claim, global alphabet minimum, or full reversible-resource optimum is made.

The pinned catalog sources are repository commit `abb327e3731f10213f7332fb91667c861256e8d9` and script blob `9c9a7b4a37719531b573a6b2be1634aaabb71816`. Source theorem locators and digests are in `SOURCES.md` and `SOURCE_SHA256SUMS.txt`. The exact primary Feng–Rao order-bound convention remains a theorem-level item for expert review; no official card checker exists.
