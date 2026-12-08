"""Reproducible direct-energy validation with prospective and exploratory results.

Only completed production chains are admitted. Statistical intervals do not
include discretization, model, equilibration, or residual intrinsic-size bias.
"""
from pathlib import Path
from collections import defaultdict
import hashlib,json,time
import numpy as np
from scipy.stats import chi2,t
from analyze_runs import read_run
from history_io import history_digest
from chain_diagnostics import diagnose
from correction import StructureModel
from parse_data import read_curves

R=Path(__file__).resolve().parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def model_for(rs,theta,theory='HNC'):
    if (rs,theta)==(10,4):
        source=R/'reference_data/rodare_4982/2D_Fig2c.txt';title=theory
    elif rs==30 and theta in (1,4) and theory=='HNC':
        source=R/'reference_data/rodare_5025/Annalen_Fig7.txt';title=f'HNC, {{/Symbol Q}}={theta:g}'
    else:raise ValueError('No identified reference for this state/theory')
    c=next(c for c in read_curves(source) if c.title==title)
    return StructureModel(c.x,c.y,rs,theta)

def summarize(folder):
    d=read_run(folder);diag=diagnose(folder)
    if d['other_sectors']:raise ValueError('Unexpected particle sectors')
    valid=[b for b in d['blocked'] if b['blocks']>=20 and b['size']>=50]
    selected=max(valid,key=lambda b:b['se'])
    # Include jackknife estimates so denominator fluctuations are not silently
    # lost when linearization underestimates the signed-ratio uncertainty.
    errors=[(selected['se'],selected['blocks']-1)]+[(e['se_jackknife'],e['blocks']-1) for e in diag['estimates']]
    se,df=max(errors)
    sign_error, sign_df = max([(b['sign_se'], b['blocks'] - 1) for b in valid]
                              + [(e['sign_se'], e['blocks'] - 1) for e in diag['estimates']])
    out=dict(run=folder.name,rs=d['rs'],theta=d['theta'],N=d['N'],P=d['P'],
             samples=d['count'],energy=d['accumulate_energy'],se=se,df=df,
             mean_sign=d['mean_sign'],energy_tau=diag['residual_correlation']['tau_int'],
             sign_se=sign_error, sign_df=sign_df,
             sign_tau=diag['sign_correlation']['tau_int'],half_difference=diag['half_difference'],
             selected_error='maximum observed block or block-jackknife SE',
             config_sha256=digest(folder/'simulation.cfg'))
    cfg={line.split('=',1)[0].strip():line.split('=',1)[1].strip() for line in (folder/'simulation.cfg').read_text().splitlines() if '=' in line}
    out['seed']=int(cfg['seed'])
    out['history_sha256']=history_digest(folder/f'seed{cfg["seed"]}.h5')
    out['corrections']={'raw':0.0,'thermal':d['theta']/(2*d['rs']*d['N']),
                        'HNC':model_for(d['rs'],d['theta']).delta(d['N'])}
    if (d['rs'],d['theta'])==(10,4):
        for theory in ['STLS','RPA']:out['corrections'][theory]=model_for(10,4,theory).delta(d['N'])
    return out

def combine(rows):
    w=np.array([1/r['se']**2 for r in rows]);y=np.array([r['energy'] for r in rows])
    mean=float(w@y/w.sum());stat=float(np.sum(w*(y-mean)**2));dof=len(rows)-1
    return dict(rs=rows[0]['rs'],theta=rows[0]['theta'],N=rows[0]['N'],P=rows[0]['P'],
                energy=mean,se=float(1/np.sqrt(w.sum())),df=min(r['df'] for r in rows),
                replica_runs=[r['run'] for r in rows],replica_chi2=stat,replica_dof=dof,
                replica_p=float(chi2.sf(stat,dof)) if dof else None,
                corrections=rows[0]['corrections'])

def difference(a,b):
    value=float(b['energy']-a['energy']);variance=a['se']**2+b['se']**2
    df=variance**2/(a['se']**4/a['df']+b['se']**4/b['df'])
    se=float(np.sqrt(variance));width=float(t.ppf(.975,df)*se)
    return dict(value=value,se=se,df=df,ci95=[value-width,value+width],z=value/se)


