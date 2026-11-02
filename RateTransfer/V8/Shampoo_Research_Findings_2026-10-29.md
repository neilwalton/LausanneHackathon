# Z47 Shampoo: tensor SDE rate-transfer research checkpoint

Date: 29 October 2026.  Repository target: `neilwalton/SGD_SDE`, `V8/`.

**Status: successful at restricted source-level research scope; independent mathematical audit pending.** No GitHub changes have been made during this research task. Do not update the Algorithm Zoo's `lean_status` or `last_verified_commit` from this checkpoint alone. Existing `V8/main.tex` and V9 sources are untouched.

## Exact algorithm covered

For the original Gupta--Koren--Singer (2018) matrix Shampoo, with gradients observed **before** updating both accumulators,

- `L_k = L_(k-1) + G_k G_k^T`, `R_k = R_(k-1) + G_k^T G_k`;
- `X_(k+1) = X_k - eta L_k^(-1/4) G_k R_k^(-1/4)`.

The base theorem is unprojected, with a **separately assumed** pathwise comparator radius `||X_k - X*||_F <= D`. It is valid for general differentiable convex objectives with conditionally unbiased stochastic gradient samples, not just quadratics. A separately specified weighted-metric-projected variant on a bounded convex domain satisfies the radius condition automatically. EMA, weight decay, grafting, inexact matrix roots, and nonconvex objectives are **not** covered.

The theorem also extends to order-`q` tensor Shampoo, with mode Gram matrices `S_(j,k)=S_(j,k-1)+G_(j,k)G_(j,k)^T` and preconditioning operator `H_k= tensor_j S_(j,k)^(a_j)` for `a_j>=0`, `sum_j a_j=1/2`. Standard Shampoo has `a_j=1/(2q)`.

## Main result and exact inequalities

Write `H_k` for the positive definite Kronecker metric on vectorized tensors, and define

`Psi(S) = 2 sum_j a_j tr sqrt(S_j)` and

`B_D(S) = D^2 tr(H(S)) / (2 eta) + eta Psi(S)`.

The new-point **rank-free tensor secant inequality** is

`<G, H(S+)^(-1) G> <= 2 (Psi(S+) - Psi(S))`,

where `S_j+ = S_j + G_(j)G_(j)^T`. For matrices this is

`tr[G^T L+^(-1/4) G R+^(-1/4)] <= (tr sqrt(L+) - tr sqrt(L)) + (tr sqrt(R+) - tr sqrt(R))`.

The proof does **not** assume that matrix accumulators at successive times commute. Its two ingredients are: (1) a Loewner weighted AM--GM inequality for the commuting tensor mode operators **at the same time**; (2) the supporting-plane inequality for concave `tr sqrt(S)` at the **new** matrix. An exact metric-switch identity keeps the negative inverse-metric switch credit rather than discarding it prematurely.

With `F_k = ||X_k-X*||_(H_(k-1))^2/(2 eta)`, there is an **exact pathwise balance**

`F_(k+1) + <G_k, X_k-X*> + R_geom,k + R_sec,k = F_k + B_D(S_k)-B_D(S_(k-1))`,

where each reserve is explicitly nonnegative. Conditional expectation and convexity then yield

`E[f(Xbar_N)-f(X*)] + (1/N) sum_k E[R_geom,k+R_sec,k]`

`<= D^2 E[tr H_N]/(2 eta N) + eta E[Psi(S_N)-Psi(S_0)]/N`.

With `||G_k||_F<=G` almost surely and positive isotropic initialization `S_(j,0)=delta_j I`, the right side is `O(N^(-1/2))` for **general convex** stochastic objectives. The same pathwise balance gives an online convex regret inequality for adversarial convex losses when `G_k` is a subgradient.

## Genuine SDE content: two related but different references

1. **Moving-metric SDE generator.** Under extra coefficient regularity, construct a legitimate finite-variation-metric plus diffusive-position SDE:

   `dZ = -eta H(S)^(-1) grad f(Z) dt + eta H(S)^(-1) sigma(Z) dB`,

   `dS_j = E[G_(j)G_(j)^T | Z] dt`, where `sigma sigma^T=Cov(vec(G)|Z)`.

   For signed potential `V=F-B_D`, the Itô generator satisfies the **exact** decomposition

   `L V = -<Z-X*,grad f(Z)> - R_metric - R_tensor - R_mean`,

   with nonnegative reserves, on the comparator tube `||Z-X*||<=D`. A stopped Dynkin formula is proved. The tube restriction is essential: it is *not* claimed that the unreflected diffusion stays bounded for all times.

2. **Frozen old-metric SDE semigroup.** For one stochastic step, freeze the **predictable pre-update** metric and gradient mean/covariance, and run an affine Gaussian SDE for the position on a unit fast clock. Its time-one semigroup exactly matches the **quadratic test expectation** of the virtual old-metric stochastic update, because its first two conditional moments agree. The actual Shampoo update then follows through the **exact same-gradient matrix reset**, giving the budgeted local rate-transfer identity without making the new random preconditioner independent of the gradient.

