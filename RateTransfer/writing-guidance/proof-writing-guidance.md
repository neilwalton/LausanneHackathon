# Proof-writing guidance

This guide governs the presentation of a proof after its mathematical argument
has been established. It supplements `mathematical-exposition-guidance.md`
and, when manuscript prose is being written, `neil-writing-style.md`. It does
not constrain proof discovery or correctness checking.

If checking and rewriting a proof in the same task, complete the mathematical
audit first. State any gap, changed assumption, or proposed repair separately.
Then edit the exposition only to the extent justified by the mathematical
verdict.

## Statements

- Keep theorem, proposition, and lemma statements short and clean.
- Put simple definitions and simple technical conditions before the statement
  when this makes the result easier to read. Include an assumption inside the
  statement when it is tightly bound to the result.
- Do not introduce notation in a statement that is needed only for the proof.
  Introduce proof-local notation at the point where it is first used.
- Make the formal result minimal and focused on what is proved, not how it will
  be proved.

## Enter a substantial proof

The opening should tell the reader:

- what the proof must establish;
- which earlier results already supply part of the argument;
- what issue remains; and
- which mathematical mechanisms resolve it.

A pre-proof roadmap may appear before the formal proof when it helps introduce
intermediate lemmas and their roles. Keep it shorter than the proof and avoid
duplicating the argument. A short, routine proof needs no roadmap.

## Name stages by mathematical purpose

Write proofs in a forward, nearly linear order. Separate motivation from the
rigorous argument. For a substantial proof, name stages by their purpose, such
as:

- fluid approximation;
- queue contraction;
- capacity-region membership;
- mixing error; or
- Foster--Lyapunov conclusion.

Prefer these names to generic `Step 1`, `Step 2`, or “the proof is in four
steps.” Use numbering only when a fixed list of obligations itself helps the
reader. Once a route is announced, follow the same order in the proof.

## Use checkpoints

After a long block or before changing proof mechanism, state what has now been
established and what remains when this helps orientation. For example:

> We have identified the arrival and queue equations. It remains to verify the
> service inequality.

A checkpoint should mark logical progress, not merely announce the next
paragraph. When the proof has several claims or cases, make clear that each
required obligation has been discharged.

## Close the proof

The final paragraph should identify why the pieces just proved establish the
claimed theorem. Restate the mathematical consequence, not the algebra. Avoid
an unsupported “This completes the proof” when the connection between the
last estimate and the theorem still needs to be made explicit.

## Choose technical detail carefully

A correct proof need not display every routine calculation. Compress standard
algebra or cite a standard result accurately, but do not hide:

- a nonstandard limit interchange;
- a dependence, conditioning, or filtration assumption;
- a state-space, measurability, or recurrence issue;
- a change in quantifiers or convergence mode;
- a fragile inequality or boundary case; or
- a theorem hypothesis that must be checked.

If detail would interrupt the main line, place it in a lemma or appendix and
state its role where it is used. Intuition may explain a rigorous step but may
not replace one.

## Judgment calls

- Better to omit a proof cleanly, with an accurate statement of what is
  omitted and why, than to present a hand-wavy argument as complete.
- If a proof is sketched, identify the omitted standard steps and retain exact
  definitions, hypotheses, and terminology.
- If the result appears false or an assumption appears missing, stop the
  exposition and return to the mathematical audit. Do not patch it silently or
  change the proof strategy during implementation without reporting that
  change.
