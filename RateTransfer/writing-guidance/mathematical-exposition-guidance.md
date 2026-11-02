# Mathematical exposition guidance

This guide governs the transition from mathematical analysis to a clear
user-visible explanation or manuscript argument. It does **not** constrain
mathematical reasoning, proof discovery, proof checking, counterexample
search, or the order in which an agent investigates a problem. Correctness
comes first. Style is applied only after the mathematical status is clear
enough to support exposition.

Use `mathematical-audit-guidance.md` for a correctness audit and
`proof-writing-guidance.md` for the final form of a formal proof. Use
`neil-writing-style.md` when producing substantive manuscript prose.

## 1. Scope

Use this guide when:

- presenting the outcome of a mathematical audit;
- explaining an accepted mathematical argument;
- repairing or completing a proof after the mathematical issue has been
  identified;
- rewriting a correct proof or mathematical section for exposition; or
- preparing a substantive implementation plan for Codex, Claude, or another
  editing agent.

Do not use it as a stylistic restriction on exploratory mathematics. A proof
may need to be investigated in a nonlinear, technical, or provisional way
before it can be explained linearly.

## 2. Correctness gate

Before polishing a mathematical argument, assign the narrowest justified
status:

- **Established:** the argument has been checked under the stated assumptions.
- **Established subject to assumptions:** the argument works, but named
  assumptions or external results still need to be stated or verified.
- **Incomplete but repairable:** a specific gap remains and a plausible repair
  has been identified.
- **Uncertain:** the available source or analysis does not justify a verdict.
- **False:** the claim or a required step fails, with a counterexample or
  decisive contradiction where available.

Do not polish an **uncertain** or **false** argument into apparently finished
manuscript prose. For an incomplete argument, separate the verified part from
the proposed repair. Never make a changed assumption, quantifier, convergence
mode, conditioning statement, or proof strategy look like an expository edit.

## 3. Presenting a proof audit

A useful order for a substantive audit is:

1. the mathematical mechanism or intended route;
2. the correctness verdict and its scope;
3. gaps, unsupported dependencies, or unverified sources;
4. mathematical issues separated from exposition issues;
5. the smallest plausible repair, when one exists; and
6. presentation improvements, but only after the status is clear.

This is an ordering principle, not a rigid response template. Lead with a
critical error when that is the fact the author needs first. A check-only
request remains diagnostic: do not rewrite the proof unless the author also
asks for correction or exposition.

## 4. Move an accepted argument into exposition

Once the argument is established, identify:

- what the result must prove;
- which earlier facts carry the argument;
- the main mathematical mechanisms;
- the point at which each obligation is discharged; and
- why the final combination proves the stated result.

Then choose a reader path that preserves this logic. Exposition may reorder
motivation, introduce a lemma, or move routine algebra to an appendix, but it
must not change the accepted argument silently. If the source conflicts with
the accepted argument, stop and report the discrepancy.

## 5. Choose the level of detail

Use the least detail that remains rigorous for the purpose.

### A. Intuition

Explain the objects, obstruction, and mechanism in plain language. Make clear
that this is intuition rather than a proof.

### B. Proof skeleton

State the hypotheses, decisive intermediate claims, dependencies, and the
logical route to the conclusion. This is suitable for planning, orientation,
or a result whose routine calculations are recorded elsewhere.

### C. Full technical proof

Give every nontrivial justification needed for the result. Routine algebra may
be compressed, but do not hide a fragile inequality, dependence assumption,
state-space issue, quantifier change, conditioning step, recurrence condition,
or nonstandard interchange of limits, expectations, sums, integrals,
derivatives, or optimization.

An intuitive explanation does not replace a proof. A proof skeleton is not a
full proof unless all omitted steps are genuinely standard and accurately
identified.

## 6. Long-proof architecture

For a substantial proof, give the reader an entry, useful navigation, logical
checkpoints, and closure.

The entry should identify:

