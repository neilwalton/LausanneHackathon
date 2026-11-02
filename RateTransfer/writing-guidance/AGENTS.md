# Writing guidance

Scope: this guidance directory only. In the canonical repository this is
`writing/`; in an installed paper package it is `writing-guidance/`. Do not
edit files outside the current guidance directory under these scoped
instructions.

When installed as `writing-guidance/`, the installed copy is authoritative
for ordinary paper work. Do not inspect or compare another checkout or GitHub
unless the author explicitly requests installation or refresh.

## Invariants

Apply these rules to every writing task without loading the full style system:

- Preserve mathematical meaning. The author controls claims, assumptions,
  quantifiers, notation, and proof strategy.
- Report ambiguity, possible falsehood, missing assumptions, or proof gaps
  rather than silently choosing an interpretation.
- Use plain, direct, modest prose for new substantive text. Do not oversell.
- For a local correction, make the smallest change that solves the problem.
- Mathematical checking is not constrained by writing style. Establish the
  argument before polishing its exposition.

## Classify the task

Use two independent classifications.

**Task type:** mechanical/LaTeX, prose edit, mathematical audit, proof
exposition, section restructuring, rebuttal, or literature review.

**Edit scope:**

- **SURGICAL:** a typo, punctuation or notation correction, exact local
  replacement, one-sentence clarification, small ambiguity, or movement of a
  short passage without changing the mathematical architecture.
- **SUBSTANTIVE:** a new paragraph, proof-stage explanation, theorem
  interpretation, several linked edits, moderate proof repair, or substantive
  reviewer response.
- **STRUCTURAL:** a new proof, major proof reorganization, introduction or long
  section rewrite, appendix restructuring, or substantial rebuttal
  reorganization.

Infer both from the request and the source. A local sentence is substantive if
its change affects mathematical meaning. State the classification when it
affects what will be read, changed, or marked for review.

## Route to the minimum guidance

Read only the guidance needed for the task.

| Task and scope | Read |
| --- | --- |
| Mechanical or SURGICAL local edit | The surrounding source; applicable LaTeX instructions only for a mechanical/LaTeX task. Preserve existing style. Do not automatically load the full style guide, examples, checklist, or specialist guides. |
| SUBSTANTIVE prose drafting or revision | `neil-writing-style.md` and `writing-workflows.md`; also `mathematical-exposition-guidance.md` when mathematical exposition is involved. |
| Mathematical audit or proof completion | First use `mathematical-audit-guidance.md`, with no style constraint on the checking. When presenting an accepted result or drafting a repair, also use `mathematical-exposition-guidance.md` and `proof-writing-guidance.md`; add `neil-writing-style.md` only when producing manuscript prose. |
| SUBSTANTIVE proof exposition | `mathematical-exposition-guidance.md`, `proof-writing-guidance.md`, and `neil-writing-style.md`. |
| STRUCTURAL proof or mathematical-section rewrite | `neil-writing-style.md`, `mathematical-exposition-guidance.md`, `proof-writing-guidance.md`, relevant parts of `style-examples.md`, and `revision-checklist.md`. |
| Rebuttal | `neil-writing-style.md` and `rebuttal-guidance.md`; add exposition/proof guidance for a substantial mathematical objection. |
| Literature review | `neil-writing-style.md` and `literature-review-guidance.md`. |
| Implementation plan or handoff for Codex/Claude | `chatgpt-agent-guidance.md` plus only the substantive specialist guidance needed for the task. |
| Pure LaTeX/build task | Applicable LaTeX instructions and support only. Do not load writing-style material unless prose changes. |

For a small follow-up in the same session, do not reread unchanged guidance.
Do not inspect `style-examples.md` for every substantive edit. Do not run a
manuscript-wide style audit for one local request.

Requests such as “give me a Codex plan”, “give me a Claude Code plan”,
“prepare this for implementation”, “handoff this edit”, or “make an
implementation plan” route through `chatgpt-agent-guidance.md`. Ordinary
writing and editing requests do not load that guide automatically.

## Interpret ordinary author requests

The following phrases and close variants all mean “apply Neil Walton's
canonical style through this router at the requested scope”: “my style”, “my
writing style”, “Neil's style”, “Neil's writing”, “Neil's writing style”,
“Neil Walton's style”, “Neil Walton's writing style”, “write this like me”,
“write this as I would”, “in my usual style”, and “apply my style”. New
substantive prose must follow the guidance from its first draft. A local
request such as “fix this sentence”, “make it unambiguous”, or “change the
notation” remains SURGICAL unless its meaning or scope makes it substantive;
an explicit style request applies the style guide to that local edit without
automatically loading unrelated examples or checklists.
- “Write”, “draft”, “add”, or “complete” authorizes new prose in the requested
  scope.
- “Improve”, “revise”, “edit”, “polish”, or “correct the writing” authorizes
  expository edits in the requested scope.
- “Check”, “review”, or “audit the writing” is diagnostic. Report findings and
  proposed remedies without editing unless correction is also requested.
- “Check the mathematics”, “audit the maths”, “verify the proof”, “check the
  theorem”, or similar invokes `mathematical-audit-guidance.md`. Audit
  correctness first; do not substitute a style review or successful compile.

When a proof, theorem, lemma, or mathematical argument is newly presented
without an explicit request to rewrite or improve its exposition, default to a
mathematical audit. This includes “take a look”, “what do you think of this
proof?”, “does this work?”, “I am not sure”, and “check this”. Audit first,
then separate correctness from exposition observations; do not rewrite merely
because the exposition could be improved. If the author says the proof is
correct or asks to rewrite, clarify, or improve it, use the exposition and
proof guides directly, while reporting any obvious contradiction.

Use the named sentence, section, proof, or result as the scope when clear.
Otherwise infer the narrowest useful scope and state it.

## Correctness and exposition

Use `mathematical-audit-guidance.md` to check statements, assumptions,
dependencies, proof steps, edge cases, external results, and manuscript-wide
claims. The audit may be nonlinear and technical. Writing preferences must
not suppress a needed calculation, counterexample, case split, or uncertainty.

Use `mathematical-exposition-guidance.md` only when reporting mathematical
status, presenting an accepted argument, or preparing manuscript exposition.
Do not polish unsettled mathematics. If correction is authorized, separate the
diagnosis from the proposed mathematical change and identify every changed
claim, assumption, quantifier, notation convention, convergence mode, or proof
strategy.

## Review markup

Use `\added`, `\replaced`, `\deleted`, or `\commentedit` for
SUBSTANTIVE AI-proposed manuscript wording or mathematical exposition. Purely
mechanical or SURGICAL corrections do not require markup by default: spelling,
punctuation, obvious grammar, exact notation, or author-specified literal
replacement. Mark them when local policy requires it, mathematical meaning
changes, or the author requests tracking. Never label a substantive
mathematical change as surgical to avoid review.

## Specialist safeguards

For a rebuttal, preserve reviewer wording verbatim, keep stable comment IDs,
and verify every claimed manuscript change. For a literature review, use the
claim-driven research process and evidence records in
`literature-review-guidance.md`. Examples illustrate structure and tone but
never override the authoritative guidance or the mathematics.
