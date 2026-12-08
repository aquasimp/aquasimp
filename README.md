<picture>
  <source media="(max-width: 640px)" srcset="./assets/profile/journey-phone.svg">
  <img width="896" src="./assets/profile/journey.svg" alt="Anurag Anand’s photo ID and journey from GEC Jamui to India Innovates, TEJAS India and applied machine learning.">
</picture>

# Anurag Anand

I’m a computer science student at **Government Engineering College, Jamui**, specialising in AI and machine learning. I build the models and the web apps people use to try them.

[Try KaushalYuva in your browser](https://kaushalyuva.vercel.app/scenarios?preset=rec01) · [See my projects](#selected-projects) · [Get in touch](#contact)

## About me

I like projects where I can check my own answer. With NEXUS AI, I can break a service on purpose and see whether the investigator finds it. With Depth Wizard, I can put a predicted rooftop next to a LiDAR reading and see exactly where I missed.

## Tech stack

<picture>
  <source media="(max-width: 640px)" srcset="./assets/profile/stack-phone.svg">
  <img width="896" src="./assets/profile/stack.svg" alt="My toolkit. Python, TypeScript, Java, JavaScript and SQL for languages. PyTorch and LightGBM for models. Next.js and FastAPI for web apps. PostgreSQL, Docker, GitHub Actions and pytest for storage and tooling.">
</picture>

<details>
<summary>Where I use these tools</summary>

- **Forecasting** — I compare LightGBM against seasonal baselines before putting its forecasts into KaushalYuva.
- **Computer vision** — I fine-tune in PyTorch, inspect predictions against LiDAR and explore the surface in Three.js.
- **Web and backend** — I use Next.js and FastAPI for the ML projects, and Java with Spring Boot for Invictus.

</details>

## Selected projects

<a href="https://kaushalyuva.vercel.app/scenarios?preset=rec01">
<picture>
  <source media="(max-width: 640px)" srcset="./assets/profile/kaushalyuva-phone.svg">
  <img width="896" src="./assets/profile/kaushalyuva.svg" alt="KaushalYuva. The Gorakhpur planner moves 97 seats under a strict rule, 140 under a moderate rule and 218 under a permissive rule.">
</picture>
</a>

**How many training seats can Gorakhpur move from retail sales to solar installation?** My planner lets you decide how much protection the retail course gets. Open the saved scenario, loosen the donor rule, and watch both courses’ numbers change.

[Open the live scenario](https://kaushalyuva.vercel.app/scenarios?preset=rec01) · [Read the allocation code](https://github.com/aquasimp/SIH26246/blob/main/ml/seat_reallocation_solver.py)

<details>
<summary>Which forecast actually won?</summary>

On 768 three-month forecasts, the seasonal baseline had a weighted absolute percentage error of 6.49%. My three-model blend brought it down to 4.17%. LightGBM alone scored 3.71%, which is why I show all three results. [Saved benchmark](https://github.com/aquasimp/SIH26246/blob/main/ml/model_artifacts/out_of_sample_metrics.json)

</details>

<a href="https://github.com/aquasimp/NexusAI">
<picture>
  <source media="(max-width: 640px)" srcset="./assets/profile/nexus-phone.svg">
  <img width="896" src="./assets/profile/nexus.svg" alt="NEXUS AI. The diagram follows a simulated Stripe outage through Payments to the API gateway. The true service ranked in the top three in 53 of 60 localisation cases.">
</picture>
</a>

**The gateway is returning errors. Where would you look first?** I built a nine-service simulator so I could plant a fault and check the diagnosis against its real location. In the dependency-outage scenario, the gateway sees errors from Payments, whose calls to the simulated Stripe API are timing out. A person reviews the proposed fix before the simulator applies it.

[Run the incident lab](https://github.com/aquasimp/NexusAI#run-the-lab) · [Inspect the fault scenarios](https://github.com/aquasimp/NexusAI/blob/main/backend/nexus/simulation/scenarios.py) · [Benchmark method](https://github.com/aquasimp/NexusAI/blob/main/docs/evaluation/benchmark-harness.md)

<a href="https://github.com/aquasimp/DepthWizard-SIH26175">
<picture>
  <source media="(max-width: 640px)" srcset="./assets/profile/depth-phone.svg">
  <img width="896" src="./assets/profile/depth.svg" alt="Depth Wizard. Wireframe of the model’s Philadelphia test tile. The v1.1.0 checkpoint had a median absolute error of 2.23 metres across 20 test crops.">
</picture>
</a>

**How tall is that rooftop?** I trained a model to estimate height from a single overhead image. The wireframe above comes from its prediction for a Philadelphia tile. Across 20 test crops, the model underestimated heights of 30 metres and up by 6.33 metres on average.

<details>
<summary>Compare the prediction with the LiDAR reading</summary>

Both maps use the same scale. Look at the L-shaped roof on the left side of each map. The model picks up the outline and smooths out the high points.

<img src="./assets/depth-comparison.webp" width="896" alt="Philadelphia tile. The bright L-shaped roof in LiDAR is darker and smoother in the model estimate. Both maps use the same 0–40 metre scale.">

</details>

[Run the 3D viewer](https://github.com/aquasimp/DepthWizard-SIH26175#try-a-sample) · [Inspect the rasters](https://github.com/aquasimp/DepthWizard-SIH26175/tree/master/artifacts/v1.1.0/rasters) · [Evaluation numbers](https://github.com/aquasimp/DepthWizard-SIH26175/blob/master/artifacts/v1.1.0/metrics_v1.1.0.json)

### More from my GitHub

| Project | A good place to start |
| --- | --- |
| [Blast Radius Mapper](https://github.com/aquasimp/blast-radius-mapper) | Pick a Python function and trace which callers a change could affect. [Try the fixture](https://github.com/aquasimp/blast-radius-mapper/tree/master/tests/fixtures/simple_project) |
| [Invictus](https://github.com/aquasimp/Invictus) | Follow a hackathon submission from its deadline to the version the judges score. [Read the workflow test](https://github.com/aquasimp/Invictus/blob/main/src/test/java/college/invictus/EventWorkflowTest.java) |
| [Qwack](https://github.com/aquasimp/quack) | A campus messaging app where I worked with end-to-end encryption and real-time delivery. |

## Hackathons and leadership

<picture>
  <source media="(max-width: 640px)" srcset="./assets/profile/campus-phone.svg">
  <img width="896" src="./assets/profile/campus.svg" alt="Presenter at India Innovates, chief coordinator of TEJAS India Hackathon, and organiser of InnovateX 2.0.">
</picture>

I helped research data sources and risk scoring for **SurakshaAI**, then presented the idea at India Innovates in New Delhi. Back at college, I helped run InnovateX 2.0 and led coordination for TEJAS India Hackathon, including the registration and judging materials.

## Contact

If you’ve tried one of these projects or worked on a similar problem, I’d like to hear what you found.

<p>
<a href="mailto:anicondilyaa@gmail.com"><img src="./assets/profile/contact-email.svg" width="100" alt="Email Anurag"></a>
<a href="https://www.linkedin.com/in/anicondilya/"><img src="./assets/profile/contact-linkedin.svg" width="100" alt="Anurag on LinkedIn"></a>
<a href="https://github.com/aquasimp?tab=repositories"><img src="./assets/profile/contact-github.svg" width="100" alt="Browse Anurag’s GitHub repositories"></a>
</p>
