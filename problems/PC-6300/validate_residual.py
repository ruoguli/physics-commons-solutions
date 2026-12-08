"""Freeze and check larger-cell tests of the fitted residual size correction."""

import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import chi2, t

from validate_direct import digest, model_for

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
PLAN = ROOT / "campaign_residual.json"
RECORD = RESULTS / "prospective_residual_predictions.json"
TRAINING_SNAPSHOT = RESULTS / "residual_training_snapshot.json"
CROSS_PLAN = ROOT / "campaign_cross_holdout.json"
CROSS_RECORD = RESULTS / "prospective_cross_regime_predictions.json"
CROSS_SNAPSHOT = RESULTS / "residual_cross_training_snapshot.json"

# Fit each state and P separately. The original HNC-only records remain evidence
# of how the model was chosen. Their already observed outcomes cannot test it.
CASES = {
    (10, 4, 80): (14, 54),
    (30, 1, 80): (14, 34),
    (30, 1, 160): (14, 34),
}
MODELS = {
    "HNC + residual 1/N": ("HNC", 1.0),
    "HNC + residual N^-3/2": ("HNC", 1.5),
    "HNC alone": ("HNC", None),
    "thermal alone": ("thermal", None),
    "uncorrected": ("raw", None),
    "raw linear in 1/N": ("raw", 1.0),
}
PRIMARY = next(iter(MODELS))


def linear_statistics(weights, rows):
    """Error propagation for independent input energies with estimated SEs."""
    terms = [(w * row["se"]) ** 2 for w, row in zip(weights, rows, strict=True)]
    variance = sum(terms)
    df = variance**2 / sum(term**2 / row["df"] for term, row in zip(terms, rows))
    return variance**0.5, df


def linear_error(weights, rows, level=0.95):
    se, df = linear_statistics(weights, rows)
    return se, t.ppf((1 + level) / 2, df) * se


def reduction_contrast(raw_gap, residual, residual_weights, rows):
    """Test absolute gap reduction with shared training and target errors."""
    raw_weights = np.array([-1.0, 0.0, 1.0])
    tests = []
    for value, weights in (
        (raw_gap - residual, raw_weights - residual_weights),
        (raw_gap + residual, raw_weights + residual_weights),
    ):
        se, df = linear_statistics(weights, rows)
        tests.append(dict(value=value, se=se, df=df,
                          p_positive=float(t.sf(value / se, df)),
                          p_negative=float(t.cdf(value / se, df))))
    # Absolute improvement requires both contrasts to have the same strict
    # sign. Each direction is an intersection-union test.
    p = min(max(test["p_positive"] for test in tests),
            max(test["p_negative"] for test in tests))
    return dict(p=float(min(1.0, 2.0 * p)),
                gap_minus_residual=tests[0], gap_plus_residual=tests[1])


def corrections(cell, name):
    rs, theta, n, _ = cell
    if name == "HNC":
        return model_for(rs, theta).delta(n)
    if name == "thermal":
        return theta / (2 * rs * n)
    return 0.0


def fit_prediction(training, target, name, exponent):
    rs, theta, n, steps = target
    cell_sizes = np.array([row["N"] for row in training], dtype=float)
    y = np.array([row["energy"] + row["corrections"][name] for row in training])
    if exponent is None:
        weights = np.array([row["se"] ** -2 for row in training])
        intercept_weights = weights / weights.sum()
        slope_weights = np.zeros(len(training))
        power = 0.0
    else:
        x = cell_sizes**-exponent
        design = np.column_stack((np.ones(len(x)), x))
        sigma = np.array([row["se"] for row in training])
        intercept_weights, slope_weights = np.linalg.pinv(design / sigma[:, None]) / sigma
        power = float(n**-exponent)
    weights = intercept_weights + power * slope_weights
    intercept = float(intercept_weights @ y)
    slope = float(slope_weights @ y)
    delta = corrections((rs, theta, n, steps), name)
    return dict(
        reference=name,
        residual_exponent=exponent,
        intercept=intercept,
        intercept_se=linear_error(intercept_weights, training)[0],
        residual_amplitude=slope,
        residual_amplitude_se=linear_error(slope_weights, training)[0] if exponent else None,
        prediction_weights=weights.tolist(),
        predicted_raw=float(weights @ y) - delta,
        predicted_raw_se=linear_error(weights, training)[0],
        training_corrections=[
            float(row["corrections"][name] - slope * row["N"]**-exponent)
            if exponent else row["corrections"][name]
            for row in training
        ],
        target_correction=delta - slope * power,
    )


