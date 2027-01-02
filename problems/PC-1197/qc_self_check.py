#!/usr/bin/env python3
"""Numerically sanity-check the diagonal first-harmonic Picard cancellation."""

import sys

import numpy as np


def main() -> None:
    n = 40001
    t = np.linspace(0.0, 2.0 * np.pi, n)
    cases = [(0.7, -0.2), (1.4, 0.9), (-2.0, 0.3)]
    phases = [0.0, 0.37, 1.91, 5.2]
    print(f"Python {sys.version.split()[0]}; NumPy {np.__version__}; trapezoid points {n}")
    for phase in phases:
        worst = 0.0
        for amplitude, spatial_derivative in cases:
            # F(t) is the exact primitive of amplitude*sin(t+phase) from 0 to t.
            primitive = amplitude * (np.cos(phase) - np.cos(t + phase))
            integrand = spatial_derivative * np.sin(t + phase) * primitive
            value = float(np.trapezoid(integrand, t))
            worst = max(worst, abs(value))
        print(f"phase={phase:.2f} max_abs_self_integral={worst:.3e}")


if __name__ == "__main__":
    main()
