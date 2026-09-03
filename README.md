<div align="center">

# Anurag Anand

<p align="center">
  <img src="assets/vanish-title.svg" alt="Anurag Anand — Roles" width="520" />
</p>

### *Build. Break. Fix.*

<p align="center">
  I build systems that combine machine learning, systems engineering, and intelligent developer tooling — from causal incident investigation to static AST analysis and secure full-stack architectures.
</p>

<p align="center">
  <a href="https://github.com/aquasimp">
    <img src="https://img.shields.io/badge/GitHub-aquasimp-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub" />
  </a>
  <img src="https://img.shields.io/badge/Focus-AI%20%26%20Systems%20Engineering-0ea5e9?style=flat-square" alt="Focus" />
  <img src="https://img.shields.io/badge/Stack-Python%20%7C%20TypeScript%20%7C%20FastAPI%20%7C%20Next.js-8b5cf6?style=flat-square" alt="Stack" />
</p>

---

</div>

## 🚀 Flagship Project: NEXUS AI

### [NEXUS AI](https://github.com/aquasimp/NexusAI)
> **Autonomous Incident Intelligence & Causal Remediation Platform**

An autonomous Site Reliability Engineering (SRE) platform prototype that couples a closed-loop causal telemetry simulation engine with a multi-stage statistical and machine learning pipeline to detect distributed microservice failures, isolate root-cause services, diagnose faults, retrieve actionable runbooks, and safely execute human-approved remediation.

```
Causal Simulation ──► Anomaly Detection ──► Topological Localization ──► RCA Classification
                                                                                │
Incident Closed ◄── Recovery Verified ◄── Human Approval ◄── Runbook Retrieval ◄┘
```

#### Measured Benchmark Results (108-Episode Evaluation)
All results are scientifically evaluated across **12 seeds × 7 fault scenarios + 24 clean baseline episodes = 108 episodes** in a closed-loop queueing simulation environment:

| Subsystem | Metric | Measured Value | Methodology / Notes |
| :--- | :--- | :--- | :--- |
| **Detection Engine** | Precision | **1.0000** | Zero false alarms across 24 clean baseline episodes |
| | Recall | **0.7143** | 95% Wilson CI: `[0.6100, 0.7999]` (60/84 incident episodes detected) |
| | F1 Score | **0.8333** | Fourier harmonic baselines ($H=3$) + AR(1) whitening + Mahalanobis/IF |
| **Fault Localization** | Top-1 Accuracy | **71.67%** | 95% CI: `[59.23%, 81.49%]` (Two-sided CUSUM + topological blame graph) |
| | Top-3 Accuracy | **88.33%** | 53 of 60 detected root-cause services in top 3 |
| **Root Cause Analysis**| Learned Model Accuracy | **95.00%** | Seed-grouped 4-fold cross-validation (`GroupKFold(n_splits=4)`) |
| | Macro F1 | **0.9500** | Balanced across all 7 fault classes (Rule baseline: 53.33%) |
| **Runbook Retrieval** | Recall@3 | **0.6000** | Pure-Python BM25 + TruncatedSVD with Reciprocal Rank Fusion |
| | MRR (Mean Reciprocal Rank) | **0.7653** | Indexed over 10 Markdown runbooks / 40 actionable chunks |
| **End-to-End System** | Joint Success Rate | **32.14%** | Strict end-to-end resolution (Detection ∧ Loc ∧ RCA ∧ RAG ∧ Recovery) |
| **Code Quality** | Test & CI Status | **25/25 Passing** | Pytest passed · TypeScript typecheck clean · GitHub Actions green |

*Note: Evaluated in a closed-loop simulated microservice environment; not claimed as multi-tenant production performance.*

---

## ⚡ Technical Highlights

What makes the systems engineering in my work technically rigorous:

* **Causal Simulation over Replay**: Built an $M/M/1$ queueing network simulating 9 services across 4 architectural tiers with diurnal Poisson traffic, worker pool saturation, and cascading retry storms — interventions causally change future states rather than replaying static CSVs.
* **Statistics Before Neural Models**: Uses classical signal processing (Fourier harmonic regression for diurnal seasonality, lag-1 AR(1) whitening of autocorrelated residuals, Ledoit-Wolf covariance shrinkage) to detect and localize anomalies in sub-millisecond compute time.
* **Leakage-Safe ML Evaluation**: RCA classification uses 35 class-agnostic, service-anonymized features evaluated strictly with `GroupKFold(4)` grouped by simulation random seed, ensuring zero fold contamination.
* **Deterministic Hybrid Retrieval**: Pure-Python BM25 exact term matching fused with TruncatedSVD latent semantic analysis via Reciprocal Rank Fusion (RRF) over structured playbooks — zero external vector DB dependencies and zero hallucination.
* **Approval-Gated Autonomous Actuation**: High-risk actions on Tier-0/1 services require an explicit operator approval barrier (`asyncio.Event`), followed by automated post-mitigation detector verification.

---

## 🛠️ Selected Engineering Projects

