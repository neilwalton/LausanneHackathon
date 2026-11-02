# Z43 RMSProp: SDE rate-transfer research checkpoint

**Date:** 29 October 2026  
**Repository context:** `neilwalton/SGD_SDE`, `V8` and `lean/docs/zoo`, but **no GitHub files were modified**.  
**Status:** **Restricted source-level research success; independent mathematical audit pending.** The general fixed-beta unbiased-oracle problem has a rigorous obstruction, not a universal successful theorem.

## Precise algorithm

The main manuscript analyses the uncentred, zero-first-momentum, current-sample RMSProp recursion

\[
G_{k+1}=\nabla f(X_k)+\xi_{k+1},\quad
V_{k+1}=\beta V_k+(1-\beta)G_{k+1}^{\odot2},\quad
X_{k+1}=X_k-\eta_k\frac{G_{k+1}}{\sqrt{V_{k+1}+\varepsilon}},
\]

where division and square root are coordinatewise, `0 <= beta < 1`, `epsilon > 0`, fresh noise is independent of the past, but the **same gradient sample** updates the denominator and parameter. Noise is IID centred bounded additive, the smooth objective has bounded globally Lipschitz gradient, and the previous EMA is kept in a deterministic compact box. The paper explicitly distinguishes PyTorch's `sqrt(v) + epsilon` convention, for which the Poisson regularity claims are **not** asserted.

## Results and mathematical evidence

| Result | Status | Exact scope and interpretation |
|---|---|---|
| Wrong-sign normalized drift, no minimizer convergence | Source-level proof | `f=log cosh`, asymmetric centred two-point noise `{100,-1}`; every fixed `beta<1`; no a.s. convergence to zero with nonsummable, square-summable deterministic steps |
| EMA two-cycle and non-telescoping positive metric variation | Exact calculation | Alternating squared gradient input; shows why AMSGrad's monotonicity budget fails |
| Symmetric-noise drift alignment | Source-level proof | Coordinates have symmetric marginals; global lower slope `c=epsilon/(epsilon+M^2)^(3/2)`; cross-coordinate independence **not** required |
| General asymmetric-noise bias modulus | Source-level proof | Normalized drift bias at zero <= `(1-beta) sqrt(d) S^3/(2 epsilon^(3/2))`; squared gradient norm rate incurs floor `O((1-beta)^2)` |
| Local covariance-matched SDE Lyapunov and mixed comparison | Source-level proof | Continuous position SDE with frozen old EMA, then exact joint same-sample EMA reset; explicit `O(eta^2)` endpoint-plus-running-cost defect |
| Smooth nonconvex stationarity | Source-level theorem | Fixed beta with symmetric bounded additive noise: weighted expected `||grad f||^2` is `O(N^-1/2)` with horizon-constant `eta~N^-1/2` |
| General centred-noise stationarity | Source-level theorem | `O(N^-1/2)+O((1-beta)^2)`; tuning beta=1-N^-1/4 recovers `O(N^-1/2)` (for the inside-root denominator) |
| Convex averaged objective gap | Source-level theorem | `O(N^-1/2)` under **coordinate sign coherence**, including separable convex objectives; exact Gaussian-semigroup equality for the squared-distance test |
| Local PL rate | Source-level corollary | `O(1/N)` for harmonic steps if the **actual iterates** remain in a local PL region; explicit nonvacuous `log cosh` symmetric-noise example |
| Frozen-EMA invariant law and Poisson solution | Source-level proof | Unique fast invariant EMA under synchronous contraction; explicit uniformly bounded Lipschitz Poisson series with nonmonotone signed correction |
| Green–Kubo/Poisson covariance | Source-level proof | Exact stationary asymptotic covariance identity for sums of frozen-filter normalised updates |
| Genuine fixed slow-time whole-window comparison | Source-level theorem | Moving actual RMSProp slow variable compared with Poisson-corrected continuous SDE, `O_T(sqrt eta)` at fixed beta; terminal + accumulated Lipschitz observables |
| Second-order functional CLT / `O(eta)` weak window comparison | **Open** | The `O(sqrt eta)` window theorem alone does not uniquely identify second-order diffusion, or give a rate via uniform restarting |
| Independent proof certification / Lean formalisation | **Not done** | Numerics and internal proof review are not independent certification |

The novel *candidate mechanism*, rather than a new rate order, is a **filter-reset calculus**: the position observable `f` makes arbitrary nonmonotone EMA resets free in a local SDE Lyapunov certificate; the Poisson equation compensates for rapid metric changes over fixed slow-time windows.

### Central alignment inequality

Let `M=B+S`, `Q=sqrt(d) M/sqrt(epsilon)`, and `c=epsilon/(epsilon+M^2)^(3/2)`. For the conditional normalized drift `q(x,v)=E[Z(x,v,xi)]`,

\[
\langle \nabla f(x),q(x,v)\rangle
\ge c\|\nabla f(x)\|^2
- D_\beta\|\nabla f(x)\|,
\quad D_\beta=\frac{\sqrt{d}(1-\beta)S^3}{2\varepsilon^{3/2}}.
\]

The bias term vanishes exactly if all coordinate noise marginals are symmetric.

### Signed Poisson corrector

For frozen `x`, let `Q_x` be the exact random EMA-refresh operator, `pi_x` its invariant law, and `b_x(v)=E[Z(x,v,xi)]`. Define

