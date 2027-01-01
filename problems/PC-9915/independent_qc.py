#!/usr/bin/env python3
"""Independent row-level replay of the two non-GFDL branch comparisons."""
import csv, math, re
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data"

def valid(x):
    try:
        y=float(x)
        return y if math.isfinite(y) and y < 1e10 else None
    except (ValueError,TypeError):
        return None

def whitespace_or_csv(path):
    lines=path.read_text().splitlines()
    hline=next(s.lstrip("# ") for s in lines if re.match(r"^\s*#?\s*year\b",s,re.I))
    comma="," in hline
    header=next(csv.reader([hline])) if comma else re.split(r"\s+",hline.strip())
    rows={}
    start=lines.index(next(s for s in lines if s.lstrip("# ").strip()==hline.strip()))+1
    for line in lines[start:]:
        if not line.strip() or line.lstrip().startswith("#"): continue
        parts=next(csv.reader([line])) if comma else re.split(r"\s+",line.strip())
        if len(parts)<len(header): continue
        try: year=int(float(parts[0]))
        except ValueError: continue
        rows[year]={header[i]:valid(parts[i]) for i in range(1,len(header))}
    return rows

def access_table():
    rows={}
    names={
      "esm-piControl":"pi", "esm-up2p0":"up", "esm-up2p0-swl2p0":"z2",
      "esm-up2p0-swl4p0":"z4", "esm-up2p0-swl2p0-50y-dn2p0":"d2",
      "esm-up2p0-swl4p0-50y-dn2p0":"d4"}
    for key,name in names.items():
        f=DATA/f"GMSAT_ACCESS-ESM1-5_{key}.txt"
        for line in f.read_text().splitlines():
            m=re.search(r"JUL-(\d+)\s*/\s*\d+:\s*([\d.]+)",line)
            if m: rows.setdefault(int(m.group(1)),{})[name]=float(m.group(2))
    return rows

def exact31(values):
    out={}
    for t in values:
        w=[values.get(j) for j in range(t-15,t+16)]
        if all(x is not None for x in w): out[t]=sum(w)/31
    return out

def run(label,rows,baseref,rate,t0,keys):
    ramp,z2,z4,d2,d4=keys
    base=baseref(rows)
    for level,zkey,dkey in [(2,z2,d2),(4,z4,d4)]:
        z={t:r[zkey] for t,r in rows.items() if r.get(zkey) is not None}
        d={t:r[dkey] for t,r in rows.items() if r.get(dkey) is not None}
        tr=min(z); td=min(d)
        composed={t:v for t,v in z.items() if t<td};composed.update(d)
        sm=exact31(composed)
        end=next(t for t in sorted(sm) if t>=td and sm[t]<=base)
        # independent direct arithmetic from branch dates and the two centered values
        warm_mass=rate*(tr-t0)
        removed_mass=rate*(end-td)
        warm=level/warm_mass
        cool=(sm[td]-sm[end])/removed_mass
        print(f"{label} GWL{level}: baseline={base:.9f} K; branch={tr}; removal={td}; return={end}; "
              f"Tremove={sm[td]:.9f} K; Treturn={sm[end]:.9f} K; "
              f"warm={warm:.12g}; cool={cool:.12g}; ratio={cool/warm:.9f}")

# MIROC: source's model-year sequence gives first finite ramp-up year 26; the
# 31-year baseline is centered on that year in its full piControl series.
m=whitespace_or_csv(DATA/"GMSAT_tipmip_MIROCES2L_20240120.txt")
base_m=lambda rows: exact31({t:r["es2l.ed-pi.tip.e02"] for t,r in rows.items()
                              if r.get("es2l.ed-pi.tip.e02") is not None})[26]
run("MIROC-ES2L",m,base_m,15.39,26,
    ("es2l.ed-rampup.tip.e02","es2l.ed-ZE2K.tip.e02","es2l.ed-ZE4K.tip.e02",
     "es2l.ed-rdn2K.tip.e02","es2l.ed-rdn4K.tip.e02"))

# ACCESS: public annual temperatures are rounded to 0.1 K and start at the
# selected control year, so use the first 31 supplied piControl values.
a=access_table()
def access_base(rows):
    pi=[rows[t]["pi"] for t in sorted(rows) if rows[t].get("pi") is not None]
    return sum(pi[:31])/31
run("ACCESS-ESM1-5",a,access_base,15.39,101,
    ("up","z2","z4","d2","d4"))
