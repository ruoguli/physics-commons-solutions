"""Plot observed direct energies and frozen predictions, keeping pending cells clear."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import t

R=Path(__file__).resolve().parent

def main():
    result=json.loads((R/'results/direct_validation.json').read_text())
    residual = json.loads((R/'results/prospective_residual_predictions.json').read_text())
    cases = list(residual['cases'])
    cross = R/'results/prospective_cross_regime_predictions.json'
    if cross.is_file():
        cases.extend(json.loads(cross.read_text())['cases'])
    states = sorted({(row['rs'], row['theta']) for row in result['pooled']})
    fig,axes=plt.subplots(len(states),2,figsize=(10,3.7*len(states)),constrained_layout=True)
    colors={40:'#1565c0',80:'#c05113',160:'#6a2d91',200:'#4c6372',320:'#00766c'}
    markers={40:'o',80:'s',160:'^',200:'X',320:'v'}
    anchors = {(10,4): ('prospective_rs10_t4_predictions.json', 'N=14 and 34'),
               (30,1): ('prospective_rs30_t1_resume_predictions.json', 'N=14')}
    for rowidx,(rs,theta) in enumerate(states):
        rows=[r for r in result['pooled'] if (r['rs'],r['theta'])==(rs,theta)]
        forecasts = [c for c in cases if (c['rs'], c['theta']) == (rs, theta)]
        pred = None
        if (rs, theta) in anchors:
            filename, anchor = anchors[rs, theta]
            frozen = json.loads((R/'results'/filename).read_text())
            pred = next(p for p in frozen['predictions'] if p['theory']=='HNC')
        for col in [0,1]:
            ax=axes[rowidx,col]
            for P in sorted({r['P'] for r in rows}):
                selected=sorted([r for r in rows if r['P']==P],key=lambda r:r['N'])
                x=np.array([1/r['N'] for r in selected])
                y=np.array([r['energy']+(r['corrections']['HNC'] if col else 0) for r in selected])
                err=np.array([t.ppf(.975, r['df'])*r['se'] for r in selected])
                ax.errorbar(x,y,yerr=err,fmt=markers[P],color=colors[P],capsize=3,
                            label=f'P={P} observed (95% bars)',markersize=5)
            if col and pred:
                ax.axhline(pred['thermodynamic_estimate'],ls='--',color='#555555',lw=1.1,
                           label=f'Frozen HNC fit, {anchor}')
                e=1.96*pred['train_standard_error'];v=pred['thermodynamic_estimate']
                ax.axhspan(v-e,v+e,color='#555555',alpha=.11)
                if (rs, theta) == (30, 1):
                    second = json.loads((R/'results/prospective_rs30_t1_n34_predictions.json').read_text())
                    v34 = next(p for p in second['predictions'] if p['theory']=='HNC')['thermodynamic_estimate']
                    ax.axhline(v34,ls=':',color='#555555',lw=1.1,label='Frozen HNC fit, N=34')
            elif pred:
                points={p['N']:p['raw_energy'] for p in pred['predictions']}
                ns=sorted(points,reverse=True)
                ax.plot([1/n for n in ns],[points[n] for n in ns],'--',color='#555555',lw=1.1,
                        label=f'Frozen HNC predictions, {anchor}')
            for i, case in enumerate(forecasts):
                fit = case['predictions'][residual['primary_model']]
                size, steps = case['N'], case['P']
                prediction = fit['predicted_raw']
                if col:
                    prediction = fit['intercept'] + fit['residual_amplitude']/size
                    x = np.array([0, max(1/r['N'] for r in case['training'])])
                    ax.plot(x, fit['intercept'] + fit['residual_amplitude']*x,
                            color=colors[steps], linewidth=1.0, alpha=.65,
                            label=f'P={steps} frozen residual fit')
                ax.plot(1/size, prediction, marker='D', linestyle='none',
                        markerfacecolor='none', markeredgecolor=colors[steps],
                        markersize=7, zorder=5,
                        label='Frozen prediction at target' if i == 0 else None)
            ax.set_title(fr'$r_s={rs:g},\ \Theta={theta:g}$  '+('HNC corrected' if col else 'Raw energy'))
            ax.set_xlabel(r'$1/N$');ax.set_ylabel(r'$r_s v$ (Hartree per electron)')
            ax.set_xlim(-.003,.077);ax.grid(alpha=.2)
            ax.ticklabel_format(axis='y',style='plain',useOffset=False)
            ax.legend(loc='best',fontsize=7)
    fig.suptitle('PC-6300 direct energy measurements and frozen predictions',fontsize=12)
    fig.savefig(R/'results/direct_energy_validation.pdf')
    fig.savefig(R/'results/direct_energy_validation.png',dpi=180)
    plt.close(fig)

if __name__=='__main__':main()
