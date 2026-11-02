# Relative and compositional SDE rate transfer: research findings

**Date:** 29 October 2026. **Status:** Standalone mathematical source-level research note, 14 pages; **independent mathematical audit pending**. **No GitHub changes**. This does not supersede `V8/main.tex` or the 26 October and 29 October transfer-calculus research documents.

## The results that closed

1. **Relative reserve–corrector compiler.** If the continuous generator contracts a nonnegative Lyapunov function and produces a nonnegative reserve, the discrete generator defect can be charged against that reserve and a correctly discounted nonnegative corrector. This yields exact geometric contraction of the corrected energy, with an explicit penalty if a corrector is added without paying its own contraction. The algebra is a relative refinement of the already-present 26 October budget compiler rather than a wholly new discovery.
2. **Lyapunov-weighted/Doob transform.** Conjugating the semigroups by a positive energy turns state-relative errors into ordinary errors of a killed, weighted Markov semigroup. For a jump diffusion the transformed jump rate is multiplied by the exact ratio `W(new)/W(old)`; one cannot replace it by a derivative. The h-transform is classical, but useful here as a systematic proof interface.
3. **Relative backward mixed-window theorem.** An explicit `O(h^(1+alpha) W)` defect on *backward Lyapunov/cost tests*, together with `Q^k W <= M_T W`, yields `O(h^alpha W)` for the genuine endpoint-plus-accumulated-cost window. A time-dependent `h C_t` corrector yields an analogous result; `C_t` must itself be relatively bounded by `W`. Conditions on all backward tests are **not** consequences of one scalar generator estimate and must be independently verified.
4. **Simpler calculus rules.** Concave coordinatewise monotone functions commute with Markov contraction in the correct one-sided sense by conditional Jensen alone (no higher derivatives); positive Metzler small-gain reduces coupled Lyapunov synthesis to linear feasibility; the exact product/jump bracket and deterministic matrix-switch identity retain joint-sample correlations.
5. **Fast-memory Poisson occupation/resolvent rule.** If a positive kernel `K` has a Lyapunov contraction `K A <= rho A` and the conditional variance is `v <= c A`, then the discrete infinite occupation series `sum K^j v` equals the continuous Poissonized occupation integral `int exp[t(K-I)]v dt`. The identity follows from the Gamma integral of the Poisson series. For Lipschitz slow-time weight, **finite-window** variance-budget discrepancy is `O(h^3 A) + O(h^2 exp[-(1-rho)T/h] A)`—so it is relative `O(h)` to a natural `h^2 A` memory energy. This is a project-level reusable lemma assembled from classical stochastic-process operations; research novelty is not asserted.
6. **Genuinely verified *relative fixed-window* and mixed cost application.** For a linearly dissipative slow variable driven by centered, same-mark fast-memory noise, with an autonomous contracting fast kernel, a real diffusion + Poisson-jump reference satisfies `|Q_h^(T/h) W_h - P_T^h W_h| <= C_T (h+exp[-(1-rho)T/h]) W_h`. The corresponding **mixed endpoint + accumulated squared-position cost** has the same relative order. The reference has a geometric contraction, which the genuine window comparison transfers by **block restarting**. This is a fully specified and proved (at source level) nontrivial fast-memory class; it is **not** the complete nonlinear SAGA algorithm.
7. **Exact frozen-table sample-sharing illustration.** Selecting a single index to update a fast gradient table and using that *same index* to produce the slow centered increment satisfies the theorem, with `rho=1-1/m`, `c=1`, and a memory weight `kappa=4m`. Sample independence is not presumed.
8. **SAGA local relative-generator rule.** The general smooth strongly convex SAGA generator identity has a reserve sufficient to pay its `h ||grad f||^2` discrete defect. For `W=||x-x*||^2+kappa*m*h^2*A*`, kappa>2, `h <= 1/((5+2*kappa)L)` gives a geometric rate `min(mu,(kappa-2)/(kappa*m*h))`; the familiar kappa=4 recovers the previous `1/(13L)` theorem. This is a short use of the reference generator plus a reusable reserve rule, not a *genuine* nonlinear full-window comparison.

