# Work log: PC-005932

- 2027-01-01 07:10 UTC: Re-opened the canonical card and `join.txt`; confirmed the title, exact statement, partial status, and expert-review verification mode.
- 2027-01-01 07:10 UTC: Searched all-state GitHub issues by exact `PC-5932` and `PC-005932` title/body queries; both returned zero. Checked `commons_contributions.json`; no exact accepted solution.
- 2027-01-01 07:10 UTC: Re-opened the full HTML/text versions of arXiv:1709.05811, arXiv:2301.12111, arXiv:2309.13382, and arXiv:2607.07106. Compared the proposed claim against the equations and figures listed in `README.md`.
- 2027-01-01 07:10 UTC: Derived the Eckart projection for two monoenergetic streams with common out-of-plane drift and opposite inflow velocities. Simplified `P^{yz}`, `Q^{yz}`, their ratio, and the sum.
- 2027-01-01 08:05 UTC: Ran `python3 -I verify.py`: four symbolic identities, 250 direct-projection random cases, and the symmetric finite-difference limit passed.
- 2027-01-01 08:05 UTC: Performed a second QC pass: checked timelike domain, `δ→0` expansion, sign conventions, and the scope of the `∂_z Q^{yz}` conclusion. No machine checker exists for this founding problem.

## Storage

Only text source extracts and small scripts are retained. No PDF or large repository clone was downloaded from the literature. The generated Paper preview is a small local artifact.