def sign_followup(rows, benchmarks):
    case = (30, 4, 34)
    by_seed = {row['seed']: row for row in rows
               if (row['rs'], row['theta'], row['N']) == case}
    plan = json.loads((R/'campaign_sign_check.json').read_text())
    pending = [job['name'] for job in plan if job['config']['seed'] not in by_seed]
    out = dict(rs=case[0], theta=case[1], N=case[2], pending_runs=pending)
    if pending:
        return out
    original, replica, fine = (by_seed[seed] for seed in (640434, 640534, 640634))
    for row, job in zip((replica, fine), plan, strict=True):
        if row['run'] != job['name'] or row['P'] != job['config']['n_bead']:
            raise ValueError('A sign diagnostic history differs from the campaign')
    coarse_signs = [dict(energy=row['mean_sign'], se=row['sign_se'], df=row['sign_df'])
                    for row in (original, replica)]
    weights = np.array([row['se']**-2 for row in coarse_signs])
    sign_pool = dict(energy=float(weights @ [row['energy'] for row in coarse_signs] / weights.sum()),
                     se=float(weights.sum()**-0.5), df=min(row['df'] for row in coarse_signs))
    fine_sign = dict(energy=fine['mean_sign'], se=fine['sign_se'], df=fine['sign_df'])
    out.update(
        runs=[row['run'] for row in (original, replica, fine)],
        replica_sign_shift=difference(*coarse_signs),
        replica_energy_shift=difference(original, replica),
        step_sign_shift=difference(sign_pool, fine_sign),
        step_energy_shift=difference(combine([original, replica]), fine),
        same_step_benchmark=next(item for item in benchmarks if item['run'] == fine['run']),
    )
    return out


