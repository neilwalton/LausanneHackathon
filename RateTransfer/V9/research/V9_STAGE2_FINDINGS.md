# V9 Stage 2: Interim mathematical research findings

**Date:** 21 October 2026  
**Status:** **INTERIM / PARTIAL**. A general split-generator *envelope theorem* and a monotone-metric correction lemma have been proved under explicit assumptions. The full Stage 2 theorem suitable for all four desired adaptive optimizers has **not** been established. No independent Pro audit has been used. No GitHub files were edited.

**Primary new source:** `V9_STAGE2_SPLIT_GENERATOR_NOTE.tex` (standalone, five compiled pages).  
**Baseline:** `V9_BASELINE_AUDIT.md`, and archived `compensated_mixed_rate_transfer_proof.tex` on `research/v9-adaptive-transfer` (initial HEAD `835fe39b43b3cfa7f1d0030bf90e2f070a33a200`).

## 1. Finding: same-sample metric normalization causes real drift bias

Unbiased gradients do not stay unbiased after normalization using a denominator computed from the same observation. For the scalar zero-mean sample `G = 1` with probability `2/3` and `G = -2` with probability `1/3`,

`E[G/sqrt(z+G^2)] = (2/3)(1/sqrt(z+1)-1/sqrt(z+4)) > 0` for every `z>0`.

Thus a frozen-*new*-metric diffusion whose drift is formed by multiplying the unbiased mean gradient by the *new random* reciprocal denominator can be incorrect. This is an exact counterexample to that naive factorization, **not** a counterexample to AdaGrad/AMSGrad convergence.

## 2. Finding: a clean flow-then-reset comparison

For each step, use the **old, predictable geometry** for a virtual slow Euler step and its frozen-geometry SDE. **After that**, model the actual use of the new denominator and any fast memory update as one **exact reset** using the same innovation.

This gives an abstract theorem for signed `V=F-B` and a nonnegative running cost `Phi`:

- The frozen SDE generator supplies `L V <= -lambda F-Phi + g`, permitting state-dependent forcing `g`.
- Conditional Taylor expansion of the virtual old-geometry slow step gives a checkable primitive defect `d_k` from the conditional *raw* second moment and third directional derivative; it is not assumed as a discrete Lyapunov inequality.
- The reset contributes the exact predictable signed debit `j_k=E[V(U_{k+1})-V(W_k)|F_k]`. No Taylor expansion of the reset (hence no smoothness of `max`) is needed.
- With a discount-aware reserve test, the theorem yields

  `E[F(U_N)] + sum R(k+1,N) h_k E[Phi(U_k)]`

  `<= R(0,N) E[F(U_0)] + sum R(k+1,N) E[omega_k g_k(U_k) + Delta B_k + j_k + e_k]`.

**Caveat:** A useful rate still requires an *independently quantified* bound on the reset debit, the geometry budget, the state-dependent forcing and any remaining primitive errors. Treating `j_k` as negligible without proof would simply hide the difficulty. This is a local-generator conditional finite-window envelope, **not** a V7/V8 two-sided weak-semigroup comparison.

## 3. Finding: exact pathwise denominator-reset correction

For an actual diagonal update `X_{k+1,i}=X_{k,i}-h_k P_{k+1,i}/D_{k+1,i}` and virtual old-metric update `X^circ_{k+1,i}=X_{k,i}-h_k P_{k+1,i}/D_{k,i}`, assuming `D_{k+1,i}>=D_{k,i}>=delta_i>0`, the exact correction is

`X_{k+1,i}-X^circ_{k+1,i} = h_k P_{k+1,i}(1/D_{k,i}-1/D_{k+1,i})`.

If `|P_{k+1,i}|<=L_i` and `h_k<=h_max`, then pathwise

`sum_{k<N}|X_{k+1,i}-X^circ_{k+1,i}| <= h_max L_i(1/D_{0,i}-1/D_{N,i}) <= h_max L_i/delta_i`.

