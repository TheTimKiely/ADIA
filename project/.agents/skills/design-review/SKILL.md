---
name: design-review
description: Generate and iteratively review GUI prototypes or architecture artifacts for a selected feature without implementing production software.
---

# Design Review

Use the feature directory the user names; if omitted, resolve .specify/feature.json or ask when ambiguous. Read its spec.md, applicable context and approved decisions. Use the user's argument to select interaction review or architecture review; ask only if the choice is unclear.

For interaction review, identify the most consequential design choice. Generate one clear self-contained HTML prototype in the feature's design/ directory; create a second alternative only if it exposes a meaningful tradeoff. Use synthetic data, credible navigation, working controls, expected results and important validation/recovery states. Reuse the product's existing visual patterns where known. No network calls, secrets, or production dependencies. Label simulated behavior and verify in a browser if available. If a browser is unavailable say what was not verified.

For architecture review, use plan.md and relevant code, contracts and data models. Show changed versus reused components, module responsibilities and dependencies, critical request/transaction sequences, persistence and failure behavior, and any significant data or interface changes. Use Mermaid in versioned Markdown and optionally a self-contained architecture.html with an interactive or visual explanation. Explain substantive alternatives and their ramifications. Prefer concise visuals rather than lengthy narrative.

Show the actual artifact paths and the choices needing approval. If Plannotator is installed and the user wants annotation, call `plannotator annotate <actual-file> --render-html` for HTML or `plannotator annotate <actual-file>` for Markdown in the local project environment. Quote the file path correctly. Allow for human review; if the shell cannot wait, have the user open the file and paste feedback. Use Air's interactive responses as an additional preview when available. Never upload or publish the design merely to view it.

Iterate on feedback. When the user approves a specific decision, record it in feature design/review.md, with the artifact and revision reviewed (include actual Git SHA if committed, otherwise identify the uncommitted diff). Synchronize approved behavioral decisions into spec.md, and architecture decisions into plan.md/contracts as appropriate, with the user's authorization. Do not mark unreviewed custom checklists complete. Capture broader guidance separately as candidates. Stop before implementing production code, tests, dependencies, or database changes.

