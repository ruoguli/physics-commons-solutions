"""Low-q matching and tail sensitivity for the direct-energy regimes.

These deterministic variants are not tuned to any direct-energy observation.
Their spread is a sensitivity diagnostic, not a statistical model-error bound.
"""
from pathlib import Path
import json
import numpy as np
from correction import StructureModel
from parse_data import read_curves

R=Path(__file__).resolve().parent

def main():
    rows=[]
    states=[(10,4,'rodare_4982/2D_Fig2c.txt',['HNC','STLS','RPA']),
            (30,1,'rodare_5025/Annalen_Fig7.txt',['HNC, {/Symbol Q}=1']),
            (30,4,'rodare_5025/Annalen_Fig7.txt',['HNC, {/Symbol Q}=4'])]
    for rs,theta,source,titles in states:
        curves=read_curves(R/'reference_data'/source)
        for title in titles:
            c=next(c for c in curves if c.title==title)
            for join in [.1,.2,.3,.4]:
                for cut in [10.,15.,20.]:
                    use=(c.x>=join-1e-8)&(c.x<=cut+1e-8)
                    x=np.r_[0.,c.x[use]];y=np.r_[0.,c.y[use]]
                    for tail in ['matched','zero','nonnegative']:
                        coeff={'matched':None,'zero':0.,'nonnegative':max(0.,(1-y[-1])*x[-1]**3)}[tail]
                        model=StructureModel(x,y,rs,theta,tail_coefficient=coeff)
                        probe=np.r_[np.geomspace(1e-10,1,512),np.linspace(1,cut,1001)]
                        values=model(probe)
                        delta={str(N):model.delta(N) for N in [14,34,54,70,100]}
                        rows.append(dict(rs=rs,theta=theta,theory=title,source=source,
                                         join=join,cut=cut,tail=tail,min_structure_factor=float(values.min()),
                                         finite_nonnegative_on_probe=bool(np.isfinite(values).all() and values.min()>=0),
                                         continuum=model.continuum(),delta=delta))
    summaries=[]
    for rs,theta,_,titles in states:
        for title in titles:
            selected=[r for r in rows if (r['rs'],r['theta'],r['theory'])==(rs,theta,title)]
            entry=dict(rs=rs,theta=theta,theory=title,variants=len(selected),
                rejected_count=sum(not r['finite_nonnegative_on_probe'] for r in selected),
                continuum_range=[min(r['continuum'] for r in selected),max(r['continuum'] for r in selected)],
                delta_ranges={str(N):[min(r['delta'][str(N)] for r in selected),max(r['delta'][str(N)] for r in selected)]
                              for N in [14,34,54,70,100]})
            summaries.append(entry);print(entry,flush=True)
    out=dict(summaries=summaries,variants=rows,
             caveat='Range over prespecified trial variants only; not a bound on the exact structure factor or intrinsic finite-cell error.')
    (R/'results/direct_model_sensitivity.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
