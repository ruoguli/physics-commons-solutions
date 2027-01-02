import os
import sys
import time
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.linalg import lu_factor, lu_solve, eigvals, svdvals


# =============================================================================
# PART 1: EXACT FIRST-PRINCIPLES 10-COMPONENT KERR LORENZ-GAUGE OPERATOR
# =============================================================================

# Component ordering matching arXiv:2611.05259:
# 0:vv, 1:vr, 2:vz, 3:vphi, 4:rr, 5:rz, 6:rphi, 7:zz, 8:zphi, 9:phiphi
SYM_PAIRS = [
    (0, 0), (0, 1), (0, 2), (0, 3),
    (1, 1), (1, 2), (1, 3),
    (2, 2), (2, 3),
    (3, 3),
]
PAIR_TO_IDX = {}
for _i, (_a, _b) in enumerate(SYM_PAIRS):
    PAIR_TO_IDX[(_a, _b)] = _i
    PAIR_TO_IDX[(_b, _a)] = _i

COMP_NAMES = ["vv", "vr", "vz", "vphi", "rr", "rz", "rphi", "zz", "zphi", "phiphi"]

# Radial prefactor exponents kappa^(mu nu) from Table I of arXiv:2611.05259
KAPPA = np.array([1, 1, 0, 0, 1, 0, 0, -1, -1, -1], dtype=np.float64)


def get_lambda_m(m: int) -> np.ndarray:
    """Angular prefactor exponents lambda_m^(mu nu) from Table I of arXiv:2611.05259."""
    am = abs(int(m))
    if am == 0:
        return np.array([0, 0, 0, 2, 0, 0, 2, -2, 2, 2], dtype=np.float64)
    elif am == 1:
        return np.array([1, 1, -1, 1, 1, -1, 1, -1, 1, 3], dtype=np.float64)
    return np.array([am, am, am - 2, am, am, am - 2, am, am - 4, am - 2, am], dtype=np.float64)


def kerr_omega(a: float, r0: float, M: float = 1.0) -> float:
    """Circular equatorial Kerr geodesic angular frequency Omega (a>0 prograde, a<0 retrograde)."""
    return 1.0 / (a + np.sqrt(r0**3 / M))


def kerr_horizons(a: float, M: float = 1.0):
    s = np.sqrt(M * M - a * a)
    return M + s, M - s


def kerr_isco(a: float, M: float = 1.0) -> float:
    """Exact Bardeen-Press-Teukolsky equatorial ISCO radius (a>0 prograde, a<0 retrograde)."""
    chi = a / M
    z1 = 1.0 + (1.0 - chi * chi) ** (1.0 / 3.0) * (
        (1.0 + chi) ** (1.0 / 3.0) + (1.0 - chi) ** (1.0 / 3.0)
    )
    z2 = np.sqrt(3.0 * chi * chi + z1 * z1)
    sgn = 1.0 if chi >= 0.0 else -1.0
    return M * (3.0 + z2 - sgn * np.sqrt((3.0 - z1) * (3.0 + z1 + 2.0 * z2)))


def exact_light_cylinders(a: float, r0: float, M: float = 1.0):
    """Exact inner and outer equatorial helical light cylinders r_LC^- < r0 < r_LC^+.

    Zeros of D_exact(r) = ((r^2+a^2)*Omega - a)^2 - Delta*(1 - a*Omega)^2
                        = r^2 * (g_{mu nu} k^mu k^nu)|_{theta=pi/2}
                        = r * [Omega^2 r^3 - (1 - a^2 Omega^2) r + 2 M (1 - a Omega)^2].
    Solved via exact depressed-cubic trigonometric Cardano formula (plus root verification).
    """
    rp, _ = kerr_horizons(a, M)
    om = kerr_omega(a, r0, M)
    # Depressed cubic: r^3 + p r + q = 0
    p_cub = -(1.0 - (a * om) ** 2) / (om * om)
    q_cub = 2.0 * M * ((1.0 - a * om) ** 2) / (om * om)
    # Three real roots when 4 p^3 + 27 q^2 < 0 (guaranteed for any timelike circular orbit r0 > r_LR)
    amp = 2.0 * np.sqrt(-p_cub / 3.0)
    arg = np.clip((3.0 * q_cub / (2.0 * p_cub)) * np.sqrt(-3.0 / p_cub), -1.0, 1.0)
    theta_c = np.arccos(arg) / 3.0
    roots = [amp * np.cos(theta_c - 2.0 * np.pi * k / 3.0) for k in range(3)]
    pos = sorted([float(rt) for rt in roots if rt > rp])
    assert len(pos) == 2, f"Expected 2 light cylinders > r+={rp:.4f}, got {roots}"
    return pos[0], pos[1]


def wkb_t_domain_phase(a: float, r0: float, m: int, r_v: float, r_u: float, M: float = 1.0):
    """Exact WKB radial oscillatory phase Phi_t = int_{r_v}^{r_u} k_r^osc(r) dr in t-domain (H=0)."""
    om = kerr_omega(a, r0, M)
    rs = np.linspace(r_v, r_u, 4000)
    Delta = rs**2 - 2.0 * M * rs + a**2
    D = ((rs**2 + a**2) * om - a) ** 2 - Delta * ((1.0 - a * om) ** 2)
    k_osc = m * np.sqrt(np.maximum(D, 0.0)) / Delta
    return float(np.trapezoid(k_osc, rs)), float(np.max(k_osc))


def kerr_metric_ef(r: np.ndarray, z: np.ndarray, a: float, M: float = 1.0):
    """Exact Kerr metric g_{mu nu} and inverse g^{mu nu} in ingoing EF (v, r, z=cos th, varphi)."""
    r = np.asarray(r, dtype=np.float64)
    z = np.asarray(z, dtype=np.float64)
    N = r.shape[0]
    s2 = 1.0 - z * z
    Sigma = r * r + a * a * z * z
    Delta = r * r - 2.0 * M * r + a * a
    r2a2 = r * r + a * a

    g = np.zeros((N, 4, 4), dtype=np.float64)
    g[:, 0, 0] = -(1.0 - 2.0 * M * r / Sigma)
    g[:, 0, 1] = 1.0
    g[:, 1, 0] = 1.0
    g[:, 0, 3] = -2.0 * M * a * r * s2 / Sigma
    g[:, 3, 0] = g[:, 0, 3]
    g[:, 1, 3] = -a * s2
    g[:, 3, 1] = g[:, 1, 3]
    g[:, 2, 2] = Sigma / s2
    g[:, 3, 3] = (r2a2 * r2a2 - a * a * Delta * s2) * s2 / Sigma

    ginv = np.zeros((N, 4, 4), dtype=np.float64)
    ginv[:, 0, 0] = a * a * s2 / Sigma
    ginv[:, 0, 1] = r2a2 / Sigma
    ginv[:, 1, 0] = ginv[:, 0, 1]
    ginv[:, 0, 3] = a / Sigma
    ginv[:, 3, 0] = ginv[:, 0, 3]
    ginv[:, 1, 1] = Delta / Sigma
    ginv[:, 1, 3] = a / Sigma
    ginv[:, 3, 1] = ginv[:, 1, 3]
    ginv[:, 2, 2] = s2 / Sigma
    ginv[:, 3, 3] = 1.0 / (Sigma * s2)
    return g, ginv