def freeze(plan_path, record_path, snapshot_path, sizes, chronology):
    if record_path.exists():
        raise FileExistsError(f"Frozen predictions already exist: {record_path}")
    plan = json.loads(plan_path.read_text())
    for job in plan:
        if (ROOT / "simulations" / job["name"]).exists():
            raise ValueError(f"Holdout folder already exists for {job['name']}")
    summary = (RESULTS / "direct_validation.json").read_bytes()
    data = json.loads(summary)
    pooled = {(r["rs"], r["theta"], r["N"], r["P"]): r for r in data["pooled"]}
    jobs_by_cell = {}
    for job in plan:
        cfg = job["config"]
        n = cfg["N_up"] + cfg["N_down"]
        key = (cfg["rs"], cfg["theta"], n, cfg["n_bead"])
        jobs_by_cell.setdefault(key, []).append(job["name"])
    cases = []
    for (rs, theta, n, steps), names in sorted(jobs_by_cell.items()):
        training = [pooled[rs, theta, small, steps] for small in sizes[rs, theta, steps]]
        runs = [r for r in data["rows"] if any(r["run"] in row["replica_runs"] for row in training)]
        cases.append(dict(
            rs=rs, theta=theta, N=n, P=steps, holdout_runs=names, training=training,
            training_history_sha256={row["run"]: row["history_sha256"] for row in runs},
            predictions={model: fit_prediction(training, (rs, theta, n, steps), ref, exponent)
                         for model, (ref, exponent) in MODELS.items()},
        ))
    record = dict(
        recorded_unix=time.time(),
        direct_validation_snapshot_sha256=hashlib.sha256(summary).hexdigest(),
        campaign_sha256=digest(plan_path),
        primary_model=PRIMARY,
        cases=cases,
        chronology=chronology,
    )
    try:
        with snapshot_path.open("xb") as file:
            file.write(summary)
    except FileExistsError:
        if digest(snapshot_path) != record["direct_validation_snapshot_sha256"]:
            raise ValueError("Existing training snapshot differs from the proposed input")
    with record_path.open("x") as file:
        json.dump(record, file, indent=2)
        file.write("\n")
    for case in cases:
        model = case["predictions"][PRIMARY]
        print(f"{case['holdout_runs']}: {model['predicted_raw']:.8f}"
              f" +/- {model['predicted_raw_se']:.8f}", flush=True)
    print("Frozen prediction SHA-256", digest(record_path), flush=True)


def completed_cell_fits(pooled):
    """Refit each fixed-P data set after the prospective comparisons."""
    fits = []
    for rs, theta, steps in sorted({(r["rs"], r["theta"], r["P"]) for r in pooled}):
        rows = [r for r in pooled if (r["rs"], r["theta"], r["P"]) == (rs, theta, steps)]
        df = len(rows) - 2
        if df < 1:
            continue
        for model, (reference, exponent) in MODELS.items():
            if exponent is None:
                continue
            last_n = max(r["N"] for r in rows)
            fit = fit_prediction(rows, (rs, theta, last_n, steps), reference, exponent)
            statistic = 0.0
            for row in rows:
                corrected = row["energy"] + row["corrections"][reference]
                predicted = fit["intercept"] + fit["residual_amplitude"] * row["N"]**-exponent
                statistic += ((corrected - predicted) / row["se"])**2
            fits.append(dict(rs=rs, theta=theta, P=steps, model=model,
                             sizes=[row["N"] for row in rows],
                             intercept=fit["intercept"], intercept_se=fit["intercept_se"],
                             residual_amplitude=fit["residual_amplitude"],
                             chi2=statistic, df=df, p=float(chi2.sf(statistic, df))))
    return fits


