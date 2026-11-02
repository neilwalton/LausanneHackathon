# RMSProp fast-filter transfer: independent audit checklist

The companion 13-page LaTeX research manuscript is a **source-level mathematical draft**, not independent certification or Lean verification. Check the following independently before marking Z43 as audited.

## A. Model and obstruction

- [ ] Confirm epsilon placement, update order and the fact that the same `G_{k+1}` updates `V_{k+1}` and `X_{k+1}`.
- [ ] Confirm the asymmetric `{100,-1}` noise is centred and the expected normalized gradient is negative at `x=0` for every fixed `beta<1`, `epsilon>0`, uniformly over the reachable compact EMA interval.
- [ ] Check the almost-sure nonconvergence argument under `sum eta=infinity`, `sum eta^2<infinity`, including martingale-series convergence; ensure it only rules out convergence to the true minimiser, not existence of some other limit.

## B. Local transfer

- [ ] Verify derivative lower/upper bounds for the sample-normalized `psi_v` and the skewness/bias modulus.
- [ ] Verify covariance factor construction for arbitrary bounded additive noise as an `L^2(rho)` Hilbert–Schmidt operator and strong solvability of the frozen-`v` SDE.
- [ ] Independently recompute the Itô generator, generator-forcing estimate, Gaussian weak comparison, and mixed running-cost quadrature.
- [ ] Confirm that the resulting convergence bounds apply to the **literal EMA reset** and do not silently substitute the old denominator.
- [ ] Check horizon-tuned `beta_N`, the `O((1-beta)^2)` bias floor, and nonconvex stationarity constants for dimension dependence and epsilon dependence.
- [ ] For the convex objective bound, check separability/sign coherence and exact second-moment SDE endpoint identity.
- [ ] For the harmonic PL rate, verify the actual bounded invariant region, the local PL inequality and the induction constants; rule out an impossible global bounded-gradient/global-strong-convexity combination.

## C. Fast EMA and whole-window transfer

- [ ] Verify the invariant law of the frozen EMA and synchronous `beta^n` contraction.
- [ ] Verify the Poisson-series convergence and `u-Q u=b-bar b` with **the correct sample order**.
- [ ] Independently check the `x`-Lipschitz proof for the Poisson corrector; especially note that bounds on `Q_x^j b_x` and `pi_x b_x` separately do **not** suffice without centering.
- [ ] Verify `Y_k=X_k-hu_{X_k}(V_k)`, the martingale increment `Z+u(V^+)-u(V)-bar b`, its sign, boundedness and `O(h^2)` remainder.
- [ ] Verify the stationary Poisson long-run covariance identity and Hilbert–Schmidt factor for the homogenized diffusion.
- [ ] Check the `O_T(sqrt h)` entire slow-window bound via Doob and Grönwall, and that the constant is independent of `h` only for **fixed beta**.
- [ ] Do not claim a functional CLT or `O(h)` weak window approximation without the additional quadratic-variation averaging proof.

## D. Scientific value and external literature

- [ ] Compare rate orders, assumptions and constants with 2024–2025 RMSProp literature; do not claim novelty of ordinary `O(N^-1/2)` smooth stochastic stationarity.
- [ ] Compare the proposed fast-filter Poisson rule with existing Markovian stochastic approximation/averaging and normalised-gradient analyses.
- [ ] Explicitly record the difference between the inside-root and outside-root epsilon variants, and exclude momentum, centered RMSProp, Adam and AdamW.
- [ ] Keep Lean proof status as `not_started`; do not silently promote a source-level draft to fully verified.

**Pending independent decision:** either accept restricted Z43 as a successful source-level research application with named proof conditions, or identify a blocking mathematical step and amend the proof before integration. No GitHub changes authorised by this checklist.
