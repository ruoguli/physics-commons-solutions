#!/usr/bin/env python3
"""Exact algebra and direct-projection checks for the two-stream Eckart model."""
import math
import random
import sympy as sp
import numpy as np

# Exact closed-form identity checks.
d, v, w, n = sp.symbols("delta v w n", real=True)
D0 = 1 - v**2 - w**2
Dd = 1 - v**2 - d**2 * w**2
P = d*n*v*w**3*(1-d**2)*(1-v**2)/(D0*Dd**2)
Q = -d*n*v*w**3*(1-d**2)*(1-v**2+d**2*w**2)/(D0*Dd**2)
S = -d**3*n*v*w**5*(1-d**2)/(D0*Dd**2)
assert sp.factor(P + Q - S) == 0
assert sp.factor(Q/P + (1-v**2+d**2*w**2)/(1-v**2)) == 0
assert sp.factor(sp.limit(P/d, d, 0) - n*v*w**3/(D0*(1-v**2))) == 0
assert sp.factor(sp.limit(Q/d, d, 0) + n*v*w**3/(D0*(1-v**2))) == 0
print("SYMBOLIC_IDENTITIES_PASS 4/4")

ETA = np.diag([-1.0, 1.0, 1.0, 1.0])
def direct(delta, vy, vz, nsum=1.0):
    gamma = 1.0 / math.sqrt(1.0 - vy*vy - vz*vz)
    up = np.array([gamma, gamma*vy, 0.0, gamma*vz])
    um = np.array([gamma, gamma*vy, 0.0, -gamma*vz])
    npop, nmop = nsum*(1+delta)/2, nsum*(1-delta)/2
    N = npop*up + nmop*um
    T = npop*np.outer(up, up) + nmop*np.outer(um, um)
    proper_n = math.sqrt(-float(N @ ETA @ N))
    U = N/proper_n
    U_cov = ETA @ U
    Delta = np.eye(4) + np.outer(U, U_cov)
    q = -Delta @ T @ U_cov
    P_tensor = Delta @ T @ Delta.T
    Q_tensor = np.outer(q, U) + np.outer(U, q)
    energy = float(U_cov @ T @ U_cov)
    return T, U, q, P_tensor, Q_tensor, energy

rng = random.Random(5932)
max_err = 0.0
for _ in range(250):
    delta = rng.uniform(-0.95, 0.95)
    vy = rng.uniform(-0.75, 0.75)
    vzmax = math.sqrt(max(0.01, 0.90-vy*vy))
    vz = rng.uniform(0.02, min(0.65, vzmax))
    nsum = rng.uniform(0.1, 4.0)
    T, U, q, PT, QT, energy = direct(delta, vy, vz, nsum)
    D0v = 1-vy*vy-vz*vz
    Ddv = 1-vy*vy-delta*delta*vz*vz
    pclosed = delta*nsum*vy*vz**3*(1-delta**2)*(1-vy**2)/(D0v*Ddv**2)
    qclosed = -delta*nsum*vy*vz**3*(1-delta**2)*(1-vy**2+delta**2*vz**2)/(D0v*Ddv**2)
    sclosed = -delta**3*nsum*vy*vz**5*(1-delta**2)/(D0v*Ddv**2)
    errs = [abs(float(q @ (ETA@U))), np.max(np.abs(PT @ (ETA@U))),
            np.max(np.abs(T - energy*np.outer(U,U) - PT - QT)),
            abs(PT[1,3]-pclosed), abs(QT[1,3]-qclosed),
            abs(PT[1,3]+QT[1,3]-sclosed)]
    max_err = max(max_err, *[float(e) for e in errs])
    assert max(errs) < 2e-11
print(f"DIRECT_PROJECTION_PASS 250/250 max_abs_residual={max_err:.3e}")

vy, vz, h = 0.6, 0.4, 1e-5
T1,U1,q1,P1,Q1,E1 = direct(h,vy,vz)
T0,U0,q0,P0,Q0,E0 = direct(-h,vy,vz)
slpP=(P1[1,3]-P0[1,3])/(2*h)
slpQ=(Q1[1,3]-Q0[1,3])/(2*h)
ratio=slpQ/slpP
assert abs(ratio+1) < 1e-8
print(f"SYMMETRIC_LIMIT_PASS dQ_dP={ratio:.12f} at vy={vy}, vz={vz}")

# The cancellation survives smooth variation of n, v, and w across the crossing.
def varying(z):
    delta = 0.25*z
    vy, vz, nsum = 0.6+0.1*z, 0.4+0.05*z, 1.0+0.2*z
    _, _, _, PT, QT, _ = direct(delta, vy, vz, nsum)
    return PT[1,3], QT[1,3]
h = 1e-6
Pp, Qp = varying(h)
Pm, Qm = varying(-h)
dP = (Pp-Pm)/(2*h)
dQ = (Qp-Qm)/(2*h)
assert abs(dP+dQ) < 1e-8
print(f"VARIABLE_PREFactor_LIMIT d(P+Q)/dz={dP+dQ:.3e} dQ_dP={dQ/dP:.12f}")
