"""Compare three imaginary-time resolutions for fixed cells and size gaps."""

import json
from pathlib import Path

import numpy as np
from scipy.stats import chi2, t

from validate_direct import digest
from validate_residual import linear_statistics

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
CAMPAIGN = ROOT / "campaign_time_convergence.json"
STATES = ((10, 4, (14, 54), (40, 80, 160)), (30, 1, (14, 34), (80, 160, 320)))


def estimate(weights, rows, offset=0.0, level=0.95):
    value = float(weights @ np.array([row["energy"] for row in rows])) + offset
    se, df = linear_statistics(weights, rows)
    width = t.ppf((1 + level) / 2, df) * se
    return dict(energy=value, se=se, df=df, interval=[value - width, value + width])


def weighted_fit(design, rows):
    energies = np.array([row["energy"] for row in rows])
    errors = np.array([row["se"] for row in rows])
    scaled = design / errors[:, None]
    if np.linalg.matrix_rank(scaled) != design.shape[1]:
        raise ValueError("Size and time terms must be identifiable within the fitted design")
    weights = np.linalg.pinv(scaled) / errors
    residual = (energies - design @ (weights @ energies)) / errors
    statistic = float(residual @ residual)
    df = len(rows) - design.shape[1]
    return weights, dict(chi2=statistic, df=df,
                         lack_of_fit_p=float(chi2.sf(statistic, df)) if df else None)


def fits_by_power(series):
    slices = np.array([row["P"] for row in series], dtype=float)
    fits = []
    for power in (0, 1, 2):
        x = (slices[0] / slices)**power
        design = np.column_stack((np.ones_like(x), x)) if power else np.ones((len(x), 1))
        weights, diagnostics = weighted_fit(design, series)
        latest = np.eye(len(x))[-1]
        fit = dict(
            power=power, continuum=estimate(weights[0], series),
            finest_minus_continuum=estimate(latest - weights[0], series), **diagnostics,
        )
        if len(x) == 3 and power:
            weight_first = (x[2] - x[1]) / (x[0] - x[1])
            contrast = np.array([-weight_first, weight_first - 1, 1.0])
            fit["third_minus_coarse_prediction"] = estimate(contrast, series)
        fits.append(fit)
    return fits


def time_series(name, state, sizes, slices, pooled, weights, hnc_offset=False):
    series = []
    for steps in slices:
        keys = [(state[0], state[1], size, steps) for size in sizes]
        if any(key not in pooled for key in keys):
            continue
        rows = [pooled[key] for key in keys]
        offset = float(weights @ np.array([r["corrections"]["HNC"] for r in rows])) if hnc_offset else 0.0
        series.append(dict(P=steps, runs=[run for row in rows for run in row["replica_runs"]],
                           **estimate(weights, rows, offset)))
    differences = []
    for coarse, fine in zip(series, series[1:]):
        pair = [coarse, fine]
        contrast = np.array([-1.0, 1.0])
        row = dict(P_coarse=coarse["P"], P_fine=fine["P"], **estimate(contrast, pair))
        if name == "raw_gap":
            lo, hi = estimate(np.array([0.0, 1.0]), pair, level=.975)["interval"]
            if lo <= 0 <= hi:
                row["upper_ratio_to_fine_raw_gap"] = None
            else:
                confidence = estimate(contrast, pair, level=.975)["interval"]
                row["upper_ratio_to_fine_raw_gap"] = max(map(abs, confidence)) / min(abs(lo), abs(hi))
        differences.append(row)
    return dict(name=name, sizes=sizes, levels=series, successive_differences=differences,
                fits=fits_by_power(series) if len(series) >= 3 else [])


def joint_size_time_fits(rows):
    numbers = np.array([row["N"] for row in rows], dtype=float)
    slices = np.array([row["P"] for row in rows], dtype=float)
    corrected = [dict(row, energy=row["energy"] + row["corrections"]["HNC"]) for row in rows]
    results = []
    for size_power in (0.5, 1.0, 1.5):
        x = (numbers.min() / numbers)**size_power
        for time_power in (1, 2):
            z = (slices.min() / slices)**time_power
            for interaction in (False, True):
                columns = [np.ones_like(x), x, z]
                if interaction:
                    columns.append(x * z)
                weights, diagnostics = weighted_fit(np.column_stack(columns), corrected)
                results.append(dict(size_power=size_power, time_power=time_power,
                                    size_time_interaction=interaction,
                                    continuum=estimate(weights[0], corrected), **diagnostics))
    return results


def main():
    source = RESULTS / "direct_validation.json"
    data = json.loads(source.read_text())
    rows = {row["run"]: row for row in data["rows"]}
    pooled = {(row["rs"], row["theta"], row["N"], row["P"]): row for row in data["pooled"]}
    plan = json.loads(CAMPAIGN.read_text())
    pending = [job["name"] for job in plan if job["name"] not in rows]
    for job in plan:
        name, cfg = job["name"], job["config"]
        if name in rows:
            observed = rows[name]
            fields = (observed["rs"], observed["theta"], observed["N"], observed["P"], observed["seed"])
            expected = (cfg["rs"], cfg["theta"], cfg["N_up"] + cfg["N_down"], cfg["n_bead"], cfg["seed"])
            if fields != expected:
                raise ValueError(f"Completed run differs from the time-convergence campaign: {name}")
    states = []
    for rs, theta, sizes, slices in STATES:
        state = (rs, theta)
        xa, xb = 1 / sizes[0], 1 / sizes[1]
        series = [
            time_series("energy", state, (size,), slices, pooled, np.array([1.0]))
            for size in sizes
        ]
        series += [
            time_series("raw_gap", state, sizes, slices, pooled, np.array([-1.0, 1.0])),
            time_series("size_intercept", state, sizes, slices, pooled,
                        np.array([-xb, xa]) / (xa - xb), hnc_offset=True),
            time_series("size_slope", state, sizes, slices, pooled,
                        np.array([1.0, -1.0]) / (xa - xb), hnc_offset=True),
        ]
        cells = [row for key, row in pooled.items() if key[:2] == state]
        states.append(dict(rs=rs, theta=theta, slices=slices, series=series,
                           joint_fits=joint_size_time_fits(cells) if all(s["fits"] for s in series) else [],
                           joint_cells=[dict(N=row["N"], P=row["P"], runs=row["replica_runs"]) for row in cells]))
    report = dict(campaign_sha256=digest(CAMPAIGN), direct_validation_sha256=digest(source),
                  pending_runs=pending, states=states)
    output = RESULTS / "time_convergence.json"
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(f"{len(plan) - len(pending)} of {len(plan)} finer time-step histories admitted.")


if __name__ == "__main__":
    main()
