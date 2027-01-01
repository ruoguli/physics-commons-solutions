#!/usr/bin/env python3
"""Independent sequence-level replay for the PC-010233 construction.

This verifier does not import verified_rule.py. It applies marker maps to
whole periodic sequences and compares the shifted compositions directly.
"""

from itertools import product


def marker(seq, left, right):
    n = len(seq)
    out = list(seq)
    for i in range(n):
        lctx = tuple(seq[(i-len(left)+k) % n] for k in range(len(left)))
        rctx = tuple(seq[(i+1+k) % n] for k in range(len(right)))
        if lctx == left and rctx == right:
            out[i] ^= 1
    return out


def forward(seq):
    # G_i=P(x)_(i-1), P=psi o phi.
    first = marker(seq, (0,), (1, 0))
    p = marker(first, (1,), (0, 1))
    n = len(seq)
    return [p[(i-1) % n] for i in range(n)]


def inverse(seq):
    # G^{-1}_i=P^{-1}(x)_(i+1), P^{-1}=phi o psi.
    first = marker(seq, (1,), (0, 1))
    pinv = marker(first, (0,), (1, 0))
    n = len(seq)
    return [pinv[(i+1) % n] for i in range(n)]


def main():
    # Directly evaluate G on a finite 15-cell window with arbitrary zero
    # exterior padding. The 7-bit center context is at indices 4..10 and G
    # at site 7 depends only on those cells.
    table = []
    for ctx in product((0, 1), repeat=7):
        embedded = [0, 0, 0, 0] + list(ctx) + [0, 0, 0, 0]
        table.append(forward(embedded)[7])
    expected = '0000000011110000110100100000111100100001000011001111111111111111' \
               '0000000011110000111111110000111100100001000011001101001011111111'
    obtained = ''.join(map(str, table))
    if obtained != expected:
        raise AssertionError(('truth table mismatch', obtained))

    # Independently recover the radius-three rule in a full radius-four
    # context. Compare all 512 contexts; exterior values must be irrelevant.
    context_checks = 0
    for xs in product((0, 1), repeat=9):
        out = forward(list(xs))[4]
        idx = int(''.join(map(str, xs[1:8])), 2)
        if out != table[idx]:
            raise AssertionError(('radius-three reduction', xs, out, table[idx]))
        context_checks += 1

    witnesses = []
    for j in range(7):
        found = None
        for ctx in product((0, 1), repeat=7):
            if ctx[j] != 0:
                continue
            flipped = ctx[:j] + (1,) + ctx[j+1:]
            out0 = table[int(''.join(map(str, ctx)), 2)]
            out1 = table[int(''.join(map(str, flipped)), 2)]
            if out0 == out1:
                found = (''.join(map(str, ctx)), out0,
                         ''.join(map(str, flipped)), out1)
                break
        if found is None:
            raise AssertionError(('coordinate is permutive', j-3))
        witnesses.append((j-3, found))

    # Check both inverse directions on every periodic word of lengths 1..10.
    # This is a second implementation of the local actions, not a replay of
    # the centered-window composition code in verified_rule.py.
    ring_counts = []
    total = 0
    for n in range(1, 11):
        count = 0
        for seq in product((0, 1), repeat=n):
            x = list(seq)
            if inverse(forward(x)) != x:
                raise AssertionError(('inverse o forward', n, seq))
            if forward(inverse(x)) != x:
                raise AssertionError(('forward o inverse', n, seq))
            count += 1
        ring_counts.append((n, count))
        total += count

    print('independent method: direct marker updates on cyclic arrays')
    print('independently generated G truth table contexts:', len(table))
    print('radius-three reduction contexts checked:', context_checks)
    print('G truth table matches primary verifier:', obtained == expected)
    print('nonpermutivity witnesses independently found:', witnesses)
    print('both inverse identities pass on periodic configurations by length:', ring_counts)
    print('total periodic configurations checked in each inverse direction:', total)
    print('verdict: PASS')


if __name__ == '__main__':
    main()
