"""Bundle the proved modules into the single file required by the official checker."""
from pathlib import Path
import json,hashlib
ROOT=Path(__file__).resolve().parents[1]
MODULES=['Foundation','Cuts','CutBounds','Spectral','Markov','Contraction','Timing']

def main():
    imports=[];chunks=[];sources=[]
    for name in MODULES:
        source=ROOT/'formal'/(name+'.lean');text=source.read_text()
        sources.append({'module':name,'sha256':hashlib.sha256(source.read_bytes()).hexdigest()})
        body=[]
        for line in text.splitlines():
            if line.startswith('import '):
                dependency=line.split()[1]
                if dependency not in MODULES and dependency not in imports:imports.append(dependency)
            elif not line.startswith('#print axioms'):
                body.append(line)
        chunks.append('\n'.join(body).strip())
    result='import Mathlib\n\n'+'\n\n'.join(chunks)+'\n\n#print axioms speedup_iff_threshold_midpoint\n'
    fixed=(ROOT/'package/environment/task/files/lean/Challenge.lean').read_text().split('open PC001363 in\ntheorem')[0].strip()
    prefix=result[:result.index('end PC001363')+len('end PC001363')].strip()
    result=fixed+result[result.index('end PC001363')+len('end PC001363'):]
    assert result[:len(fixed)]==fixed
    output=ROOT/'submission/Solution.lean';output.parent.mkdir(exist_ok=True)
    output.write_text(result)
    manifest={'modules':sources,'submission_sha256':hashlib.sha256(output.read_bytes()).hexdigest(),'bytes':output.stat().st_size}
    (ROOT/'results/submission_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(manifest,indent=2))

if __name__=='__main__':main()