def _kerr_metric_and_derivs_exact(r: np.ndarray, z: np.ndarray, a: float, M: float = 1.0):
    """Exact analytic 1st and 2nd (r, z) partial derivatives of Kerr metric in ingoing EF."""
    r = np.asarray(r, dtype=np.float64)
    z = np.asarray(z, dtype=np.float64)
    N = r.shape[0]
    s2 = 1.0 - z * z
    Sigma = r * r + a * a * z * z
    r2a2 = r * r + a * a

    invS = 1.0 / Sigma
    invS2 = invS * invS
    invS3 = invS2 * invS
    f = r * invS
    fr = (a * a * z * z - r * r) * invS2
    fz = -2.0 * a * a * r * z * invS2
    frr = 2.0 * r * (r * r - 3.0 * a * a * z * z) * invS3
    frz = 2.0 * a * a * z * (3.0 * r * r - a * a * z * z) * invS3
    fzz = -2.0 * a * a * r * (r * r - 3.0 * a * a * z * z) * invS3

    g, ginv = kerr_metric_ef(r, z, a, M)
    dg = np.zeros((N, 4, 4, 4), dtype=np.float64)
    d2g = np.zeros((N, 4, 4, 4, 4), dtype=np.float64)

    dg[:, 0, 0, 1] = 2.0 * M * fr
    dg[:, 0, 0, 2] = 2.0 * M * fz
    d2g[:, 0, 0, 1, 1] = 2.0 * M * frr
    d2g[:, 0, 0, 1, 2] = 2.0 * M * frz
    d2g[:, 0, 0, 2, 1] = 2.0 * M * frz
    d2g[:, 0, 0, 2, 2] = 2.0 * M * fzz

    s2z = -2.0 * z
    s2zz = -2.0 * np.ones_like(z)
    dg[:, 0, 3, 1] = -2.0 * M * a * s2 * fr
    dg[:, 0, 3, 2] = -2.0 * M * a * (s2z * f + s2 * fz)
    d2g[:, 0, 3, 1, 1] = -2.0 * M * a * s2 * frr
    d2g[:, 0, 3, 1, 2] = -2.0 * M * a * (s2z * fr + s2 * frz)
    d2g[:, 0, 3, 2, 1] = d2g[:, 0, 3, 1, 2]
    d2g[:, 0, 3, 2, 2] = -2.0 * M * a * (s2zz * f + 2.0 * s2z * fz + s2 * fzz)
    dg[:, 3, 0, :] = dg[:, 0, 3, :]
    d2g[:, 3, 0, :, :] = d2g[:, 0, 3, :, :]

    dg[:, 1, 3, 2] = -a * s2z
    d2g[:, 1, 3, 2, 2] = -a * s2zz
    dg[:, 3, 1, :] = dg[:, 1, 3, :]
    d2g[:, 3, 1, :, :] = d2g[:, 1, 3, :, :]

    invs2 = 1.0 / s2
    invs2_z = 2.0 * z * invs2 * invs2
    invs2_zz = (2.0 + 6.0 * z * z) * (invs2**3)
    dg[:, 2, 2, 1] = 2.0 * r * invs2
    dg[:, 2, 2, 2] = r2a2 * invs2_z
    d2g[:, 2, 2, 1, 1] = 2.0 * invs2
    d2g[:, 2, 2, 1, 2] = 2.0 * r * invs2_z
    d2g[:, 2, 2, 2, 1] = d2g[:, 2, 2, 1, 2]
    d2g[:, 2, 2, 2, 2] = r2a2 * invs2_zz

    s4 = s2 * s2
    s4z = 2.0 * s2 * s2z
    s4zz = 2.0 * (s2z * s2z + s2 * s2zz)
    dg[:, 3, 3, 1] = 2.0 * r * s2 + 2.0 * M * a * a * s4 * fr
    dg[:, 3, 3, 2] = r2a2 * s2z + 2.0 * M * a * a * (s4z * f + s4 * fz)
    d2g[:, 3, 3, 1, 1] = 2.0 * s2 + 2.0 * M * a * a * s4 * frr
    d2g[:, 3, 3, 1, 2] = 2.0 * r * s2z + 2.0 * M * a * a * (s4z * fr + s4 * frz)
    d2g[:, 3, 3, 2, 1] = d2g[:, 3, 3, 1, 2]
    d2g[:, 3, 3, 2, 2] = r2a2 * s2zz + 2.0 * M * a * a * (s4zz * f + 2.0 * s4z * fz + s4 * fzz)
    return g, ginv, dg, d2g


def kerr_connection_and_riemann(r: np.ndarray, z: np.ndarray, a: float, M: float = 1.0):
    """Exact Christoffel symbols Gamma^lam_{mu nu}, d_alpha Gamma, and Riemann tensor R^alpha_mu^beta_nu."""
    g, ginv, dg, d2g = _kerr_metric_and_derivs_exact(r, z, a, M)
    G_low = 0.5 * (dg.transpose(0, 1, 2, 3) + dg.transpose(0, 1, 3, 2) - dg.transpose(0, 3, 1, 2))
    Gamma = np.einsum("plr,prmk->plmk", ginv, G_low)
    dginv = -np.einsum("pls,psta,ptr->plra", ginv, dg, ginv)
    dG_low = 0.5 * (d2g.transpose(0, 1, 2, 3, 4) + d2g.transpose(0, 1, 3, 2, 4) - d2g.transpose(0, 3, 1, 2, 4))
    dGamma = np.einsum("plra,prmk->plmka", dginv, G_low) + np.einsum("plr,prmka->plmka", ginv, dG_low)
    T1 = np.transpose(dGamma, (0, 1, 3, 4, 2))
    T2 = np.transpose(T1, (0, 1, 2, 4, 3))
    T3 = np.einsum("prml,plks->prsmk", Gamma, Gamma)
    T4 = np.transpose(T3, (0, 1, 2, 4, 3))
    R_ulll = T1 - T2 + T3 - T4
    Ricci = np.einsum("prsrk->psk", R_ulll)
    R_ambn = np.einsum("pbs,pamsk->pambk", ginv, R_ulll)
    return g, ginv, Gamma, dGamma, R_ulll, R_ambn, Ricci


