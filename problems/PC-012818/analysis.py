#!/usr/bin/env python3
"""Reproduce the archived-profile O2 column audit for PC-012818.

The output pickle is the author's Zenodo archive, not user-supplied data.
Its MD5 is checked before deserialization. Python pickle must never be used
on untrusted files.
"""
from pathlib import Path
import hashlib
import pickle
import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "sources" / "Nominal_Bkzz_SO2.vul"
ALT_DATA = ROOT / "sources" / "A_Dkzz_SO2.vul"
EXPECTED_MD5 = {
    DATA.name: "daa2072e9226e3aecf22fd44a5799c85",
    ALT_DATA.name: "bf5e6d916b79c701fb0978f8b9665810",
}
LIMIT = 8.0e17  # Krasnopolsky (2006), p. 2, Table 1; column above ~62 km.


def load_checked(path: Path):
    md5 = hashlib.md5(path.read_bytes()).hexdigest()
    expected = EXPECTED_MD5[path.name]
    if md5 != expected:
        raise ValueError(f"{path.name}: MD5 {md5} != archived {expected}")
    with path.open("rb") as f:
        data = pickle.load(f)
    return data, md5


def evaluate(path: Path):
    d, md5 = load_checked(path)
    atm, var = d["atm"], d["variable"]
    # This altitude convention is the one used by the archive's own
    # reading_data.py: altitude = atm['zco'][1:]. It pairs with y and dz.
    z_km = np.asarray(atm["zco"][1:], dtype=float) / 1e5
    dz_cm = np.asarray(atm["dz"], dtype=float)
    species = var["species"].index("O2")
    n_o2 = np.asarray(var["y"][:, species], dtype=float)
    if not (z_km.shape == dz_cm.shape == n_o2.shape):
        raise ValueError("archived altitude, layer width, and O2 arrays do not align")
    result = {"path": path.name, "md5": md5}
    for cutoff in (58.0, 62.0, 70.0):
        sel = z_km >= cutoff
        # Sum the archived finite-volume layer contributions. Every included
        # level in these regions has dz=2e5 cm.
        result[f"sum_{int(cutoff)}"] = float(np.sum(n_o2[sel] * dz_cm[sel]))
        # Independent point-sample quadrature over the reported altitude axis.
        result[f"trap_{int(cutoff)}"] = float(np.trapezoid(n_o2[sel], z_km[sel] * 1e5))
    result["ratio_62"] = result["sum_62"] / LIMIT
    result["ratio_70"] = result["sum_70"] / LIMIT
    result["ratio_58"] = result["sum_58"] / LIMIT
    result["reported_to_70"] = result["sum_58"] / result["sum_70"]

    # Recompute the authors' chemical O2 sink from reaction-rate arrays.
    sel = (z_km >= 60.0) & (z_km < 70.0)
    sink_total = 0.0
    primary = {}
    for rid, reaction in var["Rf"].items():
        left = [x.strip() for x in reaction.split("->")[0].split("+")]
        right = [x.strip() for x in reaction.split("->")[1].split("+")]
        multiplicity = left.count("O2") - right.count("O2")
        if multiplicity <= 0:
            continue
        rate = np.asarray(var["k"][rid], dtype=float).copy()
        for reactant in left:
            if reactant == "M":
                rate *= np.asarray(atm["M"], dtype=float)
            else:
                rate *= np.asarray(var["y"][:, var["species"].index(reactant)], dtype=float)
        integrated = float(np.sum(rate[sel] * dz_cm[sel]) * multiplicity)
        sink_total += integrated
        if reaction in ("S + O2 -> SO + O", "SO + O2 -> SO2 + O"):
            primary[reaction] = integrated
    result["sink_total_60_70"] = sink_total
    result["sink_primary_60_70"] = primary
    return result


def main():
    print("PC-012818 archived O2 column audit")
    print("Source grid and altitude convention: sources/reading_data.py, altitude=zco[1:]")
    print(f"Reference observational upper limit: {LIMIT:.8e} cm^-2")
    print("Integration: sum(n_O2 * dz) using archived n in cm^-3 and dz in cm;")
    print("independent check: trapezoid on the archived zco[1:] altitude coordinates.")
    for path in (DATA, ALT_DATA):
        r = evaluate(path)
        print(f"\nDataset: {r['path']}")
        print(f"MD5: {r['md5']}")
        for cutoff in (58, 62, 70):
            print(f"sum column z >= {cutoff} km: {r[f'sum_{cutoff}']:.12e} cm^-2")
            print(f"trapz column z >= {cutoff} km: {r[f'trap_{cutoff}']:.12e} cm^-2")
        print(f"finite-volume column at 62 km / 2006 upper limit: {r['ratio_62']:.8f}")
        print(f"finite-volume column at 70 km / 2006 upper limit: {r['ratio_70']:.8f}")
        print(f"finite-volume column at 58 km / 2006 upper limit: {r['ratio_58']:.8f}")
        print(f"column at 58 km / column at 70 km: {r['reported_to_70']:.8f}")
        print(f"all integrated chemical O2 loss in [60,70) km: {r['sink_total_60_70']:.12e} cm^-2 s^-1")
        for reaction, value in r['sink_primary_60_70'].items():
            print(f"  {reaction}: {value:.12e} cm^-2 s^-1")


if __name__ == "__main__":
    main()
