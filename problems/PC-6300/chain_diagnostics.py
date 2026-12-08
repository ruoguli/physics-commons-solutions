"""Completed-chain covariance and stability diagnostics for signed ratios.

No live HDF5 access. Correlated-history errors are estimated by independent
blocks; stability tests do not certify equilibrium or absence of systematic bias.
"""
from pathlib import Path
import json
import numpy as np
from history_io import open_history
from scipy.stats import t
from analyze_runs import read_run

R=Path(__file__).parent

def autocorrelation(x):
    x=np.asarray(x,dtype=float);x=x-x.mean();n=len(x)
    if np.sum(x*x)==0:return np.ones(1)
    nfft=1<<(2*n-1).bit_length()
    f=np.fft.rfft(x,nfft)
    ac=np.fft.irfft(f*np.conj(f),nfft)[:n]
    ac=ac/ac[0] # biased autocovariance decreases variance in the far tail
    return ac

def correlation_diagnostic(x):
    ac=autocorrelation(x)
    if len(ac)<2:return dict(tau_int=0.5,window=0,constant=True)
    # Self-consistent window, tau_int=1/2+sum positive-lag autocorrelation.
    tau=0.5
    for w in range(1,min(len(ac)//10,10000)):
        tau+=ac[w]
        if w>=8*max(tau,.5):break
    return dict(tau_int=float(tau),window=w,constant=False)

def block_ratio(y,s,nb=50):
    n=len(s);size=n//nb
    if size==0:raise ValueError('Insufficient samples')
    y=y[:size*nb].reshape(nb,size).mean(axis=1)
    s=s[:size*nb].reshape(nb,size).mean(axis=1)
    Y=y.sum();S=s.sum();ratio=Y/S
    leave=(Y-y)/(S-s)
    variance=(nb-1)/nb*np.sum((leave-leave.mean())**2)
    se=np.sqrt(variance)
    return dict(blocks=nb,block_size=size,estimate=float(ratio),se_jackknife=float(se),
        bias_estimate=float((nb-1)*(leave.mean()-ratio)),
        ci95=[float(ratio-t.ppf(.975,nb-1)*se),float(ratio+t.ppf(.975,nb-1)*se)],
        sign_mean=float(s.mean()),sign_se=float(s.std(ddof=1)/np.sqrt(nb)))

def diagnose(folder):
    folder=Path(folder);d=read_run(folder) # checks no live process and recorded consistency
    if 'accumulate_energy' not in d:raise ValueError('Not an admitted physics run')
    state_path=folder/'job_state.json'
    if state_path.exists() and json.loads(state_path.read_text())['status']!='complete':
        raise ValueError('Only completed chains are admitted')
    cfg={line.split('=',1)[0].strip():line.split('=',1)[1].strip() for line in (folder/'simulation.cfg').read_text().splitlines() if '=' in line}
    nbuff=int(cfg['n_buffer']);key=f'fermion_chin_standard_{d["N"]}'
    with open_history(folder/f'seed{cfg["seed"]}.h5') as f:
        def decode(i):
            x=np.array(f[f'observables/{key}_estimator_{i}'])
            return np.diff(x.reshape(-1,nbuff),axis=0).ravel()/int(cfg['binning_level'])
        sign=decode(0);y=decode(2)*d['rs']/d['N']
    ratio=y.mean()/sign.mean();res=y-ratio*sign
    halves=[]
    for a,b in [(0,len(y)//2),(len(y)//2,len(y))]:
        halves.append(block_ratio(y[a:b],sign[a:b],50))
    quarter=[]
    for x in np.array_split(np.arange(len(y)),4):quarter.append(block_ratio(y[x],sign[x],25))
    out=dict(run=folder.name,rs=d['rs'],theta=d['theta'],N=d['N'],P=d['P'],samples=len(y),
             residual_correlation=correlation_diagnostic(res),sign_correlation=correlation_diagnostic(sign),
             estimates=[block_ratio(y,sign,nb) for nb in [20,50,100]],halves=halves,quarters=quarter)
    delta=halves[1]['estimate']-halves[0]['estimate']
    se=np.hypot(halves[0]['se_jackknife'],halves[1]['se_jackknife'])
    out['half_difference']=dict(value=delta,se=float(se),z=float(delta/se))
    return out

if __name__=='__main__':
    results=[]
    for p in sorted((R/'simulations').glob('rs*/job_state.json')):
        state=json.loads(p.read_text())
        if state['status']!='complete':continue
        d=diagnose(p.parent);results.append(d)
        b=d['estimates'][1]
        print(d['run'], 'E',round(b['estimate'],8),'SE50',round(b['se_jackknife'],8),
              'tauE',round(d['residual_correlation']['tau_int'],2),
              'tausign',round(d['sign_correlation']['tau_int'],2),
              'halves_z',round(d['half_difference']['z'],2))
    (R/'results/chain_diagnostics.json').write_text(json.dumps(results,indent=2)+'\n')