def build_lorenz_operator_ef(
    r: np.ndarray, z: np.ndarray, a: float, m: int, omega, H: np.ndarray,
    M: float = 1.0, use_angular_prefactor: bool = True,
    kappa_override=None, lambda_override=None,
):
    """Exact 10-component Kerr Lorenz-gauge first-order flux form on (r, z) before compactification.
    Supports both real and complex frequency omega (for Bianchi-preserving complex-frequency preconditioning).
    """
    r = np.asarray(r, dtype=np.float64)
    z = np.asarray(z, dtype=np.float64)
    H = np.asarray(H, dtype=np.float64)
    N = r.shape[0]
    s2 = 1.0 - z * z
    Sigma = r * r + a * a * z * z
    Delta = r * r - 2.0 * M * r + a * a
    r2a2 = r * r + a * a

    g, ginv, Gamma, dGamma, R_ulll, R_ambn, _ = kerr_connection_and_riemann(r, z, a, M)
    G_up = np.einsum("pab,psab->ps", ginv, Gamma)

    C = np.zeros((N, 4, 10, 10), dtype=np.float64)
    dC_r = np.zeros((N, 4, 10, 10), dtype=np.float64)
    dC_z = np.zeros((N, 4, 10, 10), dtype=np.float64)
    for I, (mu, nu) in enumerate(SYM_PAIRS):
        for lam in range(4):
            J1 = PAIR_TO_IDX[(lam, nu)]
            J2 = PAIR_TO_IDX[(mu, lam)]
            C[:, :, I, J1] -= Gamma[:, lam, :, mu]
            C[:, :, I, J2] -= Gamma[:, lam, :, nu]
            dC_r[:, :, I, J1] -= dGamma[:, lam, :, mu, 1]
            dC_r[:, :, I, J2] -= dGamma[:, lam, :, nu, 1]
            dC_z[:, :, I, J1] -= dGamma[:, lam, :, mu, 2]
            dC_z[:, :, I, J2] -= dGamma[:, lam, :, nu, 2]

    Rmat = np.zeros((N, 10, 10), dtype=np.float64)
    for I, (mu, nu) in enumerate(SYM_PAIRS):
        for al in range(4):
            for be in range(4):
                Rmat[:, I, PAIR_TO_IDX[(al, be)]] += 2.0 * R_ambn[:, al, mu, be, nu]

    one_p_H = 1.0 + H
    q_r = np.zeros(N, dtype=np.complex128)
    dq_r_dr = np.zeros(N, dtype=np.complex128)
    mask = np.abs(one_p_H) > 1e-14
    if np.any(mask):
        rm, Dm, r2a2m = r[mask], Delta[mask], r2a2[mask]
        q_r[mask] = omega * one_p_H[mask] * r2a2m / Dm
        dq_r_dr[mask] = omega * one_p_H[mask] * 2.0 * M * (a * a - rm * rm) / (Dm * Dm)

    c_rr = ginv[:, 1, 1]
    c_zz = ginv[:, 2, 2]
    q_r_g11 = omega * one_p_H * r2a2 / Sigma
    scal_r = 2j * q_r_g11 - 2j * omega * ginv[:, 0, 1] + 2j * m * ginv[:, 1, 3] - G_up[:, 1]
    E_r = (2.0 * (
        ginv[:, 0, 1, None, None] * C[:, 0]
        + ginv[:, 1, 1, None, None] * C[:, 1]
        + ginv[:, 3, 1, None, None] * C[:, 3]
    )).astype(np.complex128)
    for I in range(10):
        E_r[:, I, I] += scal_r

    E_z = (2.0 * ginv[:, 2, 2, None, None] * C[:, 2]).astype(np.complex128)
    for I in range(10):
        E_z[:, I, I] -= G_up[:, 2]

    q_term = np.zeros(N, dtype=np.complex128)
    if np.any(mask):
        Dm, Sm, r2a2m, hm = Delta[mask], Sigma[mask], r2a2[mask], H[mask]
        q_term[mask] = (
            omega * omega * (1.0 - hm * hm) * r2a2m * r2a2m / (Sm * Dm)
            - 2.0 * m * omega * (1.0 + hm) * a * r2a2m / (Sm * Dm)
            + 1j * (ginv[mask, 1, 1] * dq_r_dr[mask] - G_up[mask, 1] * q_r[mask])
        )
    scal_0 = (
        q_term - omega * omega * ginv[:, 0, 0] + 2.0 * m * omega * ginv[:, 0, 3]
        - m * m * ginv[:, 3, 3] + 1j * omega * G_up[:, 0] - 1j * m * G_up[:, 3]
    )
    E_0 = Rmat.astype(np.complex128)
    for I in range(10):
        E_0[:, I, I] += scal_0

    gC_0 = ginv[:, 0, 0, None, None] * C[:, 0] + ginv[:, 1, 0, None, None] * C[:, 1] + ginv[:, 3, 0, None, None] * C[:, 3]
    gC_1 = ginv[:, 0, 1, None, None] * C[:, 0] + ginv[:, 1, 1, None, None] * C[:, 1] + ginv[:, 3, 1, None, None] * C[:, 3]
    gC_3 = ginv[:, 0, 3, None, None] * C[:, 0] + ginv[:, 1, 3, None, None] * C[:, 1] + ginv[:, 3, 3, None, None] * C[:, 3]
    E_0 += -2j * omega * gC_0 + 2j * q_r[:, None, None] * gC_1 + 2j * m * gC_3
    E_0 += (
        ginv[:, 1, 0, None, None] * dC_r[:, 0]
        + ginv[:, 1, 1, None, None] * dC_r[:, 1]
        + ginv[:, 1, 3, None, None] * dC_r[:, 3]
        + ginv[:, 2, 2, None, None] * dC_z[:, 2]
    )
    E_0 += np.einsum("pab,paik,pbkj->pij", ginv, C, C, optimize=True)
    E_0 -= np.einsum("ps,psij->pij", G_up, C)

    kappa = KAPPA if kappa_override is None else np.asarray(kappa_override, dtype=np.float64)
    if lambda_override is not None:
        lam = np.asarray(lambda_override, dtype=np.float64)
    else:
        lam = get_lambda_m(m) if use_angular_prefactor else np.zeros(10, dtype=np.float64)

    pr1 = -kappa[None, :] / r[:, None]
    pr2 = kappa[None, :] * (kappa[None, :] + 1.0) / (r[:, None] ** 2)
    pz1 = -lam[None, :] * z[:, None] / s2[:, None]
    pz2 = lam[None, :] * (lam[None, :] - 2.0) * (z[:, None] ** 2) / (s2[:, None] ** 2) - lam[None, :] / s2[:, None]
    dk = kappa[:, None] - kappa[None, :]
    dl = 0.5 * (lam[None, :] - lam[:, None])
    ratio = (r[:, None, None] ** dk[None, :, :]) * (s2[:, None, None] ** dl[None, :, :])

    A_r = ratio * E_r
    A_z = ratio * E_z
    A_0 = ratio * (E_0 + E_r * pr1[:, None, :] + E_z * pz1[:, None, :])
    for I in range(10):
        A_r[:, I, I] += 2.0 * c_rr * pr1[:, I]
        A_z[:, I, I] += 2.0 * c_zz * pz1[:, I]
        A_0[:, I, I] += c_rr * pr2[:, I] + c_zz * pz2[:, I]

    scale = -Sigma / r2a2
    alpha_r = Delta / r2a2
    alpha_z = s2 / r2a2
    d_alpha_r = 2.0 * M * (r * r - a * a) / (r2a2 * r2a2)
    d_alpha_z = -2.0 * z / r2a2

    gamma_r = scale[:, None, None] * A_r
    gamma_z = scale[:, None, None] * A_z
    beta = scale[:, None, None] * A_0
    for I in range(10):
        gamma_r[:, I, I] += d_alpha_r
        gamma_z[:, I, I] += d_alpha_z
    return alpha_r, alpha_z, gamma_r, gamma_z, beta


def evaluate_lorenz_gauge_Z(
    psi, dpsi_dr, dpsi_dz, r, z, a, m, omega, H, M=1.0,
    use_angular_prefactor=True, kappa_override=None, lambda_override=None,
):
    """Exact Lorenz gauge violation Z_mu = nabla^nu hbar_{mu nu}."""
    r = np.asarray(r, dtype=np.float64)
    z = np.asarray(z, dtype=np.float64)
    H = np.asarray(H, dtype=np.float64)
    N = r.shape[0]
    s2 = 1.0 - z * z
    Delta = r * r - 2.0 * M * r + a * a
    r2a2 = r * r + a * a
    _, ginv, Gamma, _, _, _, _ = kerr_connection_and_riemann(r, z, a, M)
    kappa = KAPPA if kappa_override is None else np.asarray(kappa_override, dtype=np.float64)
    if lambda_override is not None:
        lam = np.asarray(lambda_override, dtype=np.float64)
    else:
        lam = get_lambda_m(m) if use_angular_prefactor else np.zeros(10)

    P = (r[:, None] ** (-kappa[None, :])) * (s2[:, None] ** (0.5 * lam[None, :]))
    pr1 = -kappa[None, :] / r[:, None]
    pz1 = -lam[None, :] * z[:, None] / s2[:, None]
    hbar10 = P * psi
    dh_dr_s = P * (dpsi_dr + pr1 * psi)
    dh_dz = P * (dpsi_dz + pz1 * psi)

    one_p_H = 1.0 + H
    q_r = np.zeros(N, dtype=np.complex128)
    mask = np.abs(one_p_H) > 1e-14
    if np.any(mask):
        q_r[mask] = omega * one_p_H[mask] * r2a2[mask] / Delta[mask]

    h = np.zeros((N, 4, 4), dtype=np.complex128)
    dh = np.zeros((N, 4, 4, 4), dtype=np.complex128)
    for I, (mu, nu) in enumerate(SYM_PAIRS):
        h[:, mu, nu] = hbar10[:, I]
        h[:, nu, mu] = hbar10[:, I]
        dh[:, 0, mu, nu] = -1j * omega * hbar10[:, I]
        dh[:, 1, mu, nu] = dh_dr_s[:, I] + 1j * q_r * hbar10[:, I]
        dh[:, 2, mu, nu] = dh_dz[:, I]
        dh[:, 3, mu, nu] = 1j * m * hbar10[:, I]
        if mu != nu:
            dh[:, :, nu, mu] = dh[:, :, mu, nu]
    nabla_h = dh - np.einsum("plam,plk->pamk", Gamma, h) - np.einsum("plak,pml->pamk", Gamma, h)
    return np.einsum("pak,pamk->pm", ginv, nabla_h)


# =============================================================================
# PART 2: 2D SPECTRAL DG DISCRETIZATION, MULTIGRID, SCHWARZ & BLOCK-THOMAS
# =============================================================================

