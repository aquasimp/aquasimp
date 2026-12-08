<img src="./assets/anurag-cover.webp" width="100%" alt="Anurag Anand. Build. Break. Fix.">

I’m Anurag. I study computer science at Government Engineering College, Jamui. I like having something I can check my code against. For a service outage, that’s the fault I planted. For a satellite image, it’s what LiDAR measured at the same spot.

[Try my seat planner](https://kaushalyuva.vercel.app/scenarios?preset=rec01) · [Trace an outage](#nexus-ai) · [Inspect a height map](#depth-wizard)

## KaushalYuva

How many training seats can Gorakhpur move from retail sales to solar installation before retail starts running short? I built a planner where you can change how much protection the retail course gets. Here’s what the solver allows under three settings.

<a href="https://kaushalyuva.vercel.app/scenarios?preset=rec01"><img src="./assets/seat-rules.svg" width="100%" alt="Training seats transferable in the Gorakhpur scenario. Strict protection allows 97, moderate allows 140 and permissive allows 218. Open the live scenario."></a>

[Open the Gorakhpur scenario](https://kaushalyuva.vercel.app/scenarios?preset=rec01) · [Read the solver](https://github.com/aquasimp/SIH26246/blob/main/ml/seat_reallocation_solver.py)

<details>
<summary>How I checked the demand forecast</summary>

I fitted the blend on the first three forecast dates and tested it on the next three. Across 768 three-month forecasts, the blend’s weighted absolute percentage error was **4.17%**. The seasonal baseline scored **6.49%**, and LightGBM on its own did better than either at **3.71%**. That last comparison is why I keep the individual models in the report.

[Saved forecast results](https://github.com/aquasimp/SIH26246/blob/main/ml/model_artifacts/out_of_sample_metrics.json) · [Seat allocation tests](https://github.com/aquasimp/SIH26246/blob/main/tests/test_demo_scenario_numbers.py)

</details>

## NEXUS AI

The API gateway is returning errors. Would you start there? I built a nine-service simulator so I could break one dependency and see whether the investigator found its way back to it.

<details>
<summary>Reveal where this outage started</summary>

<img src="./assets/incident-path.svg" width="100%" alt="Simulated outage path. Stripe API timeouts cause payment failures, which surface at the API gateway.">

In this scenario, the simulated Stripe API times out. The expected response is to open a circuit breaker so payments stop repeatedly calling the failing dependency. A person approves the intervention before the simulator applies it.

[Scenario definitions](https://github.com/aquasimp/NexusAI/blob/main/backend/nexus/simulation/scenarios.py)

</details>

Across 60 localisation cases in the recorded simulation, the faulty service appeared in the investigator’s top three **53 times**. [Run the lab](https://github.com/aquasimp/NexusAI#run-the-lab) · [Benchmark method](https://github.com/aquasimp/NexusAI/blob/main/docs/evaluation/benchmark-harness.md)

## Depth Wizard

I trained a model to estimate height from one overhead image. Here’s the same Philadelphia tile twice. Look at the bright rooftops in the LiDAR reading, then find them in the prediction. Both maps use the same height scale.

<img src="./assets/depth-comparison.webp" width="100%" alt="Philadelphia test tile. Bright high rooftops in the LiDAR reference at left appear darker and smoother in the model estimate at right. Both maps use a scale of zero to forty metres.">

On the v1.1.0 checkpoint’s 20-crop test, the median absolute error was **2.23 m** across 670,820 valid pixels. For reference heights of 30 m and up, the model underestimated height by **6.33 m on average**. [Inspect the test rasters](https://github.com/aquasimp/DepthWizard-SIH26175/tree/master/artifacts/v1.1.0/rasters) · [Check the numbers](https://github.com/aquasimp/DepthWizard-SIH26175/blob/master/artifacts/v1.1.0/metrics_v1.1.0.json) · [Run the 3D viewer](https://github.com/aquasimp/DepthWizard-SIH26175#try-a-sample)

## Around campus

I helped research data sources and risk scoring for SurakshaAI and presented the idea at India Innovates 2026. I also coordinated TEJAS India Hackathon 2026 at my college. If you’ve ever had to figure out which version a team submitted before the deadline, you’ll recognise one of the tests in my Java project, Invictus. [Read the judging workflow](https://github.com/aquasimp/Invictus/blob/main/src/test/java/college/invictus/EventWorkflowTest.java)

[LinkedIn](https://www.linkedin.com/in/anicondilya/) · [Email me](mailto:anicondilyaa@gmail.com) · [More repositories](https://github.com/aquasimp?tab=repositories)
