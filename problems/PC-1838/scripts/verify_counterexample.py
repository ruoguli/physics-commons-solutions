"""Independent numerical checks of the counterexample's estimates.

Uses only Python's standard library. Integrals of the orbitals are split at
all piecewise-linear-angle breakpoints. The cube energy is checked using a
Gaussian-integral representation independently of the lower-bound moments.
"""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import math

NODES = (0.1834346424956498, 0.5255324099163290, 0.7966664774136267, 0.9602898564975363)
WEIGHTS = (0.3626837833783620, 0.3137066458778873, 0.2223810344533745, 0.1012285362903763)


def theta(t):
    if t < .25:
        return -2*math.pi*t, -2*math.pi
    if t < .5:
        return 2*math.pi*t-math.pi, 2*math.pi
    return math.pi*(t-.5), math.pi


def orbital(j, epsilon, x):
    if j-epsilon < x < j+epsilon:
        a, da = theta((x-j+epsilon)/(2*epsilon))
        return math.sin(a), math.cos(a)*da/(2*epsilon)
    if j+epsilon <= x <= j+1-epsilon:
        return 1., 0.
    if j+1-epsilon < x < j+1+epsilon:
        a, da = theta((x-j-1+epsilon)/(2*epsilon))
        return math.cos(a), -math.sin(a)*da/(2*epsilon)
    return 0., 0.


def quadrature(f, breaks):
    value = 0.
    for a, b in zip(breaks, breaks[1:]):
        for part in range(4):
            left = a+(b-a)*part/4
            right = a+(b-a)*(part+1)/4
            mid, half = (left+right)/2, (right-left)/2
            value += half*sum(weight*(f(mid-half*node)+f(mid+half*node))
                              for node, weight in zip(NODES, WEIGHTS))
    return value


def cube_energy(panels):
    def f(t):
        if t == 1:
            return 0.
        s = t/(1-t)
        if s < .01:
            v = s*s
            one_dimensional = 1-v/6+v*v/30-v**3/168+v**4/1080
        else:
            one_dimensional = math.sqrt(math.pi)*math.erf(s)/s+math.expm1(-s*s)/(s*s)
        return one_dimensional**3/(math.sqrt(math.pi)*(1-t)**2)
    return (f(0)+f(1)+sum((4 if i%2 else 2)*f(i/panels)
                          for i in range(1,panels)))/(3*panels)


def main():
    results = []
    for cells in (2,4,9):
        epsilon = 1/(4*cells)
        breaks = sorted({x for j in range(cells+1)
                         for x in (j-epsilon,j-epsilon/2,j,j+epsilon)})
        gram_error = 0.
        for j in range(cells):
            for k in range(cells):
                val = quadrature(lambda x: orbital(j,epsilon,x)[0]*orbital(k,epsilon,x)[0],breaks)
                gram_error = max(gram_error,abs(val-int(j==k)))
        def density(x):
            return sum(orbital(j,epsilon,x)[0]**2 for j in range(cells))
        def variation(x):
            return abs(sum(2*v*dv for j in range(cells)
                           for v,dv in [orbital(j,epsilon,x)]))
        mass = quadrature(density,breaks)
        tv = quadrature(variation,breaks)
        interface = [1-epsilon,1-epsilon/2,1,1+epsilon]
        excess = quadrature(lambda x: sum(orbital(j,epsilon,x)[1]**2 for j in range(cells)),interface)
        expected_excess = 5*math.pi**2/(4*epsilon)
        assert gram_error < 1e-12
        assert abs(mass-cells) < 1e-12
        assert abs(tv-6) < 1e-11
        assert abs(excess/expected_excess-1) < 1e-12
        core_errors = []
        for j in range(cells):
            x = j+.5
            core_errors.append(abs(density(x)-1))
            assert sum(orbital(k,epsilon,x)[1]**2 for k in range(cells)) == 0
        results.append({'cells':cells,'epsilon':epsilon,'max_gram_error':gram_error,
                        'mass':mass,'total_variation':tv,
                        'interface_kinetic_excess':excess,
                        'expected_interface_kinetic_excess':expected_excess,
                        'max_core_density_error':max(core_errors)})
    lower = float(Fraction(789,1120))+3*math.pi/40
    dirac = .75*(6/math.pi)**(1/3)
    estimates = {str(n):cube_energy(n) for n in (2048,4096,8192)}
    assert max(estimates.values())-min(estimates.values()) < 1e-12
    assert min(estimates.values()) > lower > .94 > 15/16 > dirac
    result = {'status':'passed','scope':'Numerical checks of finite orbital examples and cube energy.',
              'orbital_checks':results,'cube_energy_estimates':estimates,
              'analytic_cube_lower_bound':lower,'dirac_q1':dirac,
              'analytic_lower_gap_at_q1':lower-dirac,
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