def main():
    rows=[];excluded=[]
    for path in sorted((R/'simulations').glob('rs*/job_state.json')):
        state=json.loads(path.read_text())
        if state['status']!='complete':
            excluded.append(dict(run=path.parent.name,status=state['status']));continue
        rows.append(summarize(path.parent))
    seeds=[r['seed'] for r in rows]
    if len(seeds)!=len(set(seeds)):raise ValueError('Repeated production random seed')
    groups=defaultdict(list)
    for r in rows:groups[(r['rs'],r['theta'],r['N'],r['P'])].append(r)
    pooled=[combine(rs) for _,rs in sorted(groups.items())]
    time_checks=[];cell_checks=[];constant_fits=[]
    for i,a in enumerate(pooled):
        for b in pooled[i+1:]:
            if (a['rs'],a['theta'])!=(b['rs'],b['theta']):continue
            if a['N']==b['N'] and a['P']!=b['P']:
                item=difference(a,b);item.update(rs=a['rs'],theta=a['theta'],N=a['N'],P1=a['P'],P2=b['P'])
                time_checks.append(item)
            if a['P']==b['P'] and a['N']<b['N']:
                raw=difference(a,b)
                for method in a['corrections']:
                    shift=b['corrections'][method]-a['corrections'][method]
                    item=dict(raw);item.update(rs=a['rs'],theta=a['theta'],P=a['P'],N1=a['N'],N2=b['N'],method=method,
                        value=raw['value']+shift,ci95=[v+shift for v in raw['ci95']],
                        z=(raw['value']+shift)/raw['se'],correction_shift=shift)
                    # Raw and corrected gaps are the SAME random variable plus
                    # a deterministic shift, not independent estimates. On an
                    # interval excluding zero the maximum residual/raw ratio
                    # occurs at an endpoint (an interior cusp is a minimum).
                    lo,hi=raw['ci95']
                    item['raw_gap']=raw['value'];item['raw_ci95']=raw['ci95']
                    item['max_abs_corrected_to_raw_ratio_on_ci95']=(
                        max(abs((lo+shift)/lo),abs((hi+shift)/hi)) if lo*hi>0 else None)
                    cell_checks.append(item)
    for rs,theta,P in sorted({(r['rs'],r['theta'],r['P']) for r in pooled}):
        selected=[r for r in pooled if (r['rs'],r['theta'],r['P'])==(rs,theta,P)]
        if len(selected)<2:continue
        for method in selected[0]['corrections']:
            y=np.array([r['energy']+r['corrections'][method] for r in selected]);w=np.array([1/r['se']**2 for r in selected])
            mean=float(y@w/w.sum());stat=float(np.sum(w*(y-mean)**2));df=len(y)-1
            constant_fits.append(dict(rs=rs,theta=theta,P=P,method=method,N=[r['N'] for r in selected],
                estimate=mean,se=float(1/np.sqrt(w.sum())),chi2=stat,dof=df,p=float(chi2.sf(stat,df)),
                role='exploratory fit including all completed cells; not a held-out prediction'))
    holdouts=[]
    files=['prospective_rs10_t4_predictions.json','prospective_rs30_t1_resume_predictions.json',
           'prospective_rs30_t1_n34_predictions.json']
    for fname in files:
        path=R/'results'/fname
        if not path.exists():continue
        record=json.loads(path.read_text())
        names=list(record['prospective_holdouts'])
        for replacements in sorted((R/'results').glob('prospective_holdout_replacements*.json')):
            mapping=json.loads(replacements.read_text())
            if mapping['prediction_record']==fname:
                if mapping['prediction_sha256']!=digest(path):
                    raise ValueError('Frozen prediction record changed')
                names += [m['replacement'] for m in mapping['replacements'] if m['original'] in names]
        current_training=[next(r for r in rows if r['run']==name) for name in record['training_runs']]
        saved_training=record['training']
        if len(saved_training)==1:
            alpha=np.ones(1)
        else:
            # Preserve the original inverse-variance fit weights, including its
            # original convention for block errors. Only reevaluate uncertainty.
            stored_se=np.array([r['se'] for r in saved_training])
            alpha=1/stored_se**2;alpha/=alpha.sum()
        terms=alpha**2*np.array([r['se']**2 for r in current_training])
        training_variance=float(terms.sum())
        training_df=training_variance**2/sum(term**2/r['df'] for term,r in zip(terms,current_training))
        for row in rows:
            if row['run'] not in names:continue
            for pred in record['predictions']:
                points=[p for p in pred['predictions'] if (p['N'],p['P'])==(row['N'],row['P'])]
                if len(points)!=1:continue
                point=points[0];res=row['energy']-point['raw_energy']
                se=float(np.hypot(row['se'],pred['train_standard_error']))
                checked_train_se=max(pred['train_standard_error'],np.sqrt(training_variance))
                checked_variance=float(row['se']**2+checked_train_se**2)
                checked_df=checked_variance**2/(row['se']**4/row['df']+checked_train_se**4/training_df)
                checked_se=float(np.sqrt(checked_variance))
                checked_width=float(t.ppf(.975,checked_df)*checked_se)
                holdouts.append(dict(run=row['run'],N=row['N'],P=row['P'],rs=row['rs'],theta=row['theta'],
                    theory=pred['theory'],predicted=point['raw_energy'],observed=row['energy'],
                    residual=res,se=se,z=res/se,approx_normal_ci95=[res-1.96*se,res+1.96*se],
                    prediction_record=fname,prediction_sha256=digest(path),
                    training_runs=record['training_runs'],training_description=pred['fit'],
                    checked_training_se=float(checked_train_se),checked_se=checked_se,checked_df=float(checked_df),
                    checked_ci95=[res-checked_width,res+checked_width],
                    error_note='Frozen prediction/weights unchanged; checked interval uses current training block diagnostics and a t quantile.'))
    sign_checks=[]
    sign_source=R/'reference_data/rodare_5025/Annalen_Fig6a.txt'
    sign_curves=read_curves(sign_source)
    for row in rows:
        if row['N']!=34:continue
        c=next(c for c in sign_curves if c.title==f'r_s={row["rs"]:g}')
        match=np.flatnonzero(np.isclose(c.x,1/row['theta']))
        if len(match)!=1:raise ValueError('Ambiguous published sign benchmark')
        index=int(match[0]);published=float(c.y[index]);published_se=float(c.err[index])
        combined=float(np.hypot(row['sign_se'],published_se))
        sign_checks.append(dict(run=row['run'],measured=row['mean_sign'],measured_se=row['sign_se'],
            published=published,published_se=published_se,
            measured_P=row['P'],published_P=200,
            z=(row['mean_sign']-published)/combined,
            source=str(sign_source.relative_to(R)),source_sha256=digest(sign_source),
            caveat='Independent benchmark of exchange sampling and simulation conventions.'))
    # Every cell/P pool is independent.
    joint_checks=[]
    for ia,a in enumerate(time_checks):
        for b in time_checks[ia+1:]:
            if (a['rs'],a['theta'],a['P1'],a['P2'])!=(b['rs'],b['theta'],b['P1'],b['P2']):continue
            x=dict(energy=a['value'],se=a['se'],df=a['df'])
            y=dict(energy=b['value'],se=b['se'],df=b['df'])
            item=difference(x,y)
            item.update(rs=a['rs'],theta=a['theta'],N1=a['N'],N2=b['N'],P1=a['P1'],P2=a['P2'],
                        interpretation='Change of the larger-minus-smaller cell gap between time resolutions. The deterministic correction cancels.')
            joint_checks.append(item)
    result=dict(generated_unix=time.time(),units='r_s times Hartree energy per electron',rows=rows,
        excluded=excluded,pooled=pooled,time_step_checks=time_checks,cell_gap_time_step_checks=joint_checks,cell_size_checks=cell_checks,
        exploratory_constant_fits=constant_fits,prospective_holdout_checks=holdouts,published_sign_checks=sign_checks,
        sign_followup=sign_followup(rows, sign_checks),
        limitations=['Intervals are statistical and conditional on equilibrated, adequately blocked chains.',
          'No confidence interval bounds unmeasured intrinsic size bias, finite-P bias, or trial-model error.',
          'Statistical compatibility is not proof of convergence; use interval width and removed size shift.',
          'Maximizing block errors is a diagnostic convention, not a rigorous coverage guarantee.',
          'Completed runs only; interrupted or running histories are never opened.'])
    (R/'results/direct_validation.json').write_text(json.dumps(result,indent=2)+'\n')
    lines=['# Direct-energy validation','', 'See [the review report](review_report.md) for the two-cell residual fits and their larger-cell tests.','',
        'All energies and errors are in $r_s$ Hartree per electron. Errors are one standard error from correlated signed-ratio blocks.','',
        '| $r_s$ | $\\Theta$ | N | P | Samples | Raw energy | SE | HNC corrected | Mean sign |',
        '|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for r in rows:
        lines.append(f'| {r["rs"]:g} | {r["theta"]:g} | {r["N"]} | {r["P"]} | {r["samples"]} | {r["energy"]:.8f} | {r["se"]:.8f} | {r["energy"]+r["corrections"]["HNC"]:.8f} | {r["mean_sign"]:.5f} |')
    lines+=['','## Predictions frozen before inspecting holdouts','',
        '| State | N | P | Model / training | Prediction | Observation | Residual ± frozen combined SE | Checked 95% interval |',
        '|---|---:|---:|---|---:|---:|---:|---|']
    for r in holdouts:
        lines.append(f'| ({r["rs"]:g}, {r["theta"]:g}) | {r["N"]} | {r["P"]} | {r["theory"]} / {r["training_description"]} | {r["predicted"]:.8f} | {r["observed"]:.8f} | {r["residual"]:+.8f} ± {r["se"]:.8f} | [{r["checked_ci95"][0]:+.8f}, {r["checked_ci95"][1]:+.8f}] |')
    lines+=['','## Imaginary-time comparisons','',
        '| State | N | P pair | Finer minus coarser | 95% statistical interval |',
        '|---|---:|---|---:|---|']
    for r in time_checks:
        lines.append(f'| ({r["rs"]:g}, {r["theta"]:g}) | {r["N"]} | {r["P1"]}, {r["P2"]} | {r["value"]:+.8f} | [{r["ci95"][0]:+.8f}, {r["ci95"][1]:+.8f}] |')
    lines+=['','## Change in the cell-size gap between time resolutions','',
        '| State | N pair | P pair | Change | 95% statistical interval |',
        '|---|---|---|---:|---|']
    for r in joint_checks:
        lines.append(f'| ({r["rs"]:g}, {r["theta"]:g}) | {r["N1"]}, {r["N2"]} | {r["P1"]}, {r["P2"]} | {r["value"]:+.8f} | [{r["ci95"][0]:+.8f}, {r["ci95"][1]:+.8f}] |')
    lines+=['','## Cell-size differences at fixed density, temperature and P','',
        'Replicas are pooled within each cell/P. The last column is the largest corrected/raw gap ratio over the raw-gap statistical interval, retaining their exact covariance. A small ratio establishes suppression of the observed cell difference, not a bound on thermodynamic bias.','',
        '| State | P | N pair | Model | Raw gap | Corrected gap | 95% corrected interval | Maximum ratio over interval |',
        '|---|---:|---|---|---:|---:|---|---:|']
    for r in cell_checks:
        if r['method'] not in ('thermal','HNC'):continue
        ratio=r['max_abs_corrected_to_raw_ratio_on_ci95']
        label=f'{ratio:.3f}' if ratio is not None else 'unresolved raw gap'
        lines.append(f'| ({r["rs"]:g}, {r["theta"]:g}) | {r["P"]} | {r["N1"]}, {r["N2"]} | {r["method"]} | {r["raw_gap"]:+.8f} | {r["value"]:+.8f} | [{r["ci95"][0]:+.8f}, {r["ci95"][1]:+.8f}] | {label} |')
    lines+=['','## Limitations','']+['- '+x for x in result['limitations']]
    lines+=['','Reproduce with `.venv/bin/python validate_direct.py`. Full run identities, input/history hashes, cell-size comparisons, replica tests, and exploratory fits are in `results/direct_validation.json`.','']
    (R/'direct_validation.md').write_text('\n'.join(lines))
    print('Validated completed production chains:',len(rows),'prospective comparisons:',len(holdouts))
    for r in time_checks:print('P check',r)
    for r in constant_fits:print('Constant fit',r)

if __name__=='__main__':main()
