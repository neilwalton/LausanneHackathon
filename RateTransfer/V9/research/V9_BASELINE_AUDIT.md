# V9 baseline mathematical audit

**Audit date:** 21 October 2026\
**Repository:** `neilwalton/SGD_SDE`\
**Read-only research branch:** `research/v9-adaptive-transfer`, HEAD `835fe39b43b3cfa7f1d0030bf90e2f070a33a200`\
**Main-branch baseline:** `34d6cbf561c4409d68a4200d6b2cce204392dbbe`\
**Primary source:** `AI_Output/Pro_Outputs/V9/original_sources/compensated_mixed_rate_transfer_proof.tex` (1,298 source lines; recorded original SHA-256 `25b1fc0a847e48519fbfa50ee0cd480df2de17df33d44c22ff0faff0c257568d`).

## 1. Executive assessment

**Overall conclusion: PARTIAL SUCCESS AT THE INTENDED V9 SCOPE.** The recovered compensated local-generator theorem and the restricted diagonal dual-averaging AdaGrad application survive this source-level audit of the essential identities, estimates, conditional telescoping, and final constants. This is not an independent formal proof certificate. No blocking mathematical error was identified in those arguments. However, the available manuscript does **not** prove standard directly preconditioned AdaGrad, AMSGrad without momentum, or AMSGrad with fixed momentum. It also does **not** prove V7/V8-type two-sided finite-window weak-semigroup comparison for its growing augmented AdaGrad state.

The recovered paper is much more than a speculative outline: it contains a general abstract generator-to-discrete theorem with primitive Taylor tests, a continuous-time compensated envelope, explicit AdaGrad generator surplus, a detailed third-order defect estimate, a reciprocal-accumulator residual bound, and a final finite-time averaged objective bound. The remaining V9 programme is to determine whether that common mechanism can be verified for the other three *standard* algorithms, potentially with a separate metric-reset interface.

| Result or claim | Audit classification | Supporting source |
|---|---|---|
| Compensated transfer under its displayed primitive tests | **Established subject to stated integrability, generator and reserve hypotheses** | Theorem `thm:v9-compensated-transfer`, lines 70-249 and 324-430 |
| Signed continuous SDE envelope | **Established subject to finite-horizon budget supremum integrability** | Lemma `lem:v9-sde-envelope`, lines 251-310 |
| AdaGrad reduced augmented SDE and generator identity | **Established under stated global coefficient and regularisation assumptions** | Lemmas `lem:v9-adagrad-wellposed`, `lem:v9-adagrad-generator`, lines 620-760 |
| Weighted AdaGrad Taylor estimate and generator-surplus absorption | **Established within the bounded-coordinate/relative-increment regime; pivotal algebra independently checked** | Proposition `prop:v9-adagrad-primitive`, lines 762-896 |
| AdaGrad accumulated error and averaged rate | **Established conditional on those same assumptions** | Lemma `lem:v9-adagrad-summability` and Theorem `thm:v9-adagrad-rate`, lines 898-982 |
| V8-style mixed endpoint/running-cost rate under the original primitive assumptions | **Established by an alternative C2 generator argument at the level of the final bound**; not a recovery of V8's two-sided semigroup comparison | Corollary `cor:v9-v8-recovery`, lines 497-615 |
| Convex-SGD calibration | **Established under its global bounded-second-moment hypotheses** | Corollary `cor:v9-convex-sgd`, lines 1024-1067 |
| Strongly convex SGD and fixed-step Heavy Ball compatibility | **Plausible/established subject to the named original V8 application conditions and moment-stability argument; not a fresh audit of all V8 application dependencies** | Lines 1069-1191 |
| Directly preconditioned AdaGrad | **NOT ESTABLISHED** in the recovered manuscript | Explicitly excluded at lines 654-657 |
| Standard AMSGrad without momentum | **NOT ESTABLISHED** from available mathematical source | Separate candidate files unrecovered |
| Standard AMSGrad with fixed momentum | **NOT ESTABLISHED** from available mathematical source | Separate candidate files unrecovered |
| Predictable random-clock finite-window weak transfer | **OPEN**; augmented constant-base-step application does not settle this general problem | `AI_Notes/PREDICTABLE_ADAPTIVE_STEPSIZE_TRANSFER.md` |

