"""Compare Blast Radius Mapper with pytest-cov test contexts on two snapshots."""

import argparse
import ast
import csv
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from blast_radius_mapper import pipeline
from blast_radius_mapper.analyzer import find_covering_tests
from blast_radius_mapper.models import AnalysisConfig
from receivers import add_receiver_edges
from receivers import functions as definitions


def graph_for(root):
    # Reuse the CLI's exact parsing and resolution path without writing HTML.
    with patch.object(pipeline, "render_full_graph") as render:
        pipeline.analyze_project(AnalysisConfig(project_root=root))
        return render.call_args.args[0]


def normalize(path):
    return path.replace(chr(92), "/").removesuffix(".py").replace("/", ".")


def observed_pairs(report, package):
    pairs = set()
    for path, data in report["files"].items():
        module = normalize(path).removeprefix("src.").removesuffix(".__init__")
        if module != package and not module.startswith(package + "."):
            raise ValueError(f"Unexpected module: {module}. Check the coverage working directory.")
        for function, lines in data["functions"].items():
            if not function:  # module body
                continue
            for line in lines["executed_lines"]:
                for context in data["contexts"].get(str(line), []):
                    if not context.endswith("|run"):
                        continue  # exclude test setup, teardown and collection
                    parts = context.removesuffix("|run").split("[", 1)[0].split("::")
                    test = ".".join([normalize(parts[0]), *parts[1:]])
                    pairs.add((f"{module}.{function}", test))
    if not pairs:
        raise ValueError(
            "No runtime contexts. Use pytest --cov-context=test and coverage json --show-contexts."
        )
    return pairs


def names_in_tests(root):
    # Baseline: match a bare function or attribute name directly in the test body.
    for path in (root / "tests").rglob("test_*.py"):
        module = normalize(str(path.relative_to(root)))
        for test, fn in definitions(ast.parse(path.read_text(encoding="utf-8")), module):
            if fn.name.startswith("test_"):
                calls = {
                    node.func
                    for stmt in fn.body
                    for node in ast.walk(stmt)
                    if isinstance(node, ast.Call)
                }
                names = {node.id for node in calls if isinstance(node, ast.Name)}
                names.update(node.attr for node in calls if isinstance(node, ast.Attribute))
                yield test, names


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("project", type=Path, help="NexusAI/backend or blast-radius-mapper")
    ap.add_argument("coverage_json", type=Path)
    ap.add_argument("--out", type=Path, default=Path("pairs.csv"))
    args = ap.parse_args()
    root = args.project.resolve()
    report = json.loads(args.coverage_json.read_text(encoding="utf-8"))
    if (root / "src" / "blast_radius_mapper").is_dir():
        # The mapper resolves imports relative to one root. Mirror the import layout.
        with TemporaryDirectory() as tmp:
            stage = Path(tmp).resolve()
            for folder in [root / "src" / "blast_radius_mapper", root / "tests"]:
                shutil.copytree(
                    folder, stage / folder.name, ignore=shutil.ignore_patterns("__pycache__")
                )
            compare(stage, report, "blast_radius_mapper", args.out)
    else:
        compare(root, report, "nexus", args.out)


def compare(root, report, package, out):
    observed = observed_pairs(report, package)
    graph = graph_for(root)
    tests = dict(names_in_tests(root))
    unknown = {test for _, test in observed} - tests.keys()
    if unknown:
        raise ValueError(f"Check test identifier normalization: {unknown}")
    # Include functions missed by the graph so they still count against recall.
    functions = {f for f in graph if f.startswith(package + ".")} | {f for f, _ in observed}
    mapped = {
        (f, t) for f in functions if f in graph for t in find_covering_tests(f, graph) if t in tests
    }
    expanded = add_receiver_edges(root, graph)
    inferred = {
        (f, t)
        for f in functions
        if f in expanded
        for t in find_covering_tests(f, expanded)
        if t in tests
    }
    named = {(f, t) for f in functions for t, names in tests.items() if f.split(".")[-1] in names}
    with out.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["function", "test", "observed", "mapper", "name_match", "receivers"])
        for pair in sorted(observed | mapped | named | inferred):
            writer.writerow([*pair, *(int(pair in s) for s in (observed, mapped, named, inferred))])
    print(f"{len(tests)} test functions, {len(functions)} target functions")
    print(f"{len(expanded.edges) - len(graph.edges)} new edges")
    for label, pairs in [
        ("Mapper", mapped),
        ("Name match", named),
        ("Receivers", inferred),
        ("Union", inferred | named),
    ]:
        hits = len(pairs & observed)
        print(f"{label}: {hits}/{len(observed)} observed pairs found, {len(pairs)} predicted")


if __name__ == "__main__":
    main()
