# AdamW: epsilon-uniform first-order transfer — status and remaining issues

**Date:** 29 October 2026  
**Scope:** standalone V8 research note; no edits to `V8/main.tex`, `V9/main.tex`, root TODO, or existing application proofs.  
**Research status:** substantial *source-level proof candidate*. **Not independently mathematically audited, refereed, or Lean-verified.** Do not cite it as an established theorem or make a novelty/priority claim without further checks.

## Artifacts

- [LaTeX](AdamW_Epsilon_Uniform_Transfer.tex) — `AdamW_Epsilon_Uniform_Transfer.tex`
- [Compiled 18-page PDF](AdamW_Epsilon_Uniform_Transfer.pdf) — `AdamW_Epsilon_Uniform_Transfer.pdf`

## Results claimed in the current draft

- Literal AdamW with fixed `beta_1, beta_2`, zero-initialised EMAs, **exact bias correction**, common-sample first/second-moment normalisation and decoupled weight decay.
- The deterministic EMA cone `beta_1^2 < beta_2` bounds the normalised output independently of `epsilon`, including `epsilon = 0`.
- For bounded additive, independent-in-time noise with bounded scalar marginal densities and sufficient density regularity, retained observations give inverse moments and an **epsilon-uniform bounded, parameter-Lipschitz first Poisson corrector**. A bounded-variation density extension is argued in the draft.
- A proposed exact corrected recursion with an `O(eta_n^2)` remainder uniform over `0 <= epsilon <= epsilon_0` for harmonic stepsizes; first-order fixed slow-time windows with `O(eta_m)` weak error and high-probability tracking.
- Proposed last-iterate `O(1/n)` loss and distance rates for a coupled log-cosh objective with symmetric additive noise, including **zero weight decay** and **zero normalisation offset**, plus a positive-decay coupled quadratic application, nonconvex stationarity bounds and a constant-stepsize error floor.
- These are **not** statements for general unbiased or heavy-tailed gradient noise, horizon-varying beta parameters, or constants uniform as `beta_2 -> 0`.

## Essential if the work is used in a paper (verification, not an extension)

- [ ] Independently check the centred stationary coupling and parameter-Lipschitz Poisson series, including inverse-moment dominators, differentiation in the frozen mean, the first two kernel terms, and the claimed `BV` noise-density extension.
- [ ] Re-derive the exact corrected AdamW recursion **with signs, sample sharing, burn-in/bias corrections, changing stepsizes and arbitrary initial states**. Check uniform bounds on *both* the martingale innovation and the transport residual.
- [ ] Check the Lyapunov bootstrap and exponential-weight finite-time bound, especially the return from corrected to physical iterates and the localisation/saturation argument in the coupled quadratic.
- [ ] Independently verify the fixed-window `C^2` backward-ODE test assumptions, SDE-existence caveat, high-probability martingale estimate and simultaneous `epsilon = 0` quantifier.
- [ ] Check exact theorem scope and related-work priority against established AdamW and Markovian stochastic-approximation literature. Numerical tests may catch errors but are **not** proof certification.

## Optional future extensions — not blocking the first-order programme

- [ ] **Second-order/covariance-sharp transfer:** add a second Poisson corrector for the centred order-`eta^2` drift and `DD^T - A_epsilon`, and track the time-dependent learning-rate and endpoint terms. Only then attempt an `o(eta_m)` corrected window or exact asymptotic `1/n` covariance/CLT constant. **This is the principal mathematical extension**, not necessary for an order-only first-order theorem.
- [ ] Relax additive, bounded, regular-density noise to more general state-dependent, discrete, unbounded or heavy-tailed gradient oracles; replace symmetry/alignment where possible.
- [ ] Investigate alternative hyperparameter regimes: `beta_1^2 >= beta_2`, parameters approaching one with `n`, or rates uniform near a degenerate second-moment memory.
- [ ] Establish unsaturated global stability for unbounded-gradient quadratics without positive weight decay; improve dimension and hyperparameter dependence of the constants.
- [ ] Add reproducible scalar/matrix numerical diagnostics and selected formalised filter/corrector identities if we revisit the project.

## Known limits and obstructions

- The draft's smooth-noise `epsilon`-uniform argument **does not** imply uniformity in `beta_1, beta_2`, noise concentration or dimension.
- The draft gives a counterexample for `beta_2 = 0 < beta_1`: a normalised update can have an expectation diverging like `log(1/epsilon)`, even with smooth noise. This rules out blanket epsilon-uniform statements in that regime.
- A separate sign-normalisation example shows that unbiasedness alone does not imply the positive averaged-gradient alignment used for objective rates.
- A first-order `O(eta_m)` weak-window comparison **does not** identify the leading diffusion covariance constant; no covariance-sharp/second-order claim is made.

**Decision / priority:** Archive the first-order result as a standalone working research contribution. Independent proof audit is a publication gate. All further mathematical extensions above are **optional** unless we choose to reopen this work; do not automatically promote them to the project's main TODO list.
