---
name: delivery-review
description: Review approved Spec Kit design and task artifacts and produce a small demonstrable delivery sequence with acceptance checks.
---

# Delivery Review

Read the named feature's spec.md, plan.md, tasks.md, contracts and design/review.md. Verify that decisions were actually approved or identify outstanding questions. Inspect existing test conventions and commands. Do not change production source. Map each significant requirement to task IDs and a concrete acceptance example; include relevant negative cases and existing behavior to preserve. For non-testable requirements, identify the human review or other evidence.

Group tasks into small independently demonstrable increments that respect prerequisites. Give each an ID, exact task IDs, changed boundary, outcome the user can see, applicable commands and acceptance evidence. Explicitly exclude later work. Create or update design/delivery-plan.md and, when useful, delivery-plan.html. If a design or task inconsistency is found, propose the source artifact fix; do not silently change the contract. Remind the user to run /speckit-analyze after task changes. Review in Plannotator if requested. Ask for approval of the specific increment. Record approval in design/review.md only after the user explicitly approves that scope; identify any changed artifact requiring renewed review. Stop before implementation.

