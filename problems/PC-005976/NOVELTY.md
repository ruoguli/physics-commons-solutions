# Novelty and scope audit — PC-005976

Date: 2027-01-02.

## Contribution compared with literature and the pinned catalog

| Claim component | Classification | Evidence / comparison |
|---|---|---|
| Square-field TVZ codes from the explicit Garcia--Stichtenoth tower | Published | Chara–Podestá–Toledano, arXiv:1710.02395v2, Proposition 3.1 and Example 3.5. No new code construction is claimed. |
| Polynomial-time primary one-point AG decoding to half the primary Feng--Rao bound | Published | Geil–Matsumoto–Ruano, arXiv:1210.6722v3, Abstract/Introduction and §6. Their primary Feng--Rao bound improves on Goppa. No new decoder is claimed. |
| DQI quality law and extension-field formulation | Published | Jordan et al., arXiv:2408.08292v5, Lemma 9.2 and §14; reach threshold also in Mazumder–Niroula, arXiv:2610.06753v1, Theorem 6. |
| One-point GS tower catalog row at optimizer rate 1/4, catalog density 1/2, and Q=256 | Catalogued candidate, screened only | Pinned repository commit `abb327e3731f10213f7332fb91667c861256e8d9`, script blob `9c9a7b4a37719531b573a6b2be1634aaabb71816`. Row B lists alpha .25, `(0.25-G)/2`, rho .5, q 256, G=1/15, TVZ, and “Farran/dd (not instantiated).” |
| Q=49, R=1/4, exact rho=24/49, primary one-point Feng--Rao instantiation, and strict DQI-over-Prange margin >0.05 | Scoped construction/result | Exact sets of size 24 exist over F49. The score is `(577+20 sqrt(138))/1176`; exact margin proof appears in `PROOF.md` and `verify.py`. |
| Comparison to pinned Q=256 row at rho=24/49 | Formula-level, density-matched reference | The row's listed rate/radius are substituted into the DQI law at rho=24/49. Q=256 exact equal-size sets cannot realize that density, and the row was catalogued at rho=1/2. It is not claimed to be an exact-density Q=256 construction. |
| Global smallest alphabet across AG/subfield-subcode families or exact reversible-resource optimum | Open | No family-wide lower bound and no reversible decoder implementation are proved. |

## Issue and Commons checks

- Exact all-state issue searches for `PC-005976` and `PC-5976` returned no matching issue on 2027-01-02.
- The accepted contribution export (49,769,464 bytes, SHA-256 `8dfd7590e5614bb9c6ea214634bb51ed25993b568f081234bb7ddde54e9b1cc4`) contained no solution mentioning either identifier. The temporary export was removed after scanning.
- `find.py --show PC-5976` lists no accepted result.
- Related issue #4063 is for PC-5974 and a distinct scalar OPI regime. It is not a prior construction for PC-005976.

These checks support the scoped Q=49 construction and the stated formula-level catalog comparison; they do not establish global novelty or global optimality.
