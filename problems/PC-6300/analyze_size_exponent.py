"""Test residual size exponents against measured corrected energies."""

import json
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import chi2

from validate_direct import digest
from validate_residual import linear_statistics

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
EXPONENTS = (0.0, 0.01, 0.05, 0.1, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, 4.0)


def fixed_exponent(rows, exponent):
    sizes = np.array([row["N"] for row in rows], dtype=float)
    energies = np.array([row["energy"] + row["corrections"]["HNC"] for row in rows])
    errors = np.array([row["se"] for row in rows])
    log_ratio = np.log(sizes / min(sizes))
    # For p > 0 this is just a change of basis in the constant-plus-power fit.
    # The p -> 0 limit has a nonsingular design and need not have a finite intercept.
    x = -np.expm1(-exponent * log_ratio) / exponent if exponent else log_ratio
    design = np.column_stack((np.ones_like(x), x))
    weights = np.linalg.pinv(design / errors[:, None]) / errors
    anchor, coefficient = weights @ energies
    if exponent:
        intercept_weights = weights[0] + weights[1] / exponent
        intercept = float(intercept_weights @ energies)
        se, _ = linear_statistics(intercept_weights, rows)
    else:
        intercept, se = None, None
    return dict(
        P=rows[0]["P"],
        sizes=sizes.astype(int).tolist(),
        reference_size=int(min(sizes)),
        anchor=float(anchor),
        coefficient=float(coefficient),
        coefficient_se=linear_statistics(weights[1], rows)[0],
        intercept=intercept,
        intercept_se=se,
        chi2=float(np.sum(((energies - design @ [anchor, coefficient]) / errors)**2)),
        df=len(rows) - 2,
    )


def profile(cells):
    by_p = defaultdict(list)
    for row in cells:
        by_p[row["P"]].append(row)
    # A two-cell stratum has zero lack-of-fit degrees of freedom for every p.
    strata = [rows for _, rows in sorted(by_p.items()) if len(rows) >= 3]
    if not strata:
        return
    for p in EXPONENTS:
        fits = [fixed_exponent(rows, p) for rows in strata]
        statistic = sum(fit["chi2"] for fit in fits)
        df = sum(fit["df"] for fit in fits)
        yield dict(p=p, chi2=statistic, df=df,
                   lack_of_fit_p=float(chi2.sf(statistic, df)), fits=fits)


def main():
    source = RESULTS / "direct_validation.json"
    cells = defaultdict(list)
    for row in json.loads(source.read_text())["pooled"]:
        cells[row["rs"], row["theta"]].append(row)
    report = []
    for (rs, theta), rows in sorted(cells.items()):
        exponents = list(profile(rows))
        if exponents:
            report.append(dict(rs=rs, theta=theta, exponents=exponents))
    result = dict(source_sha256=digest(source), profiles=report)
    (RESULTS / "size_exponent_profile.json").write_text(json.dumps(result, indent=2) + "\n")
    for row in report:
        print((row["rs"], row["theta"]),
              [(fit["p"], round(fit["chi2"], 3), fit["df"])
               for fit in row["exponents"] if fit["p"] in (0, 0.5, 1, 1.5, 2)])


if __name__ == "__main__":
    main()