### Source availability and audit scope

I examined the full 1,298-line recovered `.tex` source, including every theorem/proof chain and the closing scope qualifications. I inspected the relevant original V7 semigroup framework and theorem, and the V8 primitive assumptions, mixed envelope, one-step and window results, and restart theorem. I did **not** repeat the separate full V8 audit or inspect every V7/V8 application proof line. The following original candidate files were not located in the tracked research archive or accessible Project/Library search:

- `ADAPTIVE_GRADIENT_SDE_RATE_TRANSFER.tex`
- `ADAPTIVE_GRADIENT_TRANSFER_FINDINGS.md`
- `ADAPTIVE_GRADIENT_TRANSFER_AUDIT.md`

The recovered source additionally cites two 19 October research documents, `AdaGrad_SDE_Transfer_Research(1).tex` and `generalised_dissipative_rate_transfer(1).tex`, and `V8_TO_V9_RIGOROUS_PROOF_PLAN(1).md`; these have not been checked against their original bytes. Their absence prevents a reliable audit of provenance and of the *later* AMSGrad claims, but does not by itself invalidate the self-contained arguments that were examined.

## 2. Compensated transfer theorem: checked algebra

### 2.1 Exact statement and distinction from V7/V8

The model has deterministic positive base steps `alpha_k`, an adapted recursion

`U_{k+1} = U_k + alpha_k H_{k+1}`,  `E_k H_{k+1} = b_k(U_k)`,

and a chosen SDE on `[t_k,t_{k+1})` with drift `b_k` and diffusion coefficient `sqrt(alpha_k) sigma_k`. Its generator is

`L_k V = b_k . DV + (alpha_k/2) A_k : D2V`,  `A_k = sigma_k sigma_k^T`.

The signed potential is `V = F - B`, with `F,B >= 0`, and the SDE certificate is

`L_k V <= -lambda(s) F - Phi + g(s)`,  `Phi >= 0`.

The raw conditional second moment `M_k=E_k[H H^T]` need not equal the SDE covariance `A_k`. This distinction is essential: even covariance matching of `H` leaves `M_k-A_k = b_k b_k^T`.

The C2 primitive defect and alternative C3 primitive defect (lines 151-175) are correctly obtained by conditional one-variable Taylor expansion along the actual update segment. In the C3 case the third-order remainder is exactly bounded by `alpha_k^3 T_{3,k}/6`. The tests explicitly require integrability and admissible segments; the proof does not differentiate through the boundary of the open state domain.

### 2.2 Discount and reserve calculation

Write `p_k=R(t_k,t_{k+1})`, `omega_k=int_{t_k}^{t_{k+1}}R(s,t_{k+1})ds`, `Gamma_k=int R(s,t_{k+1})g(s)ds`. The integrated generator slack

`S_k(u)=int R(s,t_{k+1})[-lambda(s)F(u)-Phi(u)+g(s)-L_kV(u)]ds`

is nonnegative by the continuous certificate. The identity

`omega_k [L_k V(u)+Phi(u)] = -(1-p_k)F(u) + Gamma_k - S_k(u)`

is algebraically correct; so is `0 <= alpha_k-omega_k <= bar_lambda alpha_k^2/2`. Conditional Taylor gives `E_k Delta V <= alpha_k L_kV + d_k`; inserting `V=F-B`, the preceding identity, and the precise reserve inequality gives

`E_k F(U_{k+1})+alpha_k Phi(U_k) <= p_k F(U_k)+Gamma_k+E_k Delta B_k+e_k`.

Multiplication by `R(t_{k+1},t_n)` and the tower property telescope exactly, including the left-endpoint accumulated cost and the signed **discounted budget increments**. The continuous forcing composes without an extra quadrature correction. The conditional inequality from an arbitrary deterministic restart index is justified under finite-prefix integrability. The finite-window discussion is therefore a corollary of the stronger all-index one-step telescope; it does not assert two-sided weak approximation.

**Assessment:** no sign, discount-index or telescoping defect found. The reserve condition is a *substantive analytical assumption*, not a result valid for arbitrary adaptive methods. It must be separately quantified in every application. In the contractive case `lambda>0`, the discounted signed budget can remain large even if the local defect is small; controlling that budget is a further application-specific rate obligation.

