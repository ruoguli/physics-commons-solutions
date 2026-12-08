"""Evaluate the normalized square-cell Debye-Hückel mesh benchmark."""

import json
from math import pi, sqrt
from pathlib import Path

import numpy as np
from scipy.special import roots_laguerre

from check_mesh_model_error import square_zeta
from correction import shell_table


def crossover_interval(screening, radius, order):
    norm2, multiplicity = shell_table(radius**2)
    points, weights = roots_laguerre(order)
    y = points[:, None] / screening
    integrated = float(weights @ ((y / (y**2 + norm2)**1.5) @ multiplicity))
    tail3 = square_zeta(1.5) - float(multiplicity @ norm2.astype(float)**-1.5)
    tail5 = square_zeta(2.5) - float(multiplicity @ norm2.astype(float)**-2.5)
    missing_upper = tail3 / screening
    missing_lower = max(0.0, missing_upper - 9 * tail5 / screening**3)
    # Bounds apply to the omitted lattice tail. The included integral is
    # evaluated by Gauss-Laguerre quadrature with a separate order check.
    return [(2 * pi - integrated - tail) / (2 * pi)
            for tail in (missing_upper, missing_lower)]


def main():
    states = [(0.1, 4, 34), (1, 4, 34), (1, 4, 54), (4, 4, 34), (10, 4, 54)]
    rows = []
    for rs, theta, size in states:
        screening = 2 * rs * sqrt(pi * size) / theta
        interval = crossover_interval(screening, 128, 128)
        check = crossover_interval(screening, 128, 96)
        sensitivity = max(abs(a - b) for a, b in zip(interval, check, strict=True))
        assert sensitivity < 1e-7
        assert 0 < interval[0] <= interval[1] < 1
        rows.append(dict(rs=rs, theta=theta, N=size, kappa_L=screening,
                         defect_over_thermal_interval=interval,
                         quadrature_order_sensitivity=sensitivity))
    path = Path(__file__).resolve().parent / "results" / "debye_mesh_check.json"
    path.write_text(json.dumps(rows, indent=2) + "\n")
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
