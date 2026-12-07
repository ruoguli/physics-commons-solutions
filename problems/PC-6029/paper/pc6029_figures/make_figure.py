"""Plot recorded continuum interval bounds for the PC-6029 manuscript."""
from pathlib import Path
import json
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / 'convergence_data.json').read_text())
plt.rcParams.update({'font.family': 'DejaVu Serif', 'font.size': 10, 'pdf.fonttype': 42})
labels = {
    'positive_frequency': 'Positive frequency',
    'negative_frequency': 'Negative frequency',
    'zero_frequency': 'Zero frequency',
    'larger_mass_spin': 'Larger mass and spin',
    'lower_temperature': 'Lower temperature',
}
fig, ax = plt.subplots(figsize=(6.7, 3.8), layout='constrained')
markers = ['o', 'x', 's', '^', 'D']
for case, marker in zip(data['cases'], markers):
    eta = [float(row['eta']) for row in case['rows']]
    bounds = [math.ldexp(float(row['error_upper_dyadic'][0]), int(row['error_upper_dyadic'][1])) for row in case['rows']]
    assert len(eta) == len(bounds) == 7 and all(value > 0 for value in bounds)
    ax.loglog(eta, bounds, marker=marker, markersize=5, linewidth=1.4,
              label=labels.get(case['name'], case['name'].replace('_', ' ').capitalize()))
ax.set_xlabel(r'Switching rate $\eta$')
ax.set_ylabel('Upper bound on relative residue deviation')
ax.grid(True, which='both', alpha=0.18)
ax.legend(fontsize=8.5, frameon=False)
fig.savefig(ROOT / 'population_pole_convergence.pdf', metadata={'Title': 'Recorded convergence bounds for the cubic Hartree response', 'Author': 'Ruogu Li'})
fig.savefig(ROOT / 'population_pole_convergence.png', dpi=180)
