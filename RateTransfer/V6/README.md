# V6 provisional COLT manuscript

V6 is the provisional COLT-formatted focused version, forked from V5 at
`60c62dc856b592e08fe2bb56a4df8d7413ed5dec`. V5 remains unchanged as the
preceding full manuscript. This migration changes the document format and
provisional body/appendix boundary only; it does not reorganize the mathematics.

V6 currently uses the official COLT 2026 LaTeX template because the COLT 2027
template is not yet available. The template archive was obtained from the
[COLT 2026 Call for Papers](https://learningtheory.org/colt2026/cfp.html),
which links to `https://learningtheory.org/colt2026/colt2026-style.zip`.
The archive SHA-256 is
`e4e93d8bd2ebd681e0c2617f0410200acb92a0dc1c0da66f3c5342608ef47212`.
The official class and support files are retained unchanged in this directory;
the official sample and archive are retained under `template/`. Before
submission, replace or recheck this provisional style against the live COLT
2027 Call for Papers and template.

Sections 1--3 remain before the references and appendix. Former Section 4 and
all following sections are provisionally appendix material, in their existing
order. No 12-page compression or editorial reorganization has been performed.

Build with:

```text
cd V6
latexmk -pdf -interaction=nonstopmode main.tex
```

At the initial V6 conversion, the clean-preview baseline was 228 pages total;
Sections 1, 2, and 3 began on
pages 1, 3, and 11. Section 3 ended on page 85; references occupied pages
86--90; the appendix began on page 91 and occupied 138 pages. This is an
85-page main-body baseline before references; no 12-page compression has been
attempted. The default working PDF displays V5-style colored review markup
and gray margin locators. Defining `\NeilCleanPreview` or
`\NeilSubmissionMode` before loading the source hides both. The initial
marked-up V6 PDF had 232 pages, with references on pages 87--91 and appendix
pages 92--232; see the current measured counts below. The anonymous class
suppresses author and affiliation metadata,
but the bibliography contains a self-citation displaying Neil Walton's name;
flag this for the later anonymisation pass rather than changing citations in
this migration.

**V6-VRKSD-SYNTHESIS patch (28 September 2026).** The long motivating
Heavy-Ball subsection of Section 2 was replaced by Section 2.6,
variance-reduced kinetic subspace descent, and the former appendix section
`sec:v3-heavy-ball` was removed; both are preserved in V5. The complete proof
is the new Appendix A (`sec:vrksd-appendix`), so the appendix still has 28
sections and the manual lettering is unchanged. The application-template
subsection and roadmap in Section 1.1 were shortened. In the current
marked-up working PDF (measured 28 September 2026), Sections 1--3 begin on
pages 1, 3, and 11; the new example occupies pages 8--10; references occupy
pages 87--91; Appendix A occupies pages 92--99; the PDF has 238 pages total.
The clean-preview page counts above were measured before the latest V6 edits
and have not been remeasured against the current source.

The build resolves all manuscript references and citations. Existing template
and source warnings remain, including the unused `12pt` option reported by the
class, legacy `\rm` commands, and overfull boxes; these have not been repaired
by changing content or the official layout.
