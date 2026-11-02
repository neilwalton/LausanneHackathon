# V8 COLT manuscript — unified rate transfer

V8 is the active working manuscript, with V7 preserved as its predecessor.
The COLT 2026 class is retained provisionally; recheck it against the COLT
2027 template before submission.

Sections 2–4 develop the SDE-to-SA framework and applications. Section 3
states one principal result, the Rate Transfer Theorem. It transfers terminal
Lyapunov contraction together with expected accumulated dissipation under the
same primitive regularity and moment conditions. The observable $\Phi$ may
be identically zero, and its $C^1$ polynomial gradient bound is included in
the primitive finite-window assumption. The global iterate moment bound
$M_p<\infty$ remains a separate stability hypothesis. The exact cost weight
is $R(t_{k+1},t_n)$.

The appendix proof proceeds through the mixed SDE Lyapunov envelope,
discounted running-cost quadrature, one-step comparison, finite-window
estimate, block-residual transfer, abstract accumulated-cost restart theorem,
and its primitive specialization. The endpoint restart theorem and the
stronger two-sided terminal comparison remain supporting results.

Build from this directory with:

    latexmk -pdf -interaction=nonstopmode main.tex

For verification runs, use an isolated build directory so generated files do
not replace the tracked manuscript PDF.

**Current research direction (29 October 2026):** [C1–C8 general rate-transfer calculus roadmap](../../../lean/docs/zoo/TRANSFER_CALCULUS_ROADMAP.md) and [complete new-chat handoff](../../../lean/docs/zoo/TRANSFER_CALCULUS_HANDOFF_2026-10-29.md). Start with **C1 foundational audit**. The two calculus manuscripts below are source-level drafts; C2 relative Lyapunov correction, C3 nonlinear marked-jump SAGA, C6 proof compression and the eventual full human audit remain *open*. Preserve this §main.tex§ until changes are explicitly authorised.

## Separate SAGA rate-transfer research notes (29 October 2026)

- [`SAGA_Fast_Jump_SDE_Rate_Transfer.tex`](SAGA_Fast_Jump_SDE_Rate_Transfer.tex) and matching PDF: exact IID SAGA hybrid jump-diffusion generator calculus, convex/strongly convex candidate rates, and a quadratic moving-state fixed-window comparison.
- [`SAGA_General_Smooth_Hybrid_Transfer.tex`](SAGA_General_Smooth_Hybrid_Transfer.tex) and matching PDF: extends the genuine fixed-slow-clock mixed comparison to nonlinear convex globally smooth component functions; candidate O(1/N) averaged convex and geometric strongly convex local-transfer rates.

**Status:** successful source-level research candidate, **not independently audited or Lean-verified**. The nonlinear fixed-window theorem does not currently yield the geometric rate by window restarts alone. These notes are standalone and do not change `main.tex`.

## Separate Shampoo tensor SDE rate-transfer note (29 October 2026)

- [`Shampoo_Tensor_SDE_Rate_Transfer.tex`](Shampoo_Tensor_SDE_Rate_Transfer.tex) and [PDF](Shampoo_Tensor_SDE_Rate_Transfer.pdf): **literal cumulative original Shampoo**, two-sided inverse-quarter-root matrix preconditioning, a tensor Loewner/secant budget, an SDE generator with signed reserves, and an exact old-geometry local semigroup-plus-current-sample-reset calculation.
- [`Shampoo_Research_Findings_2026-10-29.md`](Shampoo_Research_Findings_2026-10-29.md): scope, mathematical limitations and independent-audit checklist.
- [`Shampoo_Tensor_Numerical_Audit.py`](Shampoo_Tensor_Numerical_Audit.py): reproducible finite-dimensional noncommuting-matrix/tensor tests; numerical checks **do not** certify the proof.

**Research status:** restricted *source-level success*, independent audit pending; unprojected theorem assumes a bounded comparator radius, while a separately specified metric-projected variant has that condition by construction. General convex expected averaged rate `O(N^{-1/2})` under bounded oracle samples; classical order, not a novelty claim. No full augmented-state fixed-window weak comparison and no Lean rate verification. The main `V8/main.tex` manuscript remains unchanged.