def leggauss_ops(N: int):
    xi, w = np.polynomial.legendre.leggauss(N)
    diff = xi[:, None] - xi[None, :]
    np.fill_diagonal(diff, 1.0)
    bary = 1.0 / np.prod(diff, axis=1)
    D = (bary[None, :] / bary[:, None]) / (xi[:, None] - xi[None, :] + np.eye(N))
    np.fill_diagonal(D, 0.0)
    np.fill_diagonal(D, -np.sum(D, axis=1))

    def interp_vec(x_eval):
        d = x_eval - xi
        if np.any(np.abs(d) < 1e-15):
            out = np.zeros(N); out[np.argmin(np.abs(d))] = 1.0; return out
        v = bary / d
        return v / np.sum(v)

    return xi, w, D, interp_vec(-1.0), interp_vec(+1.0)


def lagrange_interp_matrix(xi_from: np.ndarray, xi_to: np.ndarray) -> np.ndarray:
    N = len(xi_from)
    diff = xi_from[:, None] - xi_from[None, :]
    np.fill_diagonal(diff, 1.0)
    bary = 1.0 / np.prod(diff, axis=1)
    M = np.zeros((len(xi_to), N), dtype=np.float64)
    for i, x in enumerate(xi_to):
        d = x - xi_from
        idx = np.argmin(np.abs(d))
        if abs(d[idx]) < 1e-14:
            M[i, idx] = 1.0
        else:
            v = bary / d
            M[i, :] = v / np.sum(v)
    return M


def smoothstep_quintic(x: np.ndarray) -> np.ndarray:
    out = np.sign(x)
    mask = np.abs(x) <= 1.0
    xm = x[mask]
    out[mask] = 0.125 * (15.0 * xm - 10.0 * xm**3 + 3.0 * xm**5)
    return out


def sigma_to_r_and_jac(sigma: np.ndarray, r_u: float):
    sigma = np.asarray(sigma, dtype=np.float64)
    r = sigma.copy()
    dsig_dr = np.ones_like(sigma)
    dr_dsig = np.ones_like(sigma)
    mask = sigma > r_u
    if np.any(mask):
        denom = 2.0 * r_u - sigma[mask]
        r[mask] = (r_u * r_u) / denom
        dsig_dr[mask] = (denom * denom) / (r_u * r_u)
        dr_dsig[mask] = (r_u * r_u) / (denom * denom)
    return r, dsig_dr, dr_dsig


class DGMesh2D:
    def __init__(self, sig_edges, z_edges, r_v, r_u, N_sig=5, N_z=5, n_comp=10):
        self.sig_edges = np.asarray(sig_edges, dtype=np.float64)
        self.z_edges = np.asarray(z_edges, dtype=np.float64)
        self.r_v = float(r_v)
        self.r_u = float(r_u)
        self.Nx = len(self.sig_edges) - 1
        self.Nz = len(self.z_edges) - 1
        self.N_sig = int(N_sig)
        self.N_z = int(N_z)
        self.n_comp = int(n_comp)
        self.n_elem = self.Nx * self.Nz
        self.n_pts_elem = self.N_sig * self.N_z
        self.n_dof_elem = self.n_pts_elem * self.n_comp
        self.n_dof = self.n_elem * self.n_dof_elem
        self.xi_s, self.w_s, self.D_s, self.Lm_s, self.Lp_s = leggauss_ops(self.N_sig)
        self.xi_z, self.w_z, self.D_z, self.Lm_z, self.Lp_z = leggauss_ops(self.N_z)
        self.sig_mid = 0.5 * (self.sig_edges[:-1] + self.sig_edges[1:])
        self.H_col = np.where(self.sig_mid < self.r_v, -1.0, np.where(self.sig_mid > self.r_u, 1.0, 0.0))
        self.vtu_jump_faces = {ix for ix in range(self.Nx - 1) if abs(self.H_col[ix + 1] - self.H_col[ix]) > 0.5}

    def elem_idx(self, ix, iz):
        return iz * self.Nx + ix

    def elem_dof_slice(self, ix, iz):
        e = self.elem_idx(ix, iz)
        return slice(e * self.n_dof_elem, (e + 1) * self.n_dof_elem)

    def elem_coords(self, ix, iz):
        sL, sR = self.sig_edges[ix], self.sig_edges[ix + 1]
        zB, zT = self.z_edges[iz], self.z_edges[iz + 1]
        sig_1d = 0.5 * (sR - sL) * self.xi_s + 0.5 * (sR + sL)
        z_1d = 0.5 * (zT - zB) * self.xi_z + 0.5 * (zT + zB)
        SS, ZZ = np.meshgrid(sig_1d, z_1d, indexing="ij")
        return SS, ZZ, sR - sL, zT - zB

    def mass_diag(self):
        M_diag = np.empty(self.n_dof, dtype=np.float64)
        W2d = np.outer(self.w_s, self.w_z).ravel()
        for iz in range(self.Nz):
            hz = self.z_edges[iz + 1] - self.z_edges[iz]
            for ix in range(self.Nx):
                hs = self.sig_edges[ix + 1] - self.sig_edges[ix]
                M_diag[self.elem_dof_slice(ix, iz)] = np.repeat(0.25 * hs * hz * W2d, self.n_comp)
        return M_diag


def make_5x3_edges(a, r0, wt_half_r, r_v, r_u, z_wt=0.5, subdiv_r=(1, 1, 1, 1, 1), subdiv_z=(1, 1, 1), M=1.0):
    rp, _ = kerr_horizons(a, M)
    r_blocks = [rp, r_v, r0 - wt_half_r, r0 + wt_half_r, r_u, 2.0 * r_u]
    assert all(r_blocks[i] < r_blocks[i + 1] for i in range(5)), f"Invalid blocks: {r_blocks}"
    sig_edges = [r_blocks[0]]
    for b in range(5):
        sig_edges.extend(np.linspace(r_blocks[b], r_blocks[b + 1], subdiv_r[b] + 1)[1:].tolist())
    z_blocks = [-1.0, -z_wt, z_wt, 1.0]
    z_edges = [z_blocks[0]]
    for b in range(3):
        z_edges.extend(np.linspace(z_blocks[b], z_blocks[b + 1], subdiv_z[b] + 1)[1:].tolist())
    return np.array(sig_edges), np.array(z_edges), r_v, r_u


def prescribed_corridor_layout(a: float, r0: float, m: int, M: float = 1.0, z_wt: float = 0.5):
    """Fixed layout for the manufactured test from (a, r0, m):
      1. Compute exact helical light cylinders r_LC^- < r0 < r_LC^+ from depressed cubic.
      2. Place v->t and t->u transitions strictly inside (r_LC^-, r_LC^+) so Phi_t = 0:
           r_v = r_LC^- + 0.30 * (r0 - r_LC^-)
           r_u = r0 + 0.90 * (r_LC^+ - r0)
           wt  = 0.45 * min(r0 - r_v, r_u - r0)
      3. Keep single u-domain radial block (uL = 1) to avoid high-Peclet interior faces near I+.
      4. Record the phase proxy Phi_u = (m+1)/(2*Omega*r_u).
    """
    rp, _ = kerr_horizons(a, M)
    om = kerr_omega(a, r0, M)
    l1, l2 = exact_light_cylinders(a, r0, M)
    r_v = l1 + 0.30 * (r0 - l1)
    r_u = r0 + 0.90 * (l2 - r0)
    wt = 0.45 * min(r0 - r_v, r_u - r0)
    sig_edges = np.array([rp, r_v, r0 - wt, r0 + wt, r_u, 2.0 * r_u], dtype=np.float64)
    z_edges = np.array([-1.0, -z_wt, z_wt, 1.0], dtype=np.float64)
    phi_u = (m + 1.0) / (2.0 * om * r_u)
    N_u_rec = None  # previous order formula withdrawn
    return sig_edges, z_edges, r_v, r_u, wt, (l1, l2), phi_u, N_u_rec


