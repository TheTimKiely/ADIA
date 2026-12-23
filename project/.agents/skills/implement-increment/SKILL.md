---
name: implement-increment
description: Execute only an explicitly authorized increment of an approved Spec Kit feature, using the recorded design and acceptance checks.
---

# Implement Increment

Run only when the user requests implementation of a particular increment. Resolve the feature directory and exact task IDs in design/delivery-plan.md and tasks.md. Read AGENTS.md, relevant constitution, the approved spec, plan, contracts, design/review.md, and selected wiki evidence. If a prior decision is missing or its material content has changed, explain the affected boundary and resolve it with the user. Do not assume approval from a wiki note or successful agent run.

Implement the authorized scope using existing architecture. Add or update tests tied to the acceptance scenarios. Use real project verification commands; when docs/engineering/verification.json has the relevant configuration, run `python tools/ssw_verify.py`. Do not weaken tests, skip failures, alter the configured verification gate, or change approved requirements just to get a pass. Additional necessary work beyond the authorized increment should be discussed and recorded before proceeding. Report progress at meaningful milestones.

Record evidence in design/verification.md (test commands, pass/fail/skipped, requirement IDs, and remaining risks) and mark only completed tasks. Distinguish demonstrable progress from fully verified functionality. Show the diff and the working result, or state why a demonstration was unavailable. Stop at the increment boundary. Do not commit, push, merge or deploy unless explicitly requested. An automated workflow may run a separate verification step and independent review.