### 2.3 Continuous signed SDE envelope

Multiplying Ito's formula by `exp(int lambda)` gives drift `-Phi+g-lambda B`. The negative `-lambda B` term in lines 266-270 is necessary, not optional. Localizing the martingale, applying Fatou to nonnegative `F` and running costs, and using `E sup_{s<=r<=t}B(Z_r)<infinity` to pass the terminal budget via dominated convergence is a sound argument. It does **not** apply Fatou to signed `V` or set an unstopped local martingale's mean to zero.

**Assessment:** established with the explicitly stated supremum-integrability condition and standard nonexplosion/Itô hypotheses. The SDE identity alone does not prove the discrete algorithm rate: the primitive defect and reserve test are separate.

## 3. Restricted diagonal dual-averaging AdaGrad: independent calculation

### 3.1 Exact algorithm and state assumptions

The algorithm in the source is

`Y_{k+1}=Y_k-h G_{k+1}`, `Z_{k+1,i}=Z_{k,i}+h G_{k+1,i}^2`, `X_{k,i}=Y_{k,i}/sqrt(Z_{k,i})`,

where `Y_0=0`, `Z_{0,i}=h delta_i^2`, and `h=eta^2`. It is **dual averaging**, not the standard primal update using a preconditioner formed from the current squared-gradient accumulator. Each observed coordinate is bounded by `L_i`, the conditional mean and second moment are given by globally defined locally Lipschitz coefficient functions, a locally Lipschitz covariance factor is explicitly assumed, and `delta_i^2 >= 2 L_i^2`. These restrictions are used rather than inferred from a discrete visited-state property.

The reduced SDE has drift `(-m(x),a(x))` for `(Y,Z)` and diffusion only in `Y`, with `A=diag(Sigma,0)`. Positive accumulator dynamics, bounded drift and Frobenius-bounded covariance factor give finite-horizon domain invariance, unique nonexplosive strong solutions, and sufficient integrability. This comparator omits accumulator Brownian fluctuations deliberately; the Taylor mismatch must therefore retain the omitted raw moments and cross terms.

### 3.2 Generator certificate (lines 717-760)

For each coordinate let `D=sqrt(z)`, `x=y/D` and

`w(y,z)=y^2/(2D)-x_star*y-h D`.

Then `w_y=x-x_star`, `w_yy=1/D`, and `w_z=-(x^2+2h)/(4D)`. Consequently, with `a=m^2+Sigma_ii`, the **actual reduced SDE generator** gives

`L_h V = -(x-x_star).m - sum_i [ x_i^2 a_i/(4D_i) + h m_i^2/(2D_i) ]`.

Thus `Phi=(x-x_star).m >= f(x)-f(x_star)` by convexity, and

`S_h = sum_i [x_i^2 a_i/(4D_i) + h m_i^2/(2D_i)] >=0`

is genuine continuous-generator surplus. I checked the differentiation and cancellation of the `h Sigma_ii/(2D_i)` term against `-h a_i/(2D_i)`. This cancellation is correct. The continuous equality in line 737 follows from finite-horizon integrability; the proof supplies a suitable square-integrable martingale and a bounded finite-horizon budget.

### 3.3 Raw Hessian defect, third derivative, and absorption (lines 782-896)

For the observed coordinate `zeta=G_i`, the raw moment matrix of the discrete increment `(-zeta,zeta^2)` is

`[[a,-E_k zeta^3],[-E_k zeta^3,E_k zeta^4]]`.

The reduced SDE covariance retains only `Sigma_ii` in its `yy` slot. With the source's Hessian, the second-order defect divided by `h` is correctly

`h m^2/(2D) + h x E_k(zeta^3)/(2D^2) + h(3x^2+2h)E_k(zeta^4)/(16D^3)`.

I independently differentiated `w` through third order, including `w_yyz`, `w_yzz` and `w_zzz` (symbolic differentiation was used as a *check*, not as the proof). The signs, exponents and mixed-derivative combinatorial coefficients in lines 794-842 agree. Boundedness implies `E_k|zeta|^j <= L^{j-2} a` for `j>=2`, and the source's segment bounds use `D_theta>=D` and `|x_theta|<=|x|+sqrt(h r)`, with `r=hL^2/D^2<=1/2`.

