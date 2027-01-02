"""Rational Casimir projections and spectral checks for PC-012899. Python 3.8+."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, combinations
from math import comb, prod, isqrt


def partitions(k, m):
    return [s[::-1] for s in combinations_with_replacement(range(m+1), k)]


def casimir(s, d):
    return sum(r*(r+d-1-2*i) for i, r in enumerate(s))


def eigenvalue(s, d, m):
    return prod(F(m+j-r, m+d-j+r) for j, l in enumerate(s) for r in range(l))


def check_columns():
    for d in range(2, 51):
        for j in range(1, d//2+1):
            s = (1,)*j
            n = d+1
            assert eigenvalue(s, d, 1) == F(1, comb(n, j))
            assert casimir(s, d) == j*(n-j)
            for t in (1, 7, 13):
                ratio = prod(1 + F(casimir(s, d), r*(r+n)) for r in range(1, t+1))
                assert ratio == F(comb(n, j)*comb(t+j, j), comb(t+n, j))


def check_collisions():
    for v in range(1, 61):
        if 60 % v:
            continue
        d = 8+v
        disc = d*d + 4*(d+7+60//v)
        root = isqrt(disc)
        assert root*root != disc or (root-d) % 2 or root < d+4

    # Denominator minus numerator of R_4 with m=x+2, descending powers.
    def coeff(terms):
        return [sum(prod(f) for f in combinations(terms, k)) for k in range(5)]
    for d, expected in [(8, [0, 2, 36, 118, -156]), (9, [0, 4, 78, 338, 0]),
                        (10, [0, 6, 126, 618, 210])]:
        den = coeff([1, d+1, d, d-1])
        num = coeff([3, 4, 5, d+3])
        assert [a-b for a, b in zip(den, num)] == expected
    labels = partitions(4, 3)
    assert len(labels) == 35
    assert [s for s in labels if eigenvalue(s, 8, 3) == F(1, 286)] == [(3, 0, 0, 0)]
    assert 286**4 * 3**15 > 11**15
    for n, v in enumerate([1, F(-3, 2), F(3, 2), -1]):
        assert F(15, 4)*F(2*n, 3) >= 1-v


def radial(poly):
    """Positive Casimir on symmetric monomial dictionaries for d=9, k=4."""
    out = defaultdict(int)
    for p, v in poly.items():
        for i, r in enumerate(p):
            if r:
                out[p] -= r*(r+2)*v
                z = list(p)
                z[i] -= 1
                out[tuple(z)] += r*r*v
        for i, j in combinations(range(4), 2):
            a, b = p[i], p[j]
            # Numerator of the (i,j) term is antisymmetric. Keep the
            # A>B terms and divide x^A y^B - x^B y^A by x-y.
            for A, B, val in [(a, b, 2*(a-b)), (a+1, b, -2*a), (a, b+1, 2*b)]:
                if A > B and val:
                    for l in range(A-B):
                        z = list(p)
                        z[i], z[j] = A-1-l, B+l
                        out[tuple(z)] += v*val
    return {p: -y for p, y in out.items() if y}


def projections():
    labels = {casimir(p, 9): p for p in partitions(4, 2)}
    assert len(labels) == 15
    total = defaultdict(int)
    initial = {(2, 2, 2, 2): F(1)}
    for c, p in labels.items():
        poly = initial.copy()
        for r in labels:
            if r != c:
                tmp = defaultdict(int, radial(poly))
                for w, v in poly.items():
                    tmp[w] -= r*v
                poly = {w: v/(c-r) for w, v in tmp.items() if v}
        assert radial(poly) == {w: c*v for w, v in poly.items() if c*v}
        assert all(max(w) <= 2 for w in poly)
        for w, v in poly.items():
            total[w] += v
        slope = sum(v*(1-F(a, 2)) for (a, b, u, z), v in poly.items() if u == z == 0)
        yield p, c, eigenvalue(p, 9, 2), slope
    assert {w: v for w, v in total.items() if v} == initial


def check_table():
    valuations = defaultdict(int)
    repeated = defaultdict(list)
    table = {}
    for p, c, eig, w in projections():
        label = ''.join(map(str, p))
        repeated[eig].append(label)
        table[label] = w
        print(label, c, eig, w)
        for sign, n in [(1, eig.numerator), (-1, eig.denominator)]:
            for prime in (2, 3, 5, 11):
                while n % prime == 0:
                    valuations[prime] += sign*w
                    n //= prime
            assert n == 1
    assert not any(valuations.values())
    assert [v for v in repeated.values() if len(v) > 1] == [['2000', '1111']]
    assert table['2000'] == F(-1, 5390) and table['1111'] == 0


if __name__ == "__main__":
    check_columns()
    check_collisions()
    check_table()
    print("PASS column products, collision tests, 15 radial projections and exact log cancellation")
