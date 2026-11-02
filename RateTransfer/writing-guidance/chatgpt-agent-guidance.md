# ChatGPT Agent Guidance

This guide governs the handoff from ChatGPT's mathematical work to an agent
that will edit the paper source. It coordinates the existing guidance; it is
not another general style guide.

## The three roles

Use the following order:

1. **Mathematical analysis:** discover, check, or audit the mathematics freely.
   Correctness comes before style, and mathematical checking is not constrained
   by Neil's prose preferences.
2. **Manuscript formulation:** once the mathematical content is sufficiently
   settled, formulate proposed prose, equations, signposting, and proof
   exposition in Neil Walton's established style. Read
   `neil-writing-style.md` and only the relevant specialist guidance.
3. **Implementation handoff:** translate settled decisions into precise source
   instructions for Codex, Claude Code, or another implementation agent. Pass
   on what has already been established rather than asking that agent to
   rediscover it.

## Manuscript-facing suggestions

Proposed manuscript text should already use plain, direct, modest prose; make
the mathematical mechanism visible; avoid unnecessary repetition and generic
signposting; preserve established terminology and notation; avoid overselling;
and preserve the accepted mathematical argument.

For substantive mathematical prose, load only the relevant combination of
`neil-writing-style.md`, `mathematical-exposition-guidance.md`,
`proof-writing-guidance.md`, `literature-review-guidance.md`, and
`rebuttal-guidance.md`. Do not hand an implementation agent “rewrite this in
Neil's style” when ChatGPT can formulate the intended text first.

## Implementation freedom

Choose one mode for each source change:

- **EXACT WORDING:** the text is settled. Provide the actual insertion or
  replacement; implement it without paraphrasing.
- **CONSTRAINED EXPOSITION:** the mathematics and reader path are settled but
  wording is not. Provide the purpose, accepted argument, required points,
  reader path, and Neil-style requirements; allow limited wording freedom.
- **STRUCTURAL / MECHANICAL IMPLEMENTATION:** the change is a notation,
  label, movement, macro, or consistency operation. Specify source operations
  and constraints without prescribing prose unnecessarily.

Retain the five-part mathematical handoff:

```text
Mathematical purpose:
Accepted argument:
Reader path:
Editing scope:
Must preserve:
```

## Implementation map

For each distinct source change, add an implementation map when useful:

```text
File:
Region/label:
Source anchor:
Approximate lines:       [optional hint only]
Action:                  INSERT BEFORE | INSERT AFTER | REPLACE | DELETE |
                         MOVE | RENAME | MECHANICAL CONSISTENCY PASS
Required change:
Exact wording:           [when settled]
Review markup:
GitHub completion required:
Commit message:
Push required:
Final reference to report:
```

Identify locations by exact file path, then a label, theorem, lemma,
subsection, macro, or distinctive nearby text. Line numbers are hints only.

## Pass on settled context

For substantial work, include the information already known:

```text
Repository:
Branch:
Base/latest commit:
Authoritative manuscript:
Target files:
Relevant labels/anchors:
Accepted mathematical result:
Old/new notation:
Exact intended wording:
Review-markup requirements:
Compile target:
```

Do not require every field for a tiny edit. Do not ask the implementation
agent to re-prove settled mathematics unless verification is explicitly part
of the task.

## GitHub completion protocol

For substantive or structural implementation tasks, use this default loop:

1. ChatGPT prepares a source-specific implementation handoff.
2. The implementation agent edits the source.
3. The implementation agent validates the result.
4. The implementation agent commits and pushes the changes.
5. The implementation agent reports the GitHub commit reference.
6. ChatGPT reviews that exact GitHub state.

This is not automatic for tiny SURGICAL edits. In a substantive handoff,
include:

```text
GitHub completion required: yes
```

Defaults:

- **SURGICAL:** commit optional.
- **SUBSTANTIVE:** commit and push expected.
- **STRUCTURAL:** commit and push expected.

Exceptions are author-requested local-only work, repositories that do not use
GitHub, and explicitly exploratory implementation.

The implementation report should contain:

```text
Commit message:
Commit SHA:
GitHub reference:
Files changed:
Validation performed:
Remaining issues:
```

The commit SHA is the authoritative review checkpoint. After completion,
ChatGPT should use the repository, branch, and commit SHA to review that exact
commit. Do not assume local state, the latest branch tip, or uncommitted
changes are the implementation being reviewed.

## Scope and safeguards

State a short non-goal list when it prevents scope creep:

```text
Do not touch:
- theorem strength;
- assumptions;
- unrelated notation;
- proof strategy;
- unrelated prose or sections;
- existing author edits.
```

Substantive manuscript changes follow the existing `\added`, `\replaced`,
`\deleted`, and `\commentedit` policy. This guide does not create a separate
review-markup policy.

## Validation and stop conditions

Request narrow, concrete checks: compile the authoritative main file, verify
named labels, search for superseded notation, confirm review macros, compare
review and clean modes where appropriate, and report exactly which files
changed.

The implementation agent must stop and report if a source anchor is missing,
the repository has materially changed, the manuscript conflicts with the
accepted argument, or implementation would require changing an assumption,
theorem strength, quantifier, convergence mode, or proof strategy. It must
also stop if the requested wording cannot be inserted without changing
mathematical meaning. It must not invent a silent mathematical repair.

## Short examples

### SURGICAL prose correction

```text
Mode: EXACT WORDING
File: paper/sections/model.tex
Source anchor: “the queue is stable under all loads”
Action: REPLACE
Exact wording: “the queue is stable under the stated load condition”
Do not touch: theorem assumptions, surrounding paragraph, notation
Validation: search for the old phrase; compile the authoritative main file.
```

### SUBSTANTIVE proof repair

```text
Mathematical purpose: justify the finite-time bound in Theorem 2.
Accepted argument: the drift estimate plus the stopping-time bound implies the
claimed expectation inequality; the theorem assumptions are unchanged.
Reader path: state the drift mechanism, identify the stopping-time lemma, then
close by combining the two inequalities.
Implementation map:
  File: paper/sections/stability.tex
  Region/label: proof of Theorem~\ref{thm:finite-bound}
  Source anchor: “It follows immediately from the drift condition”
  Action: REPLACE
  Required change: insert the missing stopping-time justification.
  Exact wording: [provided above in the accepted manuscript formulation]
Must preserve: assumptions, quantifiers, convergence mode, theorem strength.
Do not touch: the model definition or unrelated lemmas.
Validation: compile `paper/main.tex`; verify the theorem and lemma references;
check that substantive wording uses review macros.
```

### Manuscript-wide notation pass

```text
Mode: STRUCTURAL / MECHANICAL IMPLEMENTATION
Old notation: B; new notation: \mathcal B
Implementation map: search the authoritative manuscript, bibliography notes,
and rebuttal for the exact symbol; REPLACE only occurrences with the old role.
Do not touch: uses of B with a different defined role.
Validation: search for superseded notation; compile the main file and rebuttal;
report every changed file.
```
