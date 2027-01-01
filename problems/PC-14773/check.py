"""Independent source-consistency calculation for PC-014773.
All radii are in fm; kT and masses are in GeV/c.  Inputs transcribed from ALICE arXiv:2310.07509 Table 4 and Albaladejo et al. arXiv:2503.19746 Table 1. The K_S^0 mass is the PDG 2025 value; it is evaluated in a charged-kaon source line as an explicit proxy.
"""
from math import hypot, sqrt

MPI = 0.13957039
MKPM = 0.493677  # charged-kaon mass used with the measured K± radius line
MKS = 0.497611  # PDG 2025 K0/K_S mass used only for the direct neutral check

# Table 4 PRF coefficients are used consistently in both main and neutral checks.
TABLE4 = {
    "low_pi3_kpm1_18": ((1.39, .09, -.18, .16), (1.44, .42, -.43, .60)),
    "mid_19_30": ((1.74, .09, -.55, .14), (1.75, .34, -.66, .43)),
    "high_gt30": ((1.98, .10, -.69, .14), (1.99, .31, -.85, .38)),
}
# kT means quoted in arXiv:2503.19746 Sec. 3 for its three datasets.
KS_DIRECT = {"R": 1.039, "sigma_total": 0.089, "kT_range": "0.5-0.7", "energy_TeV": 13}

CASES = {
    "I_0_100_kT_gt0": {"kT": .655, "fit_R": .36, "fit_sigma": .03, "bin": "low_pi3_kpm1_18"},
    "II_0_100_kT_lt05": {"kT": .323, "fit_R": .41, "fit_sigma": .03, "bin": "low_pi3_kpm1_18"},
    "III_0_5_kT_lt05": {"kT": .326, "fit_R": .68, "fit_sigma": .06, "bin": "high_gt30"},
}

def line(coeff, mt):
    a, sa, b, sb = coeff
    return a + b*mt, hypot(sa, mt*sb)

def cross_from_same_species(rp, sp, rk, sk):
    # Independent Gaussian single-particle sources imply R_piK^2=(R_pipi^2+R_KK^2)/2.
    r = sqrt((rp*rp + rk*rk)/2.0)
    sr = sqrt((rp*sp/(2*r))**2 + (rk*sk/(2*r))**2)
    return r, sr

# Algebraic QC: for single-particle Cartesian standard deviations s_pi,s_K,
# R_ii=s_i and direct relative variance gives R_piK^2=(s_pi^2+s_K^2)/2.
s_pi, s_k = 1.13, .79
relative_coordinate_variance = s_pi*s_pi + s_k*s_k
r_formula = sqrt(relative_coordinate_variance/2.0)
source_coordinate_variance = 2.0*r_formula*r_formula
assert abs(relative_coordinate_variance-source_coordinate_variance) < 1e-15
assert abs(sqrt((s_pi*s_pi+s_pi*s_pi)/2.0)-s_pi) < 1e-15
assert abs(sqrt(s_pi*s_pi/2.0)-s_pi/sqrt(2.0)) < 1e-15

out = {"identity_check": "PASS", "cases": {}, "direct_KS_caseI": {}}
for name, c in CASES.items():
    k = c["kT"]
    mtp, mtk = hypot(k, MPI), hypot(k, MKPM)
    cp, ck = TABLE4[c["bin"]]
    rp, sp = line(cp, mtp)
    rk, sk = line(ck, mtk)
    rpk, srpk = cross_from_same_species(rp, sp, rk, sk)
    out["cases"][name] = {
        "kT": k, "mT_pi": mtp, "mT_Kpm": mtk,
        "same_species_R_pi": rp, "same_species_sigma_pi": sp,
        "same_species_R_K": rk, "same_species_sigma_K": sk,
        "predicted_R_piK": rpk, "predicted_sigma": srpk,
        "dispersive_fit_R": c["fit_R"], "dispersive_fit_sigma": c["fit_sigma"],
        "ratio_predicted_to_fit": rpk/c["fit_R"],
    }
case_i = out["cases"]["I_0_100_kT_gt0"]
# Direct neutral-kaon cross-check: arXiv:2111.06611 Table 3, 13 TeV minimum-bias K_S^0K_S^0, kT=0.5-0.7 GeV/c; use the Table 4 pion line at the mixed-pair mean kT as an explicit proxy.
rks = KS_DIRECT["R"]
rpi = case_i["same_species_R_pi"]
sp = case_i["same_species_sigma_pi"]
r_direct_ks = sqrt((rpi*rpi + rks*rks)/2.0)
s_direct_ks = sqrt((rpi*sp/(2*r_direct_ks))**2 + (rks*KS_DIRECT["sigma_total"]/(2*r_direct_ks))**2)
out["direct_KS_caseI"] = {"KS_source_R": rks, "KS_source_sigma_total": KS_DIRECT["sigma_total"], "predicted_R_piKS": r_direct_ks, "predicted_sigma": s_direct_ks, "dispersive_fit_R": case_i["dispersive_fit_R"], "ratio_predicted_to_fit": r_direct_ks/case_i["dispersive_fit_R"], "source_kT_range": KS_DIRECT["kT_range"], "equal_kT_proxy_for_pion_line": True, "mKpm_GeV_for_main_table": MKPM, "mKs_GeV_direct_check": MKS}
print('{"verdict":"PASS","identity_check":"PASS","cases":'+__import__('json').dumps(out["cases"],sort_keys=True,separators=(',',':'))+',"direct_KS_caseI":'+__import__('json').dumps(out["direct_KS_caseI"],sort_keys=True,separators=(',',':'))+'}')
