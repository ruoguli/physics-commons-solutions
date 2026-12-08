"""Analyze completed ISHTAR HDF5 histories with blocking and ratio errors."""
from pathlib import Path
import argparse,json
import numpy as np
from history_io import open_history

def read_run(folder):
    folder=Path(folder)
    # A stale 'running' state is not evidence of completion, even if its process
    # has disappeared. Require the driver's exit verdict before opening HDF5.
    state_path=folder/'job_state.json'
    if state_path.exists():
        state=json.loads(state_path.read_text())
        if state.get('status')!='complete' or state.get('exit_code')!=1:
            raise RuntimeError('Refusing incomplete or unsuccessful run')
    if (folder/'INTERRUPTED.txt').exists():
        raise RuntimeError('Refusing interrupted run in production analysis')
    success='The Monte Carlo simulation has been successfully executed.'
    if success not in (folder/'run.log').read_text():
        raise RuntimeError('Missing simulation success marker')
    # HDF5 reads can take a shared lock and crash upstream's short-lived writer.
    # Refuse ALL live-target reads; use logs for progress, analyze after exit.
    resolved=folder.resolve()
    for proc in Path('/proc').iterdir():
        if not proc.name.isdigit():continue
        try:
            if (proc/'comm').read_text().strip()=='ISHTAR' and (proc/'cwd').resolve()==resolved:
                raise RuntimeError('Refusing live HDF5 read: wait for simulation exit')
        except (OSError,FileNotFoundError):pass
    if (folder/'TUNING_ONLY.txt').exists():return {'path':str(folder),'valid':False,'reason':(folder/'TUNING_ONLY.txt').read_text()}
    if (folder/'INVALID.txt').exists():return {'path':str(folder),'valid':False,'reason':(folder/'INVALID.txt').read_text()}
    cfg={}
    for line in (folder/'simulation.cfg').read_text().splitlines():
        if '=' in line:
            k,v=line.split('=',1);cfg[k.strip()]=v.split('#')[0].strip()
    N=int(cfg['N_up'])+int(cfg['N_down']);rs=float(cfg['rs'])
    if cfg.get('canonical_PIMC')!='true' or int(cfg['N_up'])!=int(cfg['N_down']):
        raise ValueError('Expected canonical spin-unpolarized ensemble')
    h5=folder/f'seed{cfg["seed"]}.h5'
    with open_history(h5) as f:
        g=f['observables'];names=list(g)
        key=f'fermion_chin_standard_{N}'
        if key+'_accumulate' not in g:return {'path':str(folder),'keys':names,'error':'No expected energy sector'}
        acc=np.array(g[key+'_accumulate']);count=int(acc[0])
        nbuf=int(cfg['n_buffer']);binning=int(cfg['binning_level'])
        # Upstream HDF5 writer does not reset estimator_data when write_old=false.
        # Each slot is cumulative over successive n_buffer appends. Decode by
        # differencing consecutive buffers, INCLUDING the initial zero buffer.
        def decode(name):
            raw=np.array(g[name])
            assert len(raw)%nbuf==0
            return np.diff(raw.reshape(-1,nbuf),axis=0).ravel()
        sign=decode(key+'_estimator_0')
        energy=decode(key+'_estimator_2')
        assert len(sign)==len(energy)
        sign=sign/binning;energy=energy/binning*rs/N
        if count!=int(cfg['total_measurements']) or len(sign)!=count:
            raise ValueError('Incomplete measurement history or accumulate count')
        if binning==1:
            assert np.all(np.isclose(np.abs(sign),1.0)), 'Invalid decoded sign history'
        if len(sign)==count:
            assert abs(sign.mean()-acc[1])<1e-12
            assert abs(energy.mean()-rs/N*acc[3])<1e-10
        block=[]
        for size in [1,10,50,100,250,500,1000,2000,5000]:
            nb=len(sign)//size
            if nb<8:continue
            s=sign[:nb*size].reshape(nb,size).mean(axis=1)
            e=energy[:nb*size].reshape(nb,size).mean(axis=1)
            mean=e.mean()/s.mean(); residual=e-mean*s
            err=residual.std(ddof=1)/np.sqrt(nb)/abs(s.mean())
            block.append(dict(size=size,blocks=nb,mean=float(mean),se=float(err),sign_se=float(s.std(ddof=1)/np.sqrt(nb))))
        keys=[k for k in names if k.startswith('fermion_chin_standard') and k.endswith('_accumulate')]
        other={k:int(np.array(g[k])[0]) for k in keys if k not in [key+'_accumulate','fermion_chin_standard_88888888_accumulate']}
        return dict(path=str(folder),N=N,rs=rs,theta=float(cfg['theta']),P=int(cfg['n_bead']),
            count=count,saved=len(sign),buffer_encoding='cumulative_per_slot_decoded_by_difference',mean_sign=float(sign.mean()) if len(sign) else None,
            accumulate_energy=rs/N*float(acc[3]/acc[1]) if acc[1] else None,
            blocked=block,other_sectors=other)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folders',nargs='+');args=ap.parse_args()
    for p in args.folders:
        try:print(json.dumps(read_run(p),indent=2))
        except Exception as e:print(json.dumps(dict(path=p,error=str(e))))
