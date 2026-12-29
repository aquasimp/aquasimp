"""Recalculate the profile's two case studies from the saved measurements."""

import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT / "notes"


def read(name):
    with (NOTES / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def matched(row, method):
    return bool(
        row["first_alert"]
        and row["service"] == row["expected_service"]
        and row[f"{method}_cause"] == row["expected_cause"]
        and row[f"{method}_action"] in row["accepted_actions"].split("|")
    )


def check_incidents():
    report = (NOTES / "incident-replay/README.md").read_text(encoding="utf-8")
    rows = read("incident-replay/episodes.csv")
    expected = {
        "db_latency_spike": "Database latency",
        "bad_deploy": "Failed deployment",
        "memory_leak": "Memory leak",
        "traffic_surge": "Traffic surge",
        "dependency_outage": "External outage",
        "api_error_explosion": "API error spike",
        "cascading_failure": "Cascading failure",
    }
    counts = Counter(r["scenario"] for r in rows)
    require(counts == {**dict.fromkeys(expected, 12), "clean": 24}, counts)
    require(len({r["seed"] for r in rows}) == 108, "Duplicate seed")
    require(all(not r["first_alert"] for r in rows if r["scenario"] == "clean"), "Clean alert")
    faults = [r for r in rows if r["scenario"] != "clean"]
    require(
        all(102 <= int(r["first_alert"] or 102) <= 189 for r in faults), "Alert outside fault window"
    )
    for row in faults:
        release = row["scenario"] in {"bad_deploy", "api_error_explosion"}
        require(row["deployment_age"] == ("87" if release else ""), row["seed"])
        a, b = ("wide", "noisy") if release else ("base", "wide")
        for key in ("cause", "action"):
            require(row[f"{a}_{key}"] == row[f"{b}_{key}"], row["seed"])

    def score(data):
        return [sum(bool(x["first_alert"]) for x in data)] + [
            sum(matched(x, method) for x in data) for method in ("base", "wide", "noisy")
        ]

    for name, title in expected.items():
        values = score([r for r in faults if r["scenario"] == name])
        line = " | ".join([title, *map(str, values)])
        require(f"| {line} |" in report, line)
    totals = score(faults)
    require(totals == [60, 27, 32, 14], totals)
    require(" | ".join(f"**{value}**" for value in totals) in report, "Total row")
    print("108 episodes. Alerts, original, wider, stress:", totals)


def pair_counts(project):
    rows = read(f"test-selection/{project}.csv")
    require(len({(r["function"], r["test"]) for r in rows}) == len(rows), "Duplicate pair")
    keys = ("observed", "name_match", "mapper", "receivers")
    for row in rows:
        require(all(row[k] in {"0", "1"} for k in keys), row)
        require(row["mapper"] <= row["receivers"], "An original edge was lost")
        require(any(row[k] == "1" for k in keys), "Empty pair")
    selected = {key: {i for i, r in enumerate(rows) if r[key] == "1"} for key in keys}
    seen = selected.pop("observed")
    return {key: (len(items & seen), len(seen), len(items)) for key, items in selected.items()}


def check_selection():
    report = (NOTES / "test-selection/README.md").read_text(encoding="utf-8").replace("**", "")
    for project, title in (("nexus", "NexusAI"), ("mapper", "Mapper")):
        counts = pair_counts(project)
        for label, (hits, seen, predicted) in zip(
            ("direct name match", "original graph", "graph with local types"),
            counts.values(),
            strict=True,
        ):
            line = (
                f"| {title} · {label} | {hits} / {seen} | {predicted} | "
                f"{hits / predicted:.1%} | {hits / seen:.1%} |"
            )
            require(line in report, line)
        print(title, "matched, observed, predicted:", counts)


if __name__ == "__main__":
    check_incidents()
    check_selection()
