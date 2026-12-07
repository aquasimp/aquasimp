<img src="assets/profile-header.svg" width="100%" alt="Anurag Anand. Applied machine learning, developer tools and Java.">

I build tools that help people make a decision when the evidence is scattered. Three problems I’ve worked on are tracing a service incident to its source, finding which Python callers a change might affect, and deciding when a hackathon result is ready to publish.

[LinkedIn](https://www.linkedin.com/in/anicondilya/) · [Email](mailto:anicondilyaa@gmail.com) · [All repositories](https://github.com/aquasimp?tab=repositories)

## Selected engineering work

### NEXUS AI · Incident investigation

When several services slow down together, which one failed first? NEXUS simulates a nine-service system, tracks how faults propagate and tests whether a proposed intervention changes the outcome. Its evaluation covers **108 simulated episodes**. Across 60 localisation cases, the root-cause service appeared in the top three candidates **53 times**.

[Explore NEXUS AI](https://github.com/aquasimp/NexusAI) · [Read the benchmark methodology](https://github.com/aquasimp/NexusAI/blob/main/docs/evaluation/benchmark-harness.md)

| Project | An engineering decision worth a look |
| --- | --- |
| **[Blast Radius Mapper](https://github.com/aquasimp/blast-radius-mapper)** · Python | Parses Python source into a call graph, then walks it backwards from a changed function. Method resolution follows C3 inheritance order, including diamond hierarchies. |
| **[Invictus](https://github.com/aquasimp/Invictus)** · Java 21, Spring Boot | Gives each hackathon submission a revision receipt. Judges score that specific revision, and publication waits until the same panel has reviewed every current project. |
| **[ImpactBridge](https://github.com/aquasimp/ImpactBridge)** · JavaScript, Firebase | Turns free-text relief reports into categorised, geocoded requests that coordinators can prioritise and assign. |
| **[Qwack](https://github.com/aquasimp/quack)** · TypeScript, Next.js | A campus collaboration app with private messaging. The browser handles message encryption with the Web Crypto API. |

For a short code read, start with the [Invictus ranking policy](https://github.com/aquasimp/Invictus/blob/main/src/main/java/college/invictus/domain/CommonPanelRanking.java) and its [tie-breaking tests](https://github.com/aquasimp/Invictus/blob/main/src/test/java/college/invictus/domain/RankingTest.java). Together they show how I turn an event rule into behaviour its organisers can check.