- the exact proof obligation;
- what earlier results already provide;
- the remaining obstacle; and
- the mechanisms that resolve it.

Name stages by mathematical purpose, such as *fluid approximation*, *queue
contraction*, *capacity-region membership*, *mixing error*, or
*Foster--Lyapunov conclusion*. Do not default to “We prove this in four
steps,” `Step 1`, or numbered stages that conceal their mathematical role.
Numbering is useful only when the proof genuinely depends on a fixed list that
the reader must track.

Use checkpoints when the proof changes mechanism or completes a substantial
obligation. For example:

> The arrival and queue equations have now been identified. It remains to
> establish the service inequality.

The checkpoint closes one part and tells the reader exactly what remains.
The final paragraph should state why the established parts imply the theorem,
not merely announce that the algebra is finished.

## 7. Roadmaps before a formal proof

A substantial explanatory passage may appear before `\begin{proof}` when it
helps introduce intermediate lemmas, state their roles, or separate the main
idea from technical machinery. The formal proof can then focus on the logical
argument.

Do not add a roadmap to a short proof. Do not duplicate the proof paragraph by
paragraph. A roadmap should expose the mathematical route, not give a table of
contents.

## 8. Section entry, closure, and handoff

Use these functions when a section or long subsection needs navigation:

- **Entry:** connect the unit to what came before and identify its objective.
- **Closure:** say what has now been established.
- **Handoff:** explain why the next substantial question is natural.

Keep the three roles distinct. Do not impose this structure on short sections
or routine passages.

## 9. Operational meaning before formulas

When a formula represents a physical, algorithmic, or stochastic event,
explain the event before or alongside the display. A useful sequence is:

1. state what event or resource constraint is being represented;
2. translate it into a state condition;
3. invoke the coupling, recursion, or structural property; and
4. derive the indicator, count, or inequality.

This lets the reader understand what the bound counts instead of having to
reverse-engineer its meaning from notation.

## 10. Important equations

After a central display, state what it proves or how it will be used. Do not
explain every routine display. The added sentence should identify the
mathematical consequence rather than repeat the symbols in words.

## 11. Handoff to an editing agent

For a **SUBSTANTIVE** or **STRUCTURAL** mathematical edit, use this compact
pattern:

```text
Mathematical purpose:
<What the change must establish or clarify.>

Accepted argument:
<The checked logical content that must be preserved.>

Reader path:
<How the reader should understand the argument.>

Editing scope:
<Exact files, sections, statements, or proof blocks to change.>

Must preserve:
<Claims, assumptions, quantifiers, notation, dependencies, and non-goals.>
```

Summarize the accepted argument precisely; do not restate the whole proof when
a short statement of its logic suffices. Do not ask the editing agent to
independently re-prove settled mathematics unless verification is part of the
task.

For source-level implementation details—file paths, labels, source anchors,
accepted wording, validation, and stop conditions—use
`chatgpt-agent-guidance.md`. This guide supplies the mathematical handoff;
the ChatGPT guide supplies the implementation map without duplicating this
five-part pattern. For substantive implementation tasks, also include the
ChatGPT guide's GitHub completion protocol so the implementation can be
reviewed against a fixed commit.

For a **SURGICAL** edit, use:

```text
Editing mode: SURGICAL.
Make only the requested local correction.
Preserve mathematical meaning and surrounding wording.
Do not perform a general style pass.
```

## 12. Safety rule

An implementation agent must stop and report a discrepancy if the accepted
argument conflicts with the manuscript or appears false. It must not
improvise a new proof strategy or silently:

- strengthen or weaken an assumption;
- change a quantifier or convergence mode;
- confuse a conditional mean with a realized random quantity;
- infer independence that has not been established;
- omit a nontrivial step for brevity; or
- use intuition in place of a required proof.

A correct technical proof may be shortened only by citing a standard result
accurately, moving details to a lemma or appendix, summarizing routine algebra,
or explaining the mechanism at a higher level while retaining the rigorous
argument elsewhere.