def compare_campaign(direct, plan_path, record_path, snapshot_path):
    from validate_direct import combine

    record = json.loads(record_path.read_text())
    if digest(plan_path) != record["campaign_sha256"]:
        raise ValueError("Residual campaign plan has changed since freezing the predictions")
    if digest(snapshot_path) != record["direct_validation_snapshot_sha256"]:
        raise ValueError("Saved pre-holdout analysis differs from the frozen digest")
    plan = {job["name"]: job for job in json.loads(plan_path.read_text())}
    rows = {row["run"]: row for row in direct["rows"]}
    out, pending = [], []
    for case in record["cases"]:
        for name, sha in case["training_history_sha256"].items():
            if rows[name]["history_sha256"] != sha:
                raise ValueError(f"Training history changed for {name}")
        names = case["holdout_runs"]
        key = tuple(case[tag] for tag in ("rs", "theta", "N", "P"))
        if any(name not in rows for name in names):
            pending.extend(name for name in names if name not in rows)
            continue
        if any(tuple(rows[name][tag] for tag in ("rs", "theta", "N", "P")) != key for name in names):
            raise ValueError(f"Holdout physical parameters differ from the frozen inputs: {names}")
        for name in names:
            launch = json.loads((ROOT / "simulations" / name / "job_state.json").read_text())
            if launch["job"] != plan[name] or launch["started"] <= record["recorded_unix"]:
                raise ValueError(f"Holdout launch differs from the planned post-freeze run: {name}")
        target = combine([rows[name] for name in names])
        training = case["training"]
        for a in training:
            current = combine([rows[name] for name in a["replica_runs"]])
            for tag in ("rs", "theta", "N", "P", "replica_runs", "energy", "se", "df", "corrections"):
                if current[tag] != a[tag]:
                    raise ValueError(f"Frozen training pool differs for {a['replica_runs']}: {tag}")
        raw = target["energy"] - training[0]["energy"]
        _, raw_width = linear_error([-1.0, 0.0, 1.0], [*training, target], 0.975)
        raw_joint_interval = [raw - raw_width, raw + raw_width]
        for label, model in case["predictions"].items():
            weights = np.array([-w for w in model["prediction_weights"]] + [1.0])
            independent = [*training, target]
            residual = target["energy"] - model["predicted_raw"]
            se, width = linear_error(weights, independent)
            _, joint_width = linear_error(weights, independent, 0.975)
            # Two 97.5% marginal intervals give >=95% joint coverage by the
            # union bound, subject to each interval's block-error approximation.
            margin = max(abs(raw) - raw_width, 0)
            ratio = (abs(residual) + joint_width) / margin if margin else None
            out.append(dict(
                rs=case["rs"], theta=case["theta"], P=case["P"], model=label,
                training_N=[r["N"] for r in training], holdout_N=case["N"], runs=names,
                raw_gap=raw, raw_gap_ci975=raw_joint_interval,
                observed_raw=target["energy"], observed_se=target["se"],
                replica_p=target["replica_p"],
                predicted_raw=model["predicted_raw"], residual=residual, se=se,
                ci95=[residual - width, residual + width],
                conservative_ratio_upper95=ratio,
                reduction_contrast=reduction_contrast(raw, residual, weights, independent),
            ))
    return record, out, pending


def replica_sensitivity(direct, case):
    cells = {(row["rs"], row["theta"], row["N"], row["P"]): row for row in direct["pooled"]}
    rs, theta, size, steps = (case[key] for key in ("rs", "theta", "N", "P"))
    training = [cells[rs, theta, row["N"], steps] for row in case["training"]]
    if [row["replica_runs"] for row in training] == [row["replica_runs"] for row in case["training"]]:
        return None
    target_cell = (rs, theta, size, steps)
    target = cells[target_cell]
    prediction = fit_prediction(training, target_cell, *MODELS[PRIMARY])
    residual = target["energy"] - prediction["predicted_raw"]
    weights = [-weight for weight in prediction["prediction_weights"]] + [1.0]
    se, width = linear_error(weights, [*training, target])
    return dict(rs=rs, theta=theta, P=steps, target_N=size,
                training_runs=[name for row in training for name in row["replica_runs"]],
                predicted_raw=prediction["predicted_raw"], residual=residual, se=se,
                ci95=[residual - width, residual + width])


