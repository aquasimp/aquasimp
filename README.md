<picture>
  <source media="(max-width: 700px) and (prefers-color-scheme: light)" srcset="./assets/profile/compact-light.svg">
  <source media="(max-width: 700px)" srcset="./assets/profile/compact-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile/hero-light.svg">
  <img src="./assets/profile/hero-dark.svg" width="100%" alt="Anurag Anand · Java and Python backends, applied ML and tools built so you can check the math">
</picture>

I'm Anurag, a developer in Jamui, India. I build Java and Python backends and work on applied ML. I like questions I can turn into tests. What happens to a judge’s score when a team edits its entry? How far off is a height estimate from a single image?

[Email](mailto:anicondilyaa@gmail.com) · [LinkedIn](https://www.linkedin.com/in/anicondilya/) · [Try the seat planner](https://kaushalyuva.vercel.app/scenarios?preset=rec01)

### [Invictus](https://github.com/aquasimp/Invictus) · Hackathon judging

A team can edit its entry after a judge scores it. Invictus keeps the old scores with the original revision and blocks publication until every judge reviews the latest one.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile/invictus-light.svg">
  <img src="./assets/profile/invictus-dark.svg" width="600" alt="New revision → collect fresh reviews from every judge → publish">
</picture>

Java 21 · Spring Boot · H2 · React<br>
[Run locally](https://github.com/aquasimp/Invictus#set-up-the-first-admin) · [Read the revision test](https://github.com/aquasimp/Invictus/blob/main/src/test/java/college/invictus/EventWorkflowTest.java#L100-L124) · [Publication rules](https://github.com/aquasimp/Invictus/blob/main/src/main/java/college/invictus/service/PublicationService.java)

### [DepthWizard](https://github.com/aquasimp/depthwizard) · Aerial height estimation

DepthWizard turns a single aerial image into a 3D surface. On **20 Washington, DC test crops**, median absolute error fell from **8.10 m to 2.23 m** after fine-tuning. The tuned model’s RMSE was 5.88 m across 670,820 valid pixels.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile/depthwizard-light.svg">
  <img src="./assets/profile/depthwizard-dark.svg" width="600" alt="Median absolute error on the DC test set, base 8.10 m and fine-tuned 2.23 m">
</picture>

PyTorch · FastAPI · Three.js<br>
[Explore the 3D preview](https://depthwizardd.vercel.app/) · [Run the model locally](https://github.com/aquasimp/depthwizard#try-a-sample) · [Inspect the metrics](https://github.com/aquasimp/depthwizard/blob/master/artifacts/v1.1.0/metrics_v1.1.0.json)

<details>
<summary>Compare a separate Philadelphia prediction with LiDAR</summary>

![LiDAR reference alongside the v1.1.0 prediction for a Philadelphia tile, both on a 0–40 m scale](./assets/depth-comparison.webp)

</details>

### [KaushalYuva](https://github.com/aquasimp/kaushalyuva) · Training seat allocation

In a synthetic Gorakhpur scenario, moving 500 seats from retail to solar installation would leave too few retail trainees. A 5% limit on the retail shortfall caps the transfer at **97 seats**. Change the limit in the browser to see the trade-off.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile/kaushalyuva-light.svg">
  <img src="./assets/profile/kaushalyuva-dark.svg" width="600" alt="Request 500 seats → limit the retail deficit to 5% → move 97 seats">
</picture>

Next.js · FastAPI · PuLP<br>
[Try the simulation](https://kaushalyuva.vercel.app/scenarios?preset=rec01) · [Read the Python solver](https://github.com/aquasimp/kaushalyuva/blob/main/ml/seat_reallocation_solver.py)

### More projects

- [NexusAI](https://github.com/aquasimp/NexusAI) simulates failures across nine services so you can compare a diagnosis with the fault that caused it. [See the 27-episode benchmark](https://github.com/aquasimp/NexusAI#reproduce-a-benchmark).
- [Blast Radius Mapper](https://github.com/aquasimp/blast-radius-mapper) traces Python callers and tests before you change a function.
- [Hazri](https://github.com/aquasimp/hazri) checks signed Android attendance submissions and routes ambiguous cases to a teacher.
- [GoldenHour](https://github.com/aquasimp/goldenhour) turns synthetic payment evidence into draft reports using AWS Step Functions.
- [Xencia](https://github.com/aquasimp/Xencia) tracks expenses offline in Flutter and stores every amount in integer paise.
