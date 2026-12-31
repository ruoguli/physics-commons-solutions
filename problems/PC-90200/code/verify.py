#!/usr/bin/env python3
"""Exact arithmetic check for the binary triangle example in PROOF.md."""
import sympy as sp

K = sp.Integer(100)
I2 = sp.eye(2)
G = sp.diag(K, 1, 1, K)  # basis |00>, |01>, |10>, |11>


def phi(X):
    """Transpose of Tr_input[G (I_output tensor X)]."""
    product = G * sp.kronecker_product(I2, X)
    partial = sp.Matrix(2, 2, lambda i, j: sum(
        product[2 * i + k, 2 * j + k] for k in range(2)
    ))
    return partial.T


def psd2(M):
    M = sp.simplify(M)
    assert M == M.conjugate().T
    assert sp.simplify(M[0, 0]) >= 0
    assert sp.simplify(M[1, 1]) >= 0
    assert sp.simplify(M.det()) >= 0


assert G.is_positive_definite
assert max(G.diagonal()) / min(G.diagonal()) == K
swap = sp.Matrix([[1, 0, 0, 0], [0, 0, 1, 0],
                  [0, 1, 0, 0], [0, 0, 0, 1]])
assert swap * G * swap == G

# Derive the closed map formula from the tensor contraction symbolically.
a, b, c, d = sp.symbols("a b c d")
Xsym = sp.Matrix([[a, b], [c, d]])
assert phi(Xsym) == sp.diag(K * a + d, a + K * d)

# Check Phi(X) >= Tr(X) I for several rational rank-one X.
inputs = [
    sp.Matrix([[1, 0], [0, 0]]),
    sp.Matrix([[0, 0], [0, 1]]),
    sp.Matrix([[1, sp.Rational(1, 2)], [sp.Rational(1, 2), sp.Rational(1, 4)]]),
    sp.Matrix([[sp.Rational(4, 9), sp.Rational(2, 3)],
               [sp.Rational(2, 3), 1]]),
]
for X in inputs:
    psd2(X)
    assert sp.simplify(X.trace()) > 0
    psd2(phi(X) - X.trace() * I2)
    assert sp.simplify(phi(X).det()) > 0

# Exact normalized diagonal update and its fixed point.
p = sp.symbols("p", real=True)
update = sp.factor((K * p + (1 - p)) / (K + 1))
assert sp.simplify(update - (1 + 99 * p) / 101) == 0
assert sp.solve(sp.Eq(update, p), p) == [sp.Rational(1, 2)]
assert sp.simplify(sp.diff(update, p)) == sp.Rational(99, 101)
assert phi(I2 / 2) / sp.trace(phi(I2 / 2)) == I2 / 2

# Off-diagonal inputs are removed in one step; all trace-one inputs therefore
# enter the one-dimensional recurrence after their first normalized update.
X = sp.Matrix([[sp.Rational(2, 3), sp.Rational(1, 5)],
               [sp.Rational(1, 5), sp.Rational(1, 3)]])
psd2(X)
Y = phi(X) / sp.trace(phi(X))
assert Y[0, 1] == 0 and Y[1, 0] == 0
assert Y.trace() == 1

print("PASS: exact local map and strict-positivity checks")
print("PASS: condition number = 100")
print("PASS: unique fixed point = I/2")
print("PASS: diagonal recurrence factor = 99/101")
