"""Read the original gnuplot tabulations; preserve curve identity and provenance."""
from dataclasses import dataclass
from pathlib import Path
import re
import numpy as np

@dataclass
class Curve:
    title: str
    columns: list[str]
    data: np.ndarray
    path: str
    index: int

    @property
    def x(self): return self.data[:,0]
    @property
    def y(self): return self.data[:,1]
    @property
    def err(self):
        if self.columns[2:4] == ['ylow','yhigh']:
            return (self.data[:,3]-self.data[:,2])/2
        return np.zeros_like(self.x)
    @property
    def N(self):
        m=re.fullmatch(r'N=(\d+)',self.title)
        return int(m.group(1)) if m else None

def read_curves(path):
    out=[]; rows=[]; title=''; cols=[]; idx=-1
    def flush():
        if idx>=0:
            out.append(Curve(title,cols.copy(),np.array(rows,dtype=float),str(path),idx))
    for line in Path(path).read_text().splitlines():
        if line.startswith('# Curve ') and ' of ' in line:
            flush();rows=[];idx=int(line.split()[2])
        elif line.startswith('# Curve title:'):
            title=line.split(':',1)[1].strip().strip('"')
        elif line.startswith('# x '):cols=line[2:].split()
        elif line and not line.startswith('#'):
            bits=line.split();rows.append([float(x) for x in bits[:-1]])
    flush();return out

if __name__=='__main__':
    root=Path(__file__).parent/'reference_data'
    for path in sorted(root.glob('rodare_*/*.txt')):
        print(path.name,[(c.index,c.title,len(c.x),[float(c.x[0]),float(c.x[-1])]) for c in read_curves(path)])
