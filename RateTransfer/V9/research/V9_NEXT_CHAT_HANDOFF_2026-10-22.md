# SDE_SGD V9 — Research continuation handoff (22 October 2026)

## Objective and philosophy
Develop a genuinely SDE-based general rate-transfer method for adaptive stochastic gradient optimisation:

`associated SDE -> generator Lyapunov certificate -> primitive conditional SA/SDE comparison -> controlled geometry/momentum reset -> accumulated finite-time convergence bound`.

**Never substitute an assumed discrete Lyapunov inequality for a proved primitive comparison.** A local-generator envelope is **weaker** than V7/V8's two-sided whole-window stochastic-flow comparison. Keep that distinction explicit. Do not modify or push to GitHub from the research chat: provide Codex Medium plans, with proof-bearing files attached, and require the user to initiate commits.

## Repo and files

- GitHub: `neilwalton/SGD_SDE`; use the **latest `main` HEAD**, not hard-coded prior SHAs.
- Current development manuscript: `V9/main.tex`, initially a byte-identical copy of `V8/main.tex` and **not yet updated with V9 results**.
- Baseline: `V7/main.tex`, `V8/main.tex`, `V9/research/V9_BASELINE_AUDIT.md`.
- Original candidate: `V9/research/original_sources/compensated_mixed_rate_transfer_proof.tex` (preserve unchanged).
- Stage 2 interim: `V9/research/V9_STAGE2_SPLIT_GENERATOR_NOTE.tex` and `V9/research/V9_STAGE2_FINDINGS.md`.
- Stage 2 rate closure (user's Codex integration plan already sent in previous chat): `V9/research/V9_STAGE2_RATE_CLOSURE_PROOFS.tex`, `V9/research/V9_STAGE2_RATE_CLOSURE_FINDINGS.md` — **verified merged to main via PR #3, SHA `a12d94c744e1c50f9e3b73ed9bed765c5c728d47`**. Recheck latest main when starting the next chat.
- **New checkpoint to commit**: `V9/research/V9_STAGE2_OBSTRUCTION_RESOLUTION.tex`, `V9/research/V9_STAGE2_OBSTRUCTION_AUDIT.md`; PDF optional.
- Documentation: `V9/README.md`, `V9/research/README.md` and, when appropriate, next-stage audit and eventual `V9_CORE_THEOREM.tex`.
- Formal Lean work is separate under `lean/`; do not modify it unless explicitly asked. V8 and V7 must remain unchanged.

## Proof status: read this carefully

1. **Dual-averaging diagonal AdaGrad:** original compensated SDE generator theorem and restriction `delta_i^2 >= 2 L_i^2`; source-level audited, independent final audit pending. Do not conflate with primal AdaGrad.
2. **Unprojected primal diagonal AdaGrad:** current-gradient denominator. Earlier rate-closure note proves a candidate averaged `O((1+log N)/sqrt N)` rate for coordinatewise star-monotone objectives. The **new** companion establishes `O((1+log^2 N)/sqrt N)` for **coupled** convex objectives if the gradient is globally Lipschitz and `||x-x*|| <= a+b(f(x)-f*)` globally. **This growth condition is automatic when the minimizer set is bounded, including a unique minimizer** (proved by a compact-sphere convexity argument).
3. **Projected primal AdaGrad:** bounded-convex-domain version from earlier note, separate algorithm; candidate `O(N^-1/2)`. Do not label it the unprojected theorem.
4. **AMSGrad, no momentum:** bounded, monotone, positive denominator, bounded gradient samples; `O((1+log N)/sqrt N)` source-level candidate, no bounded-iterate assumption.
5. **AMSGrad, fixed beta1 and beta2:** uncorrected version in rate-closure note; same candidate rate with exact momentum-corrected position and martingale stability. **New** companion extends it to an explicit bias-corrected version with second-moment debiasing **before** running maximum. Fixed beta parameters and no bounded iterates. Not general adversarial online regret.
6. **Strongest remaining open mathematical case:** **unprojected coupled convex primal AdaGrad with unbounded minimizer set** and no additional growth structure, under bounded unbiased coordinate gradients and regular SDE coefficients. This is not proved or disproved. The simple `f=0` random-sign example proves uniform iterate second moments cannot be demanded generically, not that objective convergence fails.
7. **Stronger methodological goal open:** a genuinely two-sided whole-window SDE weak-semigroup comparison for nonsmooth, state-augmented adaptive dynamics. The proven route is presently a local-generator + exact-reset transfer.

## Critical source correction

The earlier `V9_STAGE2_RATE_CLOSURE_PROOFS.tex` used a Greek `nu` (its *second moment* EMA) where the small quantity needed in the fixed-momentum shift budget is the Roman `v` (the corrected-position shift). The corrected statement is `|v_{k,i}| <= c L_i h_{k-1}/delta_i`, with `v_k=c a_{k-1} m_k`. In the new note the shift is named `q_k`, avoiding the collision. Check and make an explicit, documented correction to the prior candidate; do not silently rewrite original research sources.

## Next tasks in the new chat

1. Fetch current main and confirm the latest files, README and commit SHA. Independently audit the archived Stage 2 rate-closure source and the new obstruction-resolution note; try counterexamples first, especially momentum index shifts, bias correction, state-dependent covariance, BDG/Gronwall bounds, discount/residual accumulation, and objective-growth assumptions.
2. Decide whether the unrestricted coupled-convex primal AdaGrad gap can be solved by a different generator test, a modified energy, or an observable-specific martingale stability argument **without assuming a false uniform iterate-moment bound**. If unresolved, state it and do not claim Stage 2 full success.
3. Compare AMSGrad conventions and rates to published primary sources. Do not claim novel convergence rates based on a special restricted variant or on pre-existing AMSGrad literature.
4. Only when the mathematics warrants it, produce a consolidated `V9_CORE_THEOREM.tex` and audited application proofs. Keep original candidate files immutable and the review status clearly separated.
5. Provide Codex Medium instructions for commits; avoid editing `V9/main.tex`, `lean/`, `V7/`, or `V8/` until explicitly authorised. Keep Pro requests to a minimum; use one final adversarial audit after consolidation, unless a single precise obstruction genuinely warrants escalation.

## Immediate user workflow

The previous Codex plan archiving `V9_STAGE2_RATE_CLOSURE_PROOFS.tex` and its findings was **merged as PR #3** and verified on main at `a12d94c744e1c50f9e3b73ed9bed765c5c728d47` in this chat. The user wants the new obstruction-resolution files committed and then plans to start a new conversation. Give them those deliverables and a tightly scoped Codex plan; inspect the resulting SHA when they report completion.
