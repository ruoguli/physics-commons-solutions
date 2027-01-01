#!/usr/bin/env python3
"""Exact finite checks for a nonpermutive automorphism in Aut({0,1}^Z).

The input alphabet is A=0, B=1. Local windows are ordered left-to-right.
The marker maps are phi=A*BA and psi=B*AB. We set
    P = psi o phi,   G_i(x) = P(x)_{i-1},
so G = S o P for S(x)_i=x_{i-1}.
"""

from itertools import product


def marker(left, right):
    radius = max(len(left), len(right))

    def local(xs):
        left_match = tuple(xs[radius-len(left):radius]) == tuple(left)
        right_match = tuple(xs[radius+1:radius+1+len(right)]) == tuple(right)
        return xs[radius] ^ int(left_match and right_match)

    return radius, local


def compose(first, second):
    """Return second o first as a symmetric-radius local rule."""
    r, f = first
    s, g = second
    radius = r + s

    def local(xs):
        after_first = [f(xs[k+s:k+s+2*r+1]) for k in range(-s, s+1)]
        return g(after_first)

    return radius, local


def essential_offsets(radius, local):
    width = 2*radius + 1
    out = []
    for j in range(width):
        essential = False
        for xs in product((0, 1), repeat=width):
            if xs[j]:
                continue
            flipped = xs[:j] + (1,) + xs[j+1:]
            if local(xs) != local(flipped):
                essential = True
                break
        if essential:
            out.append(j-radius)
    return out


def coordinate_witness(radius, local, coordinate, require_change):
    width = 2*radius + 1
    for values in product((0, 1), repeat=width-1):
        a = [None] * width
        it = iter(values)
        for j in range(width):
            if j != coordinate:
                a[j] = next(it)
        a[coordinate] = 0
        b = a.copy()
        b[coordinate] = 1
        fa, fb = local(a), local(b)
        if (fa != fb) == require_change:
            return ''.join(map(str, a)), fa, ''.join(map(str, b)), fb
    return None


def compose_local(inner, outer, xs):
    """Evaluate outer o inner at the center of the required full window."""
    r, f = inner
    s, g = outer
    middle = [f(xs[k+s:k+s+2*r+1]) for k in range(-s, s+1)]
    return g(middle)


def apply_twice(radius, local, xs):
    middle = [local(xs[k+radius:k+3*radius+1])
              for k in range(-radius, radius+1)]
    return local(middle)


def main():
    phi = marker((0,), (1, 0))  # A*BA
    psi = marker((1,), (0, 1))  # B*AB
    p = compose(phi, psi)       # psi o phi
    pinv = compose(psi, phi)    # phi o psi

    # Each marker is checked as an involution on every possible radius-4
    # context (512 windows). The literature establishes the corresponding
    # monodromy membership; this check covers the finite local identities.
    involution_checks = []
    for name, (r, f) in [('A*BA', phi), ('B*AB', psi)]:
        n = 0
        for xs in product((0, 1), repeat=4*r+1):
            if apply_twice(r, f, xs) != xs[2*r]:
                raise AssertionError((name, xs))
            n += 1
        involution_checks.append((name, n))

    rp, p_local = p
    ri, pinv_local = pinv
    assert rp == ri == 4
    p_essential = essential_offsets(rp, p_local)
    pinv_essential = essential_offsets(ri, pinv_local)
    assert p_essential == pinv_essential == list(range(-2, 5))

    # P at site i-1 depends on P-offsets -2..4, hence on x-offsets -3..3.
    # The first two entries of P's radius-4 window are inessential.
    def g_local(xs):
        assert len(xs) == 7
        return p_local((0, 0) + tuple(xs))

    # P^{-1} at site i+1 has the same effective offsets -2..4, hence uses
    # x-offsets -1..5. The 11 entries supply the complete radius-5 window.
    def ginv_local(xs):
        assert len(xs) == 11
        return pinv_local(tuple(xs[2:11]))

    # Check the shifted maps are inverse on every radius-8 context. Each
    # direction has 2^17 = 131072 possible input windows.
    inverse_checks = []
    for name, inner, outer in [
        ('Ginv o G', (3, g_local), (5, ginv_local)),
        ('G o Ginv', (5, ginv_local), (3, g_local)),
    ]:
        total_radius = inner[0] + outer[0]
        n = 0
        for xs in product((0, 1), repeat=2*total_radius+1):
            if compose_local(inner, outer, xs) != xs[total_radius]:
                raise AssertionError((name, xs))
            n += 1
        inverse_checks.append((name, n))

    g_essential = essential_offsets(3, g_local)
    assert g_essential == list(range(-3, 4))

    nonpermutive = []
    for j in range(7):
        witness = coordinate_witness(3, g_local, j, require_change=False)
        if witness is None:
            raise AssertionError(('permutive coordinate', j-3))
        nonpermutive.append((j-3, witness))

    table = ''.join(str(g_local(xs)) for xs in product((0, 1), repeat=7))
    print('alphabet: A=0, B=1; windows: left-to-right, lexicographic')
    print('phi=A*BA; psi=B*AB; P=psi o phi; G_i=P(x)_(i-1)')
    print('P local essential offsets:', p_essential)
    print('P inverse local essential offsets:', pinv_essential)
    print('individual marker involution checks:', involution_checks)
    print('inverse composition checks:', inverse_checks)
    print('G centered radius:', 3)
    print('G essential offsets:', g_essential)
    print('G nonpermutive offsets:', [k for k, _ in nonpermutive])
    print('G truth table for 0000000 through 1111111:', table)
    print('nonpermutivity witnesses: (input with coordinate 0, output, input with coordinate 1, output)')
    for offset, witness in nonpermutive:
        print(offset, witness)


if __name__ == '__main__':
    main()
