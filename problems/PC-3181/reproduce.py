#!/usr/bin/env python3
"""Reproduce the bounded PC-003181 partial result using Python's standard library."""
import math

# Eq. (3.4) of arXiv:2604.26513 and its stated benchmark.
H = 3.0e-6
C = 2.73e-7 * H * H
B_PUBLISHED = 1.0e5
FSTAR_PUBLISHED = 3.2e-9
F_YR = 1.0 / (365.25 * 86400.0)
A_STAR_OMEGA = 4.25e-8
H0_REDUCED = 0.674  # adopted H0=67.4 km/s/Mpc for converting Omega to h^2 Omega
A_STAR_H2 = H0_REDUCED**2 * A_STAR_OMEGA
N_T = 2.08
F_BBN = 1.84e-11
DELTA_N_LIMIT = 0.2


def G(k):
    # The evaluation range here is safely away from zero; this form is the
    # expression in Eq. (2.31), G=sin(k)-k*cos(k).
    return math.sin(k) - k * math.cos(k)


def shape(k):
    return (1.0 + k*k) * G(k)**2 / k**4


def omega(f, b0, fstar):
    k = f / fstar
    return C * (1.0 + b0*b0 * shape(k))


def local_slope(f, b0, fstar):
    k = f / fstar
    g = G(k)
    F = shape(k)
    dlnF = 2*k*k/(1.0+k*k) + 2*k*k*math.sin(k)/g - 4.0
    weight = b0*b0*F/(1.0+b0*b0*F)
    return weight * dlnF


def simpson_log(flo, fhi, b0, fstar, n=100000):
    if n % 2:
        n += 1
    a, z = math.log(flo), math.log(fhi)
    h = (z-a)/n
    s = omega(math.exp(a), b0, fstar) + omega(math.exp(z), b0, fstar)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * omega(math.exp(a+i*h), b0, fstar)
    return s*h/3.0


def bin_average(n, years, b0, fstar, steps=100000):
    # Uniform frequency average over the nth Fourier bin of an years-year run.
    T = years * 365.25 * 86400.0
    flo, fhi = (n-0.5)/T, (n+0.5)/T
    if steps % 2:
        steps += 1
    h = (fhi-flo)/steps
    s = omega(flo,b0,fstar)+omega(fhi,b0,fstar)
    for i in range(1,steps):
        s += (4 if i % 2 else 2)*omega(flo+i*h,b0,fstar)
    return s*h/3.0/(fhi-flo)


def solve_retuned_pair():
    # Solve local_slope(f_yr)=N_T for the first growing branch, then choose
    # b0 to make h^2 omega(f_yr)=h^2 A_STAR. This is a one-dimensional bisection.
    target = N_T
    lo, hi = 0.01, 0.5
    for _ in range(100):
        mid = (lo+hi)/2
        if local_slope(F_YR, 1.0e20, F_YR/mid) < target:
            lo = mid
        else:
            hi = mid
    k = (lo+hi)/2
    fstar = F_YR/k
    b2 = (A_STAR_H2/C - 1.0) / shape(k)
    return math.sqrt(b2), fstar


def freh(T_GeV):
    # Eq. (S.9) of arXiv:2307.02399, using g*=g_s=106.75 above 100 MeV.
    return 1.84e-9 * (T_GeV/0.1) * (106.75/10.75)**(1.0/6.0)


def bbn_delta_neff(T_GeV, b0, fstar):
    return simpson_log(F_BBN, freh(T_GeV), b0, fstar) / 5.6e-6


def bisection_bbn_limit(b0, fstar):
    lo, hi = 0.1, 20.0
    for _ in range(70):
        mid = (lo+hi)/2
        if bbn_delta_neff(mid,b0,fstar) < DELTA_N_LIMIT:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def main():
    print('PC-003181 exact Eq.(3.4) audit')
    print(f'F_YR={F_YR:.12e} Hz')
    print(f'published kappa={F_YR/FSTAR_PUBLISHED:.12f}')
    op=omega(F_YR,B_PUBLISHED,FSTAR_PUBLISHED)
    sp=local_slope(F_YR,B_PUBLISHED,FSTAR_PUBLISHED)
    print(f'published pivot omega={op:.12e}; target_h2={A_STAR_H2:.12e}; ratio={op/A_STAR_H2:.12f}')
    print(f'published pivot local slope={sp:.12f}; target={N_T:.12f}')
    print('published selected multiples:')
    for x in (0.5,1.0,1.5,2.0,3.0):
        print(f'  x={x:g} omega={omega(x*F_YR,B_PUBLISHED,FSTAR_PUBLISHED):.12e} slope={local_slope(x*F_YR,B_PUBLISHED,FSTAR_PUBLISHED):.8f}')
    for eps in (1e-3,1e-4,1e-5):
        fd=(math.log(omega(F_YR*math.exp(eps),B_PUBLISHED,FSTAR_PUBLISHED))-
            math.log(omega(F_YR*math.exp(-eps),B_PUBLISHED,FSTAR_PUBLISHED)))/(2*eps)
        print(f'  finite-difference eps={eps:g} slope={fd:.12f} abs_error={abs(fd-sp):.3e}')
    print('published 15-year bin averages, target PL at bin center:')
    for n in (14,15,16):
        avg=bin_average(n,15,B_PUBLISHED,FSTAR_PUBLISHED)
        target=A_STAR_H2*(n/15.0)**N_T
        print(f'  n={n} avg={avg:.12e} PL={target:.12e} ratio={avg/target:.8f}')

    b,f=solve_retuned_pair()
    print('retuned local-power-law pair (same Eq. 3.4):')
    print(f'  b0={b:.12e}; fstar={f:.12e} Hz; kappa_pivot={F_YR/f:.12f}')
    print(f'  pivot omega={omega(F_YR,b,f):.12e}; slope={local_slope(F_YR,b,f):.12f}')
    ratios=[]
    for x in (0.5,0.67,1.0,1.5,2.0):
        om=omega(x*F_YR,b,f); pl=A_STAR_H2*x**N_T
        ratios.append(om/pl)
        print(f'  x={x:g} omega={om:.12e} PL={pl:.12e} ratio={om/pl:.8f} slope={local_slope(x*F_YR,b,f):.8f}')
    print(f'  max ratio on listed half-to-two interval={max(ratios):.8f}')
    print('retuned 15-year bin averages:')
    ratios=[]
    for n in range(1,16):
        avg=bin_average(n,15,b,f); target=A_STAR_H2*(n/15.0)**N_T
        ratios.append(avg/target)
        print(f'  n={n} avg={avg:.12e} PL={target:.12e} ratio={avg/target:.8f}')
    print(f'  15-bin ratio range={min(ratios):.8f}..{max(ratios):.8f}; this is not a global bin fit')
    limit=bisection_bbn_limit(b,f)
    print(f'BBN integral for retuned pair: DeltaNeff=0.2 at Treh={limit:.9f} GeV, freh={freh(limit):.12e} Hz')
    for T in (1.0,3.0,5.0,limit,10.0):
        print(f'  Treh={T:g} GeV integral_DeltaNeff={bbn_delta_neff(T,b,f):.12f}')

if __name__ == '__main__':
    main()