Collecting the signed-Hessian upper bound and absolute cubic remainder yields the source's sufficient estimate

`d_k/h <= h m^2/(2D) + theta(r) x^2 a/D + K(r) h a/D`,

where

`theta(r)=1/16+3r/16+5r^2/16`,
`K(r)=19r/8+7r^2/16+23r^3/16`.

The bounds `theta(1/2)=15/64<1/4` and `max_{0<=r<=1/2} K(r)/r=189/64` are correct, with nonnegative derivatives of the relevant polynomials. Thus the first two terms are absorbed by `S_h`. The remaining term uses the *actual monotone accumulator*: with `q=D_{k+1}/D_k<=sqrt(3/2)=Q`,

`Delta D = h zeta^2/[D(1+q)]`, so `h a/D <= (1+Q) E_k Delta D`.

This gives the explicit predictable error

`e_k = (189/64)(1+Q)h^2 sum_i [L_i^2/D_{k,i}^2] E_k Delta D_{k,i}`.

**Assessment:** the critical dimensional scaling, mixed moment terms, cubic Taylor contribution, and constants have been independently checked. No hidden independence assumption on gradient coordinates enters: the potential separates over coordinates, so the off-diagonal Hessian blocks vanish. The proof is valid within the explicitly restricted regime, not for arbitrary `delta_i` or unbounded samples.

### 3.4 Summability and final averaged rate (lines 898-982)

Pathwise,

`Delta D_k/D_k^2 = (D_{k+1}/D_k)(1/D_k-1/D_{k+1}) <= Q(1/D_k-1/D_{k+1})`.

Therefore

`sum_{k<N}E e_k <= C_* Q h^2 sum_i L_i^2 (1/D_{0,i}-E 1/D_{N,i})`
`                       <= C_* Q h^(3/2) sum_i L_i^2/delta_i`,

where `C_*=(189/64)(1+Q)` and `D_{0,i}=sqrt(h) delta_i`. The conditional expectation and pathwise telescoping are legitimately combined because the inverse-square denominator is predictable. This is a horizon-independent sum, and division by the total base-clock time `Nh=N eta^2` yields the claimed **additional `O(eta/N)`** objective-bound term.

Finally, `F(U_0)-B(U_0)=-h sum_i D_{0,i}`, `D_{N,i}=eta sqrt(S_{N,i})`, and `f(X_k)-f(x_star)<=Phi(U_k)`. Dropping nonnegative terminal `F` and applying convexity to `X_bar=N^{-1}sum_{k<N}X_k` gives the stated bound, including its negative initial-regularizer term. The dependence on `eta` is consistent.

For fixed `eta`, `L_i` and `delta_i`, bounded gradients give the usual **`O(N^{-1/2})` order for the averaged objective** from the leading term. This is not a general last-iterate or adversarial-regret result, nor is it a proof of improvement over standard AdaGrad. The source explicitly notes that the `O(eta/N)` correction need not be lower order if the realized accumulators barely grow.

## 4. V7/V8 interface and auxiliary calibrations

### 4.1 What carries across

- **V7:** deterministic base clock, associated diffusion generator, conditional restart at a fixed diffusion-time window, and discount composition. The V7 primitive proof additionally compares with deterministic backward semigroups `u_{k,n}=P_{t_k,t_n}V` and uses stochastic-flow derivative estimates to establish a **two-sided finite-window weak comparison**. These stronger claims do **not** follow from the V9 local-generator proof.
- **V8:** nonnegative accumulated running cost `Phi`, exact discount weights on left-endpoint costs, and the mixed endpoint-plus-running-cost rate. V9's `F-B` extension requires explicit budget terms; its continuous envelope correctly carries `-lambda B`.
- **V8 bound recovery:** with `B=0` and original C3 coefficient/C2 potential hypotheses, the new C2 primitive Taylor test yields `e_k <= C alpha_k^2 <U_k>^p`. The uniform `p`-moment assumption therefore gives `sum R alpha_k^2 E<U_k>^p <= C M_p sum R alpha_k^2`. The correct comparison direction is

  `int R(s,t_N) alpha(s) ds <= sum R(t_{k+1},t_N) alpha_k^2`

  `<= exp(bar_lambda alpha_max) int R(s,t_N) alpha(s) ds`.

  The proof thus recovers the **V8 mixed final bound**, with continuous forcing and the same order of residual, without introducing `D3 V`. It does not independently reconstruct the full V8 semigroup-comparison theorem.

