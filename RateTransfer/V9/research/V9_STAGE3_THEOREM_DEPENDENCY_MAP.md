# V9 Stage 3 theorem-dependency inventory

This inventory records how the source-level adaptive-gradient arguments relate
after consolidation. The appendix inputs are derived copies; original research
sources remain immutable.

| Result | Relationship and dependency | Status |
|---|---|---|
| General compensated rate transfer | Extends the V8 signed-potential principle and is the common analytic parent for adaptive applications. | Stage 1 source-level audit; not Lean verified or independently certified. |
| Dual-averaging AdaGrad | Restricted diagonal specialisation of the compensated theorem; it does not imply directly preconditioned AdaGrad. | Stage 1 source-level audit. |
| Frozen-geometry comparison with exact resets | Flow--then--reset interface related to, but insufficient for, a whole-window weak-semigroup estimate. | Interim Stage 2 candidate; obligations remain. |
| Bounded-metric finite variation | Adds bounded-metric and martingale-budget closure to the reset framework. | Stage 2 candidate; unaudited. |
| AMSGrad without momentum | Application of finite-variation machinery with max second-moment memory. | Stage 2 candidate; unaudited. |
| Fixed-momentum AMSGrad | Adds a fixed momentum state and reset-loss estimates. | Stage 2 candidate; unaudited. |
| Bias-corrected fixed-momentum AMSGrad | Distinct variant with bias correction before the fixed-momentum geometry. | Stage 2 candidate; unaudited. |
| Restricted primal AdaGrad | Directly preconditioned coordinatewise-alignment argument; separate from dual averaging. | Stage 2 candidate; unaudited. |
| Projected primal AdaGrad | Projection changes the algorithm, so this is a modified application rather than an unprojected corollary. | Stage 2 candidate; unaudited. |
| Coupled-convex primal AdaGrad | Stronger coupling scope under bounded minimizer-set and objective-growth assumptions. | Stage 2 candidate; unaudited. |
| Flat-objective obstruction | Shows why convexity and bounded oracle gradients alone do not give horizon-uniform state moments; it is diagnostic, not a convergence theorem. | Source-level obstruction analysis. |

## Dependency chain and review boundary

```text
V8 generator/energy inequality -> compensated transfer
  -> flow--then--reset comparison
  -> bounded-metric finite variation and martingale budgets
  -> AMSGrad / primal AdaGrad applications
```

This is a conceptual dependency map, not a claim that every source theorem has
been formally derived from every preceding document. Local generator
consistency is not a whole-window weak-semigroup estimate. Exact resets,
conditional Taylor defects, moment stability and bias-correction terms remain
application-specific obligations. No V9 candidate is marked Lean-verified.
Open questions include general unprojected coupled-convex AdaGrad without the
bounded-minimizer growth condition, stronger whole-window comparison, and
independent checking of AMSGrad memory, reset, martingale and bias-correction
estimates.