def assemble_dg_matrix(
    mesh: DGMesh2D, a: float, m: int, r0: float, M: float = 1.0,
    penalty_C: float = 1.5, scalar_only: bool = False,
    omega_override=None, complex_shift_pde=None,
):
    """Assemble exact strong-form Legendre-Gauss internal-penalty DG matrix A (CSC)."""
    omega = kerr_omega(a, r0, M) if omega_override is None else complex(omega_override)
    k_freq = m * omega
    nc = 1 if scalar_only else mesh.n_comp
    assert nc == mesh.n_comp

    Ns, Nz = mesh.N_sig, mesh.N_z
    npts = Ns * Nz
    ndof_e = npts * nc
    Is, Iz = np.eye(Ns), np.eye(Nz)
    Dxi_2d = np.kron(mesh.D_s, Iz)
    Deta_2d = np.kron(Is, mesh.D_z)
    W2d = np.outer(mesh.w_s, mesh.w_z).ravel()
    L_left = np.kron(mesh.Lm_s[None, :], Iz)
    L_right = np.kron(mesh.Lp_s[None, :], Iz)
    L_bot = np.kron(Is, mesh.Lm_z[None, :])
    L_top = np.kron(Is, mesh.Lp_z[None, :])

    rows_list, cols_list, vals_list = [], [], []

    def add_block(e_row, e_col, B):
        r0_i, c0_i = e_row * ndof_e, e_col * ndof_e
        nz_r, nz_c = np.nonzero(np.abs(B) > 1e-15)
        if len(nz_r):
            rows_list.append(r0_i + nz_r)
            cols_list.append(c0_i + nz_c)
            vals_list.append(B[nz_r, nz_c])

    def add_scalar_offdiag(e_row, e_col, F_pts):
        nz_p, nz_q = np.nonzero(np.abs(F_pts) > 1e-15)
        if not len(nz_p):
            return
        r0_i, c0_i = e_row * ndof_e, e_col * ndof_e
        c_idx = np.arange(nc, dtype=np.int64)
        rows_list.append((r0_i + nz_p[:, None] * nc + c_idx[None, :]).ravel())
        cols_list.append((c0_i + nz_q[:, None] * nc + c_idx[None, :]).ravel())
        vals_list.append(np.repeat(F_pts[nz_p, nz_q], nc))

    def eval_scalar_coeffs(r, z, H):
        s2 = 1.0 - z * z
        Delta = r * r - 2.0 * M * r + a * a
        r2a2 = r * r + a * a
        ar, az = Delta / r2a2, s2 / r2a2
        beta_s = (
            m * (m + 1) + (2.0 * M / r) * (1.0 - a * a / (M * r))
            + (2j * a * m / r) * (1.0 + a * omega * H)
        ) / r2a2 + (m * m * omega * omega * a * a * s2) / r2a2
        h_part = np.zeros_like(r, dtype=np.complex128)
        m1 = np.abs(H + 1.0) < 1e-13
        if np.any(m1):
            h_part[m1] = -2.0 * a * m * m * omega / r2a2[m1]
        mo = ~m1
        if np.any(mo):
            rm, Dm, r2a2m, Hm = r[mo], Delta[mo], r2a2[mo], H[mo]
            h_part[mo] = (r2a2m / Dm) * (
                m * m * omega * omega * (Hm * Hm - 1.0)
                + (2.0 * a * m * m * omega / r2a2m) * (2.0 * M * rm / r2a2m + Hm)
            )
        beta_s = beta_s + h_part
        gr_s = 2.0 * (a * a * Delta / (r * r2a2 * r2a2) - 1j * m * a / r2a2 - 1j * m * omega * H)
        gz_s = (2.0 * m * z / r2a2).astype(np.complex128)
        return ar, az, gr_s[:, None, None], gz_s[:, None, None], beta_s[:, None, None]

    all_sig, all_z, all_H = [], [], []
    for iz in range(mesh.Nz):
        for ix in range(mesh.Nx):
            SS, ZZ, _, _ = mesh.elem_coords(ix, iz)
            all_sig.append(SS.ravel())
            all_z.append(ZZ.ravel())
            all_H.append(np.full(npts, mesh.H_col[ix], dtype=np.float64))
    all_sig = np.concatenate(all_sig)
    all_z = np.concatenate(all_z)
    all_H = np.concatenate(all_H)
    all_r, all_dsig_dr, all_dr_dsig = sigma_to_r_and_jac(all_sig, mesh.r_u)

    if scalar_only:
        all_ar, all_az, all_gr, all_gz, all_bt = eval_scalar_coeffs(all_r, all_z, all_H)
    else:
        all_ar, all_az, all_gr, all_gz, all_bt = build_lorenz_operator_ef(
            all_r, all_z, a, m, k_freq, all_H, M
        )

    all_a_sig = all_ar * all_dsig_dr
    all_a_z = all_az * all_dr_dsig
    all_g_sig = all_gr
    all_g_z = all_gz * all_dr_dsig[:, None, None]
    all_b_eff = all_bt * all_dr_dsig[:, None, None]
    if complex_shift_pde is not None:
        all_b_eff = all_b_eff + complex_shift_pde(all_sig, all_z, all_r, all_H, nc)

    idx_p = np.arange(npts)
    for iz in range(mesh.Nz):
        zB, zT = mesh.z_edges[iz], mesh.z_edges[iz + 1]
        hz = zT - zB
        for ix in range(mesh.Nx):
            sL, sR = mesh.sig_edges[ix], mesh.sig_edges[ix + 1]
            hs = sR - sL
            e_id = mesh.elem_idx(ix, iz)
            psl = slice(e_id * npts, (e_id + 1) * npts)
            a_sig, a_z = all_a_sig[psl], all_a_z[psl]
            g_sig, g_z, b_eff = all_g_sig[psl], all_g_z[psl], all_b_eff[psl]

            M_vec = (0.25 * hs * hz) * W2d
            Dsig = (2.0 / hs) * Dxi_2d
            Dz = (2.0 / hz) * Deta_2d
            Vol_prin = -(
                (M_vec[:, None] * Dsig) @ (a_sig[:, None] * Dsig)
                + (M_vec[:, None] * Dz) @ (a_z[:, None] * Dz)
            )
            B_diag = np.zeros((ndof_e, ndof_e), dtype=np.complex128)
            B4 = B_diag.reshape(npts, nc, npts, nc)
            for c in range(nc):
                B4[:, c, :, c] += Vol_prin
            B4 += (M_vec[:, None, None] * g_sig)[:, :, None, :] * Dsig[:, None, :, None]
            B4 += (M_vec[:, None, None] * g_z)[:, :, None, :] * Dz[:, None, :, None]
            B4[idx_p, :, idx_p, :] += M_vec[:, None, None] * b_eff

            def add_face(nb_ix, nb_iz, n_sgn, L_int, L_ext, D_int_n, D_ext_n,
                         w_face, J_surf, h_int, h_ext, p_ord, alpha_face, has_vtu_jump):
                sig_pen = penalty_C * ((p_ord + 1.0) ** 2) / min(h_int, h_ext)
                Wf = J_surf * w_face
                nF_int = (n_sgn * alpha_face)[:, None] * (L_int @ D_int_n)
                nF_ext = (n_sgn * alpha_face)[:, None] * (L_ext @ D_ext_n)
                w_a_n = Wf * alpha_face * n_sgn
                DT_LT = D_int_n.T @ L_int.T
                LT = L_int.T
                F_ii = (
                    -0.5 * (DT_LT * w_a_n[None, :]) @ L_int
                    + 0.5 * (LT * Wf[None, :]) @ nF_int
                    + (LT * (Wf * sig_pen * alpha_face)[None, :]) @ L_int
                ).astype(np.complex128)
                F_ij = (
                    +0.5 * (DT_LT * w_a_n[None, :]) @ L_ext
                    - 0.5 * (LT * Wf[None, :]) @ nF_ext
                    - (LT * (Wf * sig_pen * alpha_face)[None, :]) @ L_ext
                ).astype(np.complex128)
                if has_vtu_jump:
                    jc = -0.25j * k_freq * Wf
                    F_ii += (LT * jc[None, :]) @ L_int
                    F_ij += (LT * jc[None, :]) @ L_ext
                for c in range(nc):
                    B4[:, c, :, c] += F_ii
                add_scalar_offdiag(e_id, mesh.elem_idx(nb_ix, nb_iz), F_ij)

            if ix > 0:
                z_fc = 0.5 * hz * mesh.xi_z + 0.5 * (zT + zB)
                r_fc, ds_fc, _ = sigma_to_r_and_jac(np.full_like(z_fc, sL), mesh.r_u)
                a_fc = (r_fc**2 - 2.0 * M * r_fc + a**2) / (r_fc**2 + a**2) * ds_fc
                h_ext = mesh.sig_edges[ix] - mesh.sig_edges[ix - 1]
                add_face(ix - 1, iz, -1.0, L_left, L_right, Dsig, (2.0 / h_ext) * Dxi_2d,
                         mesh.w_z, 0.5 * hz, hs, h_ext, Ns - 1, a_fc, (ix - 1) in mesh.vtu_jump_faces)
            if ix < mesh.Nx - 1:
                z_fc = 0.5 * hz * mesh.xi_z + 0.5 * (zT + zB)
                r_fc, ds_fc, _ = sigma_to_r_and_jac(np.full_like(z_fc, sR), mesh.r_u)
                a_fc = (r_fc**2 - 2.0 * M * r_fc + a**2) / (r_fc**2 + a**2) * ds_fc
                h_ext = mesh.sig_edges[ix + 2] - mesh.sig_edges[ix + 1]
                add_face(ix + 1, iz, +1.0, L_right, L_left, Dsig, (2.0 / h_ext) * Dxi_2d,
                         mesh.w_z, 0.5 * hz, hs, h_ext, Ns - 1, a_fc, ix in mesh.vtu_jump_faces)
            if iz > 0:
                s_fc = 0.5 * hs * mesh.xi_s + 0.5 * (sR + sL)
                r_fc, _, dr_fc = sigma_to_r_and_jac(s_fc, mesh.r_u)
                a_fc = (1.0 - zB * zB) / (r_fc**2 + a**2) * dr_fc
                h_ext = mesh.z_edges[iz] - mesh.z_edges[iz - 1]
                add_face(ix, iz - 1, -1.0, L_bot, L_top, Dz, (2.0 / h_ext) * Deta_2d,
                         mesh.w_s, 0.5 * hs, hz, h_ext, Nz - 1, a_fc, False)
            if iz < mesh.Nz - 1:
                s_fc = 0.5 * hs * mesh.xi_s + 0.5 * (sR + sL)
                r_fc, _, dr_fc = sigma_to_r_and_jac(s_fc, mesh.r_u)
                a_fc = (1.0 - zT * zT) / (r_fc**2 + a**2) * dr_fc
                h_ext = mesh.z_edges[iz + 2] - mesh.z_edges[iz + 1]
                add_face(ix, iz + 1, +1.0, L_top, L_bot, Dz, (2.0 / h_ext) * Deta_2d,
                         mesh.w_s, 0.5 * hs, hz, h_ext, Nz - 1, a_fc, False)
            add_block(e_id, e_id, B_diag)

    return sp.csc_matrix(
        (np.concatenate(vals_list), (np.concatenate(rows_list), np.concatenate(cols_list))),
        shape=(mesh.n_dof, mesh.n_dof),
    )


