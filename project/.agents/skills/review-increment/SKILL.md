---
name: review-increment
description: Perform independent read-only review of an implemented increment against approved specification, architecture, criteria and actual verification evidence.
---

# Review Increment

Read AGENTS.md, selected feature's spec.md, plan.md, tasks.md, approved design/review.md, delivery-plan.md, and verification.md where present. Inspect the current diff against the intended baseline (including relevant untracked files). Verify important claims against the source and relevant wiki/ADR references. Review requirement coverage, architecture boundaries, bugs, regressions, failure states, test adequacy, financial accuracy where applicable, security and simplicity. Do not modify source, tests, approved artifacts, tasks or standards. Provide findings with severity, affected requirement, actual file and line reference, impact, and recommendation. Explicitly distinguish observed failures from unverified risks. State whether blocking findings remain and identify checks not independently verified. A successful process exit is not a proof of review approval. The user decides whether to authorize fixes or accept the increment.

