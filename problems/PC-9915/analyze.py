#!/usr/bin/env python3
"""Reproduce PC-009915 secant T/CO2 slopes from the TIPMIP public GMSAT files."""
import csv
import glob
import json
import math
import re
from pathlib import Path

D = Path(__file__).parent / "data"

def number(s):
    try:
        x = float(s)
        return x if math.isfinite(x) and abs(x) < 1e10 else math.nan
    except (ValueError, TypeError):
        return math.nan

def load_table(path, mode="auto"):
    lines = Path(path).read_text().splitlines()
    meta = " ".join(lines[:2])
    hdr_i = next(i for i, s in enumerate(lines) if s.strip() and
                 (re.match(r"^\s*#?\s*year\b", s, re.I) or re.match(r"^\s*-49\s*,", s, re.I)))
    rawhead = lines[hdr_i].lstrip("# ").strip()
    delim = "," if "," in rawhead else None
    head = next(csv.reader([rawhead])) if delim else re.split(r"\s+", rawhead)
    out = {}
    for line in lines[hdr_i+1:]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        vals = next(csv.reader([line])) if delim else re.split(r"\s+", line.strip())
        if len(vals) < len(head):
            continue
        t = number(vals[0])
        if not math.isfinite(t):
            continue
        out[int(t)] = {head[j]: number(vals[j]) for j in range(1, len(head))}
    return meta, head, out

def get_series(table, key):
    return {t: row[key] for t, row in table.items() if key in row and math.isfinite(row[key])}

def centered31(series):
    """Exact 31 consecutive annual values, centered on integer model year."""
    out = {}
    for t in series:
        vals = [series.get(k, math.nan) for k in range(t-15, t+16)]
        if all(math.isfinite(v) for v in vals):
            out[t] = sum(vals) / 31.0
    return out

def baseline_from_meta(meta, pi):
    m = re.search(r"(?:Baseline\s*=\s*|year1-centred mean of piC\s*=\s*)([0-9.]+)", meta, re.I)
    if m:
        return float(m.group(1)), "stated in Zenodo file metadata"
    # The public files without an explicit value begin at their chosen control year.
    vals = [v for _, v in sorted(pi.items())[:31]]
    return sum(vals)/len(vals), "computed mean of first 31 piControl annual values (file has no baseline metadata)"

def evaluate(name, rate, table, base, ramp_key, zero2_key, zero4_key, down2_key, down4_key):
    ramp = get_series(table, ramp_key)
    if not ramp:
        return {"model": name, "excluded": "no ramp-up series"}
    t0 = min(ramp)
    result = {"model": name, "emission_rate_GtC_per_year": rate, "baseline_K": base,
              "ramp_first_year": t0, "branches": {}}
    for target, zkey, dkey in [(2, zero2_key, down2_key), (4, zero4_key, down4_key)]:
        zero = get_series(table, zkey)
        down = get_series(table, dkey)
        if not zero:
            result["branches"][str(target)] = {"available": False,
                "reason": "zero-emission branch output missing in public file"}
            continue
        t_branch = min(zero)
        # Protocol branches to zero emissions in the year after the first diagnosed
        # 31-year-mean crossing; the branch label is therefore the reproducible date.
        warm_years = t_branch - t0
        warm_mass = rate * warm_years
        warm = target / warm_mass if warm_mass > 0 else math.nan
        if not down:
            result["branches"][str(target)] = {"available": False,
                "reason": "negative-emission output missing in public file",
                "branch_year": t_branch, "warm_years": warm_years,
                "warm_mass_GtC": warm_mass, "warm_K_per_GtC": warm}
            continue
        t_remove = min(down)
        # Follow the zero-emission branch up to removal, then the negative-emission run.
        composite = {t:v for t,v in zero.items() if t < t_remove}
        composite.update(down)
        sm_path = centered31(composite)
        t_end = next((t for t,v in sorted(sm_path.items()) if t >= t_remove and v <= base), None)
        if t_end is None:
            result["branches"][str(target)] = {"available": False,
                "reason": "public negative-emission branch does not return to baseline in a centered 31-year mean",
                "branch_year": t_branch, "warm_years": warm_years,
                "warm_mass_GtC": warm_mass, "warm_K_per_GtC": warm,
                "removal_start_year": t_remove,
                "last_centered_year": max(sm_path) if sm_path else None,
                "last_centered_temperature_K": sm_path[max(sm_path)] if sm_path else None}
            continue
        T_remove = sm_path.get(t_remove)
        T_end = sm_path[t_end]
        if T_remove is None:
            result["branches"][str(target)] = {"available": False,
                "reason": "insufficient parent-run years for centered mean at removal start"}
            continue
        cool_years = t_end - t_remove
        cool_mass = rate * cool_years
        warm_dT = target
        cool_dT = T_remove - T_end
        warm = warm_dT / warm_mass
        cool = cool_dT / cool_mass
        result["branches"][str(target)] = {
            "available": True, "branch_year": t_branch,
            "warm_duration_years": warm_years, "warm_mass_GtC": warm_mass,
            "warm_deltaT_K": warm_dT, "warm_K_per_GtC": warm,
            "removal_start_year": t_remove, "T_removal_start_31ymean_K": T_remove,
            "return_year": t_end, "T_return_31ymean_K": T_end,
            "removal_duration_years": cool_years, "removed_mass_GtC": cool_mass,
            "cool_deltaT_K": cool_dT, "cool_K_per_GtC": cool,
            "cool_over_warm_ratio": cool / warm,
        }
    return result

