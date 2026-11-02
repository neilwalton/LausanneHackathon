# Literature-review guidance for mathematical papers

## Purpose

A literature review should determine where the paper sits relative to existing
work. It is not principally an exercise in expanding the bibliography.

Use a claim-driven process. First establish what the present paper actually
proves. Then search for the closest precedents that could qualify those claims.
Do not begin with a broad keyword search based only on the title or abstract.

The review should:

- identify the closest mathematical precedents;
- test and calibrate novelty claims;
- compare models, benchmarks, mechanisms, assumptions, information structures,
  computations, and guarantees;
- separate statements from cited sources from deductions and interpretations
  made by the present paper; and
- leave an auditable record supporting each important comparison.

## Research workflow

### 1. Read the complete paper

Read the authoritative manuscript identified in `PAPER_CONTEXT.md`. Include
appendices, computational sections, experiments, and the existing
bibliography. Inspect the current Git state so that the review uses the latest
paper rather than an older committed version.

Create a contribution ledger. Record:

- the problem and mathematical setting;
- the principal benchmark, target, or optimal value;
- each modelling, algorithmic, and theoretical contribution;
- convergence rates and finite-time guarantees;
- assumptions and information structure;
- oracle and computational requirements;
- constrained, unconstrained, stochastic, and adversarial variants; and
- proved applications and broader interpretations.

Derive search terms and comparison questions from this ledger.

### 2. Turn claims into comparison questions

For each proposed contribution, ask a question that could reveal a precedent.
Examples include:

- Has an earlier paper optimized over the same family of targets?
- Does an earlier benchmark equal ours in a special case?
- Has the same update or proof mechanism appeared in another model?
- Are constraints imposed on decisions, outcomes, or finite-time averages?
- Does a faster rate require geometry, smoothness, sharpness, or stronger
  information?
- Does the earlier method require a different oracle or computational model?

The search should actively look for work that could weaken or refine a novelty
claim. Do not search only for evidence that confirms the current positioning.

### 3. Organize the search by ideas

Use a small number of conceptual families, usually five to seven. Suitable
families may include:

1. foundations and historical origins;
2. characterizations and extensions of the underlying problem;
3. the closest algorithmic or proof mechanisms;
4. alternative objectives, targets, or benchmarks;
5. constraints, rates, information, and computation; and
6. applications and interpretations.

Choose families that follow the paper's intellectual structure. Do not impose
a chronological catalogue. Research may be parallelized across families, but
one person or agent must perform the final synthesis and check that comparisons
use consistent definitions.

### 4. Prioritize candidate references

Assign each candidate a priority:

- **T1 — essential positioning:** could materially change a central novelty
  claim;
- **T2 — theoretical or algorithmic context:** explains a method, assumption,
  comparison, or rate; and
- **T3 — application or background:** motivates the setting without
  determining the central positioning.

Read T1 papers in full whenever legally available. An abstract alone is not
enough for a close novelty comparison. Label conclusions based only on an
abstract, search snippet, or publisher description as provisional.

### 5. Build a searchable evidence corpus

Keep legal full-text copies of central references in the paper project when
appropriate. Extract searchable text when this improves verification. Record
missing full text explicitly rather than silently inferring details.

Verify bibliographic metadata against a primary record:

- title and author order;
- year, venue, volume, issue, and pages;
- DOI or stable URL;
- capitalization of mathematical terms; and
- whether the cited item is a preprint, conference paper, or journal version.

Prefer the version that supports the stated comparison. Do not cite a later
journal version while relying on a theorem found only in a materially different
preprint without explaining the distinction.

### 6. Create an evidence card for important papers

For each T1 paper, and each T2 paper used for a substantive comparison, record:

- problem studied;
- main contribution;
- mathematical setting and information structure;
- comparator, target, or benchmark;
- assumptions;
- performance guarantee or rate;
- computational mechanism and oracle requirements;
- connection to the present paper;
- principal distinction;
- theorem, proposition, section, or page supporting the comparison;
- full-text status; and
- BibTeX verification status.

Keep these cards in `literature/LITERATURE_NOTES.md` unless the project records
a different location in `PAPER_CONTEXT.md`.

### 7. Audit the closest precedents

Give special attention to work that may contain the same idea in a restricted
setting. For each close precedent:

1. write its benchmark or guarantee mathematically;
2. compare it directly with the present paper's object;
3. classify the relationship as equality, special case, generalization,
   reduction, analogy, or shared motivation;
4. locate the exact supporting result; and
5. state plainly when the earlier result is a special case.

Do not manufacture distinctions. If earlier work already contains the
essential idea, acknowledge it and reformulate the contribution accurately.
Pause for author review whenever this audit materially changes a central claim.

### 8. Keep epistemic categories separate

Distinguish three kinds of statement:

