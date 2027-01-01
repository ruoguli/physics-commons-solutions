#!/usr/bin/env python3
"""Independent replay of the common 66-year removal-window ratios."""
import csv, json, math, re, statistics
from pathlib import Path
ROOT=Path(__file__).parent
D=ROOT/'data'
WINDOW=66

def parse_file(path):
    lines=path.read_text().splitlines()
    hi=next(i for i,s in enumerate(lines) if re.match(r'^\s*#?\s*year\b',s,re.I))
    header_line=lines[hi].lstrip('# ').strip()
    if ',' in header_line:
        header=next(csv.reader([header_line]))
        rows=(next(csv.reader([s])) for s in lines[hi+1:] if s.strip() and not s.lstrip().startswith('#'))
    else:
        header=header_line.split()
        rows=(s.split() for s in lines[hi+1:] if s.strip() and not s.lstrip().startswith('#'))
    out={}
    for row in rows:
        if len(row)<len(header): continue
        try: year=int(float(row[0]))
        except ValueError: continue
        values={}
        for key,value in zip(header[1:],row[1:]):
            try: x=float(value)
            except ValueError: x=None
            if x is not None and (not math.isfinite(x) or x>=1e10): x=None
            values[key]=x
        out[year]=values
    return out

def access_data():
    fields={'esm-piControl':'pi','esm-up2p0':'up','esm-up2p0-swl2p0':'z2',
            'esm-up2p0-swl4p0':'z4','esm-up2p0-swl2p0-50y-dn2p0':'d2',
            'esm-up2p0-swl4p0-50y-dn2p0':'d4'}
    out={}
    for source,name in fields.items():
        pattern=re.compile(r'JUL-(\d+)\s*/\s*\d+:\s*([\d.]+)')
        for line in (D/f'GMSAT_ACCESS-ESM1-5_{source}.txt').read_text().splitlines():
            m=pattern.search(line)
            if m: out.setdefault(int(m.group(1)),{})[name]=float(m.group(2))
    return out

def centered_at(series,year):
    vals=[]
    for t in range(year-15,year+16):
        if t not in series or series[t] is None: return None
        vals.append(series[t])
    return math.fsum(vals)/31.0

def branch_ratios(name,rate,tab,ramp,z2,z4,d2,d4):
    t0=min(t for t,row in tab.items() if row.get(ramp) is not None)
    result={}
    for level,zk,dk in ((2,z2,d2),(4,z4,d4)):
        zero={t:row[zk] for t,row in tab.items() if row.get(zk) is not None}
        down={t:row[dk] for t,row in tab.items() if row.get(dk) is not None}
        tb=min(zero); tr=min(down); end=tr+WINDOW
        merged={t:v for t,v in zero.items() if t<tr}
        merged.update(down)
        a=centered_at(merged,tr); b=centered_at(merged,end)
        if a is None or b is None: raise AssertionError((name,level,tr,end))
        warm=level/(rate*(tb-t0))
        cool=(a-b)/(rate*WINDOW)
        result[str(level)]={'start':tr,'end':end,'temp_start':a,'temp_end':b,
                            'warm':warm,'cool':cool,'ratio':cool/warm}
    return result

def main():
    f=lambda n:D/n
    source=[
      ('GFDL-ESM2M',18.491,parse_file(f('GMSAT_tipesm_GFDL-ESM2M_20250127.txt')),'esm-up2p0','esm-up2p0-swl2p0','esm-up2p0-swl4p0','esm-up2p0-swl2p0-50y-dn2p0','esm-up2p0-swl4p0-50y-dn2p0'),
      ('UKESM1-2',8.0,parse_file(f('GMSAT_tipmip_sampledata_UKESM1-2_20250121.txt')),'esm-up2p0','esm-up2p0-swl2p0','esm-up2p0-swl4p0','esm-up2p0-swl2p0-50y-dn2p0','esm-up2p0-swl4p0-50y-dn2p0'),
      ('EC-Earth3-ESM-1',12.4,parse_file(f('GMSAT_tipmip_sampledata_EC-Earth3-ESM-1_20250421.txt')),'esm-esm-up2p0','esm-up2p0-swl2p0','esm-up2p0-swl4p0','esm-up2p0-swl2p0-50y-dn2p0','esm-up2p0-swl4p0-50y-dn2p0'),
      ('CESM2',10.0,parse_file(f('GMSAT_tipmip_CESM2_20250417.txt')),'esm-esm-up2p0','esm-up2p0-swl2p0','esm-up2p0-swl4p0','esm-up2p0-swl2p0-50y-dn2p0','esm-up2p0-swl4p0-50y-dn2p0'),
      ('MIROC-ES2L',15.39,parse_file(f('GMSAT_tipmip_MIROCES2L_20240120.txt')),'es2l.ed-rampup.tip.e02','es2l.ed-ZE2K.tip.e02','es2l.ed-ZE4K.tip.e02','es2l.ed-rdn2K.tip.e02','es2l.ed-rdn4K.tip.e02'),
      ('NorESM2',16.807,parse_file(f('GMSAT_TIPMIP_sampledata_NorESM2.csv')),'up2p0','up2p0-swl2p0','up2p0-swl4p0','up2p0-swl2p0-50yr-dn2p0','up2p0-swl4p0-50yr-dn2p0'),
      ('ACCESS-ESM1-5',12.0,access_data(),'up','z2','z4','d2','d4')]
    out=[]
    for name,rate,tab,*cols in source:
        branches=branch_ratios(name,rate,tab,*cols)
        out.append({'model':name,'branches':branches})
    primary=json.loads((ROOT/'common_interval_66y_metrics.json').read_text())
    assert len(primary)==len(out)==7
    for a,b in zip(primary,out):
        assert a['model']==b['model']
        for level in ('2','4'):
            p=a['branches'][level]; q=b['branches'][level]
            assert p['available'] and p['common_end_year']==q['end']
            assert abs(p['ratio']-q['ratio'])<5e-13,(a['model'],level,p['ratio'],q['ratio'])
            assert abs(p['T_start_K']-q['temp_start'])<5e-13
            assert abs(p['T_end_K']-q['temp_end'])<5e-13
    for level in ('2','4'):
        values=[x['branches'][level]['ratio'] for x in out]
        print(f'{level}C: n={len(values)} mean={statistics.mean(values):.10f} sample_SD={statistics.stdev(values):.10f} range={min(values):.10f}..{max(values):.10f}')
    print('PASS: all 14 ratios and both smoothed endpoints agree with independent direct replay within 5e-13.')
    for x in out:
        print(x['model'],f"2C={x['branches']['2']['ratio']:.10f}",f"4C={x['branches']['4']['ratio']:.10f}")
if __name__=='__main__': main()
