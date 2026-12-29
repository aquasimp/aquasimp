# Which tests actually reach this function?

[Blast Radius Mapper](https://github.com/aquasimp/blast-radius-mapper) follows a Python call graph backwards from a changed function to its tests. I compared its predictions with per-test coverage on two repositories. The first surprising result came from NexusAI. **Matching names in tests found more connections than following the graph.**

[Prototype](receivers.py) · [Comparison script](compare.py) · [NexusAI pairs](nexus.csv) · [Mapper pairs](mapper.csv)

## One missing edge

In [a detector test](https://github.com/aquasimp/NexusAI/blob/487bcb90e774ad3a2be084d185d768056c1b8215/backend/tests/unit/test_detector.py#L8-L19), the object is created once and used later in a loop.

```python
e = Engine(seed=777)
# ...
f = e.tick()
```

The graph found the constructor. It lost the connection from `e.tick()` to [`Engine.tick`](https://github.com/aquasimp/NexusAI/blob/487bcb90e774ad3a2be084d185d768056c1b8215/backend/nexus/simulation/engine.py#L142-L175). That also hid deeper calls like `self._ar()`, which a text search in the test misses.

The [prototype](receivers.py) adds edges for method calls on a local variable assigned once from a known class. It handles direct constructor assignments in the outer function body and explicit imports. It skips reassignment and does not try to infer factory returns, chained calls or types flowing across functions. It runs on a copy of the graph. **The published CLI still uses the original resolver.**

## Results

One pair means one test function and one application function. A pair counts as observed if coverage.py recorded a line in the function during the test's call phase. Parameter variants count together. A static prediction without a runtime observation may be a branch that this run never took.

| Project and method | Found / observed | Predicted | Precision | Recall |
| --- | ---: | ---: | ---: | ---: |
| NexusAI · direct name match | 63 / 218 | 63 | 100.0% | 28.9% |
| NexusAI · original graph | 52 / 218 | 52 | 100.0% | 23.9% |
| NexusAI · graph with local types | **113 / 218** | 117 | 96.6% | **51.8%** |
| Mapper · direct name match | 56 / 539 | 56 | 100.0% | 10.4% |
| Mapper · original graph | 338 / 539 | 487 | 69.4% | 62.7% |
| Mapper · graph with local types | **418 / 539** | 570 | 73.3% | **77.6%** |

I investigated the NexusAI misses first, then checked the same rule on the mapper's own suite. The extra edges recovered 61 and 80 observed pairs respectively. Seven additional predictions across the two suites did not execute. For instance, the [ranker](https://github.com/aquasimp/NexusAI/blob/487bcb90e774ad3a2be084d185d768056c1b8215/backend/nexus/ml/rca_model.py#L177-L180) can call a learned model, but the test ran without a saved model.

**Decision** — Use the predictions to order tests for faster feedback. Keep running the full suite. The prototype still missed 105 and 121 observed pairs. Even perfect coverage prediction would not tell us which assertions catch a regression.

## Reproduce the comparison

Start in this directory with a fresh Python 3.11 virtual environment. Use clean checkouts with no trained model or local overrides. Test execution runs in each repository. The static scan itself only reads Python files.

```sh
git clone https://github.com/aquasimp/blast-radius-mapper.git
git -C blast-radius-mapper checkout 491a0646ddb27a33d88429311e7c1fa6ce55fa12
git clone https://github.com/aquasimp/NexusAI.git
git -C NexusAI checkout 487bcb90e774ad3a2be084d185d768056c1b8215
python -m pip install -e ./blast-radius-mapper -r NexusAI/backend/requirements-dev.txt
python -m pip install pytest==9.2.0 pytest-cov==7.1.0 coverage==7.18.1 networkx==3.6.1

cd NexusAI/backend
python -m pytest tests --cov=nexus --cov-context=test --cov-report=
python -m coverage json --show-contexts -o ../../nexus-run.json
cd ../..
python compare.py NexusAI/backend nexus-run.json --out nexus-run.csv
git diff --no-index --ignore-space-at-eol nexus.csv nexus-run.csv

cd blast-radius-mapper
python -m pytest tests --cov=blast_radius_mapper --cov-context=test --cov-report=
python -m coverage json --show-contexts -o ../mapper-run.json
cd ..
python compare.py blast-radius-mapper mapper-run.json --out mapper-run.csv
git diff --no-index --ignore-space-at-eol mapper.csv mapper-run.csv
```

The 46 NexusAI cases and 44 mapper cases passed. Two local runs produced identical pairs for each project. For the mapper's `src` layout the script temporarily places the package beside its tests to match the import names. The name baseline looks for direct calls with the same final name in a test. The CSV files contain the union of observed and predicted pairs. Precision divides matches by predictions. Recall divides matches by observations.

These are two small Python projects, both mine. Fixtures outside the call phase, dynamic dispatch, coverage attribution across threads and unvisited branches limit what the comparison can establish. A useful next check is to replay historical pull requests in an independent project and measure time to the first failing test.

[Back to Anurag's profile](https://github.com/aquasimp)
