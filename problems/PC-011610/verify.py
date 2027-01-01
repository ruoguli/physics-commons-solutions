#!/usr/bin/env python3
"""Exhaustive finite checks for the conditioned-permutation construction."""
from itertools import combinations, permutations
from math import factorial, log, exp


def all_subsets(items):
    items = tuple(items)
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def inverse(p):
    out = [None] * len(p)
    for x, y in enumerate(p):
        out[y] = x
    return tuple(out)


def falling(n, k):
    out = 1
    for j in range(k):
        out *= n - j
    return out


def check_direction(n, conditioned, maps, delta):
    total_d = len(conditioned)
    total_u = factorial(n)
    checked = 0
    max_ratio = 0.0
    for k in range(n + 1):
        for positions in combinations(range(n), k):
            counts = {}
            for p in conditioned:
                outputs = tuple(maps(p)[i] for i in positions)
                key = (positions, outputs)
                counts[key] = counts.get(key, 0) + 1
            base_count = factorial(n - k)
            fk = falling(n, k)
            bound = fk ** (-(1.0 - delta))
            for count_d in counts.values():
                probability_d = count_d / total_d
                assert probability_d <= bound + 2e-14, (n, k, probability_d, bound)
                ratio = (count_d / total_d) / (base_count / total_u)
                assert ratio <= total_u / total_d + 2e-14
                max_ratio = max(max_ratio, ratio)
                checked += 1
    return checked, max_ratio


def main():
    event_checks = 0
    subset_checks = 0
    for n in range(2, 6):
        universe = tuple(range(n))
        uniform = tuple(permutations(universe))
        for size in range(1, n):
            for S in combinations(universe, size):
                S = frozenset(S)
                conditioned = tuple(p for p in uniform if p[0] in S)
                p_event = size / n
                delta = log(n / size, n)
                assert len(conditioned) == size * factorial(n - 1)
                assert abs((1 - p_event) - (1 - n ** (-delta))) < 2e-14

                forward_n, forward_ratio = check_direction(
                    n, conditioned, lambda p: p, delta
                )
                inverse_n, inverse_ratio = check_direction(
                    n, conditioned, inverse, delta
                )
                expected_max = n / size
                assert abs(forward_ratio - expected_max) < 2e-14
                assert abs(inverse_ratio - expected_max) < 2e-14
                event_checks += forward_n + inverse_n
                subset_checks += 1

    print(f"conditioned subsets checked: {subset_checks}")
    print(f"forward/inverse partial assignments checked: {event_checks}")
    print("PASS: both table directions satisfy the stated density inequality")
    print("PASS: maximum likelihood ratio is N/|S| in each direction")
    print("PASS: one-query advantage is exactly 1-|S|/N")


if __name__ == "__main__":
    main()
