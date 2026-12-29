"""Paired, offline experiment on a pinned NexusAI snapshot. See README.md."""

from __future__ import annotations

import argparse
import csv
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from unittest.mock import patch

REVISION = "487bcb90e774ad3a2be084d185d768056c1b8215"
HERE = Path(__file__).resolve().parent


def initialize():
    global detector
    from nexus.evaluation import benchmark

    detector, _ = benchmark.fit_detector()


def episode(case):
    """Keep all observations fixed. Change only two deployment flags at scoring."""
    from nexus.evaluation import benchmark as b
    from nexus.ml.features import FEATURE_NAMES

    scenario, seed = case
    capture = {}
    extract = b.F.extract

    def observe(window, anomaly, blame, logs, deploys, tick_seconds):
        capture.update(window=window, deployments=deploys, blame=blame)
        return extract(window, anomaly, blame, logs, deploys, tick_seconds)

    with patch.object(b.F, "extract", observe):
        result = b._episode(detector, scenario, seed)

    first = result["first_detection_tick"]
    row = {"scenario": scenario or "clean", "seed": seed, "first_alert": first}
    if scenario is None:
        return row

    window, blame = capture["window"], capture["blame"]
    leader = blame["leader"]
    changes = [d for d in capture["deployments"] if window["t_start"] <= d["tick"] <= window["t_end"]]
    ages = [window["t_end"] - d["tick"] for d in changes]
    original = b.np.asarray(result["features"])

    def predict(recent, on_leader):
        features = original.copy()
        features[FEATURE_NAMES.index("deploy_recent")] = float(recent)
        features[FEATURE_NAMES.index("deploy_on_leader")] = float(on_leader)
        values = dict(zip(FEATURE_NAMES, features.round(4).tolist(), strict=True))
        cause = b.predict_rule(features, values).top_class
        docs = b.rem.retrieve_for_class(cause, [leader, *blame["affected"]], k=5)
        plan = b.rem.plan(cause, leader, {"severity": result["severity"]}, docs)
        return cause, plan["recommended"]["action_id"]

    base = result["rule_pred"], result["planned_action"]
    if (
        predict(
            any(age <= 60 for age in ages),
            any(window["t_end"] - d["tick"] <= 60 and d["service"] == leader for d in changes),
        )
        != base
    ):
        raise RuntimeError(f"Baseline mismatch for {case}")
    wide = predict(bool(changes), any(d["service"] == leader for d in changes))
    # Stress test only. Add a misleading marker on the top suspect where none exists.
    noisy = wide if changes else predict(True, True)

    truth = b.SCENARIOS[scenario]
    return dict(
        **row,
        service=leader,
        expected_service=truth.root_service,
        expected_cause=truth.root_class,
        accepted_actions="|".join(truth.gold_actions),
        deployment_age=min(ages, default=None),
        base_cause=base[0],
        base_action=base[1],
        wide_cause=wide[0],
        wide_action=wide[1],
        noisy_cause=noisy[0],
        noisy_action=noisy[1],
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("repo", type=Path, help="Local checkout of aquasimp/NexusAI")
    ap.add_argument("--workers", type=int, default=1, help="Independent CPU processes")
    ap.add_argument("--out", type=Path, default=HERE / "replayed.csv")
    args = ap.parse_args()
    git = ["git", "-C", str(args.repo)]
    if subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip() != REVISION:
        ap.error(f"Check out NexusAI at {REVISION} first")
    subprocess.run([*git, "diff", "--exit-code", "HEAD", "--", "backend/nexus"], check=True)
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[name] = "1"
    sys.path.insert(0, str(args.repo.resolve() / "backend"))
    from nexus.simulation.scenarios import SCENARIOS

    cases = [(sid, 1000 + i * 97 + j * 7) for i, sid in enumerate(SCENARIOS) for j in range(12)]
    cases += [(None, 50000 + j * 13) for j in range(24)]
    with (
        ProcessPoolExecutor(max_workers=args.workers, initializer=initialize) as pool,
        args.out.open("w", newline="", encoding="utf-8") as stream,
    ):
        for i, row in enumerate(pool.map(episode, cases), 1):
            if i == 1:
                writer = csv.DictWriter(stream, fieldnames=list(row), lineterminator="\n")
                writer.writeheader()
            writer.writerow(row)
            stream.flush()
            print(f"{i}/{len(cases)} {row['scenario']}", flush=True)


if __name__ == "__main__":
    main()
