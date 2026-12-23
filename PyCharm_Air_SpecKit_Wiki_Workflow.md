# AI-assisted feature delivery

Use a local Junie session within PyCharm Air as the interactive workspace. Spec Kit generates the delivery artifacts. This project's custom reusable skills supplement the installed Spec Kit commands. Plannotator is an optional browser-based annotation tool; it is invoked explicitly. A Git-versioned wiki persists cross-feature knowledge. You choose how much process a change warrants. Small changes can use a short specification and plan without a full prototype.

## 1. Initialize the foundation once

Install the starter and Spec Kit (see the archive's START-HERE.md). Ensure Junie discovers root AGENTS.md and the shared .agents/skills/ directory. Run /skills and /commands in a local Junie Air session. If an existing .junie/AGENTS.md takes precedence, merge the relevant root guidance into the effective instructions or explicitly direct the agent to read the root file. Avoid conflicting duplicates. Read constitution-prompt.md, then use /speckit-constitution to establish or update project principles. Review its resulting diff. Configure verification.json using actual project commands; verification.example.json is illustrative and may not fit your repository. Use the project's venv or interpreter. Run the verified commands yourself once.

## 2. Design a feature interactively

Use the following chat commands individually. Arguments after custom skill names are ordinary requests for the agent. Installed Spec Kit commands are hyphenated in Junie. The custom skills do not automatically dispatch Spec Kit commands.

| Stage | Invoke in Air | What you review |
|---|---|---|
| Retrieve knowledge | /load-context describe the feature | Applicable rules, prior decisions and relevant wiki sources |
| Define behavior | /speckit-specify describe the goal and acceptance criteria | spec.md |
| Resolve ambiguity | /speckit-clarify | Questions, revised requirements, proposed scope |
| Explore UX if relevant | /design-review interaction phase for the selected feature | design/prototype.html and alternatives, important states |
| Plan architecture | /speckit-plan use approved prototype, constraints and reviewed decisions | plan.md, data model and contracts when applicable |
| Review architecture | /design-review architecture phase for the selected feature | visual architecture, runtime flows and alternatives |
| Review requirements | /speckit-checklist | User-reviewed quality checklist |
| Sequence tasks | /speckit-tasks explicitly include acceptance tests | tasks.md with IDs and dependencies |
| Check consistency | /speckit-analyze | Resolve material inconsistencies at their source |
| Plan delivery | /delivery-review for the selected feature | design/delivery-plan.md and optional visual summary |

Review and iterate on the artifacts before moving on. A new feature directory is created by Spec Kit. The active feature selection is recorded in .specify/feature.json, not inferred from Git branch. Name the actual directory in handoffs. If a subsequent agent invokes Spec Kit commands, make sure its active feature is correct (set SPECIFY_FEATURE_DIRECTORY or use the documented selection mechanism).

During reviews, identify approved design choices explicitly. Review artifacts under design/ are supplemental files created by the starter skills, not built-in Spec Kit artifacts. Keep the accepted behaviors synchronized in spec.md and the technical decisions in plan.md and relevant contracts. Mark reviewer-owned custom Spec Kit checklist items as complete only after their requirements-quality criteria have been met. Checklist completion is not application test coverage.

### Visual review in Plannotator

Ask Junie to create a self-contained local HTML prototype and save it under the active feature's design/ directory. Then ask it to use the installed Plannotator CLI. For example, replace the feature path with your actual path:

```text
plannotator annotate specs/001-cost-allocation/design/prototype.html --render-html
plannotator annotate specs/001-cost-allocation/plan.md
```

The first command renders the HTML artifact for annotation; the second opens a Markdown artifact. Use one command at a time. After submitting feedback, ask Junie to apply the approved changes. If its terminal invocation cannot wait or the output does not return to the agent, run the command from the PyCharm terminal and copy the feedback into your Air chat. Air can also display Mermaid and interactive pages directly. No native Junie-to-Plannotator plan hook is assumed. Use local review; do not publish private designs merely for preview.

Use /design-review as needed to revise both interaction and technical artifacts. If you want more polished output, install or reference selected Effective HTML skills later. They are optional; the supplied design-review skill can generate plain standalone HTML without them.

## 3. Deliver one increment

Review the task IDs and authorize one increment identified in design/delivery-plan.md. For manual delivery:

1. Invoke `/implement-increment specs/<actual-feature>/ I1` with your actual directory and increment ID. This implements scoped Spec Kit tasks using their approved design. Alternatively use `/speckit-implement` with the exact approved task IDs or phase in your prompt; do not run it without stating the scope when you want incremental delivery.
2. Run `python tools/ssw_verify.py` in the PyCharm terminal using the intended project interpreter. It runs only the configured commands. A failed command exits nonzero and prevents a successful verification outcome.
3. Open a new local review session (for example Codex) with the same files and explicit task boundaries. Invoke the review-increment skill if the agent exposes it, or instruct the agent to read .agents/skills/review-increment/SKILL.md. Review is read-only by instruction; actual access restrictions depend on agent permissions.
4. Fix blocking findings within authorized scope and rerun checks. Review a working demonstration and the diff. Accept the increment or identify the changes needed.
5. Invoke `/capture-learning specs/<actual-feature>/ I1` to identify durable guidance, even if a review found only a lesson.
6. Approve individual proposals and invoke `/apply-learning` with their IDs and approved wording/scope. If nothing should be promoted, leave them pending or mark rejected.

Repeat incremental delivery. For feature completion, run /speckit-converge against the correct feature. If the convergence check finds gaps, review the appended tasks before authorizing them. Confirm executable acceptance criteria and independent review before merging manually.

## 4. Knowledge management during any stage

When a conversation yields an enduring preference, you can say: "Capture that as proposed project-level guidance." Or invoke /capture-learning with your exact feedback. It writes a pending proposal rather than silently changing authority. Review whether it applies to the feature, project, all your projects, or only as reference material. Invoke /apply-learning after you approve specific items. That skill identifies the place to record the approved decision and links it from the wiki as appropriate. If the proposed change affects the constitution, consider /speckit-constitution to maintain it using Spec Kit's process.

Invoke /wiki-audit periodically and after consequential changes. It runs the structural link checker and performs a source-based audit. Do not consider a wiki fact confirmed just because the checker passed.

Use compact instructions in AGENTS.md. Keep the constitution and approved specs/ADRs as authorities for their own scopes. Keep wiki pages linked to source evidence; don't inject the entire wiki into every model's context. Existing code is evidence of what exists, while approved specs document what should exist.

## 5. Optional local automation after interactive design

Once a manual iteration has worked, you may run workflows/reviewed-increment.yml from the project root. It uses Spec Kit's workflow CLI to dispatch configured agents, run your known checks independently, pause for human acceptance, and capture learning proposals. It does not automate the initial requirements discussion or visual design review. Its two actual workflow gates authorize the increment and its acceptance; within an agent task the instructions remain prompt-level controls.

Before running:

- Set verification.json to real commands and run python tools/ssw_verify.py --check-config. Review the exact configured commands and test their behavior.
- Install and authenticate the chosen local CLI agents. Initialize their integrations (see START-HERE.md).
- Review the workflow and scripts. Use a local feature branch/worktree with a known baseline and no unrelated edits. Confirm the selected feature directory and approved increment ID.
- Ensure the terminal's python points to your project's interpreter and is on PATH.
- Use the latest installed Spec Kit version that supports workflow run of a local YAML file, prompt and shell steps, per-step integrations and gates.

Example (replace path and ID with actual values, one line):

```text
specify workflow run workflows/reviewed-increment.yml --input feature="specs/001-cost-allocation" --input increment="I1" --input builder=junie --input reviewer=codex
```

The defaults are Junie for implementation and Codex for review. Both are configurable inputs. To use particular models, edit the builder and reviewer prompt steps' `model:` fields using actual model identifiers supported by your installed CLIs (leave omitted for agent defaults). Use different agents/models for review when possible. The runner calls headless CLI processes; it does not control interactive Air tabs or inherit their chat histories.

The first gate asks for approval of the exact scope. A configured command returning nonzero stops execution before review. Resolve issues and deliberately start a fresh run or resume a failed step as appropriate. If editing code after review or test failures, rerun verification and independent review on the new version. Use `specify workflow status` to inspect state and `specify workflow resume <run_id>` when a paused gate awaits your decision. Do not automatically supply an approval verdict. Approve the second gate only after inspecting results and resolving all blockers; exiting a review step successfully does not mean its findings are clean. Rejection aborts the run. The last two steps only propose knowledge changes and check wiki structure. Use /apply-learning separately for approved standards.

This illustrative YAML is deliberately one increment per run, fail-fast, with no automatic repair loops, commits, pushes, or merges. Agents can propose fixes during interactive remediation. The workflow engine's requirements and prompt instructions are not permission sandboxes. Configure agent permissions appropriately, do not use unreviewed third-party workflows, and do not hand it production credentials.

## Sources verified for this starter (December 2026)

- [Spec Kit installation](https://github.github.io/spec-kit/installation.html)
- [Spec Kit with Junie](https://github.github.io/spec-kit/integrations/junie.html)
- [Spec Kit quickstart](https://github.github.io/spec-kit/quickstart.html)
- [Spec Kit existing projects](https://github.github.io/spec-kit/how-to/existing-projects.html)
- [Spec Kit agentic development commands](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- [Spec Kit workflow step types](https://github.github.io/spec-kit/workflow-steps/types.html)
- [Spec Kit workflow CLI](https://github.github.io/spec-kit/workflows/cli.html)
- [Spec Kit active feature selection](https://github.github.io/spec-kit/env-vars.html)
- [Junie in Air](https://junie.jetbrains.com/docs/junie-in-air.html)
- [Junie agent skills](https://junie.jetbrains.com/docs/agent-skills.html)
- [Junie guidelines](https://junie.jetbrains.com/docs/guidelines-and-memory.html)
- [Air interactive responses](https://www.jetbrains.com/help/air/air-in-ides-interact-with-the-agent.html)
- [Plannotator](https://github.com/backnotprop/plannotator)
- [Effective HTML](https://github.com/plannotator/effective-html)
- [LLM wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