### 4.2 Independent stability and classical compatibility

The coercive-energy moment lemma (lines 1074-1113) derives a uniform `p`-moment for sufficiently small deterministic steps from `b.DF<=-cF`, quadratic coercivity, Hessian growth of `(1+F)^(p/2)`, and bounded conditional `p`-moments of centered noise. Its one-step stability recursion is an auxiliary *moment-closure* estimate, not a second standalone rate proof. The displayed exponents and Taylor scaling are consistent. The strongly convex SGD and Heavy Ball compatibility sections then recover the earlier contraction exponents in the stated V8 setting. The Heavy Ball quadratic cross-term calculation was spot-checked, including the energy identity with damping `sqrt(mu)`.

These checks are limited to the stated V8 interface; the independent V8 comprehensive audit remains separate and should not be duplicated in the V9 programme.

## 5. Findings and limitations ordered by significance

### Major: the other three target applications are not supported by available proofs

**Where:** source lines 617-657, 1193-1249, source register in the V9 archive.\
**Issue:** only diagonal *dual-averaging* AdaGrad is established in the recovered original. Directly preconditioned AdaGrad, AMSGrad without momentum and fixed-momentum AMSGrad are not supplied. The later candidate AMSGrad files cannot be checked because they were not recovered.\
**Resolution:** recover exact original sources if possible; then conduct separate proof-level tests. Do not mark the missing algorithms as proved or attempt to fabricate their earlier arguments from the handoff summaries.

### Major methodological limitation: local-generator transfer is weaker than finite-window weak-semigroup transfer

**Where:** source abstract lines 39-53, Section 4 lines 324-454, Section 6 lines 1193-1222; V7 backward semigroup at `V7/main.tex` lines 264-283.\
**Issue:** the V9 argument establishes the one-step *energy/cost* inequality and hence a conditional finite-window **envelope**. It is not a two-sided comparison to `P_{t_m,t_n}V` on a whole window. Its usefulness comes from the independent SDE generator surplus and a checkable residual estimate. The latter deserves to be described precisely; calling it a full stochastic-flow transfer would overclaim.\
**Resolution:** retain this as a legitimate distinct generator-transfer route, and evaluate full finite-window or split-SDE routes separately in Stage 2.

### Moderate: no general rate follows without a budget-growth estimate

**Where:** general theorem lines 217-249; signed discounted-budget formula lines 456-465.\
**Issue:** the abstract theorem permits `B(U_k)` to grow. Unless the weighted increment sum is controlled at the target rate, even a perfectly verified local reserve may yield a weak or vacuous application bound. AdaGrad supplies such control through square-root accumulated gradients. AMSGrad and momentum require their own quantitative geometric/kinetic budgets.\
**Resolution:** make **budget control** an explicit separate primitive proof obligation, not an implicit corollary of the generator inequality.

### Moderate: fixed-memory and nonsmooth adaptive geometry fall outside the demonstrated C3 calculation

**Where:** model assumptions lines 73-100; AdaGrad-specific verification lines 620-896; missing AMSGrad sources.\
**Issue:** AMSGrad's coordinatewise maximum is nonsmooth, the new metric depends on the current stochastic gradient, and fixed `beta_2` (and fixed `beta_1` with momentum) can produce O(1)-scale fast-state changes in a step when compared with the position base clock. Smooth Taylor comparison of an entire augmented update need not have summable residuals.\
**Resolution:** try a split-SDE / exact metric-reset comparison, with explicit reset loss, optional finite-variation budget and a real proof of the required residual scaling. Do not relabel the actual algorithm as an easier slowly varying version.

### Moderate: general predictable random steps remain open

**Where:** `AI_Notes/PREDICTABLE_ADAPTIVE_STEPSIZE_TRANSFER.md`; theorem lines 80-85.\
**Issue:** the present V9 proof uses deterministic `alpha_k`; its dual-averaging example uses a constant **base** clock and state-dependent diagonal geometry. It does not resolve the anticipative-backward-semigroup problem for genuinely random diffusion horizons.\
**Resolution:** keep this extension separate unless a nonanticipative comparator and full accumulated error proof are found.

