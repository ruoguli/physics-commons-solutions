#!/usr/bin/env python3
"""Independent algebra and output audit for PC-5101 P_+ variant."""
from math import sqrt
from pathlib import Path
import re

base = Path(__file__).resolve().parent
# For a unit round covector at angle theta, the fourth-order principal
# coefficient and its inverse under g=w diag(q^2,1) are:
# c(theta)=(q/w)(sin^2 + cos^2/q^2)^2;
# s(theta)=1/c(theta) in [w/q, w*q^3].
for q in (1.0, 1.01, 1.2, 1.5, 2.0, 10.0):
    vals = []
    for k in range(10001):
        th = (k / 10000) * 1.5707963267948966
        c, s = __import__('math').cos(th), __import__('math').sin(th)
        coeff = q * (s*s + c*c/(q*q))**2  # w=1
        vals.append(1.0 / coeff)
    lo, hi = min(vals), max(vals)
    assert abs(lo - 1.0/q) < 2e-14
    assert abs(hi - q**3) < max(2e-12, 2e-14*q**3)
    # P_- = w/q has worst multiplicative mismatch q^4;
    # P_+ = w*q is the geometric mean of inverse endpoint scales,
    # with balanced mismatch q^2 at each endpoint.
    mminus = max((1/q)/(1/q), (q**3)/(1/q))
    mplus = max((1/q)/(q), (q)/(1/q), (q**3)/(q), (q)/(q**3))
    assert abs(mminus - q**4) < 1e-10 * max(1, q**4)
    assert abs(mplus - q**2) < 1e-10 * max(1, q**2)
    print(f"symbol q={q:g}: inverse_range=[{lo:.12g},{hi:.12g}] "
          f"P_minus_worst={mminus:.12g} P_plus_worst={mplus:.12g}")

# Independently inspect saved runs and verify count identities. Since the output
# prints mean PCG iterations to 3 decimals, reconstruct total I to +/- 0.05.
base_text = (base / 'pinned_replay_output.txt').read_text()
var_text = (base / 'check_output.txt').read_text()
pat = re.compile(r'^cost (0\.7|0\.76) (20|30|46) (\d+) weighted (\d+) (\d+) [0-9.]+ ([0-9.]+)$', re.M)
base_rows = {(float(a), int(L)): (int(n), int(m), int(b), float(mean))
             for a,L,n,m,b,mean in pat.findall(base_text)}
var_rows = {(float(a), int(L)): (int(n), int(m), int(b), float(mean))
            for a,L,n,m,b,mean in pat.findall(var_text)}
expected_keys = {(0.7,20),(0.7,30),(0.76,20),(0.76,30),(0.76,46)}
assert set(base_rows) >= expected_keys and set(var_rows) == expected_keys
for key in sorted(expected_keys):
    n, bm, bb, bmean = base_rows[key]
    n2, vm, vb, vmean = var_rows[key]
    assert n == n2 == (int(key[1] - 1)**2 - 1)
    # Variant / baseline code uses s=12,12,14,15,15 outer steps respectively.
    s = {(0.7,20):12,(0.7,30):12,(0.76,20):14,(0.76,30):15,(0.76,46):15}[key]
    for m,b,mean in ((bm,bb,bmean),(vm,vb,vmean)):
        total_inner = m - 6*s
        assert b == total_inner + 12*s
        assert abs(mean - total_inner/(6*s)) < 0.0006
    assert vm < bm and vb < bb and vmean < bmean
    print(f"run a={key[0]} L={key[1]}: baseline M/B={bm}/{bb} mean={bmean:.3f}; "
          f"variant M/B={vm}/{vb} mean={vmean:.3f}; count identity PASS")

# Exact variant verifier also compares the first three eigenspaces against dense
# generalized diagonalization and asserts outer residual < 2e-7. The saved run
# confirms all five cases reached that assertion (exit status 0).
print('QC PASS: symbol envelope/minimax arithmetic and five saved count rows')