1. the cited paper proves or states something;
2. the present paper establishes a comparison or implication; and
3. the authors offer an interpretation or possible application.

Use explicit language:

- “They show ...”
- “In their setting ...”
- “The present analysis implies ...”
- “We interpret this construction as ...”
- “This is an application-level analogy, not a theorem of the present paper.”

Never attribute a new deduction or interpretation to the cited authors.

### 9. Build a reference matrix before drafting

Maintain `literature/REFERENCE_MATRIX.md` with columns such as:

| Reference | Family | Priority | Main contribution | Connection | Main distinction | Full text | BibTeX verified |
|---|---|---|---|---|---|---|---|

The matrix forces comparisons to use a consistent level of detail. It also
exposes unsupported, redundant, and weakly connected references.

## Drafting the related-work text

### Use a visible claim-aligned structure

When the review covers several conceptual families, use a short titled
subsection for each family. In a related-work section inside an introduction,
`\subsubsection{...}` is often the appropriate level. Use plain descriptive
titles such as “Characterizations and extensions,” “Closest algorithmic
mechanisms,” “Constraints and rates,” or “Applications and interpretation.”

Order these subsections to follow the paper's intellectual structure. A common
route is foundations, the closest formulation, the main algorithmic mechanism,
constraints or rates, computation, and applications. Adjust the route to the
paper. The headings should help the reader see how the literature supports the
claims and results that will follow.

Keep each subsection focused. One or two paragraphs is a strong default. The
first paragraph normally explains the relevant line of work. A second paragraph
may isolate the closest precedent or make the present paper's distinction
precise. Do not force two paragraphs when one is enough, and split the
subsection if it begins to answer two different conceptual questions.

Each paragraph should remain a separate review unit for the author. Avoid
chronological lists and long strings of citations.

### Build each subsection around a comparison

A useful paragraph order is:

1. state the conceptual question;
2. explain positively what earlier work contributes;
3. identify its mathematical mechanism or benchmark;
4. state the precise relationship to the present paper; and
5. close with the distinction or a handoff to the next idea.

State the present paper's role after each relevant cluster rather than deferring
all positioning to one final paragraph. Where possible, connect the subsection
to a named contribution or part of the paper: its benchmark, target family,
algorithm, finite-time bound, oracle, constraint model, or interpretation.

A useful two-paragraph subsection has this form:

1. explain the conceptual family and its main results;
2. identify the closest precedent and compare it directly with the present
   paper's corresponding claim.

The final sentence should provide closure or a handoff. It may state what the
present paper retains, changes, or adds, or explain why the next literature
family is the natural comparison.

### Compare mathematical objects

Do not write only that two problems are “different.” Name the distinction.
Examples include:

- fixed target versus optimized target family;
- realized-sequence comparator versus game-defined value;
- simultaneous action versus sequential observation;
- stochastic scheduling region versus adversarial minimax game;
- constraints on decisions versus constraints on empirical outcomes; and
- a general sublinear rate versus faster convergence under additional
  structure.

Use notation only when it resolves a genuine ambiguity about a benchmark,
target, constraint, or rate. Preserve decisive formulas and rate statements.

### Use calibrated language

Prefer “extends,” “specializes,” “reformulates,” “interprets,” and “combines.”
Use “closest precedent” or “close special case” when accurate. Prefer “does not
cover” to adversarial wording such as “fails to address.”

Avoid “novel,” “unique,” “unprecedented,” and “first” unless the evidence base
directly supports the claim. Present existing work positively before explaining
what the present paper changes or adds.

### Give each citation a role

Every reference should support a recognizable statement. Group citations only
when they support the same claim. The surrounding sentence should make clear
why each reference is present.

Treat applications carefully. Distinguish a proved application, a formal
instance of the framework, an architectural interpretation, and broad
contextual relevance.

## Deliverables and verification

Keep the research record separate from the manuscript. The default artifacts
are:

1. `literature/LITERATURE_NOTES.md` — contribution ledger and evidence cards;
2. `literature/REFERENCE_MATRIX.md` — compact cross-paper comparison; and
3. a concise related-work `.tex` file suitable for inclusion in the manuscript.

The `.tex` file should follow
`writing-guidance/latex-support/subfiles-and-standalone.md`: derive its root
from the authoritative manuscript in `PAPER_CONTEXT.md`, and make it buildable
both through the paper and independently.

Before importing or proposing related-work prose:

- verify each citation key against the active bibliography;
- verify each substantive comparison against its evidence card;
- compile the related-work file independently and through the main manuscript;
- mark AI-proposed prose with the project's review macros;
- visually inspect the rendered pages;
- report missing full text and provisional claims;
- identify comparisons that require author judgment; and
- accept marked prose only after the author has reviewed the substantive
  positioning.

The manuscript review should be much shorter than the evidence supporting it.
Retain the evidence ledger and matrix for rebuttals, revisions, and later work.
