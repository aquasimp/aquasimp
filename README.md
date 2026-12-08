<picture>
  <source media="(max-width: 767px) and (prefers-reduced-motion: reduce)" srcset="./assets/profile/journey-phone.svg#still">
  <source media="(max-width: 767px)" srcset="./assets/profile/journey-phone.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/journey.svg#still">
  <img src="./assets/profile/journey.svg" width="896" alt="Anurag Anand’s engineering pass and timeline: started B.Tech CSE (AI & ML) at GEC Jamui in 2025, presented SurakshaAI R&D at India Innovates in New Delhi, served as Chief Hackathon Coordinator for TEJAS India Hackathon, and now builds applied ML and full-stack systems.">
</picture>

# Anurag Anand

Computer science (**AI & ML**) undergraduate at **Government Engineering College, Jamui** — building **applied ML pipelines** and the **full-stack web interfaces** people use to inspect and test them.

[Try KaushalYuva Live ↗](https://kaushalyuva.vercel.app/scenarios?preset=rec01) · [Try AICTE Scrutiny ↗](https://aicte-scrutiny.vercel.app) · [Selected projects](#selected-projects) · [Hackathons](#hackathons-and-leadership) · [Contact](#contact)

## About me

I build systems where every prediction can be checked against ground truth. In **KaushalYuva**, a linear-programming solver lets policymakers adjust donor-protection rules and watch district seat allocations change in real time. In **NEXUS AI**, I plant faults across a nine-service queueing simulator to verify whether the investigator pinpoints the true root cause. In **DepthWizard**, I put predicted rooftop elevations next to airborne LiDAR rasters to measure exactly where single-view vision holds—and where skyscrapers still under-predict.

## Tech stack

<picture>
  <source media="(max-width: 767px) and (prefers-reduced-motion: reduce)" srcset="./assets/profile/stack-phone.svg#still">
  <source media="(max-width: 767px)" srcset="./assets/profile/stack-phone.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/stack.svg#still">
  <img src="./assets/profile/stack.svg" width="896" alt="Four animated circuit branches connect Anurag Anand’s portrait to Languages, ML & Data, Web & Backend, and Geo, Data & Ops.">
</picture>

<details>
<summary>Full technical stack and where I use it</summary>

| Area | Tools & frameworks | Applied in |
| --- | --- | --- |
| **Languages** | Python, TypeScript, JavaScript (ES6+), Java, SQL | [SIH26246](https://github.com/aquasimp/SIH26246), [NexusAI](https://github.com/aquasimp/NexusAI), [Invictus](https://github.com/aquasimp/Invictus) |
| **AI & ML** | PyTorch (ViT fine-tuning), LightGBM, scikit-learn, statsmodels, TreeSHAP, PuLP | Walk-forward forecasting, LP seat optimization, anomaly & depth models |
| **Web & Backend** | Next.js (14–16), React 19, FastAPI, Node.js, Spring Boot, Tailwind CSS, Three.js, SSE | Live Vercel dashboards, REST/SSE streams, 3D terrain flythroughs |
| **Data & Geospatial** | PostgreSQL, SQLite, MongoDB, Pandas, NumPy, SciPy, rasterio | PLFS/EPFO/NCVT tables, GeoTIFF calibration, spatial choropleths |
| **Cloud, DevOps & QA** | Docker, GitHub Actions (CI), Vercel, AWS (Step Functions, Textract, Bedrock), pytest, Playwright, Vitest | Automated CI pipelines, E2E verification, [GoldenHour](https://github.com/aquasimp/IIT-Bombay-Hackathon) |

</details>

## Selected projects

<table>
<tr><td>
<a href="https://kaushalyuva.vercel.app/scenarios?preset=rec01">
<picture>
  <source media="(max-width: 767px) and (prefers-reduced-motion: reduce)" srcset="./assets/profile/kaushalyuva-phone.svg#still">
  <source media="(max-width: 767px)" srcset="./assets/profile/kaushalyuva-phone.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/kaushalyuva.svg#still">
  <img src="./assets/profile/kaushalyuva.svg" width="100%" alt="KaushalYuva: 3.41% 12-month forecast WAPE (50.8% reduction over seasonal naive) and Gorakhpur seat reallocation moving 97, 140, or 218 seats across donor rules.">
</picture>
</a>
<p><strong>How many training seats can Gorakhpur safely shift from retail sales to solar installation?</strong> Built for Smart India Hackathon 2026 (PS 26246 · MSDE) on <strong>8,704 district-trade observations</strong> across 5 states and 16 priority districts (PLFS, EPFO, NCVT/ITI). A <strong>PuLP linear-programming solver</strong> balances shortfall closure against donor non-depletion, paired with <strong>TreeSHAP</strong> explanations and a Next.js 16 + FastAPI dashboard localized in <strong>7 Indic languages</strong>.</p>
<details>
<summary>Walk-forward forecast benchmark (768 out-of-sample series per horizon)</summary>
<ul>
<li><strong>12-month horizon:</strong> Tri-model blend (LightGBM + Theta + ETS) achieves <strong>3.41% WAPE</strong> vs <strong>6.93%</strong> seasonal naive (<strong>50.8% relative error reduction</strong>).</li>
<li><strong>3-month &amp; 6-month horizons:</strong> Blend scores <strong>4.17% WAPE</strong> at 3M (vs 6.49% naive; LightGBM standalone <strong>3.71%</strong>) and <strong>4.18% WAPE</strong> at 6M (vs 6.05% naive; LightGBM standalone <strong>3.58%</strong>). <a href="https://github.com/aquasimp/SIH26246/blob/main/ml/model_artifacts/out_of_sample_metrics.json">Saved metrics artifact</a></li>
</ul>
</details>
<p><a href="https://kaushalyuva.vercel.app/scenarios?preset=rec01">Open live scenario ↗</a> · <a href="https://kaushalyuva.vercel.app/">Explore platform ↗</a> · <a href="https://github.com/aquasimp/SIH26246/blob/main/ml/seat_reallocation_solver.py">Allocation solver</a> · <a href="https://github.com/aquasimp/SIH26246">Repository</a></p>
</td></tr>
</table>

<table>
<tr><td>
<a href="https://github.com/aquasimp/NexusAI">
<picture>
  <source media="(max-width: 767px) and (prefers-reduced-motion: reduce)" srcset="./assets/profile/nexus-phone.svg#still">
  <source media="(max-width: 767px)" srcset="./assets/profile/nexus-phone.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/nexus.svg#still">
  <img src="./assets/profile/nexus.svg" width="100%" alt="NEXUS AI: 95.0% root-cause classification accuracy and 88.3% top-3 service localization across 108 simulated episodes with 0 false positives.">
</picture>
</a>
<p><strong>The API gateway is returning 5xx errors—where did the failure actually begin?</strong> NEXUS AI pairs a closed-loop <strong>nine-service queueing simulator</strong> with a 15-stage investigation pipeline: <strong>Fourier AR(1) whitening</strong>, <strong>Isolation Forest</strong>, <strong>Ledoit-Wolf Mahalanobis</strong> scoring, <strong>CUSUM</strong> changepoint localization, a <strong>35-feature Logistic Regression</strong> classifier, hybrid <strong>BM25 + SVD</strong> runbook retrieval, and a human-approval gate.</p>
<p>Benchmarked across <strong>108 simulated episodes</strong> (24 clean + 7 fault scenarios × 12 seeds): <strong>1.00 precision</strong> (0 false alarms), <strong>71.4% recall</strong>, <strong>72.0 ms</strong> mean detection delay, <strong>88.3% top-3 localization</strong> (53/60 cases), and <strong>95.0% RCA accuracy</strong> under seed-grouped 4-fold cross-validation—with documented detector blind spots on slow memory leaks and isolated univariate spikes.</p>
<p><a href="https://github.com/aquasimp/NexusAI#run-the-lab">Run the incident lab</a> · <a href="https://github.com/aquasimp/NexusAI/blob/main/backend/nexus/simulation/scenarios.py">Fault scenarios</a> · <a href="https://github.com/aquasimp/NexusAI/blob/main/docs/evaluation/benchmark-harness.md">Benchmark harness</a> · <a href="https://github.com/aquasimp/NexusAI">Repository</a></p>
</td></tr>
</table>

<table>
<tr><td>
<a href="https://github.com/aquasimp/DepthWizard-SIH26175">
<picture>
  <source media="(max-width: 767px) and (prefers-reduced-motion: reduce)" srcset="./assets/profile/depth-phone.svg#still">
  <source media="(max-width: 767px)" srcset="./assets/profile/depth-phone.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/depth.svg#still">
  <img src="./assets/profile/depth.svg" width="100%" alt="DepthWizard: 2.23 m median absolute height error and 0.88 Pearson r across 670,820 valid pixels on a 20-crop evaluation, rendered with a Philadelphia elevation wireframe.">
</picture>
</a>
<p><strong>How tall is that rooftop from a single overhead RGB image?</strong> Built for Smart India Hackathon 2026 (PS 26175 · ISRO / Space Applications Centre). I fine-tuned <strong>Depth Anything V3 Small (ViT-S)</strong> with a DPT decoder in PyTorch using composite SILog + L1 + gradient loss, paired with multi-path <strong>SRTM / GCP</strong> scale calibration, a FastAPI backend, and an interactive <strong>Three.js 3D terrain flythrough</strong>.</p>
<p>In the committed <strong>20-crop evaluation</strong> (<code>v1_1_0_best</code>, 670,820 valid LiDAR pixels), the checkpoint achieved <strong>2.23 m median absolute error</strong>, <strong>5.88 m RMSE</strong>, and <strong>0.88 Pearson correlation</strong>—while transparently underestimating extreme structures ≥30 m by <strong>6.33 m</strong> on average due to single-view facade foreshortening.</p>
<details>
<summary>Compare the v1.1.0 model prediction with airborne LiDAR</summary>
<p>Both maps share the same 0–40 m+ vertical scale on the Philadelphia test tile. The model recovers the L-shaped building footprint cleanly while smoothing out peak roof edges.</p>
<p><img src="./assets/depth-comparison.webp" width="100%" alt="Side-by-side comparison of LiDAR reference and DepthWizard v1.1.0 height estimate on a Philadelphia test tile using a 0 to 40 m+ elevation scale."></p>
</details>
<p><a href="https://github.com/aquasimp/DepthWizard-SIH26175#try-a-sample">Run the 3D viewer</a> · <a href="https://github.com/aquasimp/DepthWizard-SIH26175/tree/master/artifacts/v1.1.0/rasters">Inspect test rasters</a> · <a href="https://github.com/aquasimp/DepthWizard-SIH26175/blob/master/artifacts/v1.1.0/metrics_v1.1.0.json">Evaluation metrics JSON</a> · <a href="https://github.com/aquasimp/DepthWizard-SIH26175">Repository</a></p>
</td></tr>
</table>

### Full-stack, cloud, security & developer tooling

| Project | What I built |
| --- | --- |
| **[AICTE Scrutiny](https://github.com/aquasimp/SIH26261)** · [Live ↗](https://aicte-scrutiny.vercel.app) | Regulatory document inspection workstation (`Next.js 15`, `TypeScript`, SIH 2026 · PS 26261) featuring Error Level Analysis canvas shaders, bilingual `EN/हिन्दी` UI, and a SHA-256 Merkle audit ledger. |
| **[GoldenHour](https://github.com/aquasimp/IIT-Bombay-Hackathon)** | Built for **IIT Bombay Techfest × AWS Campus to Cloud**: bilingual post-debit cyber-fraud recovery pipeline using `AWS Step Functions`, `Textract`, `Bedrock`, `Transcribe` (`hi-IN`), and S3 Object Lock. |
| **[PashuPoshan](https://github.com/aquasimp/PashuPoshan)** | Offline-first dairy feed & silage quality PWA + Android app (`FastAPI`, `Next.js 14`, `Capacitor`) combining NIR chemometrics (`PLSR`, `SVR`, `Random Forest`) and computer vision with **64 automated tests**. |
| **[Blast Radius Mapper](https://github.com/aquasimp/blast-radius-mapper)** | Python AST + C3 MRO refactoring-risk CLI (`NetworkX`, `Tree-sitter`) with **51 ms–488 ms** latency benchmarks, **39 pytest tests**, and green CI. [Try fixture](https://github.com/aquasimp/blast-radius-mapper/tree/master/tests/fixtures/simple_project) |
| **[Invictus](https://github.com/aquasimp/Invictus)** | College hackathon backend (`Java 21`, `Spring Boot`, `H2`) tracking submission revision locks, judge scorecard parity, tie-breaking rules, and verifiable PDF certificates. [Workflow test](https://github.com/aquasimp/Invictus/blob/main/src/test/java/college/invictus/EventWorkflowTest.java) |
| **[Qwack](https://github.com/aquasimp/quack)** · [Live ↗](https://quack-rose.vercel.app) | Campus messaging platform (`Next.js 16`, `Web Crypto`, `MongoDB`) with client-side `ECDH + AES-256-GCM` encryption, **68 passing tests**, and green CI. |

<details>
<summary>More deployments & coursework repositories</summary>

- **[AICTE Treasury Portal](https://github.com/aquasimp/SIH26265)** ([Live ↗](https://aicte-treasury-portal.vercel.app)) — Fixed-deposit & statutory security deposit lifecycle terminal with deterministic 8-rule discrepancy detection and SHA-256 audit chaining (`Next.js 14`, `Vitest`).
- **[ImpactBridge](https://github.com/aquasimp/ImpactBridge)** — Humanitarian relief coordination SPA built for Google Solution Challenge 2026 (`Firebase`, `Gemini`, `Playwright` CI).
- **[ExpenseTrackerClone](https://github.com/aquasimp/ExpenseTrackerClone)** & **[JavaProject](https://github.com/aquasimp/JavaProject)** — Flutter/Dart financial UI exploration and core Java engineering coursework.

</details>

## Hackathons and leadership

<picture>
  <source media="(max-width: 767px) and (prefers-reduced-motion: reduce)" srcset="./assets/profile/campus-phone.svg#still">
  <source media="(max-width: 767px)" srcset="./assets/profile/campus-phone.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/campus.svg#still">
  <img src="./assets/profile/campus.svg" width="896" alt="Presenter for SurakshaAI at India Innovates in Bharat Mandapam New Delhi, Chief Coordinator for TEJAS India Hackathon at GEC Jamui, Smart India Hackathon 2026 builder, and IIT Bombay Techfest AWS Campus to Cloud participant.">
</picture>

I contributed to research, data sourcing, and risk scoring for **SurakshaAI**, and presented the project at **India Innovates 2026** at Bharat Mandapam, New Delhi. At **Government Engineering College, Jamui**, I served as **Chief Hackathon Coordinator** for **TEJAS India Hackathon 2026**, leading evaluation materials, brochure design, and registration coordination. I have also built working prototypes for **Smart India Hackathon 2026** and **IIT Bombay Techfest × AWS Campus to Cloud**.

## Contact

I’d love to connect on **full-stack**, **backend**, or **applied AI/ML** internships and engineering projects—especially work involving forecasting, computer vision, developer tooling, or real-world public data.

<p>
  <a href="mailto:anicondilyaa@gmail.com"><img src="./assets/profile/contact-email.svg" width="116" height="44" alt="Email Anurag at anicondilyaa@gmail.com"></a>
  <a href="https://www.linkedin.com/in/anicondilya/"><img src="./assets/profile/contact-linkedin.svg" width="116" height="44" alt="Connect with Anurag on LinkedIn"></a>
  <a href="https://github.com/aquasimp?tab=repositories"><img src="./assets/profile/contact-github.svg" width="116" height="44" alt="Browse Anurag’s GitHub repositories"></a>
  <a href="https://kaushalyuva.vercel.app/"><img src="./assets/profile/contact-live.svg" width="116" height="44" alt="Try KaushalYuva live application"></a>
</p>
