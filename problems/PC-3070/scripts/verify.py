#!/usr/bin/env python3
"""Exact finite certificates and numerical audits for the written PC-3070 proof.

This is an independent reproduction script, NOT the official Lean checker.
The theorem for all measurable protocols is proved in manuscript.md, not by tests.
"""
from __future__ import annotations
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
import random
import sys

ROOT = Path(__file__).resolve().parents[1]


def vec(*xs):
    return tuple(F(x) for x in xs)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def scale(a, x):
    return tuple(a * b for b in x)


def prob(x):
    return len(x) == 3 and sum(x) == 1 and min(x) > 0


def cert(p, a, exponent=2):
    """Exact feasible transport plan and matching dual certificate."""
    u, b, v = p
    assert prob(p) and 0 < a < u and exponent >= 1
    q = vec(u - a, b, v + a)
    m = min(a, b)
    coupling = (
        vec(u - a, m, a - m),
        vec(0, b - m, m),
        vec(0, 0, v),
    )
    if b >= a:
        alpha, beta = vec(2, 1, 0), vec(-2, -1, 0)
    else:
        h = F(2) ** exponent
        alpha, beta = vec(h, 1, 0), vec(-h, 1 - h, 0)
    cost = tuple(tuple(F(abs(i - j)) ** exponent for j in range(3))
                 for i in range(3))
    assert all(x >= 0 for row in coupling for x in row)
    assert tuple(sum(row) for row in coupling) == p
    assert tuple(sum(coupling[i][j] for i in range(3)) for j in range(3)) == q
    assert all(alpha[i] + beta[j] <= cost[i][j]
               for i in range(3) for j in range(3))
    primal = sum(cost[i][j] * coupling[i][j] for i in range(3) for j in range(3))
    dual = sum(alpha[i] * p[i] + beta[i] * q[i] for i in range(3))
    formula = 2 * a + (F(2) ** exponent - 2) * max(a - b, 0)
    assert primal == dual == formula
    return {"p": p, "q": q, "coupling": coupling,
            "dual_alpha": alpha, "dual_beta": beta, "value": primal,
            "exponent": exponent}


def divergence(flux):
    f01, f10, f12, f21 = flux
    j01, j12 = f01 - f10, f12 - f21
    return vec(-j01, j01 - j12, j12)


def occupation(protocol):
    law = defaultdict(F)
    total = sum(dt for dt, _ in protocol)
    for dt, flux in protocol:
        law[flux] += dt / total
    return dict(law)


def construct_protocol(points, durations, baselines):
    """Positive constant fluxes realizing prescribed linear state segments."""
    result = []
    for left, right, dt, baseline in zip(points, points[1:], durations, baselines):
        v = scale(1 / dt, sub(right, left))
        j01, j12 = -v[0], v[2]
        flux = vec(max(j01, 0) + baseline[0], max(-j01, 0) + baseline[0],
                   max(j12, 0) + baseline[1], max(-j12, 0) + baseline[1])
        assert divergence(flux) == v and min(flux) > 0
        result.append((dt, flux))
    return result


def check_detailed_balance(rho, flux):
    """Exact instantaneous Gibbs weights certify single-bath detailed balance."""
    assert prob(rho)
    k01, k10 = flux[0] / rho[0], flux[1] / rho[1]
    k12, k21 = flux[2] / rho[1], flux[3] / rho[2]
    weights = vec(1, k01 / k10, k01 * k12 / (k10 * k21))
    stationary = scale(1 / sum(weights), weights)
    assert stationary[0] * k01 == stationary[1] * k10
    assert stationary[1] * k12 == stationary[2] * k21
    assert vec(k01 * rho[0], k10 * rho[1], k12 * rho[1], k21 * rho[2]) == flux


def audit_repetition(p, q, r, protocol):
    delta = sub(q, p)
    target = add(r, delta)
    assert prob(p) and prob(q) and prob(r) and prob(target)
    m = min(*r, *target)
    n = int(1 / m) + 1
    assert F(1, n) < m
    repeated = [(dt / n, flux) for _ in range(n) for dt, flux in protocol]
    assert occupation(repeated) == occupation(protocol)
    assert sum(dt for dt, _ in protocol) == sum(dt for dt, _ in repeated)
    rho, original = r, p
    original_points = [p]
    for dt, flux in protocol:
        original = add(original, scale(dt, divergence(flux)))
        assert prob(original)
        original_points.append(original)
    assert original == q
    minimum = min(rho)
    for k in range(n):
        for ell, (dt, flux) in enumerate(protocol):
            left = rho
            rho = add(rho, scale(dt / n, divergence(flux)))
            expected = add(add(r, scale(F(k, n), delta)),
                           scale(F(1, n), sub(original_points[ell + 1], p)))
            assert rho == expected and prob(rho)
            minimum = min(minimum, *rho)
            assert min(rho) >= m - F(1, n)
            # A linear segment is positive iff both endpoints are positive.
            check_detailed_balance(scale(F(1, 2), add(left, rho)), flux)
    assert rho == target
    return n, minimum


