"""Compile current helper lemmas; NOT the registered full-theorem comparator."""
from pathlib import Path
import os,shutil,subprocess,json,hashlib
ROOT=Path(__file__).resolve().parents[1]
PROJECT=Path('/opt/pc1363-lean')
BIN=Path('/opt/lean-env/elan/toolchains/leanprover--lean4---v4.35.0/bin')

def main():
    PROJECT.mkdir(parents=True,exist_ok=True)
    for name in ['lakefile.toml','lake-manifest.json','lean-toolchain']:
        shutil.copy2(ROOT/'package/environment/task/files/lean'/name,PROJECT/name)
    build=PROJECT/'.lake/build/lib/lean';build.mkdir(parents=True,exist_ok=True)
    env=os.environ.copy();env['PATH']=str(BIN)+os.pathsep+env.get('PATH','');env['LEAN_NUM_THREADS']='2'
    results=[]
    for module in ['Foundation', 'Cuts', 'CutBounds', 'Spectral', 'Markov', 'Contraction', 'Timing']:
        source=ROOT/'formal'/(module+'.lean')
        cmd=[str(BIN/'lake'),'env','lean','--root='+str(ROOT/'formal'),'-o',str(build/(module+'.olean')),str(source)]
        result=subprocess.run(cmd,cwd=PROJECT,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=600)
        log=ROOT/'results'/(module.lower()+'_compile.log');log.write_text(result.stdout)
        results.append({'module':module,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'exit_code':result.returncode,'log':str(log.relative_to(ROOT))})
        print(module,'exit',result.returncode,flush=True)
        if result.returncode:print(result.stdout);break
    (ROOT/'results/helper_build.json').write_text(json.dumps({'official_checker':False,'helper_modules':results},indent=2)+'\n')
    if any(x['exit_code'] for x in results):raise SystemExit(1)

if __name__=='__main__':main()