class AdditiveSchwarzSmoother:
    """Model overlapping additive Schwarz smoother (face neighbors + quintic smoothstep)."""

    def __init__(self, mesh: DGMesh2D, A: sp.csc_matrix, overlap: int = 1,
                 shift_mode: str = "none", shift_param: float = 0.0,
                 A_shift: sp.csc_matrix = None, n_passes: int = 2):
        self.mesh = mesh
        self.A = A.tocsr()
        self.n_passes = int(n_passes)
        A_src = (A_shift if A_shift is not None else A).tocsc()
        M_diag = mesh.mass_diag() if shift_mode == "mass_scalar" else None
        Ns, Nz, nc = mesh.N_sig, mesh.N_z, mesh.n_comp
        ov = min(int(overlap), Ns - 1, Nz - 1)

        def face_ov_weights(xi_1d, ov_pts):
            if ov_pts <= 0:
                return np.ones_like(xi_1d), np.zeros(0), np.zeros(0)
            delta = 1.0 + xi_1d[ov_pts]
            wc = 0.5 * (smoothstep_quintic((xi_1d + 1.0) / delta) - smoothstep_quintic((xi_1d - 1.0) / delta))
            wr = 0.5 * (smoothstep_quintic((3.0 + xi_1d[:ov_pts]) / delta) - smoothstep_quintic((1.0 + xi_1d[:ov_pts]) / delta))
            wl = 0.5 * (smoothstep_quintic((-1.0 + xi_1d[-ov_pts:]) / delta) - smoothstep_quintic((-3.0 + xi_1d[-ov_pts:]) / delta))
            return wc, wl, wr

        ws_c, ws_l, ws_r = face_ov_weights(mesh.xi_s, ov)
        wz_c, wz_b, wz_t = face_ov_weights(mesh.xi_z, ov)

        self.sub_dofs, self.sub_lu, raw_weights = [], [], []
        weight_sum = np.zeros(mesh.n_dof, dtype=np.float64)

        for iz in range(mesh.Nz):
            for ix in range(mesh.Nx):
                dofs, wts = [], []
                ws_loc = np.where(mesh.xi_s < 0, 1.0, ws_c) if ix == 0 else ws_c.copy()
                if ix == mesh.Nx - 1:
                    ws_loc = np.where(mesh.xi_s > 0, 1.0, ws_loc)
                wz_loc = np.where(mesh.xi_z < 0, 1.0, wz_c) if iz == 0 else wz_c.copy()
                if iz == mesh.Nz - 1:
                    wz_loc = np.where(mesh.xi_z > 0, 1.0, wz_loc)

                base = mesh.elem_idx(ix, iz) * mesh.n_dof_elem
                for ps in range(Ns):
                    for pz in range(Nz):
                        p0, wv = base + (ps * Nz + pz) * nc, ws_loc[ps] * wz_loc[pz]
                        dofs.extend(range(p0, p0 + nc))
                        wts.extend([wv] * nc)
                if ov > 0:
                    if ix > 0:
                        nb = mesh.elem_idx(ix - 1, iz) * mesh.n_dof_elem
                        for io, ps in enumerate(range(Ns - ov, Ns)):
                            for pz in range(Nz):
                                p0, wv = nb + (ps * Nz + pz) * nc, ws_l[io] * wz_loc[pz]
                                dofs.extend(range(p0, p0 + nc)); wts.extend([wv] * nc)
                    if ix < mesh.Nx - 1:
                        nb = mesh.elem_idx(ix + 1, iz) * mesh.n_dof_elem
                        for io, ps in enumerate(range(ov)):
                            for pz in range(Nz):
                                p0, wv = nb + (ps * Nz + pz) * nc, ws_r[io] * wz_loc[pz]
                                dofs.extend(range(p0, p0 + nc)); wts.extend([wv] * nc)
                    if iz > 0:
                        nb = mesh.elem_idx(ix, iz - 1) * mesh.n_dof_elem
                        for ps in range(Ns):
                            for io, pz in enumerate(range(Nz - ov, Nz)):
                                p0, wv = nb + (ps * Nz + pz) * nc, ws_loc[ps] * wz_b[io]
                                dofs.extend(range(p0, p0 + nc)); wts.extend([wv] * nc)
                    if iz < mesh.Nz - 1:
                        nb = mesh.elem_idx(ix, iz + 1) * mesh.n_dof_elem
                        for ps in range(Ns):
                            for io, pz in enumerate(range(ov)):
                                p0, wv = nb + (ps * Nz + pz) * nc, ws_loc[ps] * wz_t[io]
                                dofs.extend(range(p0, p0 + nc)); wts.extend([wv] * nc)

                da = np.array(dofs, dtype=np.int64)
                wa = np.array(wts, dtype=np.float64)
                weight_sum[da] += wa
                A_sub = A_src[da, :][:, da].toarray()
                if shift_mode == "spectre_unweighted" and shift_param != 0.0:
                    A_sub[np.diag_indices_from(A_sub)] -= 1j * shift_param
                elif shift_mode == "mass_scalar" and shift_param != 0.0:
                    A_sub[np.diag_indices_from(A_sub)] -= 1j * shift_param * M_diag[da]
                self.sub_dofs.append(da)
                self.sub_lu.append(lu_factor(A_sub, check_finite=False))
                raw_weights.append(wa)

        self.sub_weights = [w / weight_sum[d] for w, d in zip(raw_weights, self.sub_dofs)]

    def smooth(self, u: np.ndarray, b: np.ndarray, n_passes: int = None) -> np.ndarray:
        passes = self.n_passes if n_passes is None else n_passes
        u = u.copy()
        for _ in range(passes):
            r = b - self.A @ u
            du = np.zeros_like(u)
            for dofs, lf, wts in zip(self.sub_dofs, self.sub_lu, self.sub_weights):
                du[dofs] += wts * lu_solve(lf, r[dofs], check_finite=False)
            u += du
        return u


