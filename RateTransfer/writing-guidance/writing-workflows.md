# Writing workflows

This file defines task-level drafting, revision, and writing-audit workflows.
Use the task-and-scope router in `AGENTS.md` first. A SURGICAL edit does not
require the full style guide; substantive prose uses `neil-writing-style.md`
and only the specialist guidance relevant to the task.

## Interpret the request

Use the author's verb to decide whether to write, edit, or report.

- **Write, draft, add, complete:** create new text in the requested scope.
- **Improve, revise, edit, polish, correct the writing, apply Neil's style:**
  edit the requested text while preserving its mathematical meaning.
- **Check, review, audit the writing:** report expository findings without
  changing the source unless correction is also requested.

Phrases such as “Neil's writing” or “Neil's writing style” invoke the whole
relevant writing workflow. They do not mean only shortening sentences or
changing tone, but they also do not expand a local request into a
manuscript-wide rewrite.

## Match the workflow to the edit scope

- **SURGICAL:** inspect the sentence or paragraph and any definition or result
  needed to preserve its meaning. Make the smallest correct change. Do not run
  a general style pass or load examples and specialist guides automatically.
- **SUBSTANTIVE:** inspect the relevant unit and its dependencies. Use the
  general style guide and any needed specialist guide.
- **STRUCTURAL:** inspect the complete affected section and its role in the
  paper. Use the exposition and proof guides where relevant, consult selected
  examples, and run the revision checklist before completion.

If a seemingly local wording change alters a claim, assumption, quantifier,
notation role, or proof architecture, treat it as substantive rather than
surgical.

## Common preparation

Before substantive or structural drafting or editing:

1. Identify the authoritative source and requested scope.
2. Read enough surrounding text to understand the section's purpose and its
   connection to the rest of the paper.
3. Identify the intended reader, main mathematical point, and result or
   transition that the text must support.
4. Check established terminology, notation, assumptions, and theorem labels.
5. Read only the specialist guidance relevant to the task.

Do not edit a paragraph in isolation when its role depends on a theorem,
definition, preceding argument, or later claim. For a literal local correction,
stop once enough context has been read to preserve meaning and style.

## Draft new text

Start from the mathematical purpose rather than from generic prose.

1. State the object, problem, or goal.
2. Make the main mechanism or distinction visible.
3. Present the result, construction, or argument in its natural order.
4. Explain what the result means or what it enables.
5. Add entry, navigation, closure, discussion, and handoff only when the scale
   of the unit requires them.

The first draft must follow Neil's style. Do not create an ornate or generic
draft with the intention of simplifying it later.

## Improve existing writing

Revise at the level at which the problem occurs.

- Fix the section structure when the reader's route is unclear.
- Fix paragraph order when the mathematical mechanism appears too late.
- Fix a paragraph when it carries more than one main point.
- Fix a sentence when it carries several distinct mathematical steps.
- Remove notation when it increases rather than reduces the reader's burden.
- Add a short interpretation after an important display or formal result when
  its role is not immediate.

Preserve mathematical content. If clearer prose appears to require a changed
claim, assumption, quantifier, definition, or proof step, stop and report the
mathematical issue. Do not disguise a mathematical correction as copy-editing.

For LaTeX, use the shared review macros for substantive proposed wording. A
purely mechanical or surgical correction does not require markup by default
unless it affects mathematical meaning, local policy requires tracking, or the
author asks for it. Keep the pass small enough for the author to review.

## Check the writing

A writing audit considers more than grammar. Check, in this order:

1. **Purpose and route:** Is the reader told what the unit does and why it is
   here? Is the order natural?
2. **Mathematical exposition:** Are objects defined before use? Is the main
   mechanism visible? Are important equations and results interpreted?
3. **Statements and notation:** Are formal statements clean? Is notation
   economical, consistent, and introduced close to first use?
4. **Paragraphs and transitions:** Does each paragraph have one purpose? Are
   closure, discussion, and handoff distinct where needed?
5. **Sentences and tone:** Is the prose direct, modest, and free of vague or
   promotional language?
6. **Consistency:** Do the abstract, introduction, formal results, conclusion,
   and rebuttal describe the same contribution and limitations?

Report the most consequential findings first. Give a location, explain the
reader's difficulty, and propose the smallest useful remedy. Distinguish an
expository weakness from a possible mathematical problem.

## Proof exposition

Correctness comes first. For a check or audit, use
`mathematical-audit-guidance.md`; the checking is not constrained by style.
Once the argument is accepted, use `mathematical-exposition-guidance.md` and
`proof-writing-guidance.md`, adding `neil-writing-style.md` for manuscript
prose. A check-only request remains diagnostic and does not authorize a rewrite.

## Abstract and introduction alignment

For each principal contribution, verify the chain

```text
question -> claimed contribution -> formal result -> proof or evidence
```

The abstract should state only contributions supported by this chain. The
introduction may give interpretation and context, but it must not strengthen
the theorem. Make limitations and restricted regimes visible when they matter
to the main claim.

## Citations and related work

A compilation check only confirms that a citation key resolves. Use
`literature-review-guidance.md` for a substantive literature review or
citation audit. In particular, verify that:

- the cited source supports the specific claim made;
- theorem conditions, model differences, and limitations are represented
  accurately;
- priority or novelty claims are appropriately qualified;
- related work is compared through mathematical content rather than a list of
  references; and
- bibliographic metadata identifies the intended source.

When a source cannot be accessed, mark the claim as unverified. Do not infer
precise source content from a title or remembered summary.

## Final submission audit

Before submission, check the complete package rather than only the main PDF.

- Remove accepted or rejected review wrappers and internal notes from source.
- Compile the manuscript, supplement, and rebuttal where applicable.
- Resolve references, citations, duplicate labels, and material warnings.
- Recheck title, author, affiliation, abstract, keywords, anonymity, and
  journal-specific metadata.
- Verify figure legibility, captions, permissions, and referenced files.
- Confirm that the bibliography, supplement, data or code statements, and all
  required source files are included.
- Recheck that the abstract, introduction, conclusion, and response letter
  match the final formal results.

Use the generated paper's `scripts/check-paper.sh --submission` for the
automated part. Human inspection and mathematical verification remain
necessary.

## Finish the pass

For a substantive pass, run the relevant parts of `revision-checklist.md`.
For a structural pass, run the complete checklist. A surgical correction does
not require a global checklist. Compile edited LaTeX. Report:

- where the writing changed or where problems were found;
- the main expository improvement;
- whether any mathematical meaning or principal notation changed;
- how many marked edits remain; and
- any mathematical or author decision that must be settled next.
