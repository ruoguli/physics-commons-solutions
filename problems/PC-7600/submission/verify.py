#!/usr/bin/env python3
import json, math

def interval(d, s1, s2):
    z0 = d / math.hypot(s1, s2)
    zmin = d / (s1 + s2)
    zmax = d / abs(s1 - s2)
    return z0, zmin, zmax

# Exact pinned DESI values from arXiv:2611.12556v2 Sec. VII.1.
K = 180.0 / math.pi
x, sx = 13.58758434, 0.16836678
t2, s2 = K / x, K * sx / (x*x)
d1, s1 = 4.81, 0.17
d = abs(d1 - t2)
z0, zmin, zmax = interval(d, s1, s2)
assert math.isclose(t2, 4.216774525874429, rel_tol=0, abs_tol=1e-14)
assert math.isclose(s2, 0.05225099113589048, rel_tol=0, abs_tol=1e-14)
assert math.isclose(z0, 3.3355622954786286, rel_tol=0, abs_tol=1e-13)
assert math.isclose(zmin, 2.669169082637996, rel_tol=0, abs_tol=1e-13)
assert zmin < z0 < zmax
# Rounded values reproduced from the PC card / arXiv:2602.11936v4.
zr = interval(abs(4.81-4.217), .17, .052)
assert math.isclose(zr[0], 3.3356745142860627, rel_tol=0, abs_tol=1e-13)
assert math.isclose(zr[1], 2.671171171171171, rel_tol=0, abs_tol=1e-13)
# SDSS rounded value.
ts, ss = K / 13.366, K * .204 / (13.366**2)
zs = interval(abs(4.81-ts), .17, ss)
assert math.isclose(zs[0], 2.8729271998139696, rel_tol=0, abs_tol=1e-13)
assert math.isclose(zs[1], 2.222860121488172, rel_tol=0, abs_tol=1e-13)
# Algebraic endpoint inequality, sampled over rho.
for rho in [ -1.0, -0.75, -0.25, 0.0, 0.4, 0.9, 1.0 ]:
    den = math.sqrt(s1*s1+s2*s2-2*rho*s1*s2)
    assert den <= s1+s2+1e-14
    assert d/den >= zmin-1e-12
print(json.dumps({
  "valid": True,
  "claims_passed": 5,
  "claims": 5,
  "desi_exact": {"theta_deg": t2, "sigma_deg": s2, "pull_rho0": z0, "pull_min": zmin, "pull_max": zmax},
  "desi_rounded": {"pull_rho0": zr[0], "pull_min": zr[1], "pull_max": zr[2]},
  "sdss_rounded": {"pull_rho0": zs[0], "pull_min": zs[1], "pull_max": zs[2]}
}, sort_keys=True))
