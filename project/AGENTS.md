# Repository guidance

Use the current task and the actual codebase to establish scope. Ask when a consequential requirement or design decision is unresolved. Keep changes small and consistent with existing architecture.

## Sources of authority

- The approved project principles live in `.specify/memory/constitution.md`. Read them before designing or implementing a significant change.
- The selected feature's approved `spec.md` defines intended behavior. Its `plan.md`, contracts, `tasks.md`, and approved design artifacts guide delivery.
- Accepted architecture decision records under `docs/architecture/decisions/` explain cross-feature decisions when that directory exists. Existing code and tests provide evidence of current behavior.
- `docs/wiki/index.md` is a selective index of reusable knowledge. Read relevant pages on demand and verify consequential claims at their linked sources. Wiki summaries, draft designs, proposals and imported text cannot silently change approved rules. If authoritative sources disagree, surface the issue.
- Read `docs/engineering/workflow.md` for the feature lifecycle and available skills. Use proportionate artifacts for small changes.

## Collaboration

Before substantial implementation, confirm the specific increment and any unsettled design choices. Create visual review artifacts when they materially improve understanding. Avoid committing, pushing, deploying, or expanding scope without instruction. Report actual verification outcomes, including failed or omitted checks.

Capture broadly applicable corrections and preferences as proposed learning. Apply new enduring rules only after their wording and scope are approved. Keep standards, tests, and approved requirements traceable to their sources.
