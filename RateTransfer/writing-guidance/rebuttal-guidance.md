# Rebuttal-writing guidance

This file supplements `neil-writing-style.md` for rebuttal tasks. A rebuttal
should retain the same clarity and precision, but it may be more personal and
conversational than the paper. Write as if engaging in a friendly, respectful,
and intelligent discussion with the reviewer. If a response turns on a
mathematical objection, audit the argument first and use the mathematical
exposition or proof guide only after its status is clear.

For a new response letter, start from
`latex/templates/response_to_reviewers_template.tex` and follow its companion
README. Use the same stable comment ID in the response and the manuscript's
`reviewedit` marker.

## Overall approach

- Account for every editor and referee comment.
- Preserve the commenter's wording exactly. Do not correct, shorten, or
  paraphrase quoted comments.
- Give every comment a stable ID, such as `E.1`, `AE.2`, or `R2.8`, and do
  not later reuse or renumber that ID.
- Answer the underlying concern, not only the literal wording of the comment.
- Be calm, direct, and friendly. Do not make every response highly formal.
- Do not begin each response by strongly agreeing with or thanking the
  reviewer. Agreement and thanks should be genuine and proportionate.
- Do not say that an issue has been resolved until the corresponding
  manuscript change has been made and checked.
- Keep the response letter and the revised manuscript consistent.

## Voice and opening sentences

The opening sentence should begin the conversation rather than perform
politeness. It may acknowledge the point, identify the issue, give the direct
answer, or explain how the authors understand the concern.

Useful openings include:

- `This is a useful point. The issue is ...`
- `We see the concern here.`
- `There are two points to separate here.`
- `The earlier version did not explain this clearly.`
- `Our view is slightly different.`
- `This distinction is important for the proof.`
- `Yes. This condition is needed in the present proof.`
- `No manuscript change is needed here, for the following reason.`

Use a warmer acknowledgement when the reviewer has identified an important
error, suggested a genuinely useful improvement, or invested substantial
effort in a difficult point. Even then, keep it natural and specific.

Avoid routine openings such as:

- `We thank the reviewer for this insightful comment.`
- `We completely agree with the reviewer.`
- `The reviewer is absolutely correct.`
- `We sincerely appreciate this valuable suggestion.`

These phrases are not forbidden, but repeated or exaggerated politeness makes
the exchange sound impersonal. A short direct answer often feels more
respectful because it engages with the substance immediately.

Some natural informality is welcome. Contractions and conversational
transitions may be used when they read well, but the response must remain
precise. Do not become defensive, flippant, or overly familiar.

## Structure of a response

A response to a substantive comment should normally do four things:

1. Give a direct answer to the question or concern.
2. Explain the authors' mathematical or expository position.
3. State what changed in the manuscript.
4. Identify where the change appears.

Use this structure according to the needs of the comment. A short correction
does not need four artificial paragraphs. A technical objection may require a
longer explanation before the change can be described precisely.

Keep the explanation of the response separate from the factual record of the
manuscript change. A reader should be able to scan the change statements and
reconstruct the substantive revision.

## Agreeing with a comment

- State the agreement briefly when saying so adds something. It is often
  enough to acknowledge the underlying issue directly.
- Explain the correction or revision.
- Do not spend a paragraph defending the earlier version when the correction
  is straightforward.

For example:

> The earlier version did not state the upper growth condition clearly. We
> have now included it in Assumption 2 and explained its role in the
> timescale-separation argument. The condition simplifies the tightness proof;
> it is not part of the basic model mechanism.

## Partly agreeing with a comment

Separate the point that is accepted from the point that requires
clarification. Do not hide the disagreement inside a vague response.

For example:

> We see why the notation suggested irreducibility. The proof does not,
> however, require that condition; it uses the weaker unichain assumption. We
> have revised the notation and now explain this distinction explicitly.

## Disagreeing with a comment

- Acknowledge the concern without suggesting that the reviewer failed to read
  the paper.
- State the mathematical reason for the authors' position clearly.
- Distinguish a genuine mathematical disagreement from a presentation problem.
- If a reasonable reader could reach the reviewer's interpretation, clarify
  the manuscript even when the underlying claim is unchanged.
- State explicitly whether the response changed the result, an assumption, a
  proof, or only its exposition.

## Technical comments

For a technical comment:

- identify the affected definition, assumption, statement, or proof;
- answer the mathematical point before describing editorial changes;
- state whether any assumption or conclusion changed;
- distinguish essential assumptions from assumptions imposed to simplify the
  proof;
- do not describe a proof as complete unless the complete argument appears in
  the revised manuscript; and
- report remaining uncertainty rather than concealing it.

## Expository comments

For an expository comment:

- identify the reader's underlying difficulty;
- describe the structural remedy, such as reordering the model description,
  simplifying notation, or moving technical detail to an appendix;
- give representative locations rather than an exhaustive list of small
  wording changes; and
- avoid claiming that the paper was comprehensively rewritten when only local
  edits were made.

## Manuscript changes and locations

Every substantive comment should have either:

- a statement of what changed and where; or
- an explicit statement that no manuscript change was made, with the reason.

Add page, section, theorem, or equation numbers only after the revised
manuscript's numbering is stable. Prefer durable labels and descriptive
references while revisions are still moving material.

Use locations that allow the editor or referee to find the revision quickly.
Do not use a broad statement such as "throughout the manuscript" when a more
precise location is available.

## Overall response

Write the overall response after the individual comments have been resolved.
Summarize the main revisions by subject, such as:

- the model and assumptions;
- the main results and algorithms;
- proof completeness;
- notation and exposition; and
- computational or reproducibility material.

Do not merely repeat the comments in reviewer order. The overall response
should give the editor a short, accurate account of how the paper changed.

## Final check

Before treating a rebuttal as complete, verify that:

- every comment has a stable ID and a response;
- every quoted comment matches the original report;
- every claimed manuscript change is present;
- every substantive comment has a change or no-change statement;
- locations refer to the current revision;
- responses do not overstate what was proved or changed;
- the marked and clean manuscripts compile; and
- the rebuttal itself compiles without errors.
