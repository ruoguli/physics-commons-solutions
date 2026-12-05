#!/usr/bin/env python3
"""Deterministic figure and thermodynamic check for the proof's transfer map."""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.integrate import quad
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from verify import vec, add, sub, scale, divergence, audit_repetition

ROOT = Path(__file__).resolve().parents[1]
p = vec(F(1,2), F(1,4), F(1,4))
q = vec(F(1,4), F(1,4), F(1,2))
r = vec(F(1,2), F(1,8), F(3,8))
s = vec(F(1,4), F(1,8), F(5,8))
protocol = [(F(1,2),vec(F(1,10),F(1,10),F(1,2),F(1,10))),
            (F(1,2),vec(F(3,5),F(1,10),F(1,5),F(1,10)))]
n, minimum = audit_repetition(p,q,r,protocol)
assert n == 9 and minimum == F(37,360)
naive_mid = add(r,scale(F(1,2),divergence(protocol[0][1])))
assert naive_mid[1] == -F(3,40)


def thermodynamics(initial, segments):
    rho = np.array([float(x) for x in initial])
    nodes = [rho.copy()]
    times = [0.0]
    sigma, activity, mobility, medium = 0.0, 0.0, 0.0, 0.0
    for dt, raw in segments:
        dt = float(dt)
        f = np.array([float(x) for x in raw])
        velocity = np.array([float(x) for x in divergence(raw)])
        j = np.array([f[0]-f[1], f[2]-f[3]])
        a = np.log(f[[0,2]] / f[[1,3]])
        sigma += dt * float(j @ a)
        activity += dt * float(f.sum())
        mobility += dt * sum(float(f[2*k]) if abs(a[k])<1e-13 else float(j[k]/a[k])
                             for k in range(2))
        def medium_rate(t):
            state = rho + t * velocity
            kij = f / state[[0,1,1,2]]
            return float(j @ np.log(kij[[0,2]] / kij[[1,3]]))
        medium += quad(medium_rate,0,dt,epsabs=1e-12,epsrel=1e-12)[0]
        rho = rho + dt * velocity
        nodes.append(rho.copy())
        times.append(times[-1] + dt)
    start = np.array([float(x) for x in initial])
    dS = float(-rho @ np.log(rho) + start @ np.log(start))
    assert abs(sigma-medium-dS)<1e-11
    return {'entropy_production':sigma, 'activity':activity, 'mobility':mobility,
            'system_entropy_change':dS, 'medium_entropy_change':medium}, np.array(times), np.array(nodes)

A, ta, ra = thermodynamics(p,protocol)
repeated = [(dt/n,f) for _ in range(n) for dt,f in protocol]
B, tb, rb = thermodynamics(r,repeated)
for key in ['entropy_production','activity','mobility']:
    assert abs(A[key]-B[key])<1e-12
assert np.max(np.abs(rb[-1]-np.array([float(x) for x in s])))<1e-12

plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig, axes = plt.subplots(2,1,figsize=(8.4,6.4),height_ratios=[1.25,1],layout='constrained')
ax=axes[0]
ax.plot(ta,ra[:,1],'-o',color='#176a95',label='Original A protocol')
ax.plot(ta,ra[:,1]-0.125,'--o',color='#bd4444',label='Direct translation to B (infeasible)')
ax.plot(tb,rb[:,1],'-',color='#19805c',label='B protocol after 9 repetitions')
ax.axhline(0,color='black',lw=0.7)
ax.set(xlabel='Time / prescribed duration',ylabel='Probability at middle vertex',
       title='Finite repetition restores positivity while preserving the flux law',xlim=(0,1))
ax.legend(loc='upper right',fontsize=8)
ax=axes[1]
original_net=np.array([float(protocol[0][1][2]-protocol[0][1][3]),
                       float(protocol[1][1][2]-protocol[1][1][3])])
ax.stairs(original_net,[0,.5,1],color='#176a95',lw=2,label='Original current 1 → 2')
ax.stairs(np.tile(original_net,n),np.linspace(0,1,2*n+1),color='#19805c',lw=1.2,
          label='Repeated current 1 → 2')
ax.set(xlabel='Time / prescribed duration',ylabel='Net probability current',xlim=(0,1),ylim=(0,.47))
ax.legend(loc='upper right',fontsize=8)
fig.savefig(ROOT/'results'/'protocol_repetition.png',dpi=180)
fig.savefig(ROOT/'results'/'protocol_repetition.pdf')
summary={'status':'independent illustration; not an official checker',
         'original':A,'repeated':B,'repetitions':n,
         'minimum_B_probability':str(minimum),
         'naive_middle_probability':str(naive_mid[1])}
text=json.dumps(summary,indent=2)+'\n'
(ROOT/'results'/'thermodynamic_demo.json').write_text(text)
print(text,end='')
