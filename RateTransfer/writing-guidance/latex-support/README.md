# latex/

Reusable LaTeX macros and environments shared across papers.

## Contents

- `macros/revision-notes.tex` — draft notes, Neil's paragraph summaries, and
  purple AI-edit markers (with `bluerevision` retained as a backwards-compatible
  alias). Requires `xcolor`.
- `macros/review.tex` — dark-purple substantive-edit markers
  (`\added`/`\replaced`/`\deleted`/`\commentedit`) for the LaTeX review
  workflow. Requires `xcolor` and `ulem` (with the `normalem` option).
- `macros/common.tex` — a small mathematical core containing only commands
  that recur with the same meaning across papers.
- `macros/proof-standard.tex` — the `\Beginproof`/`\Endproof` adapter for
  article, arXiv, ACM, and other `amsthm` documents.
- `macros/proof-informs.tex` — the matching adapter for INFORMS classes.
- `environments/theorem-environments.tex` — standard `theorem`/`proposition`/
  `lemma`/`corollary`/`definition`/`assumption`/`example`/`remark`
  environments. Requires `amsthm`.
- `templates/preamble.tex` — a minimal preamble that loads `xcolor`, `ulem`,
  and `amsthm` and inputs the files above.
- `templates/article-starter.tex` — a compilable article/arXiv paper shell.
- `templates/informs-starter.tex` — an Operations Research/MOR paper shell
  requiring the journal-provided `informs4` class.
- `templates/response_to_reviewers_template.tex` — the official portable
  rebuttal starter, with stable comment IDs, manuscript-link markers, AI review
  modes, and an optional final checklist.
- `templates/section-subfile.tex` — a manuscript-section starter using the
  `subfiles` package and a VS Code `% !TeX root` directive.
- `templates/standalone-figure.tex` — a self-contained TikZ figure starter
  using the `standalone` class.
- `subfiles-and-standalone.md` — the rules for body files, standalone figures,
  and non-document macro or configuration inputs.
- `macro-catalogue.md` — the macro inventory, portability decisions, and
  INFORMS-to-arXiv proof workflow.
- `tests/minimal.tex` — a compile test exercising every macro above.

## `macros/revision-notes.tex`

| Command / environment | Purpose |
|---|---|
| `\tinytodo[<width>]{<text>}` | A small red draft note, rendered as a tiny minipage. Only appears when draft notes are enabled. `<width>` (default `0.5`) is a fraction of `\linewidth`. |
| `\neil{<text>}` | A one-to-four-word paragraph summary by Neil, numbered and rendered in tiny orange monospace. Only appears when Neil-comments are enabled. The counter still increments even when hidden, so numbering stays consistent if you toggle visibility. |
| `\edits{<text>}` | Renders AI-edited text in purple (`RGB 92,45,120`). Set `\showeditsfalse` for clean black text. |
| `\edit{<text>}` | Backwards-compatible shorthand for `\edits`. Prefer the more precise review macros for new substantive edits. |
| `purplerevision` environment | Renders a revised block in the same purple. Always visible. |
| `bluerevision` environment | Backwards-compatible alias for existing papers; it now renders in the same purple. |

### Showing and hiding AI edits

Legacy AI edits are purple by default. Existing papers may wrap new or revised
text in `\edits{...}` or `\edit{...}`:

```latex
\edits{This text was added or revised with AI assistance.}
```

Use `\showeditsfalse` to retain the text but render it normally in the final
clean copy. Use `\showeditstrue` to restore the purple markup.

For new substantive edits, prefer `\added`, `\replaced`, `\deleted`, and
`\commentedit`, which support precise acceptance and rejection.

### Enabling and disabling draft notes

Draft notes are controlled by the `\ifdraftnotes` boolean, defined false by
default (final-copy behaviour). To enable them, after `\input`-ing the file:

```latex
\draftnotestrue   % show \tinytodo notes
\draftnotesfalse  % hide them (default)
```

