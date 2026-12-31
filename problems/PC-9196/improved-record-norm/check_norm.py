"""Exact rational spectral-norm certificate for the PC-9196 F matrix.

Usage: python3 check_norm.py [path/to/certificate.txt]
The certificate uses rows: F i j z, with F=Z/1e6 and Z antisymmetric.
"""
from pathlib import Path
import hashlib
import sys
N = 1_000_000
K = 984_000                 # proves ||F||_2 < K/N = 123/125
D = 55
EXPECTED_SHA256 = "0b362982faef096f8b52f185118721a59a4644c59689b0db01a49893c5c3669d"
src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("certificate.txt")
assert hashlib.sha256(src.read_bytes()).hexdigest() == EXPECTED_SHA256
Z = [[0] * D for _ in range(D)]
for line in src.read_text(encoding="ascii").splitlines():
    cols = line.split()
    if not cols:
        continue
    c, i, j, val = cols
    if c != "F":
        continue
    i, j, val = int(i), int(j), int(val)
    assert 0 <= i < D and 0 <= j < D and i != j
    Z[i][j] = val
    Z[j][i] = -val
# Q = K^2 I - Z^T Z. Positive definiteness implies ||Z||_2 < K.
Q = [[0] * D for _ in range(D)]
for i in range(D):
    for j in range(i, D):
        q = (K * K if i == j else 0) - sum(Z[k][i] * Z[k][j] for k in range(D))
        Q[i][j] = Q[j][i] = q
# Fraction-free Bareiss elimination; positive pivots are Sylvester's criterion.
prev = 1
for k in range(D):
    pivot = Q[k][k]
    assert pivot > 0, (k, pivot)
    for i in range(k + 1, D):
        for j in range(i, D):
            num = pivot * Q[i][j] - Q[i][k] * Q[k][j]
            value, remainder = divmod(num, prev)
            assert remainder == 0, (k, i, j, remainder)
            Q[i][j] = Q[j][i] = value
    prev = pivot
print("PASS: all 55 leading principal minors of 984000^2 I - Z^T Z are positive")
print("Certified bound: ||F||_2 < 984000/1000000 = 123/125 = 0.984")
print("Improved endpoint correction: 2||F||_2 < 246/125 = 1.968")
