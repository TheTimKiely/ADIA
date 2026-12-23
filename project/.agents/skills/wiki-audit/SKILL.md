---
name: wiki-audit
description: Check the engineering wiki for broken links, unsupported claims, drift and conflicts with current sources.
---

# Wiki Audit

Run `python tools/ssw_wiki_lint.py` from the repository root. Read docs/wiki/index.md and relevant topics. Check links manually where automated checking is not possible. Compare verified claims against cited source files, versioned specs, ADRs and tests. Check external claims using the exact primary source when available; flag offline/unverified references. Look for stale conclusions, duplicates, unsupported generalizations, contradictions, orphan topics, pending proposals that appear to have become instructions, and obsolete decisions with no successor. A valid link is not evidence that the claim is true. Report findings by severity, source, and proposed repair.

Read-only by default. When the user asks to repair factual index/link/reference problems, fix those directly without changing policy. Propose material changes to approved standards, decisions or requirements through /capture-learning and apply only after explicit approval. Do not treat the wiki as a source of new requirements. Run the structural checker again after any repairs and state what remains unverified.

