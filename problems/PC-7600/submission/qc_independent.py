#!/usr/bin/env python3
"""Independent endpoint/monotonicity QC; deliberately separate implementation."""
from decimal import Decimal, getcontext
import math
getcontext().prec = 40

def direct(d, a, b, rho):
    return d / math.sqrt(a*a+b*b-2*rho*a*b)

def check(label, theta_a, sig_a, theta_b, sig_b):
    d=abs(theta_a-theta_b)
    grid=[-1.0,-0.5,0.0,0.5,1.0]
    vals=[direct(d,sig_a,sig_b,r) for r in grid]
    assert all(vals[i] <= vals[i+1]+1e-12 for i in range(len(vals)-1))
    assert math.isclose(vals[0], d/(sig_a+sig_b), rel_tol=0, abs_tol=1e-12)
    print(label, 'rho=-1', format(vals[0],'.12f'), 'rho=0',format(vals[2],'.12f'), 'rho=+1',format(vals[-1],'.12f'))

K=180/math.pi
x=13.58758434; sx=.16836678
check('DESI exact', 4.81,.17,K/x,K*sx/(x*x))
x=13.366; sx=.204
check('SDSS rounded', 4.81,.17,K/x,K*sx/(x*x))
print('independent QC: PASS (monotone pull and endpoint equality)')
