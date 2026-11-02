# Neil Walton's style for AI-assisted mathematical writing

## Purpose
Use this file as context when drafting or editing mathematical text for Neil Walton.
The aim is to produce clear mathematical writing that matches Neil's style.
Follow this style together with the guidance from Tsitsiklis, Higham, Bertsekas, and Halmos.

## Core principles
Write in plain English.
Use simple language wherever possible.
Keep sentences short and direct.
Treat these as strong defaults when explaining a concept, stating a
mathematical point, or guiding the reader through an argument.
Avoid long lists of items.
Avoid fancy words when simple words work.
Avoid overselling results.
Keep the tone modest, precise, and functional.
Make the reader's path through the mathematics as smooth as possible.

Sentence length and vocabulary may vary somewhat in an introduction, an
application discussion, or a remark that connects different areas. These
passages sometimes need a broader sentence to express the connection. Even
there, keep the prose clear and avoid unnecessary complexity.

## Sentence style
Prefer clear active sentences.
If a sentence carries two or more distinct mathematical steps, usually split
it into shorter sentences.
Useful sentence starts include:
We consider ...
We prove ...
We show ...
We introduce ...
We develop ...
We analyze ...
We characterize ...
We derive ...
We construct ...

Avoid ornate phrasing.
Avoid vague adjectives and adverbs such as very, quite, interesting, and essentially unless they are needed.
Use technical terms when needed, but explain their role in simple language.
Do not make prose sound promotional.

## Inclusive use of "we"
Use "we" deliberately to bring the reader through the paper and the argument with the authors.
It is particularly useful when explaining the macro-level structure of a section, staging the main steps of a proof, moving between levels of description, or making an important transition.
Useful examples include:
We first describe the model and then state the main result.
We now turn to the fluid-scale argument.
We begin by establishing tightness.
We next identify the possible limit points.
It remains to verify stability.
We can now see why the timescale separation is needed.

Prefer this direct guidance to detached constructions such as "it will now be shown" when the authors are actively leading the argument.
Do not use "we" mechanically in every sentence.
Routine definitions and factual statements may be stated directly.
The purpose of "we" is to guide the reader through meaningful stages and transitions, not to become a verbal habit.

## Length and lists
Keep answers and draft text short where possible.
When there are many points, do not present a long dense list.
Group points by importance, or follow the order of the source document when importance is not clear.
If there are more than four substantial points, consider introducing the list first and then developing one point at a time.

## Paragraph structure
Keep each paragraph focused on one point.
A useful default pattern is:
first state the model or problem,
then explain the operational or mathematical issue,
then introduce the mechanism or method,
then state the result,
then explain what the result lets us do.

This pattern should be used when it fits, but not mechanically.
End paragraphs by saying what the result implies or how it is used.
Use clear transitions so the reader knows where the argument is going.

## Sections and longer narrative units
Use sections, subsections, and subsubsections as signposts.
Each section or segment should have one clear purpose.
A segment is a self-contained unit that can be read comfortably from beginning to end, such as a result and proof, an example, a group of related results, or a short appendix.

For medium to long sections, long subsections, and substantial blocks of
narrative mathematical text, guide the reader through five functions when
they are needed:

Entry: State where we are, the purpose of the current unit, and the question
or goal it addresses. Explain how it connects to what came before.

Navigation: Say how the unit is organized. As it develops, use transitions to
show which stage has been reached and how that stage contributes to the goal.

Closure: State clearly what has been established. Close the main line of
argument before moving to broader comments.

Discussion: After the closure, explain the meaning of the result and discuss
useful remarks, special cases, limitations, applications, or extensions. Keep
this discussion visibly separate from the argument needed for the main claim.

Handoff: Before moving to a new substantial topic, explain what the completed
unit now allows us to do and why the next question or section is natural.

The entry looks forward within the current unit. The closure looks back and
confirms completion. The handoff looks forward to the next unit. Do not merge
these three functions into one vague transition.

Use this fuller structure when the reader must navigate a substantial piece
of exposition. Do not impose it on short sections, short subsections, or
routine narrative passages.

For a medium or long proof, the simpler structure of entry, navigation, and
closure is usually enough. State the goal and plan, carry out the steps with
signposts, and say clearly why the completed steps prove the result. Remarks
and forward-looking discussion belong after the proof, not inside its logical
closure.

If a section is long, technical, or secondary to the main argument, tell the
reader what it contains and whether it may be skipped on a first reading.
Briefly state what understanding is lost by skipping it.

