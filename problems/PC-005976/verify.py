#!/usr/bin/env python3
"""Exact scalar replay for the scoped Q=49 PC-005976 certificate."""
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60
R = Fraction(1, 4)
rho = Fraction(24, 49)
delta = Fraction(1, 20)
baseline = R + (1 - R) * rho
target = baseline + delta
assert baseline == Fraction(121, 196)
assert target == Fraction(327, 490)

D = Decimal
rd = D(rho.numerator) / D(rho.denominator)
td = D(target.numerator) / D(target.denominator)
lambda_required = (((1 - rd) * td).sqrt() - (rd * (1 - td)).sqrt()) ** 2
q_cutoff = D(1) + 1 / (D(1) / 4 - 2 * lambda_required)
assert D(6) < q_cutoff < D(7)

# For decoder rate 3/4 the TVZ distance is 1/4-1/(q-1).
tvz_distance = {
    2: Fraction(1, 4) - 1,
    3: Fraction(1, 4) - Fraction(1, 2),
    4: Fraction(1, 4) - Fraction(1, 3),
    5: Fraction(1, 4) - Fraction(1, 4),
    7: Fraction(1, 4) - Fraction(1, 6),
}
assert all(tvz_distance[q] <= 0 for q in (2, 3, 4, 5))
assert tvz_distance[7] == Fraction(1, 12)
q, Q = 7, 49
radius = tvz_distance[q] / 2
assert radius == Fraction(1, 24)
assert radius > lambda_required
assert Q * rho == 24
assert abs((D(577) + D(20) * D(138).sqrt()) / D(1176) - (
    (D(1) / D(24) * (1 - rd)).sqrt() + (rd * (1 - D(1) / D(24))).sqrt()
) ** 2) < D("1e-58")
score49 = (D(577) + D(20) * D(138).sqrt()) / D(1176)
margin49 = score49 - D(121) / D(196)
assert margin49 > D(1) / D(20)
# Exact algebraic check: (20*sqrt(138)-149)/1176 > 1/20.
assert 100 * 100 * 138 > 1039 * 1039

# Pinned catalog row: listed R=1/4, lambda=(1/4-1/15)/2=11/120.
# Re-evaluate its listed radius at the same rho=24/49. This is a law-level
# comparison only: 24/49 is not an attainable exact equal-set density at Q=256.
catalog_lambda = (Fraction(1, 4) - Fraction(1, 15)) / 2
assert catalog_lambda == Fraction(11, 120)
cld = D(catalog_lambda.numerator) / D(catalog_lambda.denominator)
score256 = ((cld * (1 - rd)).sqrt() + (rd * (1 - cld)).sqrt()) ** 2
margin256 = score256 - D(121) / D(196)
assert margin256 > D(1) / D(20)
assert (D(125) / D(256)) < rd < (D(126) / D(256))
assert D(256) * rd != (D(256) * rd).to_integral_value()
assert 1 << 6 == 64 and 1 << 8 == 256

print(f"R={R}; rho={rho}; delta={delta}")
print(f"Prange baseline={baseline}={float(baseline):.15f}")
print(f"target={target}={float(target):.15f}")
print(f"required radius={lambda_required:.15f}")
print(f"strict square-field TVZ q cutoff={q_cutoff:.15f}; first prime power q=7")
print(f"q=7, Q=49: distance={tvz_distance[7]}, radius={radius}, exact set size={Q*rho}")
print(f"Q=49 score={score49:.18f}; margin={margin49:.18f} (> 0.05)")
print(f"pinned Q=256 listed radius={catalog_lambda}; score at rho=24/49={score256:.18f}")
print(f"Q=256 formula-level margin at rho=24/49={margin256:.18f}; exact density infeasible")
print("exact Q=49 margin check: 1,380,000 > 1,079,521 (pass)")
