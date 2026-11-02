# V5 focused manuscript development

V5 was forked from V4 at
`e71b298f0e228b3c5c02a78c6ea9e4a8d3d2fb76`.

V4 is now frozen as the broad research-expansion version. V5 is the active
focused manuscript. This initial V5 copy is mathematically and textually an
exact copy of V4; its inclusion of every V4 result does not mean that every
result will survive final scope selection.

V5 work proceeds through bounded human-review and editing passes. The final
manuscript will select and classify material as CORE, STRONG ILLUSTRATION,
APPENDIX, or REMOVE.

Build with:

```text
cd V5
latexmk -pdf -interaction=nonstopmode main.tex
```
