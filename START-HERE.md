# PyCharm Air, Spec Kit and engineering wiki

A starter for careful AI-assisted development of an existing project, including Sunstone. Install it alongside your current code and choose one bounded feature to learn the process.

## Start in PyCharm

Prerequisites: Python 3.11+, a supported PyCharm Air version, Junie CLI installed and authenticated, and uv (or another supported Specify installer). Plannotator and other agent CLIs are optional initially.

1. Extract this ZIP into its own folder outside your application repository. Make a reviewable Git baseline or back up local work and use a feature branch. From the extracted folder, run `python install.py "PATH_TO_YOUR_PROJECT" --dry-run` and then `python install.py "PATH_TO_YOUR_PROJECT"`. Use the actual path. The installer adds only missing files, preserves existing files, and reports conflicts. An exit code of 2 means review needed. Review any existing AGENTS.md conflict and merge only useful guidance. If you prefer, manually copy the contents of project/ into your repository, including .agents/, without overwriting existing files.
2. In your project's PyCharm terminal, initialize Spec Kit if it isn't already installed and initialized. If uv and Specify are available, use the existing installation as appropriate. For a new Spec Kit adoption in an existing repository:

   ```text
   uv tool install specify-cli
   specify version
   specify init --here --force --integration junie --script py
   ```

   The force flag permits initialization in a nonempty project and can replace conflicting managed infrastructure files. Review the diff. For a repository already initialized with Spec Kit using another agent, use `specify integration install junie` instead. If Junie is already installed as an integration, no reinitialization is needed. Current documentation: https://github.github.io/spec-kit/how-to/existing-projects.html and https://github.github.io/spec-kit/integrations/junie.html.

3. In Air, start a **local Junie session** in the project root. Use `/commands` to confirm that /speckit-specify is present, and `/skills` to confirm load-context, design-review, delivery-review, implement-increment, review-increment, capture-learning, apply-learning and wiki-audit. They are shared Agent Skills installed under .agents/skills/; Junie supports this location for trusted projects. If discovery fails, confirm your version and project trust, start a fresh session, or place the same skill folders in .junie/skills/ (avoid conflicting duplicates). If you have a .junie/AGENTS.md that overrides the root AGENTS.md, reconcile the instructions.
4. Read docs/engineering/constitution-prompt.md. Start with /speckit-constitution, discuss and approve the rules. Set the real commands in docs/engineering/verification.json (the example shows pytest, Ruff and mypy, adjust paths and tools for your project). The verification configuration is intentionally empty because your actual test setup has not been inspected. `python tools/ssw_verify.py --check-config` validates it without executing commands; `python tools/ssw_verify.py` runs them. The wiki already has a source-linked process page, and all other knowledge should develop from actual work.
5. Begin one feature in Air. For example, use the following prompts individually, reviewing each answer.

   ```text
   /load-context I want to add a cost allocation preview. Show me relevant existing domain knowledge and architecture.
   /speckit-specify Allow a user to preview how a shared AI expense will be allocated to two business initiatives and see total reconciliation before confirming.
   /speckit-clarify
   /design-review interaction phase for the current feature
   /speckit-plan Use the approved prototype and preserve existing project boundaries.
   /design-review architecture phase for the current feature
   /speckit-checklist
   /speckit-tasks Include tests for reconciliation and failure cases.
   /speckit-analyze
   /delivery-review for the current feature
   ```

   Inspect the spec, prototype, technical diagrams, proposed changes and task dependencies. Refine until you're satisfied. Authorize a single increment when ready (see workflow.md). These are chat instructions, not a block to paste into the shell or run unattended.

6. Add Plannotator when useful. Use its official installation directions at https://github.com/backnotprop/plannotator (including the Windows installer). Verify `plannotator --help` in the local PyCharm terminal. Ask Junie to use the CLI to annotate the actual generated artifact. Neither a Claude Design account nor an additional IDE is required for the starter. You can skip Plannotator and view artifacts with Air or your browser while learning.

## Your reusable commands

| Air command | What it does |
|---|---|
| /load-context | Find relevant approved rules, prior decisions and wiki evidence |
| /design-review | Create and iterate on clickable mockups or architecture diagrams |
| /delivery-review | Map requirements to tests and independently demonstrable tasks |
| /implement-increment | Deliver one explicitly authorized increment |
| /review-increment | Review code independently against design and verification evidence |
| /capture-learning | Record reusable corrections and preferences as pending proposals |
| /apply-learning | Apply only the approved proposals and update wiki links |
| /wiki-audit | Check links and inspect knowledge drift and contradictions |

They are starter-defined skills, not built-in Spec Kit commands. Use `/speckit-converge` after completing the feature. Full workflow: project/docs/engineering/workflow.md (also copied into your project by the installer).

## Personal knowledge across projects

The archive's personal/AGENTS.md is an optional proposed set of preferences for you to review. Merge approved lines into your global Junie guidelines (~/.junie/AGENTS.md, or %USERPROFILE%\.junie\AGENTS.md on Windows) if desired. Keep the global guidance concise. Each project has its own wiki. If cross-project knowledge grows, maintain a separate version-controlled personal engineering handbook; link it from your global guideline so it can be consulted locally. Don't assume a cloud agent can access your home directory. Other agents may need their own reference to that shared handbook and root AGENTS.md. No personal settings are changed by this installer.

## Automate only after the interactive steps work

Optional multi-agent delivery workflow: project/workflows/reviewed-increment.yml. Install additional Spec Kit integrations only for agents you intend to dispatch, e.g. `specify integration install codex` or `specify integration install claude` after installing and authenticating their CLI. The local workflow performs one authorized increment, runs your configured verification, asks another agent for an independent review, pauses for acceptance, and captures learning proposals. It works with CLI agents operating on the same repository; it is not an Air chat automation.

Read workflow.md for the exact example run, prerequisites, model selection and failure handling. Keep manual design and approval in Air until you're comfortable with the process.

## Verification and limitations

The archive is a starter overlay and is not installed into Sunstone. The example feature names and financial preferences are proposals, not findings about your actual codebase. The Python utilities have local tests. The Skill files use the documented shared Agent Skills format and the optional YAML follows the documented Spec Kit workflow schema. The actual installed version, agent runtime, browser annotation round trip and model permissions must be validated in your environment. Prompt-level gates are not hard security boundaries. The optional workflow gates and configured command exit codes control its transition order, while the quality of the tests and reviewer still matters. The repo's real application test suite must be configured before relying on it.

No changes to your remote repositories are made by the starter. Review and commit your local setup when you are satisfied.
