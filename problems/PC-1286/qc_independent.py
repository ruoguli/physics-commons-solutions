from fractions import Fraction
from decimal import Decimal, getcontext
getcontext().prec=40

# Independent derivation using rational arithmetic.
def f_gain(F_num,F_den=1000):
    F=Fraction(F_num,F_den)
    c=max(Fraction(0),2*F-1)
    return 4*c*c

def wall(T,tau,g):
    return g*T/(T+tau)

assert f_gain(0) == 0
assert f_gain(500) == 0
assert f_gain(501) == Fraction(1,62500)
F=Fraction(959,1000)
g=f_gain(959)
assert g == Fraction(210681,62500) # 3.370896
r=Fraction(11,1000)
tau=1/r
T=Fraction(1,2)
ideal=wall(T,tau,Fraction(4))
assert ideal == Fraction(44,2011)
assert ideal < Fraction(22,1000) and ideal > Fraction(21,1000)
assert Fraction(1,3*T) == Fraction(2,3)
assert Fraction(1,((g-1)*T)) == Fraction(125000,148181)
assert tau/Fraction(3) == Fraction(1000,33)
# direct N-cycle simulation: variance scales 1/N and N is wall time/cycle time.
wall_time=Fraction(1000,1)
Nu=wall_time/T
Ne=wall_time/(T+tau)
ratio=(Ne/Nu)*Fraction(4) # ideal variance-reduction gain
assert ratio == ideal
# fidelity coherence inequality: F <= 1/2 + |c|, so C=2|c| >= 2F-1.
a=Fraction(2,10); d=Fraction(3,10); c=Fraction(1,4)
Fbound=(a+d+2*c)/2
assert Fbound <= Fraction(1,2)+abs(c)
print('PASS rational formula and direct-cycle replay')
print('g=',float(g),'ideal_wall_gain=',float(ideal),'sigma_ratio=',float(1/ideal)**0.5)
print('rate_threshold=',float(Fraction(1,3*T)),'fidelity_rate_threshold=',float(Fraction(1,((g-1)*T))))
print('T_threshold_ideal=',float(tau/3),'T_threshold_fidelity=',float(tau/(g-1)))
