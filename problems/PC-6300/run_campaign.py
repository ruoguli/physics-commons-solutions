"""Run explicitly listed independent ISHTAR chains with persistent job state.

Never overwrite an existing completed or unfinished run. This driver is itself
supervised by the live exec handle; job_state.json records PID and timestamps.
"""
from pathlib import Path
import subprocess,json,time,os,argparse,hashlib
from concurrent.futures import ThreadPoolExecutor,as_completed

ROOT=Path(__file__).resolve().parent
BIN=ROOT/'build/ishtar_2d/ISHTAR'
BASE=ROOT/'simulations/pilot_canonical2_rs10_t4_N14_P40/simulation.cfg'

def parse_cfg(text):
    d={}
    for line in text.splitlines():
        if '=' in line:
            k,v=line.split('=',1);d[k.strip()]=v.split('#')[0].strip()
    return d

def run(job):
    name=job['name'];folder=ROOT/'simulations'/name
    if folder.exists():raise RuntimeError(f'Refusing to overwrite existing run {folder}')
    folder.mkdir()
    cfg=parse_cfg(BASE.read_text());cfg.update({k:str(v).lower() if isinstance(v,bool) else str(v) for k,v in job['config'].items()})
    (folder/'simulation.cfg').write_text(''.join(f'{k} = {v}\n' for k,v in cfg.items()))
    binary=Path(job.get('binary',str(BIN))).resolve()
    state=dict(job=job,started=time.time(),status='starting',binary=str(binary),
               binary_sha256=hashlib.sha256(binary.read_bytes()).hexdigest())
    def save():
        temp=folder/'job_state.tmp';temp.write_text(json.dumps(state,indent=2)+'\n');temp.replace(folder/'job_state.json')
    save()
    with (folder/'run.log').open('w') as log:
        p=subprocess.Popen([str(binary)],cwd=folder,stdout=log,stderr=subprocess.STDOUT)
        state.update(pid=p.pid,status='running')
        try:
            state['process_start_ticks']=Path(f'/proc/{p.pid}/stat').read_text().rsplit(')',1)[1].split()[19]
        except FileNotFoundError:
            pass  # An immediate failure will be recorded by wait() below.
        save()
        code=p.wait()
    success='The Monte Carlo simulation has been successfully executed.' in (folder/'run.log').read_text()
    state.update(exit_code=code,status='complete' if success and code==1 else 'failed',finished=time.time())
    save();return state

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('plan');p.add_argument('--workers',type=int,default=4);args=p.parse_args()
    plan=json.loads(Path(args.plan).read_text())
    names=[j['name'] for j in plan]
    if len(names)!=len(set(names)):
        raise RuntimeError('Duplicate run names in plan')
    for name in names:
        if (ROOT/'simulations'/name).exists():
            raise RuntimeError(f'Refusing existing output folder before launching any job: {name}')
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        fs=[ex.submit(run,j) for j in plan]
        for f in as_completed(fs):
            result=f.result();print(json.dumps(result),flush=True)