class BlockTridiagonalSolver:
    """Exact O(Nx * (Nz * Ns * Nz_pts * nc)^3) radial block-Thomas direct solver."""

    def __init__(self, mesh: DGMesh2D, A: sp.csc_matrix):
        self.Nx = mesh.Nx
        A_csr = A.tocsr()
        self.col_dofs = [
            np.concatenate([
                np.arange(mesh.elem_dof_slice(ix, iz).start, mesh.elem_dof_slice(ix, iz).stop, dtype=np.int64)
                for iz in range(mesh.Nz)
            ])
            for ix in range(self.Nx)
        ]
        self.L_blocks, self.U_blocks, self.S_lu = [None] * self.Nx, [None] * self.Nx, [None] * self.Nx
        for ix in range(self.Nx):
            ci = self.col_dofs[ix]
            Di = A_csr[ci, :][:, ci].toarray()
            if ix < self.Nx - 1:
                self.U_blocks[ix] = A_csr[ci, :][:, self.col_dofs[ix + 1]].toarray()
            if ix > 0:
                Li = A_csr[ci, :][:, self.col_dofs[ix - 1]].toarray()
                self.L_blocks[ix] = Li
                Di = Di - Li @ lu_solve(self.S_lu[ix - 1], self.U_blocks[ix - 1], check_finite=False)
            self.S_lu[ix] = lu_factor(Di, check_finite=False)

    def solve(self, b: np.ndarray) -> np.ndarray:
        x = np.empty_like(b, dtype=np.complex128)
        y = [None] * self.Nx
        for ix in range(self.Nx):
            rhs = b[self.col_dofs[ix]].copy()
            if ix > 0:
                rhs -= self.L_blocks[ix] @ y[ix - 1]
            y[ix] = lu_solve(self.S_lu[ix], rhs, check_finite=False)
        xc = [None] * self.Nx
        xc[-1] = y[-1]
        for ix in range(self.Nx - 2, -1, -1):
            xc[ix] = y[ix] - lu_solve(self.S_lu[ix], self.U_blocks[ix] @ xc[ix + 1], check_finite=False)
        for ix in range(self.Nx):
            x[self.col_dofs[ix]] = xc[ix]
        return x


def build_p_prolongation(coarse_mesh: DGMesh2D, fine_mesh: DGMesh2D) -> sp.csc_matrix:
    Ps = lagrange_interp_matrix(coarse_mesh.xi_s, fine_mesh.xi_s)
    Pz = lagrange_interp_matrix(coarse_mesh.xi_z, fine_mesh.xi_z)
    P_elem = np.kron(np.kron(Ps, Pz), np.eye(coarse_mesh.n_comp))
    return sp.block_diag([sp.csc_matrix(P_elem) for _ in range(coarse_mesh.n_elem)], format="csc")


class MultigridSchwarzPreconditioner:
    def __init__(self, levels_A, levels_smoothers, prolongations, use_bottom_solver=False, bottom_A_shift=None):
        self.levels_A = [A.tocsr() for A in levels_A]
        self.smoothers = levels_smoothers
        self.P = [P.tocsr() for P in prolongations]
        self.R = [P.T.tocsr() for P in prolongations]
        self.use_bottom_solver = use_bottom_solver
        self.n_levels = len(levels_A)
        if use_bottom_solver:
            Ab = bottom_A_shift if bottom_A_shift is not None else levels_A[0]
            self.bottom_lu = BlockTridiagonalSolver(levels_smoothers[0].mesh, Ab.tocsc())
        else:
            self.bottom_lu = None

    def v_cycle(self, level: int, b: np.ndarray) -> np.ndarray:
        if level == 0:
            return self.bottom_lu.solve(b) if self.use_bottom_solver else self.smoothers[0].smooth(np.zeros_like(b), b)
        u = self.smoothers[level].smooth(np.zeros_like(b), b)
        r_c = self.R[level - 1] @ (b - self.levels_A[level] @ u)
        u = u + self.P[level - 1] @ self.v_cycle(level - 1, r_c)
        return self.smoothers[level].smooth(u, b)

    def as_linear_operator(self) -> spla.LinearOperator:
        n = self.levels_A[-1].shape[0]
        return spla.LinearOperator((n, n), matvec=lambda v: self.v_cycle(self.n_levels - 1, v), dtype=np.complex128)


def run_gmres(A, b, M_precond=None, rtol=1e-10, maxiter=100, restart=50):
    """Restarted complex right-preconditioned GMRES with an Arnoldi step budget."""
    A_csr = A.tocsr()
    b_norm = float(np.linalg.norm(b))
    if b_norm == 0.0:
        return np.zeros_like(b), True, 0, 0.0
    n = len(b)
    x = np.zeros(n, dtype=np.complex128)
    total_iters = 0
    apply_M = (lambda v: v) if M_precond is None else M_precond.matvec

    while total_iters < maxiter:
        r = b - A_csr @ x
        beta = float(np.linalg.norm(r))
        if beta / b_norm <= rtol:
            return x, True, total_iters, beta / b_norm
        m_cyc = min(restart, maxiter - total_iters)
        V = np.zeros((n, m_cyc + 1), dtype=np.complex128)
        Z = np.zeros((n, m_cyc), dtype=np.complex128)
        H = np.zeros((m_cyc + 1, m_cyc), dtype=np.complex128)
        cs = np.zeros(m_cyc, dtype=np.complex128)
        sn = np.zeros(m_cyc, dtype=np.complex128)
        g = np.zeros(m_cyc + 1, dtype=np.complex128)
        V[:, 0] = r / beta
        g[0] = beta
        k_used = 0
        for j in range(m_cyc):
            zj = apply_M(V[:, j])
            Z[:, j] = zj
            w = A_csr @ zj
            total_iters += 1
            k_used = j + 1
            for _ in range(2):
                for i in range(j + 1):
                    hij = np.vdot(V[:, i], w)
                    H[i, j] += hij
                    w -= hij * V[:, i]
            hn = float(np.linalg.norm(w))
            H[j + 1, j] = hn
            if hn > 1e-15:
                V[:, j + 1] = w / hn
            for i in range(j):
                tmp = cs[i] * H[i, j] + sn[i] * H[i + 1, j]
                H[i + 1, j] = -np.conj(sn[i]) * H[i, j] + np.conj(cs[i]) * H[i + 1, j]
                H[i, j] = tmp
            av, bv = H[j, j], H[j + 1, j]
            den = np.hypot(abs(av), abs(bv))
            cs[j], sn[j] = (1.0, 0.0) if den == 0.0 else (np.conj(av) / den, np.conj(bv) / den)
            H[j, j] = cs[j] * av + sn[j] * bv
            H[j + 1, j] = 0.0
            g[j + 1] = -np.conj(sn[j]) * g[j]
            g[j] = cs[j] * g[j]
            if abs(g[j + 1]) / b_norm <= rtol:
                break
        y = np.linalg.solve(H[:k_used, :k_used], g[:k_used])
        x = x + Z[:, :k_used] @ y
        true_res = float(np.linalg.norm(b - A_csr @ x) / b_norm)
        if true_res <= rtol:
            return x, True, total_iters, true_res
    true_res = float(np.linalg.norm(b - A_csr @ x) / b_norm)
    return x, (true_res <= rtol), total_iters, true_res


