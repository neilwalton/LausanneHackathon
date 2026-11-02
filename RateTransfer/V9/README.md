# V9 development manuscript and research archive

V9 is the development version following V8. The manuscript is
[`main.tex`](main.tex). It retains the V8 baseline and now includes a
consolidated appendix of V9 adaptive-gradient candidate arguments. The
appendix is integrated for review and does not certify the candidates.

The research archive is in [`research/`](research/). The Stage 1 audit checked
the compensated transfer theorem and the restricted diagonal dual-averaging
AdaGrad result at the available-source scope. These findings are source-level
audit results, not formal verification or final independent certification.

The split-generator work in
[`research/V9_STAGE2_SPLIT_GENERATOR_NOTE.tex`](research/V9_STAGE2_SPLIT_GENERATOR_NOTE.tex)
and [`research/V9_STAGE2_FINDINGS.md`](research/V9_STAGE2_FINDINGS.md) is an
INTERIM / PARTIAL Stage 2 research result. It has not been independently
certified. Full standard AdaGrad and AMSGrad guarantees remain open. A
candidate source-level proof for bias-corrected fixed-momentum AMSGrad is
archived below, but it remains unaudited. Final independent mathematical
review is pending.

## Stage 3 consolidation

The [theorem-dependency inventory](research/V9_STAGE3_THEOREM_DEPENDENCY_MAP.md) maps the compensated transfer, frozen-geometry reset, bounded-metric, martingale, AMSGrad and AdaGrad arguments. The manuscript includes derived appendix inputs under [`appendix/`](appendix/); the original research sources under [`research/`](research/) remain unchanged. Results are classified as established V8 results, Stage 1 source-level audited results, or unaudited V9 candidates.
The detailed [proof-status ledger](research/V9_PROOF_STATUS.md) records those classifications and their remaining review obligations.

## New Stage 2 candidate results

The [rate-closure findings](research/V9_STAGE2_RATE_CLOSURE_FINDINGS.md) and
[rate-closure proofs](research/V9_STAGE2_RATE_CLOSURE_PROOFS.tex) record
source-level checks for the following candidate results:

- bounded-metric finite-variation transfer theorem;
- AMSGrad without momentum: candidate rate proof;
- fixed-momentum AMSGrad: candidate rate proof;
- unprojected primal AdaGrad: candidate restricted coordinatewise-alignment
  rate proof; and
- projected primal AdaGrad: candidate general convex bounded-domain rate proof.

Status: source-level checks completed; independent mathematical audit pending.
General unprojected coupled-convex AdaGrad remains an unresolved proof
obligation. These candidates do not certify the mathematics or establish full
standard AdaGrad and AMSGrad guarantees.

## Obstruction-resolution continuation

The [obstruction-resolution note](research/V9_STAGE2_OBSTRUCTION_RESOLUTION.tex),
[obstruction audit](research/V9_STAGE2_OBSTRUCTION_AUDIT.md), and
[next-chat handoff](research/V9_NEXT_CHAT_HANDOFF_2026-10-22.md) archive the
next Stage 2 continuation. They record candidate source-level results for
bias-corrected fixed-momentum AMSGrad and coupled convex primal AdaGrad with a
bounded minimizer set under the specified smoothness and bounded-oracle
assumptions. Independent mathematical audit remains pending. The
unbounded-minimizer-set case and stronger whole-window comparison remain open
questions.

Build the baseline from this directory with:

    latexmk -pdf -interaction=nonstopmode main.tex

The Stage 2 note is a separate standalone document and can be built with:

    latexmk -pdf -interaction=nonstopmode research/V9_STAGE2_SPLIT_GENERATOR_NOTE.tex
