# V9 Stage 2 — Obstruction-resolution audit and mathematical status

**Date:** 22 October 2026  
**Repository:** `neilwalton/SGD_SDE`, `V9/`  
**Status:** New source-level research results, **not** an independent Pro audit or formal verification. The complete original four-algorithm generality has **not** been established.

## 1. Sources and scope

Examined the original `V9/research/original_sources/compensated_mixed_rate_transfer_proof.tex`, `V9/research/V9_BASELINE_AUDIT.md`, `V9/research/V9_STAGE2_SPLIT_GENERATOR_NOTE.tex`, `V9/research/V9_STAGE2_RATE_CLOSURE_PROOFS.tex` (verified on main after PR #3, merge SHA `a12d94c744e1c50f9e3b73ed9bed765c5c728d47`), and the V7/V8 theorem philosophy. The new companion file is `V9_STAGE2_OBSTRUCTION_RESOLUTION.tex`, with a compiled PDF of the same name.

The mathematical input is a frozen-geometry SDE generator certificate, a *derived* raw-conditional-moment Taylor comparison for the virtual position step, and an *exact* stochastic reset of the metric/momentum state. This gives a conditional one-step cost/energy envelope and an accumulated objective gap bound. It **does not** give a two-sided comparison of the actual nonsmooth augmented algorithm to one SDE over the whole finite diffusion-time window.

## 2. Mathematical results obtained in this checkpoint

### A. Bias-corrected AMSGrad with fixed momentum

The new proof includes an exactly specified variant, initialized with `m_0=v_0=vhat_0=0`, and parameters fixed in time: `beta1,beta2 in [0,1)`, regularization `epsilon>0`.

The first moment is corrected by dividing `m_(k+1)` by `1-beta1^(k+1)`. The second moment is divided by `1-beta2^(k+1)` *before* taking its coordinatewise running maximum, and `D_(k+1)=sqrt(vhat_(k+1))+epsilon`. The actual update uses `h_k m_(k+1)/[(1-beta1^(k+1))D_(k+1)]`.

Define `htilde_k=h_k/(1-beta1^(k+1))`. This is positive, deterministic, nonincreasing, and lies between `h_k` and `h_k/(1-beta1)`. The exact corrected-position identity and monotone denominator reset remain valid for base steps `htilde_k`. Because the debiased second moment is a convex combination of past squared samples, the corrected running maximum is **both bounded and nondecreasing** under bounded stochastic gradients. The sum of absolute resets and the momentum-shift forcing are bounded respectively by a finite constant and by `C sum htilde_k^2`.

Under the precisely stated globally regular SDE comparator, bounded conditionally unbiased gradient samples, convex fixed objective with minimizer, and finite initial second moment, the bounded-metric transfer and its auxiliary martingale stability proof give

`E[f(sum h_k X_k / sum h_k)-f(x*)] <= C (1+sum h_k^2)/(sum h_k)`.

For `h_k=eta/sqrt(k+1)`, the order is `O((1+log N)/sqrt(N))` without bounded iterates or beta1 decaying with step size. This is **an extension for the exact variant stated**, not all AMSGrad/Adam implementations, online adversarial regret, or unbounded-noise settings.

**Reference:** `V9_STAGE2_OBSTRUCTION_RESOLUTION.tex`, Lemma `lem:corrected`, Theorem `thm:bc-amsgrad`.

### B. Coupled-convex, unprojected primal AdaGrad with an objective-growth condition

The previous source-level proof obtained an unprojected primal AdaGrad rate under *coordinatewise star-monotonicity*; this does not cover arbitrary coupled convex objectives. The new proof eliminates coordinatewise star-monotonicity in a distinct theorem, at the cost of explicitly assuming:

- globally bounded coordinate gradients and conditionally unbiased bounded samples;
- globally Lipschitz gradient (finite smoothness constant);
- a globally regular covariance factor for the frozen SDE;
- global **linear objective-growth/error-bound condition** `||x-x*|| <= a + b(f(x)-f(x*))` for finite `a,b`. **Crucially, this condition is automatic whenever the convex objective has a nonempty bounded minimizer set (including a unique minimizer).** A compact-sphere convexity argument is proved in the companion source.

The objective itself gives a useful auxiliary stability certificate. Global smoothness and the exact old-/new-metric splitting lead to a negative `sum eta m_i^2/D_i` drift, a martingale with second moment `O(log N)`, and a deterministic `O(log N)` curvature remainder. Doob's inequality yields

`E[max_(k<=N) (f(X_k)-f*)^2] = O(1+log^2 N)`.

The assumed objective-growth bound then supplies `E[max_(k<=N)||X_k-x*||^2] = O(1+log^2 N)`. This controls the **actual** nonnegative metric-reset debit `0.5 sum (D_(k+1)-D_k)||e_k||_coordinate^2`, and the frozen-SDE generator forcing is bounded by the usual self-normalized gradient sum. The final bound is

`E[f((1/N) sum_(k<N) X_k)-f(x*)] = O((1+log^2 N)/sqrt(N))`.

No bounded-iterate **assumption** and no projection are used. Thus the conclusion covers **all coupled convex objectives with bounded minimizer sets** that satisfy the separate smoothness, bounded-oracle and SDE-coefficient hypotheses. It does not automatically cover objectives with unbounded minimizer sets. A genuinely coupled example is `f(x)=sqrt(1+x^T H x)-1`, `H=[[2,-3],[-3,5]]` positive definite; it fails coordinatewise star-monotonicity at `x=(1,1)` but satisfies the new hypotheses.

**Reference:** `V9_STAGE2_OBSTRUCTION_RESOLUTION.tex`, Lemma `lem:automatic-growth`, Lemma `lem:objective-stability`, Theorem `thm:coupled-ada` and Remark `rem:coupled-example`.

### C. A true obstruction to a general bounded-iterate shortcut

Take scalar `f=0`, independent symmetric gradient samples `G_j=+/-1`, and diagonal primal AdaGrad with `D_0=delta>0`. Then `D_N^2=delta^2+N` and

`E X_N^2 = eta^2 sum_(j=1)^N 1/(delta^2+j) = Theta(log N)`.

Thus convexity and bounded gradient samples **cannot imply horizon-uniform second moments** of unprojected AdaGrad iterates. Because the objective gap is zero, this does **not** disprove an unrestricted objective-gap rate. It invalidates the particular missing-moment shortcut, not the research goal.

**Reference:** `V9_STAGE2_OBSTRUCTION_RESOLUTION.tex`, Proposition `prop:flat`.

## 3. Targeted audit of the previous Stage 2 rate-closure source

**Main structure checked:** the corrected-position momentum algebra, old/new metric discrepancy, raw-mean-square SDE Taylor defect, exact quadratic reset identity, bounded total variation of AMSGrad denominators, pathwise Gronwall for the energy ledger, scalar martingale maximal bound, and the final `S2/S1` accumulation. No blocking contradiction was identified in these checked steps. This remains a source-level mathematical check and **not** an adversarial independent proof certification.

**Confirmed source-level correction (minor notation, mathematically meaningful):** In the AMSGrad verification of `V9_STAGE2_RATE_CLOSURE_PROOFS.tex`, the sentence following the variation bound states, in effect, `|nu_(k,i)| <= c L_i h_(k-1)/delta_i`. The document had defined `nu` as the EMA **second moment**. The small quantity is the **position shift** `v_(k,i)=X_(k,i)-Z_(k,i)`, not the second-moment EMA. The intended estimate follows from `v_k=c a_(k-1) m_k`. Fix this symbol and its subsequent weighted sum before citing the proof. The companion note uses `q_k` instead to avoid the ambiguity.

**Check before promoting:** Independently recheck the discrete martingale maximal inequality and its constants; confirm all hypotheses of the bounded-metric transfer theorem when passing to debiased `htilde_k`; ensure time-zero conventions and maximum/bias-correction order match the stated algorithm. Do not claim an SDE weak-semigroup theorem based only on the local generator comparison.

## 4. Updated proof status of the four primary targets

| Target | Exact algorithm scope | Best currently supported result | Remaining scope limit |
|---|---|---|---|
| Diagonal **dual-averaging** AdaGrad | Augmented `(Y,Z)` recursion from original compensated source | Audited restricted rate `O(N^-1/2)` | Bounded coordinates; `delta_i^2 >= 2 L_i^2` |
| **Primal** diagonal AdaGrad | Current-gradient denominator, unprojected | `O((1+log N)/sqrt N)` under coordinatewise alignment; **new** `O((1+log^2 N)/sqrt N)` for coupled objectives under linear objective-growth and smoothness | Unbounded-minimizer-set case not proved without extra growth/error-bound structure |
| AMSGrad **without** momentum | Unprojected, bounded nondecreasing regularized metric, fixed `beta2` | Candidate `O((1+log N)/sqrt N)` from rate-closure source | Independent adversarial audit, exact convention restrictions |
| AMSGrad with **fixed** momentum | Unprojected, fixed `beta1,beta2`, no pathwise bounded-iterate assumption; both uncorrected and newly specified bias-corrected variant | Candidate `O((1+log N)/sqrt N)` | Not a projected online-regret or unbounded-noise theorem; independent audit pending |

The projected primal AdaGrad bounded-domain result from the previous source remains a separate, expressly **modified algorithm**, not a solution to the unprojected objective.

## 5. What is still open, and what not to claim

1. The central unproved target is **unprojected, noncoercive, coupled-convex primal AdaGrad** under only the original bounded-coordinate-oracle and global SDE-coefficient assumptions. The present proof cannot eliminate its weighted geometry-reset budget without either a different potential, a distinct state-specific growth estimate, or a genuine counterexample. *Do not delete this obligation or label it false.*
2. The current general theorem is a generator-to-discrete envelope with exact nonsmooth resets. It is **not yet** the original stronger single whole-window V7/V8 stochastic-flow comparison for the augmented nonsmooth state.
3. The bias-corrected algorithm theorem covers the **specific** maximum-after-debiasing convention. Maximum-before-debiasing need not preserve monotonicity of the resulting denominator and requires separate analysis.
4. These are source-level **candidate** results pending an independent adversarial audit, especially the fixed-momentum result. Neither successful compilation nor this audit is formal certification.

## 6. Relevant contemporary literature (comparison only)

- Ou and Wang, *Revisiting AdaGrad in Stochastic Convex Optimization: Last Iterates, High Probability, and Lower Bounds* (arXiv:2609.32729, 26 September 2026), https://arxiv.org/html/2609.32729. The paper distinguishes lower bounds for *last iterates* and for *average iterates*, bounded variance vs sub-Gaussian noise, and bounded vs unbounded trajectories. These results do not imply that our precise stronger bounded-oracle theorem fails, and cannot replace a proof of its remaining gap.
- Besançon and Le, *On the Iterate Convergence of AdaGrad for Generalized Smooth Convex Optimization* (arXiv:2608.00482, August 2026), https://arxiv.org/abs/2608.00482. This concerns sequential convergence conditions and does not itself certify our nonasymptotic stochastic rate.
- AdaGrad classical background: Duchi, Hazan and Singer, *Adaptive Subgradient Methods for Online Learning and Stochastic Optimization*, JMLR 2011. Be careful about projected online regret versus an unprojected fixed stochastic objective.

## 7. Recommendation for the next chat and repository checkpoint

Archive the new companion `.tex`, its compiled `.pdf` optionally, this `.md` audit and the new chat handoff below under `V9/research/` in a **fresh branch from current `main`**. Do not modify `V9/main.tex` until mathematical integration is explicitly requested; do not modify V7, V8 or Lean. Make the one-symbol correction in the preceding *candidate* research note only if preserving source provenance and explicitly recording the change. The original `original_sources/` must remain immutable. Use a normal PR to merge, then record the commit SHA and start a new chat using `V9_NEXT_CHAT_HANDOFF_2026-10-22.md`.

**Pro budget:** No Pro request needed simply to commit these candidates. A single well-scoped independent Pro attack is best reserved for the consolidated theorem and AMSGrad proof before the manuscript asserts those rates.
