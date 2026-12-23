---
name: apply-learning
description: Apply only explicitly approved learning proposals to the correct source of authority and update wiki links.
---

# Apply Learning

Accept proposal IDs and approved scope/wording. If the user has not approved a specific proposal, ask rather than silently promote it. Read the proposal and check for overlapping or contradictory current guidance. Apply only the authorized changes. Place an engineering invariant in the constitution (coordinate via /speckit-constitution if that is the existing maintenance process), repository conventions in approved AGENTS.md or a linked standards document, an important architectural decision in an accepted ADR, and reusable procedures in a targeted skill. Do not duplicate the same rule in several authorities. Feature-specific feedback stays in the feature artifacts. Reference-only knowledge belongs in a sourced wiki topic; update the index and mark dates accurately.

For an approved personal preference, prepare exact wording for the user's global Junie guideline or personal handbook and identify it in the response. Keep the project working tree separate; if editing the global file is requested, use the actual configured path and preserve any existing content. Do not automatically apply a project decision to all projects. Do not store personal or sensitive facts in a shared project repo.

Record the user-approved decision, date, resulting target path and unresolved issues in the proposal. Synchronize wiki references, preserve superseded rationale where useful, and run `python tools/ssw_wiki_lint.py`. Show the diff or summarize exactly what changed. Authorization to update guidance does not authorize retroactive application changes, a commit, or a push.

