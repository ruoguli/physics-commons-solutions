from math import sqrt

def wall_gain(T, tau, shot_gain):
    return shot_gain*T/(T+tau)

def fidelity_gain(F):
    return 4*max(0.0,2*F-1)**2

# Primary benchmark: 1.2-km paper (r=0.011 s^-1, F=0.959 +/- 0.015).
r = 0.011
tau = 1/r
F = 0.959
for T in (0.5, 0.015):
    print('T_R', T)
    print('tau_g', tau)
    print('ideal_wall_gain', wall_gain(T,tau,4.0))
    print('ideal_sigma_ratio', sqrt(1/wall_gain(T,tau,4.0)))
    g = fidelity_gain(F)
    print('fidelity_shot_gain_lower',g)
    print('fidelity_wall_gain_lower_bound_calculation',wall_gain(T,tau,g))
    print('ideal_rate_threshold',1/(3*T))
    print('fidelity_rate_threshold',1/((g-1)*T))
    print('ideal_T_threshold',tau/3)
    print('fidelity_T_threshold',tau/(g-1))
# 2-m sanity comparison: mean generation duration about 9.2 ms, F=0.960.
print('2m_sanity', wall_gain(.5,.0092,4), wall_gain(.5,.0092,fidelity_gain(.960)))