\[
u_x(v)=\sum_{j\ge0}(Q_x^j b_x(v)-\pi_x b_x),\qquad
u_x-Q_xu_x=b_x-\bar b(x).
\]

Then `Y_k=X_k-eta u_{X_k}(V_k)` has conditional drift `-eta bar b` plus an **exact martingale difference** and bounded `O(eta^2)` remainder. The quadratic variation of that martingale defines a canonical long-run frozen-filter covariance. This leads to a true fixed-window `O(sqrt eta)` slow-state comparison, not a full-augmented-path weak theorem.

## Context and limitations

1. **No unconditional fixed-beta theorem.** The explicit bounded-oracle wrong-sign example prevents such a statement, even for a strictly convex objective with a unique minimum.
2. **The main positive theorem requires symmetry, or accepts a bias floor.** This assumption is stronger than generic unbiased stochastic gradients. General oracle noise with state-dependent laws, heavy tails or unbounded gradients is not covered.
3. **Continuous comparison is different from original primitive V8.** The EMA has order-one jumps. The local theorem freezes `v` only inside each SDE step, while the whole-window theorem replaces the fast filter by its Poisson-corrected averaged drift and covariance.
4. **Harmonic PL results are local.** Global bounded gradients and global strong convexity on `R^d` are incompatible. The actual trajectory must remain inside a PL region, and the note proves a trapped one-dimensional `log cosh` example.
5. **Full covariance CLT is open.** The stationary covariance calculation is exact, but the `O(sqrt eta)` comparison with the corresponding SDE is only a first-order fixed-window estimate; uniqueness of a fluctuation-level diffusion limit needs more work.
6. **No advantage over direct descent automatically follows.** The classical discrete smoothness inequality is shorter for the local stationarity rate. Potential value is the reusable mixed SDE certificate, exact quadratic Gaussian transfer and the fast EMA Poisson calculus.

## Numerical checks, not proofs

`verify_rmsprop.py` checks the wrong-sign inequality over previous EMA states and multiple fixed beta values, 100,000 random symmetric alignment instances, 50,000 exact linear-EMA Poisson identities, the alternating EMA two-cycle and empirical nonlinear symmetric RMSProp stationarity. `verify_window.py` compares nonlinear RMSProp with the frozen-filter averaged ODE for a fixed slow window; the empirical terminal error decreases at a rate consistent with the theorem's `sqrt(eta)` upper bound. The **analytical theorem does not rely on these simulations**.

## Independent audit priorities

- Recompute the two-point counterexample's normalized drift for all reachable `v`, and check the martingale-series contradiction carefully.
- Check both derivative bounds for `psi_v` and the uniform asymmetry estimate, especially the near-zero epsilon and beta-near-one regimes.
- Verify the local SDE's Hilbert–Schmidt covariance factor, Itô generator, exact same-gradient timing and the endpoint-plus-cost `O(eta^2)` comparison.
- Check that convex objective gaps use only **sign-coherent** gradients; for a general nonseparable convex function the relevant distance-dot-normalized-gradient expression need not be nonnegative.
- Verify the Poisson corrector `u_x` via the stationary coupling and the jointly Lipschitz derivative calculation; check that constants remain independent of `eta` when beta is fixed but can blow up as beta approaches one.
- Check the sign and filtration of the corrected martingale increment, the exact long-run covariance identity and the Grönwall/Doob fixed-window bounds.
- Check exact RMSProp software implementation conventions before generalizing beyond the present inside-root/uncentred/no-momentum variant.
- Audit novelty relative to existing 2024–2025 RMSProp convergence results; do not claim the rate order is new.

## Suggested Algorithm Zoo record, if the author requests a GitHub update

**Z43 RMSProp — source-level restricted successful application, independent audit pending.** Exact fixed-beta symmetric-additive-noise nonconvex stationarity and sign-coherent convex rates, an explicit general asymmetric bias floor/no-go example, and a Poisson-corrected `O_T(sqrt eta)` slow-time SDE window comparison. No claim of general fixed-beta unbiased-oracle convergence, full augmented weak approximation, or Lean theorem. Keep `math_evidence=incomplete` and `lean_status=not_started` until the independent audit and Lean work actually occur.

## Literature orientation

- Tieleman and Hinton (2012), original RMSProp lecture.
- Zhou et al. (TMLR 2024), *On the Convergence of Adaptive Gradient Methods for Nonconvex Optimization*.
- Zhang, Zhou and Zou (TMLR 2025), *Convergence Guarantees for RMSProp and Adam in Generalized-smooth Non-convex Optimization with Affine Noise Variance*: https://arxiv.org/abs/2404.01436
- Surendran et al. (NeurIPS 2024), *Non-asymptotic Analysis of Biased Adaptive Stochastic Approximation*: https://arxiv.org/abs/2402.02857
- Li, Dong and Lin (JMLR 2025), *On the O(sqrt(d)/T^(1/4)) Convergence Rate of RMSProp and Its Momentum Extension Measured by l1 Norm*: https://www.jmlr.org/papers/v26/24-0523.html
- PyTorch RMSProp implementation: https://docs.pytorch.org/docs/stable/generated/torch.optim.RMSprop.html

No repository writes were performed in this investigation. The LaTeX PDF, numerical scripts, findings and audit checklist form a self-contained local checkpoint.
