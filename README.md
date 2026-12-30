# ADIA: AI-Driven Implementation Assistant

**AI coding agents write code quickly. Who decides what they build, and who checks it?** ADIA is a
starter kit that adds those controls to an existing codebase. A person approves each piece of
work before an agent starts it, the project's own tests have to pass, a second agent reviews the
result, and a person decides whether to accept it.

It installs as plain files: instructions that agents read, two small Python tools, and an optional
automated workflow. It builds on [Spec Kit](https://github.github.io/spec-kit/), GitHub's open
source toolkit for writing the specification before the code.

## How one piece of work moves through it

```mermaid
flowchart TD
    A[Specification, design and plan] --> B{Person approves<br/>one increment}
    B -- approve --> C[Agent builds it]
    B -- reject --> X[Stop]
    C --> D{Project's own<br/>checks pass?}
    D -- no --> X
    D -- yes --> E[Second agent reviews<br/>the change]
    E --> F{Person accepts<br/>the result}
    F -- reject --> X
    F -- accept --> G[Lessons recorded<br/>as proposals]
```

An increment is a small piece of a feature that can be demonstrated on its own.
[`reviewed-increment.yml`](project/workflows/reviewed-increment.yml) automates these steps after
the design is agreed. The same steps can be followed by hand, which is the suggested way to start.

## Design decisions

- **People decide; agents propose.** The workflow stops for a person twice: before any code is
  written and before the result is accepted. It has no step that commits, pushes or merges.
- **Checks run outside the agent.** [`ssw_verify.py`](project/tools/ssw_verify.py) runs the
  project's real test commands and stops at the first failure, so the result does not rest on an
  agent's word that the tests passed. With no commands configured, it fails instead of passing.
- **The reviewer is not the builder.** By default, one agent (Junie) writes the code and a
  different one (Codex) reviews it. Claude can take either role.
- **Lessons need approval too.** An agent can suggest a new rule from what went wrong, but it is
  told to record it as a proposal. It becomes a standing rule only after a person approves the wording.
- **Project knowledge has to cite sources.** Agents consult a small wiki kept in the repository.
  [`ssw_wiki_lint.py`](project/tools/ssw_wiki_lint.py) finds broken local links and pages with no
  sources.

## Try it

You need Python 3.11 or later. The installer uses only the standard library. It adds missing files
and never overwrites existing ones; if one of yours differs, it lists the file for you to merge.

```bash
git clone https://github.com/TheTimKiely/ADIA.git
cd ADIA
python install.py "PATH_TO_YOUR_PROJECT" --dry-run   # preview only
python install.py "PATH_TO_YOUR_PROJECT"
```

Then, in your project, list your test commands in `docs/engineering/verification.json`
([example](project/docs/engineering/verification.example.json)) and run them:

```bash
python tools/ssw_verify.py
```

The [setup guide](START-HERE.md) covers Spec Kit and the coding agents. It is written for PyCharm
with JetBrains' Junie agent.

## What gets installed

| Path | What it is |
| --- | --- |
| [`AGENTS.md`](project/AGENTS.md) | Ground rules for agents, including which documents outrank others |
| [`.agents/skills/`](project/.agents/skills) | Eight reusable instructions, from gathering context to auditing the wiki |
| [`docs/engineering/`](project/docs/engineering/workflow.md) | The full process and the list of checks to run |
| [`docs/wiki/`](project/docs/wiki/index.md) | A starting wiki, with a page template and an inbox for proposed lessons |
| [`tools/`](project/tools) | The two Python tools described above |
| [`workflows/`](project/workflows/reviewed-increment.yml) | The optional automated workflow |

## Status and limits

- **Early version.** Six automated tests cover the installer and both tools. Run them with
  `python -m unittest discover -s tests`. The workflow's approvals and stops have been tried with
  Spec Kit 1.5.1 and stand-in agents, not yet with real ones. There is no worked example yet.
- **Instructions are not a security boundary.** The approvals and checks control the order of the
  workflow, but an agent can still ignore what it is told. Limit its permissions separately.
- **The checks are only as good as your tests.** Passing them does not prove a requirement was met.

## Related work

[Sunstone](https://github.com/TheTimKiely/Sunstone) measures whether AI spending pays off. ADIA is
not installed there, but Sunstone shows similar habits in a larger project: written instructions
for the agent, plans approved before code, and recorded decisions.
