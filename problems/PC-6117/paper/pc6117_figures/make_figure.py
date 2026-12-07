"""Draw the exact frozen matching and the finite sweep patches for PC-6117."""
from itertools import combinations
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
plt.rcParams.update({'font.family': 'DejaVu Serif', 'font.size': 9, 'pdf.fonttype': 42})

def position(vertex):
    x, y = vertex
    return x + y / 2, y * math.sqrt(3) / 2

def edges(width, height):
    vertices = [(x, y) for y in range(height) for x in range(width)]
    shifts = {(1, 0), (0, 1), (1, -1)}
    return vertices, [(a, b) for a in vertices for b in vertices if (b[0]-a[0], b[1]-a[1]) in shifts]

def lattice(ax, width, height):
    vertices, links = edges(width, height)
    for a, b in links:
        ax.plot(*zip(position(a), position(b)), color='#c8cdd2', linewidth=0.65, zorder=1)
    ax.scatter(*zip(*(position(v) for v in vertices)), s=10, color='#59636d', zorder=2)
    ax.set_aspect('equal')
    ax.axis('off')
    return vertices, links

fig, axes = plt.subplots(1, 4, figsize=(10, 3), layout='constrained', gridspec_kw={'width_ratios': [0.8, 1.1, 1.3, 1.1]})
vertices, links = lattice(axes[0], 3, 4)
witness = [(0,1),(2,4),(3,6),(5,8),(7,9),(10,11)]
allowed = {frozenset((a[0]+3*a[1], b[0]+3*b[1])) for a,b in links}
assert sorted(v for e in witness for v in e) == list(range(12))
assert all(frozenset(e) in allowed for e in witness)
for (a,b),(c,d) in combinations(witness,2):
    assert not (frozenset((a,c)) in allowed and frozenset((b,d)) in allowed)
    assert not (frozenset((a,d)) in allowed and frozenset((b,c)) in allowed)
for a,b in witness:
    axes[0].plot(*zip(position((a%3,a//3)),position((b%3,b//3))), color='#b14035', linewidth=3.4, zorder=3)
axes[0].set_title(r'Frozen $T(3,4)$', fontsize=10)
for ax, mode, width, prepared in zip(axes[1:], ['Start','Middle','End'],[6,8,6],[4,6,6]):
    vertices,_=lattice(ax,width,6)
    boundary=[v for v in vertices if ((v[0]==width-1 or v[1]==5) if mode=='Start' else ((v[0] in (0,width-1) or v[1]==5) if mode=='Middle' else (v[0]==0 or v[1]==5))) and not (mode!='Start' and v in ((0,0),(0,1)))]
    ax.scatter(*zip(*(position(v) for v in boundary)),s=33,facecolors='white',edgecolors='#a97818',linewidths=1.2,zorder=4)
    for y in (0,1):
        for x in range(0,prepared,2):
            ax.plot(*zip(position((x,y)),position((x+1,y))),color='#216581',linewidth=3,zorder=3)
    ax.set_title(f'{mode} target',fontsize=10)
fig.savefig(ROOT/'dimer_sweep.pdf',metadata={'Title':'Frozen matching and boundary sweep targets','Author':'Ruogu Li'})
fig.savefig(ROOT/'dimer_sweep.png',dpi=180)
print('Checked the 12-vertex frozen matching and drew the three patch targets.')