### Scope restrictions, not proof faults

The AdaGrad result assumes bounded realized coordinate gradients and globally bounded/locally Lipschitz SDE coefficients, a locally Lipschitz covariance factor, strictly positive initialized accumulators, and `delta_i^2 >= 2L_i^2`. The SDE's omitted accumulator diffusion is not an illicit simplification *here* because the resulting raw second-moment and cross defects are explicitly estimated. The same omission cannot automatically be presumed harmless for other adaptive optimizers. Correlated gradient coordinates are allowed only because this particular test function is coordinate-separable.

### Critical errors

**None identified in the checked core theorem and restricted AdaGrad proof.** This is an evidential statement about the audited source and the calculations above, not an absolute proof certification or a claim that unexamined AMSGrad arguments work.

## 6. Stage 2 strategy (proposal only; no new theorem proved in this audit)

1. **Preserve the verified core:** take `V=F-B`, generator certificate, signed discount-aware primitive defects, and the explicit budget/residual ledger as the starting interface. Avoid adding assumptions that already encode the desired discrete Lyapunov drift.
2. **Separate three proof obligations:** (i) a genuine SDE generator certificate with useful contraction/dissipation; (ii) a primitive one-step or finite-window comparison from actual algorithm coefficients and conditional moments; (iii) independently quantified growth/telescoping of the geometry or kinetic budget and the residual.
3. **Study standard directly preconditioned AdaGrad next:** write its *actual* current-gradient-dependent primal update, record all state increments and raw cross moments, and test whether an old-metric virtual SDE step plus an exact new-metric correction admits a small residual. First compare its Lyapunov certificate to the dual-averaging one; do not claim they are the same algorithm.
4. **Use AMSGrad without momentum as the decisive generality test:** explicitly retain the max operation and fixed exponential-memory coefficient. Examine a hybrid comparator (SDE flow for position under the predictable old metric, then the exact metric reset), with a monotone geometry budget; derive rate-scale bounds for reset losses rather than treating them as negligible by assertion.
5. **Only then add fixed momentum:** include the true fixed `beta_1` recursion, kinetic energy/corrected position, covariance cross terms and any fast-slow-timescale issue. If a macro-step split is required, specify it rather than silently scaling `beta_1` with the base stepsize.
6. **Protect the V7/V8 route:** do not modify or implicitly claim the old whole-window stochastic-flow regularity for nonsmooth or growing augmented states. If the common result ultimately has a local-generator and a split-reset verification as separate alternatives, say so in the theorem rather than overstate a uniform smooth-SDE mechanism.
7. **Referee checkpoint:** once one theorem really covers both AdaGrad formulations and AMSGrad without momentum, reassess whether a *single targeted* Pro review is justified. No Pro request is needed merely to archive this baseline.

### Stage 2 proof-obligation ledger

| Target | SDE generator | Primitive comparison | Geometry/budget rate | Additional issue |
|---|---|---|---|---|
| Dual-averaging AdaGrad | Checked | Checked under `delta_i^2 >= 2 L_i^2` | Checked via reciprocal accumulator | Generalising oracle/regularisation remains open |
| Primal AdaGrad | Unproved | Unproved | Unproved | New-metric dependence on current gradient |
| AMSGrad, no momentum | Unproved | Unproved | Unproved | Coordinatewise max, fixed second-moment memory |
| AMSGrad, fixed momentum | Unproved | Unproved | Unproved | Fixed first-moment timescale, kinetic and noise cross terms |

## 7. Next archival checkpoint and verification

Save this report as `AI_Output/Pro_Outputs/V9/V9_BASELINE_AUDIT.md` on `research/v9-adaptive-transfer`, with a corresponding entry in `AI_Output/Pro_Outputs/V9/README.md`. Do not edit the immutable `original_sources/` manuscript, `V7/main.tex`, `V8/main.tex` or the main branch. Before committing, verify exact changed paths, preserve any intervening commits, and run `git diff --check`. Report starting and resulting SHA and the final file URL. The contents of this report are an independent research audit, not a replacement for a final Pro mathematical referee check.