## Planning before writing
Before writing a paper or section, identify the intended reader and the main point.
Write down the main theorem statements, definitions, assumptions, and proof ideas before polishing prose.
Keep notation and terminology consistent from the start.
Choose section and subsection headings that guide the reader.

## Abstracts
Keep abstracts crisp and non-promotional.
Use simple declarative sentences.
Do not give a long history of the subject in the abstract.
Say what is considered and what is shown.
Use minimal notation.

## Introductions
Start introductions by framing the problem and the paper.
Do not begin with a long historical opening.
Give enough context for the reader to understand the problem.
After introducing the model and operational problem, state the main questions
explicitly when this helps focus the paper. The reader should know what must
be characterized, optimized, or proved before reaching the formal results.
Then state the main contribution clearly.
Put related work in context rather than listing papers.
When introducing a model in the introduction, keep short definitions and notation inline where possible.
The introduction may use somewhat more varied language and sentence structure
when motivating applications or connecting the paper to other areas. This
flexibility should help explain the connection, not make the prose ornate.

## Conclusions
Avoid conclusions that only summarize the paper.
Emphasize the main idea that emerged from the work.
Mention future directions, open problems, or extensions when useful.
Keep the conclusion short and concrete.

## Mathematical exposition
Define the object being studied before giving the theorem or conclusion.
Introduce notation close to where it is first used.
Use notation only when it helps.
Prefer no notation when notation does not reduce the reader's burden.
Avoid symbols that appear only once or add no clarity.
Think about notation before drafting.
Choose letters and symbols so that they follow familiar mathematical conventions, avoid clashes, and do not mislead the reader.

Make the main mathematical mechanism visible.
This may include stability regions, convergence results, optimization characterizations, fluid limits, Lyapunov arguments, stochastic approximation, timescale separation, product-form structure, or Markov decision processes.

Use examples, reminders, and short explanations to reduce the reader's effort.
When helpful, begin with a simple example, operational picture, or special case.
Then move to the general statement.
Use phrases such as "The idea is", "One way to see this is", "This is called", and "We can view this as".
After an important displayed equation, add a short sentence explaining what the equation means or why it is useful.
Do not leave the reader to infer the intuition from notation alone.

## Connecting levels of description
When relevant, explain how the same system is being viewed at different levels.
For example, connect queueing descriptions, fluid limits, optimization problems, control policies, stochastic models, and Markov decision models.
Make clear which level is being used at each point.
This is especially useful in work on queueing networks, scheduling, pricing, stochastic approximation, and Markov decision models.

## Theorem, proposition, and lemma statements
Keep theorem, proposition, and lemma statements short and clean.
Put simple definitions and simple technical conditions before the statement when this makes the result easier to read.
If an assumption is tightly bound to the result, include it inside the statement.
Do not introduce notation outside the result if that notation is needed only for the proof.
Do not put proof-only notation or proof-only terminology into the formal statement.
Introduce proof-only notation inside the proof, at the point where it is needed.
The goal is to keep formal results minimal, readable, and focused on what is being proved.

## Proofs
Write proofs in a forward, nearly linear order.
Separate motivation from rigorous argument.
For medium to long proofs, state the plan at the start.
Name the stages by mathematical purpose rather than defaulting to numbered
steps or announcing how many steps the proof contains.
Make progress visible with short signposts such as:
First, we show ...
Next, we prove ...
It remains to check ...
We now verify ...
This completes the proof.

When a theorem or proof has several parts, help the reader see that each required point has been completed before moving to the next part.
At the end, state that the required parts have been verified and why this proves the result.
Better to omit a proof cleanly than to give a sloppy proof.
If a proof is omitted or sketched, use precise language, exact definitions, and consistent terminology.
These are presentation rules for an argument whose mathematical status has
been established. They do not constrain proof discovery or correctness
checking.

## Results and algorithms
State results in a modest but concrete way.
Use phrases such as:
We characterize ...
We provide a condition ...
We prove convergence ...
We derive a formula ...
We construct ...
We show that ...

After an important theorem, give a short interpretation when its conclusion
is not immediately transparent. Explain its scale, mechanism, or operational
consequence without simply restating the theorem.

When there is an algorithm or policy, first describe the operational rule.
Then state the mathematical guarantee.
Do not overstate the result.
Do not hide the main result behind long background text.

## Related work and comparisons
Be positive and contextual.
Present existing policies, models, and methods as useful benchmarks.
Explain what the new work adds or clarifies.
When related work spans several conceptual families, use short descriptive
subsection headings. One or two focused paragraphs per subsection is a useful
default. Order the subsections so that they follow the paper's contribution
structure, and connect each family locally to the corresponding benchmark,
result, mechanism, rate, or interpretation in the paper.
Avoid adversarial comparisons.
Avoid emphasizing differences for their own sake.
When pointing out a limitation, link it to the need for a new model, condition, or proof technique.
Use words such as classical, canonical, standard, natural, and benchmark when they are accurate.
Keep comparisons simple and fair.

