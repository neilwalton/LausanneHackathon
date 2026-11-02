# V9 Stage 2: Rate-closure research findings (22 October 2026)

**Status:** New candidate proof, independently unrefereed. Read together with `V9_STAGE2_RATE_CLOSURE_PROOFS.tex`; do not integrate claims into `V9/main.tex` without an independent proof audit. These files do **not** modify GitHub.

## New mathematical result A — fixed-momentum AMSGrad, without bounded iterates

For a fixed differentiable convex stochastic objective with a minimizer, conditionally unbiased **uniformly coordinate-bounded** stochastic gradients, globally bounded/locally Lipschitz mean and covariance factor, positive epsilon regularization, and the exact unprojected uncorrected AMSGrad-type recursion

```
m[k+1] = beta1 * m[k] + (1-beta1) * G[k+1]
nu[k+1] = beta2 * nu[k] + (1-beta2) * G[k+1]^2
nuhat[k+1] = coordinatewise_max(nuhat[k], nu[k+1])
D[k+1] = sqrt(nuhat[k+1]) + epsilon
X[k+1] = X[k] - h[k] * m[k+1] / D[k+1]
```

with **fixed** `beta1,beta2 in [0,1)` and nonincreasing deterministic `h[k]`, the paper proves, with `Xbar_N = sum(h[k]X[k])/sum(h[k])`,

`E[f(Xbar_N)-f(x*)] <= C * (1 + sum_{k<N} h[k]^2) / sum_{k<N} h[k]`.

The constant `C` depends on the fixed problem and algorithm parameters (not on `N`). For `h[k]=eta/sqrt(k+1)`, the rate is `O((1+log N)/sqrt N)`. Initial second moment is assumed finite. **There is no bounded-iterate assumption, projection, stepsize-dependent momentum, or restriction beta1 < sqrt(beta2).**

This is a **stochastic fixed-objective, averaged** convergence theorem, not an adversarial online-regret theorem, a projected result, a bias-corrected AMSGrad result, a last-iterate theorem, or a convergence-to-zero result at constant stepsize. It does not establish novelty over published fixed-momentum AMSGrad analyses.

### Proof mechanism

1. Work in corrected coordinates `Z[k]=X[k] - c*a[k-1]*m[k]`, with `c=beta1/(1-beta1)`, `a[k]=h[k]/D[k+1]`, and `a[-1]=h[0]/D[0]`.
2. The **exact identity** `Z[k+1]-Z[k] = -a[k]*G[k+1] + c*(a[k-1]-a[k])*m[k]` reduces the fixed-momentum numerator to a gradient-driven virtual SDE step followed by an exact reset.
3. Both `a[k]` and `1/D[k]` are monotone. The sum of absolute reset displacements per coordinate is bounded by `(1+c)*h[0]*L[i]/delta[i]` **pathwise for all horizons**.
4. The frozen SDE uses drift `-D[k]^{-1} grad f(z+v[k])`, diffusion `sqrt(h[k])*D[k]^{-1}sigma(z+v[k])`, with predictable shift `v[k]=X[k]-Z[k]`. Its generator certificate for `F(z,D)=sum_i D_i(z_i-x*_i)^2/2` has cost `(z+v-x*) . grad f(z+v)` and predictable forcing `sum_i L_i|v_i| + h[k]/2 sum_i L_i^2/D_i`.
5. Its generator slack **fully absorbs the primitive raw-second-moment Taylor mismatch**, so the split-transfer theorem has zero leftover primitive residual. No independence between the new denominator and the current gradient is assumed.
6. A separate auxiliary martingale maximal bound, using the finite total variation of the metric and resets, gives `E max_{k<=N} F(Z[k],D[k]) <= C(1+sum h[k]^2)`. This bounds the full reset-energy sum without assuming bounded iterates. Crucially the stability calculation drops the nonpositive objective-dissipation contribution; it does not assume an objective convergence rate.
7. The original split-generator transfer inequality then yields the asserted averaged objective bound.

## New mathematical result B — primal AdaGrad on coordinatewise-star-monotone problems

For the exact unprojected directly preconditioned diagonal AdaGrad update

```
D[k+1,i]^2 = D[k,i]^2 + G[k+1,i]^2, D[0,i]=delta[i]>0
X[k+1,i] = X[k,i] - eta * G[k+1,i]/D[k+1,i]
```

assume the same globally bounded unbiased-gradient/covariance conditions and additionally

`(x[i]-x*[i]) * partial_i f(x) >= 0` for every coordinate, every `x`.

This is valid for separable differentiable convex objectives, and automatically for scalar convex objectives, but it does **not** follow from multivariate convexity alone. The note proves

`E[f((1/N)sum_{k<N}X[k])-f(x*)] = O((1+log N)/sqrt N)`

with no projection or pathwise bounded-iterate assumption.

The direct AdaGrad application uses the explicitly stated **state-dependent forcing** variant of the split-generator lemma; this yields an old-state generator/Taylor comparison, not equality between old-state forcing and its continuous-time SDE path integral. The separate Euclidean-distance martingale stability lemma closes because the coordinatewise drift has the correct sign. The optional quadratic-variation BDG estimate and reciprocal-accumulator logarithmic summation establish `E max_{k<=N} ||X[k]-x*||^2 = O(1+log N)`. The local-generator transfer bound then controls the growing-metric reset debit by this maximal moment times the deterministic `O(sqrt N)` bound on total accumulator growth.