def random_prob(rng):
    raw = [rng.randrange(1, 100) for _ in range(3)]
    return scale(F(1, sum(raw)), raw)


def main():
    rng = random.Random(3070)
    A = cert(vec(F(1, 2), F(1, 4), F(1, 4)), F(1, 4))
    B = cert(vec(F(1, 2), F(1, 8), F(3, 8)), F(1, 4))
    assert sub(A['q'], A['p']) == sub(B['q'], B['p'])
    assert A['value'] == F(1, 2) and B['value'] == F(3, 4)
    certificates = [A, B]
    for _ in range(200):
        p = random_prob(rng)
        a = p[0] * F(rng.randrange(1, 10), 10)
        for exponent in (1, 2, 3):
            certificates.append(cert(p, a, exponent))
    repetition_checks = 0
    naive_translation_failed = 0
    minimum = F(1)
    repeat_counts = set()
    for source, destination in ((A, B), (B, A)):
        for _ in range(100):
            interior = [random_prob(rng) for _ in range(4)]
            points = [source['p'], *interior, source['q']]
            raw = [rng.randrange(1, 30) for _ in range(5)]
            durations = [F(x, sum(raw)) for x in raw]
            baselines = [(F(rng.randrange(1, 20), 13), F(rng.randrange(1, 20), 17))
                         for _ in raw]
            protocol = construct_protocol(points, durations, baselines)
            naive = [add(destination['p'], sub(point, source['p'])) for point in points]
            naive_translation_failed += any(min(x) <= 0 for x in naive)
            n, lower = audit_repetition(source['p'], source['q'], destination['p'], protocol)
            minimum = min(minimum, lower)
            repeat_counts.add(n)
            repetition_checks += 1
    # Exercise the proof with different increments and rational prescribed times.
    for _ in range(80):
        p, q, base = random_prob(rng), random_prob(rng), random_prob(rng)
        delta = sub(q, p)
        # Shrink both paths toward the same interior base to ensure shifted positivity.
        q = add(p, scale(F(1, 100), delta))
        r = add(scale(F(1, 2), p), scale(F(1, 2), base))
        if not prob(add(r, sub(q, p))):
            continue
        tau = F(rng.randrange(1, 20), rng.randrange(1, 20))
        points = [p, random_prob(rng), random_prob(rng), q]
        protocol = construct_protocol(points, [tau / 7, tau * 2 / 7, tau * 4 / 7],
                                      [(F(1, 3), F(1, 5))] * 3)
        audit_repetition(p, q, r, protocol)
        repetition_checks += 1
    # Separate floating-point LP sanity check; the exact certificates above are primary.
    from scipy.optimize import linprog
    import numpy as np
    eq = np.zeros((6, 9))
    for i in range(3):
        eq[i, 3*i:3*i+3] = 1
        eq[3+i, i::3] = 1
    max_error = 0.0
    for item in certificates:
        exponent = item['exponent']
        c = np.array([abs(i-j)**exponent for i in range(3) for j in range(3)])
        rhs = np.array([float(x) for x in (*item['p'], *item['q'])])
        sol = linprog(c, A_eq=eq, b_eq=rhs, bounds=(0, None), method='highs')
        assert sol.success, sol.message
        error = abs(sol.fun - float(item['value']))
        max_error = max(max_error, error)
        assert error < 1e-9, (item, sol.fun)
    summary = {
        'problem': 'PC-3070',
        'local_checks_passed': True,
        'kind': 'independent computational support; this script does not invoke the official Lean verifier',
        'proof_scope': 'finite certificates and finite protocol audits; universal theorem is a written proof',
        'random_seed': 3070,
        'exact_primal_dual_certificates': len(certificates),
        'independent_linear_programs': len(certificates),
        'maximum_lp_error': max_error,
        'exact_repetition_audits': repetition_checks,
        'naive_translation_failures_repaired': naive_translation_failed,
        'example_repeat_counts': sorted(repeat_counts),
        'minimum_repeated_probability_in_examples': str(minimum),
        'examples': [A, B],
    }
    text = json.dumps(summary, indent=2, default=str) + '\n'
    (ROOT / 'results' / 'verification.json').write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