This requires **no independence**, accommodates an AMSGrad coordinatewise maximum, and also holds for a bounded fixed-momentum numerator. It bounds the **sum of local corrections**, not the distance between two separately evolving algorithm trajectories or the weighted Lyapunov reset budget.

## 4. Restricted no-momentum calibration

For a convex differentiable objective with unbiased bounded coordinate gradients, a positive nondecreasing diagonal denominator, and the actual primal update `X_{k+1}=X_k-h_k D_{k+1}^{-1}G_{k+1}`, the note proves a quantitative envelope **provided** the iterates additionally satisfy a uniform pathwise coordinate bound `|X_{k,i}-x_i^*|<=M_i`.

Use the old-geometry energy `F(x,D)=0.5 sum_i D_i(x_i-x_i^*)^2`, a geometry budget `B(D)=sum_i K_i D_i`, and cost `Phi=(x-x^*) . grad f(x)`. The SDE generator is

`L F = -Phi + (h_k/2) sum_i Sigma_ii(x)/D_i`.

Choosing a state-dependent forcing `(h_k/2) sum_i a_i(x)/D_i` produces a nonnegative generator surplus that **exactly pays for** the raw-mean-square virtual-Euler/SDE defect. The paper derives an exact reset identity and chooses `K_i` so its signed `V=F-B` reset is nonpositive pathwise under the bounded-iterate hypothesis.

The result is:

`E[F(X_N,D_N)] + sum_{k<N} h_k E[f(X_k)-f(x^*)]`

`<= E[F(X_0,D_0)] + sum_i K_i E[D_{N,i}-D_{0,i}]`

`   + (1/2) sum_{k<N} h_k^2 E[sum_i a_i(X_k)/D_{k,i}]`.

Two corollary-style **restricted calibrations** follow for the precise recursions stated in the TeX source:

- **Primal diagonal AdaGrad with `D_{k+1,i}^2=D_{k,i}^2+G_{k+1,i}^2`, `D_0=delta`, and constant base step `eta`:** a pathwise relative-increment bound makes the forcing proportional to `D_N-D_0`; hence the expected averaged objective gap is `O(N^-1/2)` under the additional uniformly bounded-iterate assumption.
- **No-momentum AMSGrad-type monotone max/EMA metric with `D_k=sqrt(vhat_k)+epsilon` and `h_k=eta/sqrt(k+1)`:** bounded gradients imply the metric itself is bounded; the result gives `O((1+log N)/sqrt N)` under the same uniformly bounded-iterate assumption.

These are **not** claims that the unrestricted, published AdaGrad or AMSGrad theorems have been recovered. The bounded-iterate assumption may be restrictive or false for an unprojected stochastic optimizer. No projections or fixed-parameter changes were silently added to the displayed algorithms. The exact AMSGrad source convention and benchmark comparison also remain unchecked.

## 5. Open tasks before Stage 2 is complete

1. Find a rate-closing reset/energy mechanism that does **not** assume uniform pathwise boundedness of all unprojected iterates, or explicitly analyse a standard constrained method without modifying its update.
2. Develop the best general interface between local-generator forcing and continuous SDE envelopes when forcing depends on the frozen state; do not claim exact deterministic continuous-convolution forcing without the quadrature argument.
3. Show the primitive hypotheses and geometry budget for directly preconditioned AdaGrad in its desired standard setting.
4. Use fixed-`beta_2` AMSGrad without momentum, including the literal maximum, as the next structural test.
5. Treat fixed-`beta_1` momentum separately: the true momentum reset can be of order one per step and the virtual slow drift may not be descending. A genuine kinetic-energy certificate is still missing.
6. Audit the new interim proof and primary references independently before declaring the shared theorem final; preserve the original V7/V8 route and the Stage 1 source.

**Pro budget:** No Pro request warranted now. Reassess only after the general theorem handles both AdaGrad formulations and a substantive AMSGrad case, or if one specific mathematical obstruction persists despite careful independent work.