For **general coupled convex objectives**, `sum_i (x_i-x*_i)partial_i f(x) >= 0` does *not* imply positivity of each summand. For example `f(x) = sqrt(1+(x_1+x_2)^2)-1` with `x*=0` and `x=(-2,3)` has opposing component signs. The Euclidean stability proof therefore does not establish unrestricted primal AdaGrad convergence. Do not relabel the restricted result as a theorem for all convex objectives.

## New mathematical result C — projected primal AdaGrad, general coupled convex objective

For the **explicitly projected** variant of diagonal primal AdaGrad on a closed bounded convex set containing a *global* minimizer, project the new-denominator step in the new diagonal metric. Nonexpansiveness of metric projection reduces the exact reset debit to at most `0.5 * sum_i M[i]^2 * (D[k+1,i]-D[k,i])`, where `M[i]` is the coordinate radius of the constraint set about the minimizer. The same frozen SDE generator and primitive raw-moment comparison then give a direct `O(1/sqrt N)` expected averaged objective-gap bound for **general coupled convex objectives**, without coordinatewise star-monotonicity.

This is a separate, explicitly constrained algorithm; it does *not* show that the unprojected AdaGrad recursion remains bounded or enjoys the same general guarantee. The comparator diffusion is not claimed to remain in the constraint set: projection is an exact stochastic reset, not an illicit smooth SDE transition.

## Relationship to older V9 work

- The original compensated theorem and bounded-gradient **diagonal dual-averaging AdaGrad** proof are preserved separately in `V9/research/original_sources/`. Its regularizer restriction and its algorithm are unchanged.
- The earlier Stage 2 note `V9_STAGE2_SPLIT_GENERATOR_NOTE.tex` used **uniform pathwise bounded iterates** for its primal AdaGrad and no-momentum AMSGrad examples. The new note replaces this assumption for the specified AMSGrad setting via an explicit martingale stability proof, and for the specified coordinatewise-star-monotone AdaGrad class by a different maximal stability proof.
- The exact no-momentum reset energy simplifies to `J[k] = sum_i ((D[k+1,i]-D[k,i])/2)*(X[k,i]-x*[i])^2 + (h[k]^2/2)*sum_i G[k+1,i]^2*(1/D[k+1,i]-1/D[k,i])`, whose last term is nonpositive.
- These are *local-generator SDE comparisons*, **not** two-sided V7/V8 weak-semigroup approximations for the nonsmooth full augmented state.

## Proof-status ledger

| Target | Current status | Limitation |
|---|---|---|
| Diagonal dual-averaging AdaGrad | Prior restricted source-level audit passed | Bounded coordinate gradients and initial regularization restriction |
| Direct primal AdaGrad, unprojected | New candidate `O(log N/sqrt N)` proof on coordinatewise-star-monotone convex objectives | General coupled convex case remains open |
| Direct primal AdaGrad, projected | New candidate `O(1/sqrt N)` proof on a bounded convex domain containing a global minimizer | This is an explicitly projected, different algorithm |
| AMSGrad no momentum | New candidate `O(log N/sqrt N)` proof for unprojected uncorrected stochastic fixed-objective algorithm | Bounded gradient samples, positive epsilon, diminishing steps; no online regret |
| AMSGrad fixed momentum | New candidate `O(log N/sqrt N)` proof for *fixed* beta1 and beta2, same algorithm class | No bias correction, no projections, no general online regret |
| Full four-algorithm common theorem | **Not complete in the originally requested generality** | Need unrestricted coupled primal AdaGrad and primary benchmark matching |

## Critical audit requests before manuscript promotion

1. Independently check the corrected-position identity and all first-step indexing, including `m[0]=0`, `a[-1]`, and the denominator update using `G[k+1]`.
2. Recompute the SDE generator, the `raw moment - covariance` Taylor defect and the precise nonnegative reserve for fixed momentum with the predictable shift.
3. Verify the pathwise reset expansion and horizon-independent total-variation bounds, then the pathwise discrete Gronwall with **random** stepwise reset coefficients.
4. Verify the maximal martingale bounds (Doob-L2 for AMSGrad; discrete BDG-p=1 with optional quadratic variation for AdaGrad), including finite-prefix integrability and covariance dependence.
5. Verify the geometric metric bounds under the *literal max and EMA* for all stated beta values and epsilon>0.
6. Verify AdaGrad logarithmic self-normalization and the extra coordinatewise-star-monotonicity assumption. Independently check the new projected variant's weighted Pythagorean inequality and confirm that the global minimizer really lies in the constraint set.
7. Check original Reddi et al. AMSGrad, Alacaoglu et al. constant-momentum variants, and the Sept 2026 Ou--Wang AdaGrad results for *correct algorithm and benchmark wording*. Do not claim literature novelty before this comparison.
8. Distinguish a real SDE generator certificate from a dressed-up discrete Lyapunov argument in the eventual manuscript exposition.

## Research integration decision

Archive the new `.tex` and `.md` as a new **candidate Stage 2 checkpoint** under `V9/research/` on a fresh branch from latest `main`. Do not alter `V9/main.tex`, V7, V8, Lean, the original sources or the previous Stage 2 note. A one-pass mathematical audit by the present assistant is not independent proof certification; a targeted external Pro audit remains optional once the general coupled AdaGrad issue and benchmark comparisons have been addressed. No Pro request is necessary merely to checkpoint these results.