<table>
  <tr>
    <td width="33%" valign="top">
      <h3><a href="https://github.com/aquasimp/NexusAI">NEXUS AI</a></h3>
      <p><strong>Autonomous Incident Intelligence Platform</strong></p>
      <p>Closed-loop SRE platform coupling causal telemetry simulation with multi-stage statistical anomaly detection, topological localization, and ML root cause analysis.</p>
      <p><code>Python 3.11</code> · <code>FastAPI</code> · <code>Next.js 16</code> · <code>React 19</code> · <code>scikit-learn</code> · <code>TypeScript</code> · <code>Tailwind v4</code></p>
    </td>
    <td width="33%" valign="top">
      <h3><a href="https://github.com/aquasimp/blast-radius-mapper">Blast Radius Mapper</a></h3>
      <p><strong>Local Static Analysis Tooling</strong></p>
      <p>Function-level static analysis for Python codebases that extracts AST call graphs to compute direct callers, transitive dependents, and refactoring risk scores.</p>
      <p><code>Python 3</code> · <code>AST Static Analysis</code> · <code>Call Graph Traversal</code> · <code>CLI Tooling</code></p>
    </td>
    <td width="33%" valign="top">
      <h3><a href="https://github.com/aquasimp/quack">Qwack</a></h3>
      <p><strong>Secure Campus Communication Platform</strong></p>
      <p>Campus collaboration ecosystem featuring client-side ECDH + AES-256-GCM end-to-end encryption, real-time channels, and Gemini AI career readiness scoring.</p>
      <p><code>Next.js 16</code> · <code>TypeScript</code> · <code>MongoDB</code> · <code>Socket.io</code> · <code>Web Crypto API</code> · <code>Gemini API</code></p>
    </td>
  </tr>
  <tr>
    <td colspan="3" valign="top">
      <h3><a href="https://github.com/aquasimp/ImpactBridge">ImpactBridge</a></h3>
      <p><strong>Data-Driven Volunteer Coordination Platform · Google Solution Challenge 2026</strong></p>
      <p>Humanitarian resource allocation platform translating unstructured field incident reports into geocoded assistance requests via Gemini 2.0 Flash and Firebase Firestore.</p>
      <p><code>JavaScript (ES6+)</code> · <code>Google Gemini 2.0 Flash</code> · <code>Firebase Firestore</code> · <code>Google Maps Platform</code></p>
    </td>
  </tr>
</table>

---

## 💻 Technical Stack

<table>
  <tr>
    <td width="22%"><strong>Languages</strong></td>
    <td>
      <code>Python</code> &nbsp;
      <code>TypeScript</code> &nbsp;
      <code>JavaScript (ES6+)</code> &nbsp;
      <code>SQL</code> &nbsp;
      <code>HTML5</code> &nbsp;
      <code>CSS3</code>
    </td>
  </tr>
  <tr>
    <td><strong>Frameworks &amp; Web</strong></td>
    <td>
      <code>Next.js 16 (App Router)</code> &nbsp;
      <code>React 19</code> &nbsp;
      <code>FastAPI</code> &nbsp;
      <code>Node.js</code> &nbsp;
      <code>Express.js</code> &nbsp;
      <code>Tailwind CSS v4</code> &nbsp;
      <code>Framer Motion</code>
    </td>
  </tr>
  <tr>
    <td><strong>AI, ML &amp; Systems</strong></td>
    <td>
      <code>scikit-learn (LogisticRegression, IsolationForest, LedoitWolf, TruncatedSVD)</code> &nbsp;
      <code>NumPy</code> &nbsp;
      <code>SciPy</code> &nbsp;
      <code>Google Gemini API</code> &nbsp;
      <code>Hybrid RAG (BM25 + SVD)</code> &nbsp;
      <code>AST Static Analysis</code> &nbsp;
      <code>Signal Processing (Harmonic Regression, AR(1) Whitening)</code>
    </td>
  </tr>
  <tr>
    <td><strong>Databases &amp; State</strong></td>
    <td>
      <code>PostgreSQL</code> &nbsp;
      <code>SQLite</code> &nbsp;
      <code>MongoDB (Mongoose)</code> &nbsp;
      <code>Firebase Firestore</code>
    </td>
  </tr>
  <tr>
    <td><strong>Tools &amp; Protocols</strong></td>
    <td>
      <code>Git &amp; GitHub Actions</code> &nbsp;
      <code>Docker &amp; Compose</code> &nbsp;
      <code>Server-Sent Events (SSE)</code> &nbsp;
      <code>WebSockets</code> &nbsp;
      <code>Web Crypto API (ECDH, AES-256-GCM)</code> &nbsp;
      <code>Pytest</code>
    </td>
  </tr>
</table>

---

## 🎯 Current Focus

* Developing statistical anomaly detection and causal fault localization models for distributed systems.
* Building local-first developer tooling and static AST analysis for code refactoring and dependency tracking.
* Engineering resilient full-stack web applications with modern Next.js architectures and verified cryptographic primitives.

---

## 🌐 Connect

<p align="left">
  <a href="https://github.com/aquasimp">
    <img src="https://img.shields.io/badge/GitHub-aquasimp-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub Profile" />
  </a>
</p>
