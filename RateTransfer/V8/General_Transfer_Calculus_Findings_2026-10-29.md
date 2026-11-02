# General rate-transfer calculus: research findings

**Date:** 29 October 2026  
**Status:** New standalone *source-level research manuscript*, 16 pages. All mathematical proofs and literature comparisons require independent audit. No GitHub files changed.

## Scientific assessment

The best framework is a *typed mechanism calculus*, not a universal Euler approximation of the whole augmented optimiser. Preserve the actual coupled sampled transition. Choose the reference continuous generator for calculable Lyapunov dissipation. Use one of four primitive compatibility libraries to pay for generator/semigroup error: (J) jump Ito/Bregman rules; (P) fast-memory Poisson normal forms; (M) monotone matrix/Loewner secants; and (B) nonnegative reserves plus signed budgets. Do not conflate an **observable-local** identity, an **O(h) slow-window** weak comparison, an **O(h²) corrected slow-window** comparison, and a **rate-relative** contraction test.

## New results proved in the source draft

1. **Nonlocal chain/composition rule** for jump-diffusion generators and literal kernels, with the jump Bregman remainder present explicitly. Works with order-one memory resets, unlike a global Taylor expansion.
2. **Exact Poisson-coordinate normal form** for the joint fast-memory/slow-sample kernel, retaining same-sample dependence. For Y_k = X_k+h u_{X_k}(Z_k), the increment is averaged drift + an exact martingale difference + a bounded O(h²) correction. Includes a strong sufficient Dobrushin condition for a bounded parameter-Lipschitz corrector (continuous EMA often needs weighted Wasserstein instead).
3. **General C² weak fixed-slow-time O(h) comparison** for slow terminal observables and accumulated costs; does not identify the correct fluctuation covariance.
4. **Exact stationary effective covariance/Green–Kubo formula**, including temporal memory correlations. A two-state example has effective variance c²(1+rho)/(1-rho), not c².
5. **Second-order local Poisson–Ito modified SDE** with explicit covariance A_eff and drift correction c_mod = pi E[D_xu_x(Z')F] - (D bar b)bar b/2. Needs an additional Poisson solution and stronger smoothness assumptions.
6. **Genuine second-order fixed-window O(h²) corrected weak comparison** for slow terminal tests, using time-dependent backward SDE tests and a second Poisson equation. Explicit O(h) endpoint corrections remain indispensable; it does not assert raw O(h²) weak accuracy.
7. **Genuine corrected O(h²) mixed endpoint-plus-running-cost result**, via augmented accumulated-cost state. The modified cost includes the left-endpoint quadrature term -h (bar b · grad r)/2.
8. **General nonconvex stationarity rate:** O(1/(Nh)+h+delta²) under lower bounded smooth f, bounded derivatives and mean-field alignment; O(N^-1/2) with h~N^-1/2 if delta=0.
9. **Relative fast-memory geometric transfer:** under much stronger multiplicative vanishing of the noise and Poisson corrector at equilibrium, a single quadratic Ito identity yields geometric mean-square convergence without assuming uniform-in-time state moments. This is not an automatic proof of SAGA because the stale table can be nonzero at x=x*.
10. **Negative theorem:** a naive Poisson continuous-time embedding of an order-one fast reset cannot give an o(1) one-step full-augmented-state weak comparison on all fast-state tests. Reference/process existence, relative weights and test-class regularity must be separate gates.

## Earlier results inherited, not rediscovered

The 26 October transfer-calculus report already contained the one-sided reserve/compiler theorem, signed budgets, product and chain rules for diffusion generators, matrix *dual averaging* resolvents, and mixed-window Duhamel. Those components remain useful but are **not new proofs** here. The standalone SAGA and Shampoo results supply, respectively, a coupled stale-table Lyapunov and a Loewner/tensor secant. The present note does not fully derive the five applications from a single primitive theorem.

## The precise audit boundaries

- **Poisson regularity:** uniform contraction and parameter derivatives can fail for practical continuous EMA unless recast in weighted Wasserstein norms; do not infer bounds merely from mixing at fixed x.
- **Second-order window:** requires uniform backward-SDE time/space derivatives and a smooth bounded time-dependent second Poisson solution. These are explicit extra analytical assumptions, not verified for all optimizers.
- **Modified diffusion:** A_eff must admit a regular square-root factor; statewise positive semidefiniteness alone does not guarantee global Lipschitz square roots.
- **Rate-to-algorithm:** check alignment and relative-noise hypotheses for the *actual* averaged normalized/recursive gradient, including sample sharing.
- **Stability:** boundedness/coercivity or localisation is separate. Do not assume global state moment bounds as a hidden prerequisite and then declare stability proved.
- **Novelty:** perturbed-test-function Poisson methods, Green–Kubo covariance, and Markovian SA theory are classical. The potential contribution is a concise compositional optimizer-facing calculus and its exact error-type discipline. A proof-length improvement and substantive novelty have not been benchmarked.

## Reproducible check

`python verify_general_calculus.py` validates the exact two-state Poisson/corrector identities, an effective long-run covariance, O(h) weak slow windows, a second-order local residual O(h³), and an exact (non-Monte-Carlo) characteristic-function check of the corrected O(h²) whole-window boundary formula. These numerical checks cannot certify the general theorems.

## Recommended next research milestone

**Relative second-order backward transfer for a composite Lyapunov energy.** Derive a criterion in which the jump/Poisson/matrix budgets control their own state-relative defect, and apply the criterion to SAGA's coupled table energy and one matrix-adaptive model. This would close the most important remaining gap between a weak window comparison and a rate-bearing convergence theorem. Separately, verify a uniform weighted-norm fast-kernel theorem to handle RMSProp's continuous EMA and mixed scaling beta_h→1.