# LaTeX starter and macro catalogue

This catalogue separates portable author commands from journal configuration
and paper-specific notation. The aim is to keep body files stable when a paper
moves between an INFORMS submission and an article or arXiv version.

## Recommended layout in a paper repository

```text
main.tex
references.bib
writing-guidance/latex-support/
  common.tex
  proof-standard.tex
  proof-informs.tex
  revision-notes.tex
  review.tex
  theorem-environments.tex
sections/
figures/
```

When the author explicitly requests installation or refresh, run
`scripts/install-writing-guidance.sh <paper-repository>` from this repository
to create or update the consolidated package. Ordinary paper work uses the
installed copy and does not inspect this source repository. Keep mathematical
notation specific to the paper in its main source or a local `notation.tex`
file, with principal symbols also recorded in the paper's embedded notation
register.

## Starter documents

- `templates/article-starter.tex` is the portable article/arXiv shell. It uses
  `amsthm`, the shared theorem environments, and `proof-standard.tex`.
- `templates/informs-starter.tex` is the INFORMS shell. Change the class option
  between `opre` and `moor` as needed and keep the journal-supplied class and
  bibliography files with the paper.
- `templates/preamble.tex` is a smaller article/arXiv preamble fragment.

The starters include the AI edit workflow and an optional notation register.
They intentionally omit algorithms, TikZ, restatable theorems, special fonts,
and other packages until a paper needs them.

## Class-independent proofs

Write proofs in body files as follows:

```latex
\Beginproof{ of Theorem~\ref{thm:main}}
We first establish the drift bound.
\Endproof
```

Load exactly one adapter:

```latex
% Article, arXiv, or ACM:
\input{writing-guidance/latex-support/proof-standard.tex}

% INFORMS Operations Research or Mathematics of Operations Research:
\input{writing-guidance/latex-support/proof-informs.tex}
```

Thus an INFORMS-to-arXiv conversion changes the document shell and proof
adapter, not every proof in the paper.

## Supporting source files

Use `subfiles` for sections and appendices that should compile independently,
and place a `% !TeX root = ../main.tex` directive at the top when appropriate.
Use `standalone` for self-contained figures. Macro and configuration inputs
remain plain `.tex` files and should be exercised by a test driver. See
`subfiles-and-standalone.md` and the two templates under `templates/`.

## Portable mathematical core

The following commands live in `macros/common.tex`. They were promoted only
because the same semantics recur in more than one paper.

| Command | Meaning | Package requirement |
|---|---|---|
| `\brac{x}` | Automatically sized parentheses | none |
| `\cbrac{x}` | Automatically sized braces | none |
| `\sbrac{x}` | Automatically sized square brackets | none |
| `\indic{A}` | Indicator `1_{\{A\}}` | `bbm` |
| `\expect{X}` | Expectation with square brackets | `amssymb` |
| `\define` | Definition symbol `\triangleq` | `amssymb` |
| `\spnorm{f}` | Span seminorm | `amsmath` |
| `\argmax`, `\argmin` | Limit-style optimization operators | `amsmath` |

These are defined with `\providecommand`. A paper may deliberately define a
local version before loading the shared file, but the local choice should be
documented.

## Workflow modules

Purple denotes proposed or new manuscript text; dark red-brown denotes text
being removed or superseded.

| File | Purpose |
|---|---|
| `revision-notes.tex` | Draft notes, paragraph summaries, and legacy `\edit`/`\edits` wrappers |
| `review.tex` | Precise `\added`, `\replaced`, `\deleted`, and `\commentedit` review workflow, plus stable `reviewedit` manuscript links |
| `theorem-environments.tex` | Standard theorem environments plus the short INFORMS-style aliases `thm`, `prop`, `lem`, `cor`, and `rem` |
| `proof-standard.tex` | Maps `\Beginproof`/`\Endproof` to the `amsthm` proof environment |
| `proof-informs.tex` | Maps the same commands to the INFORMS proof interface |

## Keep local to the paper

Do not promote the following automatically:

- single-letter commands such as `\R`, `\T`, `\F`, `\bR`, or `\mA`;
- alphabet-wide bold or calligraphic shortcuts;
- paper concepts such as mixing-time suffixes, policy names, or model-specific
  state variables;
- equation wrappers such as `\eq`, `\EQ`, `\eqn`, and `\EQN` that obscure the
  underlying environment and can make source editing harder;
- journal metadata, spacing, bibliography style, running heads, and class
  commands;
- large optional package groups for algorithms, diagrams, code listings,
  quantum notation, or restatable theorems.

The same short command can have different meanings in different projects.
Keeping these commands local prevents a shared update from silently changing
mathematical notation.

## Audit basis

This structure was checked against the MDPN Operations Research manuscript
and recent paper sources using INFORMS, ACM, and ordinary `article` classes.
Repeated behavior was promoted; class configuration and notation that varied
between papers were kept out of the shared core.