def simple_table(name, rate, path, baseline_key, keys):
    meta, head, tab = load_table(path)
    pi = get_series(tab, baseline_key)
    base, method = baseline_from_meta(meta, pi)
    r = evaluate(name, rate, tab, base, *keys)
    r["baseline_method"] = method
    r["file"] = Path(path).name
    return r

def main():
    F = lambda n: D / n
    results = []
    results.append(simple_table("GFDL-ESM2M",18.491,F("GMSAT_tipesm_GFDL-ESM2M_20250127.txt"),"esm-piControl",
      ("esm-up2p0","esm-up2p0-swl2p0","esm-up2p0-swl4p0","esm-up2p0-swl2p0-50y-dn2p0","esm-up2p0-swl4p0-50y-dn2p0")))
    # MIROC control coverage permits the protocol's 31-year centered baseline at
    # the first available ramp-up year.
    f = F("GMSAT_tipmip_MIROCES2L_20240120.txt")
    meta, head, tab = load_table(f)
    pi = get_series(tab,"es2l.ed-pi.tip.e02")
    ramp = get_series(tab,"es2l.ed-rampup.tip.e02")
    base = centered31(pi)[min(ramp)]
    r = evaluate("MIROC-ES2L",15.39,tab,base,"es2l.ed-rampup.tip.e02","es2l.ed-ZE2K.tip.e02",
                 "es2l.ed-ZE4K.tip.e02","es2l.ed-rdn2K.tip.e02","es2l.ed-rdn4K.tip.e02")
    r["baseline_method"] = "31-year centered piControl mean at first available ramp-up year"
    r["file"] = Path(f).name
    results.append(r)

    # ACCESS-ESM1-5 publishes its runs as one small file per experiment; join on absolute model year.
    table = {}
    names = ["esm-piControl.txt", "esm-up2p0.txt", "esm-up2p0-swl2p0.txt", "esm-up2p0-swl4p0.txt",
             "esm-up2p0-swl2p0-50y-dn2p0.txt", "esm-up2p0-swl4p0-50y-dn2p0.txt"]
    for name in names:
        path = D / ("GMSAT_ACCESS-ESM1-5_" + name)
        key = path.stem.removeprefix("GMSAT_ACCESS-ESM1-5_")
        if key == "esm-piControl": outkey="piControl"
        elif key == "esm-up2p0": outkey="up2p0"
        elif key == "esm-up2p0-swl2p0": outkey="up2p0-swl2p0"
        elif key == "esm-up2p0-swl4p0": outkey="up2p0-swl4p0"
        elif key == "esm-up2p0-swl2p0-50y-dn2p0": outkey="up2p0-swl2p0-50y-dn2p0"
        elif key == "esm-up2p0-swl4p0-50y-dn2p0": outkey="up2p0-swl4p0-50y-dn2p0"
        else: continue
        for line in path.read_text().splitlines():
            m = re.search(r"JUL-(\d+)\s*/\s*\d+:\s*([\d.]+)",line)
            if m:
                year=int(m.group(1)); table.setdefault(year,{})[outkey]=number(m.group(2))
    pi = get_series(table,"piControl")
    base, method = baseline_from_meta("",pi)
    r=evaluate("ACCESS-ESM1-5",12.0,table,base,"up2p0","up2p0-swl2p0","up2p0-swl4p0",
               "up2p0-swl2p0-50y-dn2p0","up2p0-swl4p0-50y-dn2p0")
    r["baseline_method"]=method; r["file"]="six GMSAT_ACCESS-ESM1-5 experiment files"; results.append(r)

    # Report baseline sensitivity for the two new model cases. This perturbation
    # is especially relevant for ACCESS, whose source temperatures are rounded to 0.1 K.
    for r in results:
        if r["model"] not in ("MIROC-ES2L","ACCESS-ESM1-5"): continue
        if r["model"] == "MIROC-ES2L":
            f=F("GMSAT_tipmip_MIROCES2L_20240120.txt"); _,_,tab=load_table(f)
            base=r["baseline_K"]; args=("es2l.ed-rampup.tip.e02","es2l.ed-ZE2K.tip.e02","es2l.ed-ZE4K.tip.e02","es2l.ed-rdn2K.tip.e02","es2l.ed-rdn4K.tip.e02")
        else:
            base=r["baseline_K"]; tab=table
            args=("up2p0","up2p0-swl2p0","up2p0-swl4p0","up2p0-swl2p0-50y-dn2p0","up2p0-swl4p0-50y-dn2p0")
        sens={}
        for shift in (-0.1,-0.05,0.0,0.05,0.1):
            v=evaluate(r["model"],r["emission_rate_GtC_per_year"],tab,base+shift,*args)
            sens[f"baseline_shift_{shift:+.2f}K"]={k:b.get("cool_over_warm_ratio")
                for k,b in v["branches"].items() if b.get("available")}
        r["ratio_baseline_sensitivity"] = sens

    out = Path(__file__).parent / "metrics.json"
    out.write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results,indent=2))
    print("wrote metrics.json")

if __name__ == "__main__": main()
