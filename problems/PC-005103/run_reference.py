"""One-command runner for the fixed-worldtube low-m and high-m scan plus QC."""
from pathlib import Path
import subprocess,sys,os
here=Path(__file__).resolve().parent
files=("layout_arithmetic_qc.py","fixed_worldtube_final.py","fixed_worldtube_final_highm.py","qc_fixed_scipy.py","outer_control.py")
env=os.environ.copy();env.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
for name in files:
 out=here/(name.removesuffix('.py')+".out")
 with out.open('w') as f:
  subprocess.run([sys.executable,"-Bu",str(here/name)],stdout=f,stderr=subprocess.STDOUT,check=True,env=env)
 print(f"===== {name} =====",flush=True)
 print(out.read_text(),end='',flush=True)