### Enabling and disabling Neil's comments

Neil's paragraph summaries are controlled separately by
`\ifshowneilcomments`, also false by default:

```latex
\showneilcommentstrue   % show \neil summaries
\showneilcommentsfalse  % hide them (default)
```

The two toggles are independent — you can show draft notes without Neil's
comments, or vice versa.

## `macros/review.tex` — the LaTeX review workflow

These macros mark substantive proposed edits so they show up in dark purple
(`editpurple`, `HTML 5B2C83`) in the compiled PDF, letting a human reviewer
read proposed changes directly in context. Deleted or superseded text uses
`deletedbrown` (`HTML 8B2E2E`).

| Command | Purpose | Renders |
|---|---|---|
| `\added{new text}` | An insertion. | `new text` in purple. |
| `\replaced{new text}{old text}` | A replacement. The original text remains in the source but is hidden by default. | `new text` in purple. |
| `\deleted{old text}` | A deletion. The deleted text remains in the source but is hidden by default. | A dark red-brown `[deleted]` marker. |
| `\commentedit{comment}` | An editorial comment, not part of the document text. | `[Comment: comment]` in bold purple. |

Use these — not ordinary `\color` commands — for any substantive edit, so
edits stay greppable and machine-removable.

### Review, detailed-review, and clean-preview modes

The shipped default is review mode:

```latex
\showeditstrue
\showpreviouseditsfalse
```

Proposed final wording is purple. Superseded wording is retained in the
source but does not interrupt the PDF. A deletion is represented by a compact
purple `[deleted]` marker.

For a detailed comparison, show the superseded wording with strikethroughs:

```latex
\showeditstrue
\showpreviouseditstrue
```

For a clean preview of the proposed final paper, use:

```latex
\showeditsfalse
```

In clean-preview mode, additions and replacements appear as ordinary text;
deletions and editorial comments disappear. This previews acceptance but does
not accept the edits: the wrappers and previous wording remain in the source.

### Accepting and rejecting edits

Acceptance and rejection are mechanical operations. Do not rewrite nearby
text in the same pass.

When accepting an edit:

- replace `\added{new}` with `new`;
- replace `\replaced{new}{old}` with `new`;
- remove `\deleted{old}` and `\commentedit{comment}`; and
- replace a legacy `\edit{text}` or `\edits{text}` with `text`.

When rejecting an edit, remove the argument of `\added`, restore the old
argument of `\replaced`, restore the argument of `\deleted`, and remove a
`\commentedit`. A legacy `\edit` wrapper does not retain the earlier wording,
so reject it only when the author identifies the text to restore.

After either operation, search the requested scope for unresolved wrappers,
compile the document, and report how many marked edits remain.

## Self-contained paper use

For new and migrated papers, an explicit installation or refresh may copy the
complete writing package from this repository root:

```bash
./scripts/install-writing-guidance.sh ~/Documents/GIT/<paper-repo>
```

This puts the files in `writing-guidance/latex-support/` beside the writing
style and specialist guidance. It keeps the paper self-contained locally, on
Overleaf, and for journal submission. Do not make a paper source `\input`
files directly from a sibling checkout or GitHub URL. During ordinary paper
work, do not consult a separate `Neil_Writing` checkout at all; use it only
when the author explicitly requests installation or refresh. The older
`install-latex-support.sh` is retained only for papers that already use a
root-level `latex-support/` directory.

For a new paper, prefer the root `scripts/bootstrap-paper.sh`, which assembles
the paper starter, AI instructions, task files, context file, and local LaTeX
support together. The individual sources remain under `templates/` for manual
use. Body files should use `\Beginproof` and `\Endproof`; select
`proof-standard.tex` for an article or arXiv version and `proof-informs.tex`
for an INFORMS version. If the manuscript is nested below the Git repository
root, the generated main file uses a relative path such as
`../writing-guidance/latex-support/review.tex`; never replace this with an
absolute filesystem path.