def check():
    source = (RESULTS / "direct_validation.json").read_bytes()
    direct = json.loads(source)
    record, out, pending = compare_campaign(direct, PLAN, RECORD, TRAINING_SNAPSHOT)
    cross_provenance = {}
    if CROSS_RECORD.exists():
        cross, comparisons, unresolved = compare_campaign(direct, CROSS_PLAN, CROSS_RECORD, CROSS_SNAPSHOT)
        out.extend(comparisons)
        pending.extend(unresolved)
        cross_provenance = dict(prediction_sha256=digest(CROSS_RECORD),
                                training_snapshot_sha256=cross["direct_validation_snapshot_sha256"])
        if not unresolved:
            cross_provenance["replica_sensitivity"] = replica_sensitivity(direct, cross["cases"][0])
    fine_fit = next(case for case in record["cases"] if case["P"] == 160)
    coarse_fit = next(case for case in record["cases"]
                      if (case["rs"], case["theta"], case["P"]) ==
                      (fine_fit["rs"], fine_fit["theta"], 80))
    time_step_checks = []
    for model, (_, exponent) in MODELS.items():
        if exponent is None:
            continue
        weights, independent = [], []
        for sign, case in ((-1, coarse_fit), (1, fine_fit)):
            small, large = case["training"]
            x_small, x_large = small["N"]**-exponent, large["N"]**-exponent
            weights.extend([-sign * x_large / (x_small - x_large),
                            sign * x_small / (x_small - x_large)])
            independent.extend(case["training"])
        value = (fine_fit["predictions"][model]["intercept"]
                 - coarse_fit["predictions"][model]["intercept"])
        se, width = linear_error(weights, independent)
        time_step_checks.append(dict(model=model, rs=fine_fit["rs"], theta=fine_fit["theta"],
                                     P1=coarse_fit["P"], P2=fine_fit["P"],
                                     value=value, se=se, ci95=[value - width, value + width]))
    report = dict(prediction_sha256=digest(RECORD),
                  training_snapshot_sha256=record["direct_validation_snapshot_sha256"],
                  direct_validation_sha256=hashlib.sha256(source).hexdigest(),
                  cross_regime=cross_provenance or None,
                  comparisons=out, pending_runs=pending,
                  intercept_time_step_checks=time_step_checks,
                  completed_cell_fits=completed_cell_fits(direct["pooled"]))
    (RESULTS / "residual_validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"Checked {len(out)} comparisons, {len(pending)} pending runs")
    for row in out:
        if row["model"] == PRIMARY:
            print(row)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--freeze", action="store_true")
    parser.add_argument("--cross-regime", action="store_true")
    args = parser.parse_args()
    if args.freeze and args.cross_regime:
        freeze(CROSS_PLAN, CROSS_RECORD, CROSS_SNAPSHOT, {(30, 4, 80): (14, 34)},
               "The third-state protocol fixed the state, sizes, P and seeds before starting training. "
               "The named holdout directory was absent when this prediction was written.")
    elif args.freeze:
        freeze(PLAN, RECORD, TRAINING_SNAPSHOT, CASES,
               "The residual model was selected after inspecting the first campaign, including N=70 "
               "at P=80 for (30,1). The named holdout directories were absent when this record was "
               "written. Fits use the two listed smaller cells at the target P and no intervening sizes. "
               "The historical holdout results remain in the direct validation report.")
    elif args.cross_regime:
        parser.error("Use --cross-regime with --freeze. The default analysis checks both campaigns.")
    else:
        check()