## Separate RMSProp fast-filter SDE rate-transfer note (29 October 2026)

- [`RMSProp_Fast_Filter_SDE_Rate_Transfer.tex`](RMSProp_Fast_Filter_SDE_Rate_Transfer.tex) and [PDF](RMSProp_Fast_Filter_SDE_Rate_Transfer.pdf): literal fixed-decay, current-sample RMSProp with nonmonotone exponential second-moment memory, an asymmetric-noise impossibility example, symmetric-additive-noise local SDE rate-transfer certificates, and a fast-filter Poisson-corrected slow-state finite-window comparison.
- [Restricted research findings](RMSProp_Research_Findings_2026-10-29.md) and [independent-audit checklist](RMSProp_Independent_Audit_Checklist.md) are now archived beside the manuscript. Their original pre-upload provenance statements describe the *initial drafting date*, not the repository's present contents.
- **Status:** restricted *source-level research candidate*, **independent audit pending**. The general fixed-beta method does not converge to the true minimiser under unbiased noise alone; the positive statements require explicit symmetry or calibrated noise assumptions. No Lean rate verification or full-state diffusion approximation. This standalone note does not modify `main.tex`.

## Standalone compositional and relative SDE rate-transfer calculus (29 October 2026)

These are **two separate source-level research manuscripts**, building on the existing V8/V9 framework and the 26 October `AI_Output/TRANSFER_CALCULUS_RESEARCH_REPORT.tex`. They are not changes to the main COLT manuscript.

1. **[General compositional rate-transfer calculus (TeX)](General_Rate_Transfer_Calculus_Research.tex) · [PDF](General_Rate_Transfer_Calculus_Research.pdf)** (16 pages): jump Itô rules, same-sample Poisson-corrected fast-memory coordinates, modified SDE and corrected mixed endpoint/cost window comparisons; generic rate and geometric-contraction criteria under stated hypotheses. [Findings](General_Transfer_Calculus_Findings_2026-10-29.md) · [independent-audit checklist](../../../Research/IndependentAudits/Legacy_V8/General_Transfer_Calculus_Independent_Audit.md).
2. **[Relative compositional rate-transfer calculus (TeX)](Relative_Compositional_Rate_Transfer_Calculus.tex) · [PDF](Relative_Compositional_Rate_Transfer_Calculus.pdf)** (14 pages): relative Lyapunov-weighted window transfers, a restricted fast-memory resolvent comparison for a linearly dissipative slow variable, geometric rate by whole-window restart, and a nonlinear SAGA counterexample to uniform relative approximation by the Gaussian hybrid. [Findings](Relative_Transfer_Findings_2026-10-29.md) · [independent-audit checklist](../../../Research/IndependentAudits/Legacy_V8/Relative_Transfer_Independent_Audit.md).

**Trust boundary:** source-level research proofs, *not independently mathematically audited or Lean-verified*. The relative-window result does **not** claim to cover arbitrary nonlinear SAGA, and its marked-jump extension remains open. No Algorithm Zoo theorem evidence or Lean status has been upgraded. `V8/main.tex` remains unchanged.

## Separate epsilon-uniform AdamW SDE rate-transfer note (29 October 2026)

- [LaTeX](AdamW_Epsilon_Uniform_Transfer.tex) and [compiled PDF](AdamW_Epsilon_Uniform_Transfer.pdf): source-level finite-time analysis for **literal bias-corrected AdamW**, with a first Poisson corrector and rate/window constants claimed uniform as the normalisation offset approaches zero under explicit EMA-cone and regular additive-noise assumptions.
- [Research status and remaining issues](AdamW_Epsilon_Uniform_Issues.md): independent-audit checklist, known parameter/noise obstructions, and **optional** second-order covariance-sharp or broader-oracle extensions.

**Trust boundary:** standalone *working mathematical proof candidate*, **independent audit outstanding**. The \(O(1/n)\) examples and first-order \(O(\eta_m)\) window comparisons are not a covariance-sharp CLT claim. These notes do not change the main COLT manuscript or its research priorities.