def _suite2_vtu_conv_task(cfg):
    a,r0,m,Ns,Nz = cfg
    M=1.
    scalar_only=False
    om = kerr_omega(a, r0, M)
    kf = m * om
    nc = 1 if scalar_only else 10
    sig_edges,z_edges,r_v,r_u,wt,_,phi,_=prescribed_corridor_layout(a,r0,m)
    d=1/(r_u-r_v)
    mesh = DGMesh2D(sig_edges, z_edges, r_v, r_u, N_sig=Ns, N_z=Nz, n_comp=nc)
    A = assemble_dg_matrix(mesh, a, m, r0, M=M, scalar_only=scalar_only)

    Del_v = r_v**2 - 2.0 * M * r_v + a**2
    Del_u = r_u**2 - 2.0 * M * r_u + a**2
    drsv, drsu = (r_v**2 + a**2) / Del_v, (r_u**2 + a**2) / Del_u
    ft = lambda x: np.cos(d * (x - r_v)) + 0.3 * np.sin(d * (x - r_v))
    dft = lambda x: -d * np.sin(d * (x - r_v)) + 0.3*d * np.cos(d * (x - r_v))
    d2ft = lambda x: -d*d * np.cos(d * (x - r_v)) - 0.3*d*d * np.sin(d * (x - r_v))
    fv0, fv1 = ft(r_v), dft(r_v) + 1j * kf * drsv * ft(r_v)
    fu0, fu1 = ft(r_u), dft(r_u) - 1j * kf * drsu * ft(r_u)
    vec = np.array([1.0 + 0j]) if nc == 1 else np.array([1.0, -0.5, 0.3j, 0.4, 0.7, -0.2j, 0.6, 0.25, -0.25j, -0.25])

    u_ex = np.zeros(mesh.n_dof, dtype=np.complex128)
    b = np.zeros(mesh.n_dof, dtype=np.complex128)
    W2d = np.outer(mesh.w_s, mesh.w_z).ravel()

    for iz in range(mesh.Nz):
        for ix in range(mesh.Nx):
            SS, ZZ, hs, hz = mesh.elem_coords(ix, iz)
            sf, zf = SS.ravel(), ZZ.ravel()
            rf, dsig_dr, dr_dsig = sigma_to_r_and_jac(sf, r_u)
            Hv = mesh.H_col[ix]
            Hf = np.full_like(rf, Hv)
            if Hv < -0.5:
                f = fv0 + fv1 * (sf - r_v) + 0.1 * (sf - r_v) ** 2
                fs, fss = fv1 + 0.2 * (sf - r_v), np.full_like(sf, 0.2, dtype=np.complex128)
            elif Hv > 0.5:
                h=2./r_u
                f = fu0 + fu1*(sf-r_u)+np.cos(h*(sf-r_u))-1
                fs, fss = fu1-h*np.sin(h*(sf-r_u)), -h*h*np.cos(h*(sf-r_u))
            else:
                f, fs, fss = ft(sf).astype(np.complex128), dft(sf).astype(np.complex128), d2ft(sf).astype(np.complex128)
            s2 = 1.0 - zf**2
            gz_f = (s2**2) * (1.0 + 0.3 * zf)
            dgz = -4.0 * zf * s2 * (1.0 + 0.3 * zf) + 0.3 * s2**2
            d2gz = (-4.0 * s2 + 8.0 * zf**2) * (1.0 + 0.3 * zf) - 2.4 * zf * s2

            psi = (f * gz_f)[:, None] * vec[None, :]
            ps_s, ps_ss = (fs * gz_f)[:, None] * vec[None, :], (fss * gz_f)[:, None] * vec[None, :]
            ps_z, ps_zz = (f * dgz)[:, None] * vec[None, :], (f * d2gz)[:, None] * vec[None, :]
            u_ex[mesh.elem_dof_slice(ix, iz)] = psi.ravel()

            r2a2 = rf**2 + a**2
            Del = rf**2 - 2.0 * M * rf + a**2
            dar_dr = 2.0 * M * (rf**2 - a**2) / (r2a2**2)
            daz_dz = -2.0 * zf / r2a2
            d_dsig = -2.0 * (2.0 * r_u - sf) / (r_u**2) if Hv > 0.5 else np.zeros_like(sf)
            if scalar_only:
                ar, az = Del / r2a2, s2 / r2a2
                beta_s = (m * (m + 1) + (2.0 * M / rf) * (1.0 - a**2 / (M * rf)) + (2j * a * m / rf) * (1.0 + a * om * Hf)) / r2a2 + (m**2 * om**2 * a**2 * s2) / r2a2
                beta_s += (-2.0 * a * m**2 * om / r2a2) if abs(Hv + 1.0) < 1e-13 else (r2a2 / Del) * (m**2 * om**2 * (Hf**2 - 1.0) + (2.0 * a * m**2 * om / r2a2) * (2.0 * M * rf / r2a2 + Hf))
                gr = (2.0 * (a**2 * Del / (rf * r2a2**2) - 1j * m * a / r2a2 - 1j * m * om * Hf))[:, None, None]
                gz = (2.0 * m * zf / r2a2).astype(np.complex128)[:, None, None]
                bt = beta_s[:, None, None]
            else:
                ar, az, gr, gz, bt = build_lorenz_operator_ef(rf, zf, a, m, kf, Hf, M)

            a_sig, da_sig = ar * dsig_dr, dar_dr + ar * d_dsig
            a_z, da_z = az * dr_dsig, daz_dz * dr_dsig
            S = (
                -(a_sig[:, None] * ps_ss + da_sig[:, None] * ps_s)
                -(a_z[:, None] * ps_zz + da_z[:, None] * ps_z)
                + np.einsum("pij,pj->pi", gr, ps_s)
                + np.einsum("pij,pj->pi", gz * dr_dsig[:, None, None], ps_z)
                + np.einsum("pij,pj->pi", bt * dr_dsig[:, None, None], psi)
            )
            b[mesh.elem_dof_slice(ix, iz)] = ((0.25 * hs * hz * W2d)[:, None] * S).ravel()

    # Solve with our MG-Schwarz + Block-Thomas preconditioner to relative residual <= 1e-10
    Nc = 3
    mesh_c = DGMesh2D(sig_edges, z_edges, r_v, r_u, N_sig=Nc, N_z=Nc, n_comp=nc)
    Ac = assemble_dg_matrix(mesh_c, a, m, r0, M=M, scalar_only=scalar_only)
    P = build_p_prolongation(mesh_c, mesh)
    sm_c = AdditiveSchwarzSmoother(mesh_c, Ac, overlap=1, n_passes=2)
    sm_f = AdditiveSchwarzSmoother(mesh, A, overlap=1, n_passes=2)
    mg = MultigridSchwarzPreconditioner([Ac, A], [sm_c, sm_f], [P], use_bottom_solver=True)
    u_num, conv, iters, res = run_gmres(A, b, mg.as_linear_operator(), rtol=1e-10, maxiter=60)
    rel_err = float(np.linalg.norm(u_num - u_ex) / np.linalg.norm(u_ex))

    i=np.concatenate([np.arange(mesh.elem_dof_slice(4,j).start,mesh.elem_dof_slice(4,j).stop) for j in range(3)])
    err_out=np.linalg.norm((u_num-u_ex)[i])/np.linalg.norm(u_ex[i])
    if Ns==Nz==8:
        assert conv and rel_err < 1.2e-3 and err_out < 1e-3
    print(a,r0,m,Ns,Nz,round(float(phi),3),iters,'%.3g %.3g %.3g'%(res,rel_err,err_out),flush=True)
if __name__=='__main__':
    param_grid = [
        (-0.60,  8.00,  2), (-0.60,  8.00, 12), (-0.60,  8.00, 15),
        ( 0.00, 10.00,  2), ( 0.00, 10.00, 15),
        ( 0.00,  6.00,  2), ( 0.00,  6.00, 12), ( 0.00,  6.00, 20),
        ( 0.00,  4.00,  5), ( 0.00,  4.00, 12), ( 0.00,  4.00, 15), ( 0.00,  4.00, 20),
        ( 0.50,  6.00,  8), ( 0.50,  4.23,  5), ( 0.50,  4.23, 15),
        ( 0.90,  6.00, 12), ( 0.90,  3.00,  1), ( 0.90,  3.00,  8),
        ( 0.90,  3.00, 15), ( 0.90,  2.40, 12), ( 0.90,  2.40, 20),
        ( 0.95,  2.10, 15), ( 0.99,  1.60, 12), ( 0.99,  1.60, 20),
    ]


    print('a r0 m Ns Nz phase iters residual exact_global_error exact_out_error')
    for i,c in enumerate(param_grid[::-1]):
        for Ns,Nz in ([(5,5),(7,7),(8,7),(7,8),(8,8)] if i in [0,3,7,12,23] else [(7,7),(8,8)]):
            _suite2_vtu_conv_task((*c,Ns,Nz))
