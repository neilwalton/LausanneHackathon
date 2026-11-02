# Mathematical audit guidance

Use this workflow when the author asks to “check the mathematics”, “audit the
maths”, “verify the proof”, “check the theorem”, or uses similar language.
The purpose is to test mathematical correctness and internal consistency. A
successful LaTeX build and polished prose are not evidence that an argument is
correct.

The audit itself is not constrained by Neil's writing style. Use whatever
mathematical order, notation, case analysis, calculation, counterexample
search, or computational check is needed to determine correctness. Do not omit
a nontrivial step to make the analysis shorter or more elegant. Apply
`mathematical-exposition-guidance.md` only when presenting the audit, an
accepted repair, or a manuscript proof.

The author controls the claims, assumptions, notation, and proof strategy.
Report a problem before changing any of them.

## Interpret the request

- **Check or audit:** inspect and report. Do not edit the manuscript unless the
  author also asks for corrections.
- **Check and correct, fix, or repair:** audit first. Then propose the smallest
  correction that addresses each confirmed issue. Mark substantive LaTeX
  changes for review.
- **Check a named proof, theorem, or section:** use that item and the results it
  depends on as the primary scope.
- **Audit the paper or all mathematics:** inspect every principal formal result
  and its dependency chain, then check consistency with the abstract,
  introduction, examples, conclusion, and any rebuttal.

State the scope actually checked. If time or source availability prevents a
complete audit, describe the unexamined part precisely.

At the end of the check, classify the argument as **established**,
**established subject to named assumptions or unverified results**,
**incomplete but repairable**, **uncertain**, or **false**. Do not turn an
uncertain or false argument into polished manuscript prose.

## Establish the claim and its dependencies

For each result being audited:

1. Restate its mathematical content in plain language without strengthening
   it.
2. Identify all explicit and implicit assumptions.
3. Record the definitions, earlier lemmas, cited results, and model properties
   used by the proof.
4. Identify later claims that rely on it.
5. Separate what is proved from interpretation, heuristic explanation, and
   empirical evidence.

Use the paper's result ledger or `MATH_AUDIT.md` when present. `MATH_AUDIT.md`
is optional: use it when it already exists or the author has chosen to maintain
durable audit state for a complex or long-running manuscript. Do not create it
automatically for an ordinary targeted proof check. Verify any ledger against
the source rather than assuming it is current.

## Check the formal statement

Check that:

- every object has a defined type, domain, and role;
- quantifiers and their order are clear;
- probability-one, almost-everywhere, uniform, asymptotic, and conditional
  claims specify their scope;
- assumptions are sufficient and are available at the point of use;
- boundary, degenerate, empty, zero, and infinite cases are covered or
  excluded;
- existence, uniqueness, attainability, measurability, integrability,
  compactness, continuity, and regularity are stated when the conclusion needs
  them;
- notation in the conclusion has the same meaning as in the definitions; and
- the statement says exactly what the subsequent proof establishes.

Check whether a stronger-looking informal claim appears in the abstract,
introduction, discussion, captions, or conclusion.

## Check the proof

Read the proof as a sequence of obligations. For every step, ask:

- What is being inferred, and from which earlier facts?
- Does the cited definition, lemma, theorem, or calculation imply it under the
  present hypotheses?
- Are all cases covered?
- Is any conclusion used before it is proved?
- Does a limiting, optimization, expectation, derivative, or interchange
  operation require an unstated justification?
- Are constants and bounds uniform in the variables for which uniformity is
  claimed?
- Is an equality being used where only an inequality or approximation is
  known?
- Does the proof establish the claimed direction, rate, mode of convergence,
  or probability statement?

Recompute short algebraic, probabilistic, and analytic steps when practical.
For long calculations, check the governing identities, dimensions, signs,
indices, boundary terms, and a representative set of intermediate steps.

Pay particular attention to:

- hidden division by zero or use of an inverse without invertibility;
- maxima or minima that need not be attained;
- circular definitions or circular lemma dependencies;
- induction bases and transitions;
- conditioning and filtration information;
- independence, stationarity, irreducibility, or Markov assumptions used
  without being available;
- exchanges of limits, sums, integrals, derivatives, expectations, or
  optimization;
- strict versus weak inequalities and open versus closed sets;
- finite-time versus asymptotic conclusions;
- pointwise versus uniform statements; and
- deterministic arguments applied to random objects without the required
  almost-sure event or measurability statement.

## Check external results

For each external theorem or standard fact that carries a substantive step:

1. Identify the exact result being used.
2. Check its hypotheses against the manuscript's definitions and assumptions.
3. Check that the conclusion is used in the form actually provided.
4. Verify the citation or source when it is available.

If the source cannot be checked, label the dependency as unverified. Do not
present remembered theorem wording as confirmed.

## Check manuscript-wide consistency

Search beyond the proof for consequences of the audited mathematics.

- Do definitions and assumptions remain consistent across sections?
- Does every principal symbol retain one role?
- Do examples and figures satisfy the stated model assumptions?
- Do algorithms match the policy or recursion analyzed in the proof?
- Do the abstract, introduction, related-work comparison, conclusion, and
  rebuttal state no more than the formal results support?
- If a result changed, which later results, claims, numerical experiments, and
  reviewer responses must be rechecked?

Compilation can confirm syntax, references, and some notation consistency. It
cannot confirm any of the mathematical points above.

## Use computational checks carefully

Small symbolic, numerical, or exhaustive checks can expose sign errors,
missing cases, or false conjectures. Use them when they materially test a
step. Record what was tested and its range.

A finite computation does not prove a general claim unless the mathematics
reduces the claim to that finite computation. Distinguish a counterexample,
which can disprove a universal statement, from examples that merely support
it.

## Report findings

For a substantive proof audit, normally explain the intended mathematical
mechanism, give the correctness verdict, identify gaps or unverified
dependencies, separate mathematical issues from exposition issues, and only
then discuss a repair or presentation. This is a useful ordering, not a rigid
response template; lead with a critical error when that is most useful. See
`mathematical-exposition-guidance.md` for the transition from the audit to a
reader-facing argument.

Lead with the findings, ordered by consequence:

- **Critical:** the stated result appears false, the proof is circular, or a
  central conclusion is unsupported.
- **Major:** a substantive proof gap, missing assumption, invalid theorem use,
  or overclaim affects the result.
- **Moderate:** an ambiguity, omitted case, local inconsistency, or incomplete
  justification needs resolution but may not change the main claim.
- **Minor:** a mathematical notation or exposition issue could mislead the
  reader but does not appear to affect correctness.

For each finding give:

1. the precise source location;
2. the claim or proof step at issue;
3. why the current argument does not establish it;
4. the assumptions or dependent results affected;
5. the smallest plausible resolution, clearly labelled as a proposal; and
6. confidence and any source that remains unverified.

Separate confirmed errors, likely gaps, and questions requiring the author's
mathematical judgment. If no error is found, say what was checked and state
the limits of the audit; do not claim that the paper is proved correct in an
absolute sense.

## Correct only when asked

When correction is authorized:

1. preserve the original issue in the audit report;
2. distinguish a proof completion from a changed theorem or added assumption;
3. identify every downstream statement that must be updated;
4. mark substantive proposed LaTeX changes with the review macros;
5. compile the affected documents; and
6. re-audit the corrected dependency chain.

Never add an assumption, weaken a conclusion, change a quantifier, or replace
the proof strategy silently.
