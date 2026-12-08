"""Check the square-cell model-error bound by reciprocal-space quadrature."""

import json
from math import pi
from pathlib import Path

import mpmath as mp
import numpy as np

from correction import shell_table


def square_zeta(s):
    return float(4 * mp.zeta(s) * mp.dirichlet(s, [0, 1, 0, -1]))


def mesh_error(length, ell, d, gaussian, cutoff):
    k = 2 * pi / length
    norm2, multiplicity = shell_table(int((cutoff / (ell * k))**2))
    q = k * np.sqrt(norm2)
    function = d * q * np.exp(-ell * q) + gaussian * q**2 * np.exp(-q**2)
    half_sum = float(multiplicity @ function) / (2 * length**2)
    half_integral = d / (2 * pi * ell**3) + gaussian / (8 * pi)
    return half_sum - half_integral


def main():
    # F_d(q) = d q exp(-ell q) + gamma q^2 exp(-q^2), with e^2 = 1.
    # Bounding each monomial of the fourth x derivative by its absolute
    # Gaussian moment gives D_4 <= 240 pi |gamma| by radial symmetry.
    ell, d, gamma = 0.7, 1.1, 0.2
    zetas = {s: square_zeta(s) for s in (1.5, 2.0, 2.5)}
    cases = []
    for coefficient in (d, 0.0):
        for length in (4, 8, 16, 32):
            measured = mesh_error(length, ell, coefficient, gamma, cutoff=45)
            check = mesh_error(length, ell, coefficient, gamma, cutoff=38)
            leading = -coefficient * zetas[1.5] / (4 * pi * length**3)
            cutoff_sensitivity = abs(measured - check)
            bound = (
                240 * pi * abs(gamma) * zetas[2.0] / (8 * pi**2 * length**4)
                + 9 * abs(coefficient) * ell**2 * zetas[2.5] / (8 * pi * length**5)
            )
            remainder = measured - leading
            assert cutoff_sensitivity < 2e-12
            assert abs(remainder) <= bound
            cases.append(dict(L=length, ell=ell, d=coefficient, gamma=gamma,
                              mesh_error=measured, leading=leading, remainder=remainder,
                              analytic_bound=bound, cutoff_sensitivity=cutoff_sensitivity))
    path = Path(__file__).resolve().parent / "results" / "mesh_model_error_check.json"
    path.write_text(json.dumps(cases, indent=2) + "\n")
    print(f"Checked {len(cases)} independently summed square-cell model errors.")


if __name__ == "__main__":
    main()