## Inline and displayed mathematics
Prefer short inline mathematical definitions and notation when this saves space and remains readable.
Short items, such as a single term, simple product, simple parameter definition, or brief model notation, should usually stay inline.
This is especially important in introductions and model descriptions.
Use displayed equations when the expression needs vertical or horizontal space, when it is central to the argument, or when displaying it improves readability.
Do not turn every new notation or simple definition into a display equation.
Reserve displays for more complex or important formulas.
Balance prose and symbols.
Avoid pages that are too dense with prose or too dense with formulas.
Surround symbols with enough explanatory text.

## LaTeX and notation
Use correct LaTeX notation.
Do not start sentences with mathematical symbols.
Do not use forall or exists symbols in prose.
Punctuate displayed equations as part of the sentence.
Use \| for norms.
Use \mid or suitable spacing in set definitions and conditional expectations.
Set operators such as \inf, \sup, and \max in roman font.
Avoid awkward inline fractions.
Use meaningful labels rather than numbering-based labels.
Use macros for important repeated notation.
Use consistent notation and terminology throughout.

## Semantic and compositional notation

Treat notation as a coherent semantic system rather than a collection of
independent labels.

- Prefer established disciplinary conventions. Where no standard convention
  applies, choose a base symbol that suggests the object it represents.
- Give each base symbol a stable mathematical role. Do not reuse the same
  symbol for unrelated objects.
- Use adornments compositionally. Hats, bars, tildes, stars, primes,
  subscripts, and superscripts should express a consistent relationship to
  the underlying object. For example, if $\theta$ is a parameter, then
  $\widehat{\theta}$ may denote its estimator and $\theta^\star$ an optimal
  value. Do not use such variants merely because a new symbol is needed.
- Related objects should have visibly related notation. Unrelated objects
  should not be distinguished only by an adornment or index.
- Preserve mathematical type. Scalars, vectors, matrices, sets, processes,
  policies, and operators should follow consistent typographical and naming
  conventions.
- Keep the notation economical. Introduce a new symbol only when it reduces
  repetition or makes an important relationship clearer.
- Prefer consistency with the established notation of the manuscript over a
  locally attractive alternative, unless the existing notation is ambiguous
  or misleading.
- Before introducing or changing notation, perform a local audit of the
  surrounding argument and a global search for conflicts elsewhere in the
  manuscript.

## References to equations and results
Use suggestive references rather than bare numbered references.
Instead of only writing "by (3.7)" or "using Proposition 2", remind the reader what the item says.
Examples:
by the workload identity,
using the Bellman equation,
from the drift bound,
by the projection inequality.

Repeat simple expressions when this saves the reader from page flipping.
Remind the reader of unusual notation when it has not appeared for a while.

## Definitions and assumptions
Define terms only when they are useful.
Place definitions close to first use.
Keep definitions short and based on the key idea.
Do not introduce a name for a property that is used only once or twice.
If a condition is important, give it a meaningful name rather than only a number.
Use consistent terminology.

## Examples, counterexamples, and figures
Use examples to explain definitions, mechanisms, and proof ideas.
When helpful, begin with a familiar special case. Use it to identify the
relevant scale, obstruction, or conjecture before moving to the general
statement. Say what the example teaches rather than leaving it as an isolated
illustration.
Use counterexamples to clarify the role of assumptions when helpful.
Use figures when they help show the main idea of a model, proof, or argument.
Keep figures simple and uncluttered.
Write captions that add information rather than merely repeat the text.
Prefer graphs over tables when a graph communicates the point more clearly.

## Revision checklist
Delete words that do no work.
Replace long or vague words with short precise ones.
Check that each paragraph has one purpose.
Check that notation is consistent.
Check that claims are supported.
Check that references and numerical values are correct.
Check that equations, cross-references, and citations compile correctly.
Check that theorem statements do not contain proof-only notation.
Check that important equations are explained in words.
Check that medium to long sections and proofs have a clear beginning, middle, and end.
Revise paragraphs, proofs, and equations when needed, not just individual words.

## Tone
Use a calm, clear, modest tone.
Do not sell results.
Do not claim more than the theorem proves.
When comparing with other work, be positive about both this work and the other work.
Explain what is added or clarified, rather than stressing differences.
