# Supporting LaTeX files

Use the right mechanism for each kind of supporting `.tex` file.

## Section and body files

Use the `subfiles` package for sections, appendices, and other manuscript body
files that should compile both through the main paper and on their own. Load
`subfiles` in the main preamble and include a section with `\subfile`.

First read the paper's `PAPER_CONTEXT.md` and identify the authoritative main
manuscript. Do not assume that it is named `main.tex`. Compute the path from
the supporting file to that manuscript. For example, if the main manuscript
is `paper.tex` and the supporting file is under `sections/`, begin with:

```tex
% !TeX root = ../paper.tex
% Build full paper: latexmk -pdf paper.tex
% Build this file: cd sections && latexmk -pdf section-name.tex
\documentclass[../paper.tex]{subfiles}

\begin{document}
% Section text
\end{document}
```

The `% !TeX root` magic comment makes VS Code LaTeX Workshop and compatible
editors build the main paper by default when the section file is active. The
direct command remains available when the section alone should be checked.
Adjust both the filename and relative path for the actual project. The
`section-subfile.tex` template uses explicit placeholder tokens. The bootstrap
script replaces them with `main.tex` only because that script creates a main
file with that name.

## Standalone figures

Use the `standalone` class for self-contained TikZ figures or similar visual
assets. Add `\usepackage{standalone}` to the main paper when using
`\includestandalone{figures/figure-name}`. The figure source should also use a
`% !TeX root` path computed from its location to the authoritative manuscript.

## Macro and configuration files

Do not wrap macro, preamble, theorem-environment, bibliography-configuration,
or package files in `subfiles` or `standalone`. They are inputs rather than
document bodies. Test reusable macro files through a small driver document,
as `latex/tests/minimal.tex` does in this repository.

Do not mechanically convert an existing paper. Apply this convention when a
body file is created or when the author asks to migrate an existing split
manuscript.
