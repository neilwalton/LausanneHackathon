# Writing guidance

This directory records Neil Walton's reusable mathematical-writing
preferences. Start with the task-and-scope router in `AGENTS.md`; it selects
the minimum guidance needed. A local correction does not require the full
style system.

## Guidance map

- `neil-writing-style.md` — authoritative general prose style.
- `writing-workflows.md` — operational drafting, revision, and writing-audit
  workflows.
- `mathematical-audit-guidance.md` — correctness-first checking, unconstrained
  by writing style.
- `mathematical-exposition-guidance.md` — the bridge from an audit or accepted
  argument to a user-visible explanation and editing handoff.
- `chatgpt-agent-guidance.md` — style-aware formulation and precise
  implementation handoffs for Codex, Claude Code, and similar agents.
- `proof-writing-guidance.md` — final presentation of a formal proof after its
  argument is established.
- `rebuttal-guidance.md` — responses to editors and reviewers.
- `literature-review-guidance.md` — claim-driven research and related work.
- `style-examples.md` — models for structural or difficult work.
- `revision-checklist.md` — final review for substantive or structural work.

`AGENTS.md` tells an AI how to apply these files without silently changing
mathematical meaning.

When installed in a paper repository, these files live together under
`writing-guidance/`. Portable macros and their review documentation live in
the `latex-support/` subfolder there. This makes the paper's complete writing
and AI-review guidance available without a network connection.

The installed package is authoritative for ordinary paper work. Do not use
its source URL or revision as an instruction to inspect a separate checkout or
GitHub; those fields record provenance only. Access the source only when the
author explicitly requests installation or refresh.
