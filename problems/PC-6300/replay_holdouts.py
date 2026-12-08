"""Reproduce the larger-cell comparisons from a verified energy-series replay."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
import math
from numbers import Real
from pathlib import Path

from validate_direct import combine
from validate_residual import (
    CROSS_PLAN, CROSS_RECORD, CROSS_SNAPSHOT, MODELS, PLAN, PRIMARY, RECORD,
    RESULTS, TRAINING_SNAPSHOT, compare_campaign, fit_prediction,
)


def audit(replay_bytes):
    replay = json.loads(replay_bytes)
    if replay["status"] != "pass" or replay["discrepancies"]:
        raise ValueError("The energy-series replay must pass before testing the predictions")
    archived_bytes = (RESULTS / "direct_validation.json").read_bytes()
    direct = json.loads(archived_bytes)
    replayed = {item["run"]: item["direct_validation"] for item in replay["runs"]}
    if len(replayed) != len(replay["runs"]) or replayed.keys() != {
        row["run"] for row in direct["rows"]
    }:
        raise ValueError("The replay and archived run inventories differ")

    max_difference = 0.0
    numeric_count = 0

    def compare(expected, actual, label):
        nonlocal max_difference, numeric_count
        if isinstance(expected, Real) and isinstance(actual, Real):
            if math.isclose(expected, actual, rel_tol=3e-7, abs_tol=3e-10):
                max_difference = max(max_difference, float(abs(expected - actual)))
                numeric_count += 1
                return
        elif isinstance(expected, dict) and isinstance(actual, dict) and expected.keys() == actual.keys():
            for key in expected:
                compare(expected[key], actual[key], f"{label}.{key}")
            return
        elif isinstance(expected, list) and isinstance(actual, list) and len(expected) == len(actual):
            for index, (left, right) in enumerate(zip(expected, actual, strict=True)):
                compare(left, right, f"{label}[{index}]")
            return
        elif expected == actual:
            return
        raise ValueError(f"{label} differs: expected {expected!r}, got {actual!r}")

    pools = defaultdict(list)
    for row in direct["rows"]:
        recomputed = replayed[row["run"]]
        compare({key: value for key, value in row.items() if key != "corrections"},
                recomputed, row["run"])
        row.update(recomputed)
        pools[row["rs"], row["theta"], row["N"], row["P"]].append(row)
    counts = len(direct["rows"]), sum(row["samples"] for row in direct["rows"])
    compare([replay["runs_verified"], replay["measurements_verified"]], list(counts), "counts")
    compare(direct["pooled"], [combine(rows) for _, rows in sorted(pools.items())], "pooled")

    rows_by_run = {row["run"]: row for row in direct["rows"]}
    comparisons = []
    for campaign, prediction, snapshot in (
        (PLAN, RECORD, TRAINING_SNAPSHOT), (CROSS_PLAN, CROSS_RECORD, CROSS_SNAPSHOT),
    ):
        frozen, observed, pending = compare_campaign(direct, campaign, prediction, snapshot)
        if pending:
            raise ValueError(f"Missing larger-cell runs: {pending}")
        comparisons.extend(observed)
        for case in frozen["cases"]:
            training = [combine([rows_by_run[name] for name in row["replica_runs"]])
                        for row in case["training"]]
            target = tuple(case[key] for key in ("rs", "theta", "N", "P"))
            for model, (reference, exponent) in MODELS.items():
                compare(case["predictions"][model], fit_prediction(training, target, reference, exponent),
                        f"{campaign.name}.{target}.{model}")
    expected = json.loads((RESULTS / "residual_validation.json").read_text())["comparisons"]
    compare(expected, comparisons, "holdouts")
    primary = [row for row in comparisons if row["model"] == PRIMARY]
    return {
        "status": "pass",
        "runs": counts[0],
        "measurements": counts[1],
        "cell_pools_rebuilt": len(pools),
        "comparisons_recomputed": len(comparisons),
        "numeric_values_compared": numeric_count,
        "max_absolute_numeric_difference": max_difference,
        "energy_series_replay_sha256": sha256(replay_bytes).hexdigest(),
        "archived_summary_sha256": sha256(archived_bytes).hexdigest(),
        "nominal_95_intervals_including_zero": sum(1 for row in primary if row["ci95"][0] <= 0 <= row["ci95"][1]),
        "primary_comparisons": primary,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("energy_replay", type=Path, help="JSON report from replay_energy.py")
    parser.add_argument("--output", type=Path, help="Write the audit to a new JSON file")
    args = parser.parse_args()
    report = audit(args.energy_replay.read_bytes())
    if args.output:
        serialized = json.dumps(report, allow_nan=False, indent=2)
        with args.output.open("x", encoding="utf-8") as file:
            file.write(serialized + "\n")
    print(f"PASS {report['cell_pools_rebuilt']} cell pools, {report['comparisons_recomputed']} comparisons, "
          f"max absolute numeric difference {report['max_absolute_numeric_difference']:.3g}")
    for row in report["primary_comparisons"]:
        low, high = row["ci95"]
        print(f"N={row['holdout_N']}, P={row['P']}: ratio upper={row['conservative_ratio_upper95']:.9f}, "
              f"residual={row['residual']:+.9f}, interval=[{low:+.9f}, {high:+.9f}]")


if __name__ == "__main__":
    main()
