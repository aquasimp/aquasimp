# When a deployment is a red herring

[NexusAI](https://github.com/aquasimp/NexusAI) simulates a checkout system with nine services. A bad release and a slow database can both make payments fail. How much should an incident diagnosis depend on seeing a recent deployment?

**One timing change fixed five diagnoses. A misleading deployment signal broke twelve database diagnoses.** I'd keep the release timestamp visible to the operator and ask for a second signal before recommending a rollback.

[Episode data](episodes.csv) · [Replay code](replay.py) · [Original benchmark](https://github.com/aquasimp/NexusAI/blob/487bcb90e774ad3a2be084d185d768056c1b8215/backend/nexus/evaluation/benchmark.py#L60-L140)

## The timing mismatch

The simulator [schedules the payment release](https://github.com/aquasimp/NexusAI/blob/487bcb90e774ad3a2be084d185d768056c1b8215/backend/nexus/simulation/scenarios.py#L71-L88) at tick 102. The benchmark scores the cause at tick 189. By then, the release is 87 ticks old. The [two deployment flags](https://github.com/aquasimp/NexusAI/blob/487bcb90e774ad3a2be084d185d768056c1b8215/backend/nexus/ml/features.py#L60-L63) only look back 60 ticks, even though the diagnostic window still contains the release.

Take seed **1104**. The detector fired at tick 104 and picked the payment service. By the time the rules ranked causes, they picked an API error spike. Letting those two flags use the whole window changed the answer to a failed release. Both diagnoses recommended a rollback. Checking the action alone would have hidden the mistake.

## What changed

For each episode the detector and the service ranking stay fixed. The script rescores the same observations three ways, then runs retrieval and action selection again. A full match requires an alert, the correct service, the correct cause and an action on the scenario's accepted list.

| Simulated fault | Alerts | Original | Wider window | Stress test |
| --- | ---: | ---: | ---: | ---: |
| Database latency | 12 | 12 | 12 | 0 |
| Failed deployment | 12 | 7 | 12 | 12 |
| Memory leak | 0 | 0 | 0 | 0 |
| Traffic surge | 12 | 0 | 0 | 0 |
| External outage | 12 | 0 | 0 | 0 |
| API error spike | 0 | 0 | 0 | 0 |
| Cascading failure | 12 | 8 | 8 | 2 |
| **Full set of 84 faults** | **60** | **27** | **32** | **14** |

Each row covers 12 seeds. An additional 24 clean episodes produced zero alerts. The first alerts in the fault set all came after the fault was scheduled. The detector missed every memory leak and API error spike in this sample. A later diagnosis step cannot rescue those misses.

- **Original** uses the [rule ranker](https://github.com/aquasimp/NexusAI/blob/487bcb90e774ad3a2be084d185d768056c1b8215/backend/nexus/ml/rca_model.py#L96-L151) with its existing flags. The replay checks that recomputing this baseline gives the same class and action as the original episode.
- **Wider window** checks all 140 ticks in the final window for a deployment and for a deployment on the top suspect. Everything else stays fixed.
- **Stress test** starts with that wider window. In episodes without a recorded deployment, it forces both flags on as if the leading suspect had a recent release. This deliberately misleading input tests sensitivity. It does not simulate the base rate of harmless deployments.

For example, on database seed **1000** the false flags flip the recommendation from stopping a blocking query to rolling back a release. No change runs against a real service.

## Reproduce it

Use Python 3.11 in a fresh virtual environment. From this directory, use a clean checkout without a local environment file or settings overrides.

```sh
git clone https://github.com/aquasimp/NexusAI.git
git -C NexusAI checkout 487bcb90e774ad3a2be084d185d768056c1b8215
python -m pip install -r NexusAI/backend/requirements.txt
python replay.py NexusAI --workers 3
git diff --no-index --ignore-space-at-eol episodes.csv replayed.csv
```

The script writes `replayed.csv`. A clean diff means all saved columns match. Each worker fits the same detector on seed 101. Use one worker on a smaller machine. To check the saved counts without installing ML dependencies, run `python ../../scripts/check_evidence.py`.

## What I'd test next

The release ages are fixed, the incidents have one cause each, and the sample is small. The experiment uses the benchmark's rule path. It measures neither the learned classifier nor a live deployment. The next test would randomize release timing, include unrelated releases on healthy services, hold out new seeds and compare the first alert with the end-of-window diagnosis. I'd track unnecessary rollback suggestions separately from total matches.

[Back to Anurag's profile](https://github.com/aquasimp)