## An important counterexample, not a successful extension

For **literal** two-component SAGA on the globally smooth strongly convex objective with identical component gradients

`q_i(x)=mu*x+epsilon*x^3/(1+x^2)`,

start at `x=0`, gradient table `a=(A/h,-A/h)`, and use the original Gaussian-position + independent-Poisson-table hybrid. At a fixed slow time T, both models converge in second moment to deterministic gradient flow started from a *random fast-layer displacement*. The discrete displacement has `E Z_d^2 = 3A^2/2` and `E Z_d^4 = 75 A^4/8`, while the Gaussian-hybrid displacement has `E Z_c^2 = 3A^2/2` but `E Z_c^4 = 21 A^4/2`. A nonlinear flow detects the fourth-moment discrepancy. In particular,

`(Q_h^(T/h) W_h - P_T^h W_h)/W_h(initial)` tends to

`[9 epsilon/(64 mu)] exp(-2 mu T)(1-exp(-2 mu T)) A^2 + O(A^4)`,

**not zero** for sufficiently small fixed A. Thus there is no **uniform** `O(h^alpha W_h)` vanishing relative weak comparison for this Gaussian hybrid over arbitrary augmented initial tables. This does not invalidate its SAGA **local generator rate theorem**. The initial gradient table `a=O(1/h)` is a valid but very stale state and is essential to the obstruction.

The note proposes the **same-index marked-jump/continuous-drift** reference

`L f = -<q(x),D_x f> + 1/(m h) sum_i [f(x-h xi_i(x,a),R_i a)-f(x,a)]`,

which preserves the discrete fast-layer *joint law* and has exactly the same quadratic-energy generator as the original hybrid. **A vanishing relative nonlinear full-window comparison for this alternative is an OPEN research target**, not a claim of the manuscript.

## How the rules shorten proofs

- **Lyapunov rate only:** use reference Itô/jump Itô to get `L W`; compute one exact conditional quadratic or matrix-secant defect; charge the defect to the reference's reserve; iterate. No backward stochastic flow is necessary.
- **True finite window:** normalize tests by W, use the exact mixed Duhamel identity, and verify either a backward-test local defect or the fast resolvent budget. The latter avoids a step-by-step Taylor analysis of order-one refresh jumps.
- **Coupled energies:** use positive small gain and/or concave Jensen rather than hand-tuning a new nonlinear Lyapunov inequality for every combination.
- **Matrix metrics:** use the exact Loewner switch rule plus a single source-level matrix-function secant lemma, rather than repeated bespoke coordinate expansions.
- **Same-sample updates:** always use the joint mark / marked-jump bracket; do not factor the kernel into independent noises.

The shared library proof has its own cost; we have **not yet measured a net proof-length improvement across all five optimizer notes**. In the linear seed case a direct discrete second-moment argument is still short, so the main value is reusability and the ability to add distinct continuous processes and mechanisms without another long special-purpose proof.

## Numerical verification (not proof)

- `verify_relative_calculus.py`: exact finite-state occupation resolvent, one-model relative terminal windows under varying h, same-mark table refresh, exact fourth moments; includes the very stale table scaling.
- `verify_mixed_relative.py`: exact finite-dimensional endpoint + running-cost comparison without Monte Carlo; confirms O(h) relative scaling.
- `test_nonlinear_boundary.py`: deterministic numerical quadrature for the fast-layer distribution (continuous law is the convolution of Laplace variables with scales A/sqrt(2) and A/2) and numerical gradient-flow integration; confirms the predicted small-A coefficient.
- `saga_operator_audit.py`: exploratory exact operator comparison on quadratic SAGA, **not a general nonlinear SAGA proof**.

## Audit and remaining mathematical obligations

All results need an independent mathematical audit. In particular, re-derive the SAGA nonlinear fast-layer L2 convergence/localisation, which is more delicate than the finite-state resolvent theorem; verify the weighted h-transform domain/nonexplosion assumptions; and audit the corrected mixed Duhamel signs. Then pursue the **marked-jump SAGA** weighted backward estimates and a genuinely noncommutative relative-window application, using the present calculus with no unverified optimizer-specific theorems assumed. 