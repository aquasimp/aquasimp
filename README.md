<picture>
  <source media="(max-width: 930px) and (prefers-color-scheme: light)" srcset="./assets/profile/compact-light.svg">
  <source media="(max-width: 930px)" srcset="./assets/profile/compact-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile/hero-light.svg">
  <img src="./assets/profile/hero-dark.svg" width="100%" alt="Anurag Anand · Backend systems and developer tools · Java and Python">
</picture>

I’m Anurag from Jamui, India. I like questions I can turn into tests. Here’s one from my checkout simulator. **Can a harmless release trick the system into recommending a rollback?**

[Email](mailto:anicondilyaa@gmail.com) · [LinkedIn](https://www.linkedin.com/in/anicondilya/) · [3D terrain](https://depthwizardd.vercel.app/) · [Seat planner](https://kaushalyuva.vercel.app/scenarios?preset=rec01)

### [NexusAI](https://github.com/aquasimp/NexusAI) · Diagnosing outages

I replayed **108 synthetic episodes** across nine simulated services. When the rules could see older deployments, they identified **12 of 12 failed releases**, up from 7.

Then I added a misleading release signal to 12 database slowdowns. The rules blamed the release **all 12 times**. I’d want a second piece of evidence before recommending a rollback.

[Read the experiment](https://github.com/aquasimp/aquasimp/tree/main/notes/incident-replay) · [Inspect every episode](https://github.com/aquasimp/aquasimp/blob/main/notes/incident-replay/episodes.csv) · [Run the simulator](https://github.com/aquasimp/NexusAI#run-it)

### [Invictus](https://github.com/aquasimp/Invictus) · Two people, one team seat

Two students try to take the last spot on a hackathon team. In this Java 21 and Spring Boot app, each request locks the event row before checking capacity. Only one joins. The trade-off is that **unrelated teams also wait on that lock**.

[See the race test](https://github.com/aquasimp/Invictus/blob/ab581b4ad7bfc0ae151ca669ea548cc4a18fa863/src/test/java/college/invictus/PrivateEventTest.java#L179-L211) · [Follow the transaction](https://github.com/aquasimp/Invictus/blob/ab581b4ad7bfc0ae151ca669ea548cc4a18fa863/src/main/java/college/invictus/service/PeopleService.java#L239-L247) · [Inspect the lock](https://github.com/aquasimp/Invictus/blob/ab581b4ad7bfc0ae151ca669ea548cc4a18fa863/src/main/java/college/invictus/service/EventGate.java#L20-L39)

### [Blast Radius Mapper](https://github.com/aquasimp/blast-radius-mapper) · Which tests reach a function?

My Python call graph could find `e = Engine()` but lost track of `e.tick()`. I prototyped a way to follow those local variables and compared the predictions with what actually ran in two pytest suites.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile/recall-light.svg">
  <img src="./assets/profile/recall-dark.svg" width="600" alt="Share of observed test and function pairs found. NexusAI rose from 23.9% to 51.8%. The mapper’s own suite rose from 62.7% to 77.6%.">
</picture>

The prototype found **61 more connections** in NexusAI and **80 more** in the mapper. It still missed 105 in NexusAI alone. I’d use it to prioritize tests and keep running the full suite.

[See the misses](https://github.com/aquasimp/aquasimp/tree/main/notes/test-selection) · [Read the prototype](https://github.com/aquasimp/aquasimp/blob/main/notes/test-selection/receivers.py) · [Try the CLI](https://github.com/aquasimp/blast-radius-mapper#install-and-run)

### More work

- [DepthWizard](https://github.com/aquasimp/depthwizard) estimates terrain height from a single image. On 20 Washington, DC crops, median absolute error fell from **8.10 m to 2.23 m** after fine-tuning. [Saved metrics](https://github.com/aquasimp/depthwizard/blob/master/artifacts/v1.1.0/metrics_v1.1.0.json) · [Browser preview](https://depthwizardd.vercel.app/) (illustrative)
- [Hazri](https://github.com/aquasimp/hazri) checks signed attendance submissions on a Spring Boot server and lets teachers review ambiguous readings. [Walkthrough](https://github.com/aquasimp/hazri/blob/main/docs/DEMO_SCRIPT.md)
- [KaushalYuva](https://github.com/aquasimp/kaushalyuva) models a training seat transfer. In the [synthetic example](https://kaushalyuva.vercel.app/scenarios?preset=rec01), the district can move only **97 of 500** requested seats under a 5% shortfall limit.

<details>
<summary>Where the header comes from</summary>

The mesh uses 15 × 15 height samples from a separate DepthWizard prediction for Philadelphia. The comparison below shows the LiDAR reference and the prediction on the same scale.

![Philadelphia tile shown as a LiDAR reference and a model prediction, on a 0–40 m scale](./assets/depth-comparison.webp)

</details>