The moving-metric SDE is the genuine generator certificate; the frozen semigroup is the actual local comparison device. They are not claimed to be the same process, and their full augmented laws are **not** assumed to approximate each other.

## The exact SDE-to-discrete generator-defect bridge

The revised manuscript now also proves a **reserve-completed generator consistency theorem**. At the *same* current state `(x,S)`, let `A` be the genuine conditional discrete Shampoo generator on the unit step clock and `L` the moving-accumulator SDE generator. With `V=F-B_D`, the results above give

`L V = -Phi - R_SDE` and `A V = -Phi - E[R_discrete | x,S]`.

Therefore, **exactly**,

`(A-L)V = R_SDE - E[R_discrete | x,S] <= R_SDE`.

This is a verified *one-sided reserve-dominating generator comparison*. It is the formal way the continuous SDE certificate transfers to the discrete algorithm, even though the raw matrix jumps fail a vanishing full augmented-state weak defect. The derivation requires both an actual SDE generator calculation and the independent noncommutative secant/reset lemmas; it is **not** a generic weak approximation and it is algebraically related to classical matrix mirror-descent analysis. This point is important for the project's SDE-rate-transfer philosophy and for a future independent audit.

## Fixed-window obstruction and what has *not* been proved

The literal mode Gram matrices can change by order one. For scalar `G in {0,1}` equally likely, `S+ = S+G^2`, while the raw-moment flow gives `Sbar=S+1/2`. On test `psi(s)=s^2`, `E psi(S+) - psi(Sbar) = 1/4`, independent of `eta`. Thus covariance matching only for the position and mean matching for the accumulator cannot justify a small **full augmented** one-step weak defect. No fixed-slow-time whole-window transfer theorem is asserted. That stronger route is unnecessary for the stated convex convergence rate, but may merit study if it improves constants, assumptions or methodology.

## Computational verification and audit status

The companion Python script checks random positive definite matrices with unrelated eigenvectors for orders 1--4, including nonuniform mode exponents, exact tensor-metric Loewner monotonicity, trace-budget inequalities, signed switching identities and pathwise transfer residuals. It also performs finite-difference checks of the moving SDE generator using a two-atom stochastic oracle and exact first-two-moment matching with a frozen Gaussian semigroup.

Representative residuals: maximum matrix-switch identity error `4.55e-13`; maximum moving-SDE finite-difference generator discrepancy `1.60e-9`; maximum frozen-semigroup quadratic-moment discrepancy `9.95e-14`. Every tested secant slack was nonnegative up to the numerical tolerances. These tests **are not an independent audit or formal certification**.

### Independent mathematical-audit gate

- Verify row-/column-/tensor vectorisation and current-sample matrix timing against 2018 Shampoo Algorithm 1.
- Verify the operator weighted AM--GM inequality, trace square-root supporting plane, and *new-metric* placement; inspect noncommuting matrices and exponent-edge cases.
- Verify exact reserve equality, including the negative inverse-metric term (it is what avoids an unnecessary multiplicative old/new metric constant).
- Independently re-derive the genuine continuous SDE generator, especially the raw-versus-central covariance correction and absence of spurious cross-quadratic-variation terms in finite-variation matrix coordinates.
- Check the predictable conditioning/filtration for the frozen semigroup and exact same-sample reset, as well as comparator-radius and integrability assumptions.
- Compare constants and technical conditions to the original Shampoo rank-sensitive regret theorem and modern Shampoo variants; do not claim a new optimal rate, general nonconvex Shampoo, or practical algorithm speed-up.

## Recommendation for Algorithm Zoo classification

**Z47: successful restricted source-level research candidate; independent mathematical audit pending; Lean status not started.** Mark the algorithmic target as the *literal cumulative original matrix Shampoo* with fixed base step, unbiased samples, positive matrix ridge, bounded comparator radius, and bounded samples for explicit `O(N^(-1/2))`. Record the matrix/tensor generator and local semigroup distinction, the theorem's pathwise online extension, and the whole-window weakness. Do not automatically promote general Shampoo implementations (AdamW-style, momentum, grafted, EMA, inexact roots).

## Sources to check

- Gupta, Koren, Singer (2018), *Shampoo: Preconditioned Stochastic Tensor Optimization*, https://proceedings.mlr.press/v80/gupta18a.html
- Li, Dong, Lin (2026), *Convergence Rate Analysis of the AdamW-Style Shampoo*, https://proceedings.mlr.press/v306/li26ai.html
- Project research source `AI_Output/TRANSFER_CALCULUS_RESEARCH_REPORT.tex` (26 October 2026); its matrix result is **dual averaging**, not the primal Shampoo update.