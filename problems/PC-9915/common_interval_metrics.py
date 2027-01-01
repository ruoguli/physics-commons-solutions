#!/usr/bin/env python3
"""Uniform first-66-year removal-window replay for PC-9915 admin recheck."""
import csv, json, math, re, statistics
from pathlib import Path
ROOT=Path(__file__).parent; D=ROOT/'data'; WINDOW=66

def val(s):
    try:
        x=float(s); return x if math.isfinite(x) and x<1e10 else None
    except: return None

def load(path):
    lines=path.read_text().splitlines()
    hi=next(i for i,s in enumerate(lines) if re.match(r'^\s*#?\s*year\b',s,re.I))
    hline=lines[hi].lstrip('# ').strip(); comma=',' in hline
    h=next(csv.reader([hline])) if comma else re.split(r'\s+',hline)
    out={}
    for line in lines[hi+1:]:
        if not line.strip() or line.lstrip().startswith('#'): continue
        a=next(csv.reader([line])) if comma else re.split(r'\s+',line.strip())
        if len(a)<len(h): continue
        try: t=int(float(a[0]))
        except: continue
        out[t]={h[i]:val(a[i]) for i in range(1,len(h))}
    return out

def centered(s):
    return {t:sum(s[j] for j in range(t-15,t+16))/31 for t in s
            if all(j in s and s[j] is not None for j in range(t-15,t+16))}

def access():
    names={'esm-piControl':'pi','esm-up2p0':'up','esm-up2p0-swl2p0':'z2','esm-up2p0-swl4p0':'z4','esm-up2p0-swl2p0-50y-dn2p0':'d2','esm-up2p0-swl4p0-50y-dn2p0':'d4'}
    t={}
    for k,n in names.items():
        for line in (D/f'GMSAT_ACCESS-ESM1-5_{k}.txt').read_text().splitlines():
            m=re.search(r'JUL-(\d+)\s*/\s*\d+:\s*([\d.]+)',line)
            if m:t.setdefault(int(m.group(1)),{})[n]=float(m.group(2))
    return t

def one(name, rate, tab, ramp,z2,z4,d2,d4):
    rs={t:v for t,row in tab.items() if (v:=row.get(ramp)) is not None}; t0=min(rs)
    out={'model':name,'rate_GtCyr':rate,'branches':{}}
    for lev,zk,dk in [(2,z2,d2),(4,z4,d4)]:
        z={t:row[zk] for t,row in tab.items() if row.get(zk) is not None}
        d={t:row[dk] for t,row in tab.items() if row.get(dk) is not None}
        if not z or not d: out['branches'][str(lev)]={'available':False}; continue
        tb=min(z); tr=min(d); comp={t:v for t,v in z.items() if t<tr}; comp.update(d)
        sm=centered(comp); te=tr+WINDOW
        if tr not in sm or te not in sm:
            out['branches'][str(lev)]={'available':False,'reason':'common endpoints unavailable','tr':tr,'te':te}; continue
        sw=lev/(rate*(tb-t0)); sc=(sm[tr]-sm[te])/(rate*WINDOW)
        out['branches'][str(lev)]={'available':True,'ramp_first_year':t0,'zero_branch_year':tb,
            'removal_start_year':tr,'common_end_year':te,'window_years':WINDOW,
            'T_start_K':sm[tr],'T_end_K':sm[te],'warm_K_per_GtC':sw,
            'cool_K_per_GtC':sc,'ratio':sc/sw}
    return out

def main():
    F=lambda n:D/n; out=[]
    out.append(one('GFDL-ESM2M',18.491,load(F('GMSAT_tipesm_GFDL-ESM2M_20250127.txt')),'esm-up2p0','esm-up2p0-swl2p0','esm-up2p0-swl4p0','esm-up2p0-swl2p0-50y-dn2p0','esm-up2p0-swl4p0-50y-dn2p0'))
    out.append(one('UKESM1-2',8.0,load(F('GMSAT_tipmip_sampledata_UKESM1-2_20250121.txt')),'esm-up2p0','esm-up2p0-swl2p0','esm-up2p0-swl4p0','esm-up2p0-swl2p0-50y-dn2p0','esm-up2p0-swl4p0-50y-dn2p0'))
    out.append(one('EC-Earth3-ESM-1',12.4,load(F('GMSAT_tipmip_sampledata_EC-Earth3-ESM-1_20250421.txt')),'esm-esm-up2p0','esm-up2p0-swl2p0','esm-up2p0-swl4p0','esm-up2p0-swl2p0-50y-dn2p0','esm-up2p0-swl4p0-50y-dn2p0'))
    out.append(one('CESM2',10.0,load(F('GMSAT_tipmip_CESM2_20250417.txt')),'esm-esm-up2p0','esm-up2p0-swl2p0','esm-up2p0-swl4p0','esm-up2p0-swl2p0-50y-dn2p0','esm-up2p0-swl4p0-50y-dn2p0'))
    out.append(one('MIROC-ES2L',15.39,load(F('GMSAT_tipmip_MIROCES2L_20240120.txt')),'es2l.ed-rampup.tip.e02','es2l.ed-ZE2K.tip.e02','es2l.ed-ZE4K.tip.e02','es2l.ed-rdn2K.tip.e02','es2l.ed-rdn4K.tip.e02'))
    out.append(one('NorESM2',16.807,load(F('GMSAT_TIPMIP_sampledata_NorESM2.csv')),'up2p0','up2p0-swl2p0','up2p0-swl4p0','up2p0-swl2p0-50yr-dn2p0','up2p0-swl4p0-50yr-dn2p0'))
    out.append(one('ACCESS-ESM1-5',12.0,access(),'up','z2','z4','d2','d4'))
    for lev in ('2','4'):
        vals=[x['branches'][lev]['ratio'] for x in out if x['branches'][lev].get('available')]
        print(f'{lev}C n={len(vals)} mean={statistics.mean(vals):.10f} sample_sd={statistics.stdev(vals):.10f} min={min(vals):.10f} max={max(vals):.10f}')
    Path(ROOT/'common_interval_66y_metrics.json').write_text(json.dumps(out,indent=2)+'\n')
    for x in out:
        print(x['model'],*(f"{k}C={x['branches'][k].get('ratio')}" for k in ('2','4')))
if __name__=='__main__': main()
