# V8 to V9: integration of the proved compensated transfer theorem

## 1. Status, inputs, and editing boundary

This is an **implementation plan for the accompanying completed research proof**, not another request to discover a theorem.

Repository: `neilwalton/SGD_SDE`  
Branch inspected: `main`  
Inspected commit: `34d6cbf561c4409d68a4200d6b2cce204392dbbe`  
Authoritative starting manuscript: `V8/main.tex`  
Bibliography: `V8/mybib.bib`  
Mathematical source: `compensated_mixed_rate_transfer_proof.tex`  
Checking record: `COMPENSATED_TRANSFER_AUDIT.md`

The proof is complete for its explicitly stated primitive tests. Its AdaGrad verification assumes bounded coordinate gradients, positive regularisation satisfying `delta_i^2 >= 2 L_i^2`, and the stated regularity of the mean, second moments, and covariance factor. These are restrictions of the proved result, not tasks that an implementation agent should silently remove.

**Do not edit V8, its predecessors, or GitHub from this research chat.** An authorised coding agent should create V9 after the author approves this integration. Do not commit or push without explicit authorisation. No V9 manuscript or repository modification is claimed to have been made by this deliverable.

Before implementation, refresh the branch and inspect its status and relevant uncommitted changes. If the mathematical source has materially changed, reconcile against the inspected commit and report the difference before applying changes. Do not overwrite newer author edits.

Read the repository's `AGENTS.md`, `PAPER_CONTEXT.md`, and applicable pinned `writing-guidance/` instructions. Use its existing mathematical review macros and proof/subfile conventions. Do not retrieve or update a separate writing-guidance repository.

## 2. Mathematical handoff

**Mathematical purpose:** Extend the V8 mixed rate-transfer conclusion to a signed Lyapunov potential `V = F - B`, with `F,B >= 0`, a general budget `B`, and a single running cost `Phi`.

**Accepted argument:** The SDE generator supplies the continuous certificate. A proved directional Taylor lemma bounds the discrete generator defect from conditional raw moments and derivatives. An explicit quantitative reserve test lets the continuous slack absorb that defect. A discount-aware one-step comparison then gives the conditional finite-window envelope, and the original scalar discount/restart composition gives the global bound. AdaGrad verifies the derivative test with a summable reciprocal-accumulator error.

**Reader path:** Continuous compensated envelope -> primitive local comparison -> mixed one-step envelope -> conditional fixed windows -> discounted restart -> recovery of V8 -> AdaGrad verification and bound.

**Editing scope:** Create V9 from V8, add the compensated theorem and supporting proof, and make only the necessary application and interpretation changes. Preserve the existing classical theorem, proof machinery, schedule results, and examples in the first integration pass.

**Must preserve:** The old theorem's assumptions and conclusions; `V` as the rate potential; one public `Phi`; general `B`; actual endpoint indices; exact forcing or its explicitly stated correction; the distinction between raw moments and covariance; the restricted AdaGrad assumptions; realised accumulators; all existing author review markup.

### What is, and is not, established

The new theorem is a **primitive generator-transfer extension**. It retains V8's local-to-window-to-restart structure. It does not establish a new two-sided weak comparison with one augmented AdaGrad diffusion run over an entire window, or a new stochastic-flow regularity theorem for that augmented state.

V8's original stochastic-flow and backward-semigroup results remain valid in their original class and must remain available. The new `C^2` primitive route recovers V8 without requiring a third derivative of its old Lyapunov functions. The `C^3` weighted route is an additional sufficient verification mechanism, not a new requirement on every example.

The quantitative reserve test is a real analytic hypothesis. It is expressed only in derivatives, conditional oracle moments, and the SDE certificate, not a hypothesised difference of potential values. The source proof explicitly verifies it for AdaGrad and the original V8 class. Do not abbreviate this verification to “assume the comparison holds.”

## 3. The exact theorem to incorporate

Use the statement and definitions in Section 1 of `compensated_mixed_rate_transfer_proof.tex`, with labels:

- `eq:v9-recursion`, `eq:v9-sde`, `eq:v9-generator`;
- `eq:v9-compensation`, `eq:v9-generator-certificate`;
- `eq:v9-kernels`, `eq:v9-cell-data`, `eq:v9-discount-cell`;
- `eq:v9-c2-test`, `eq:v9-c2-defect`;
- `eq:v9-c3-test`, `eq:v9-c3-defect`;
- `eq:v9-reserve-test`;
- `thm:v9-compensated-transfer`;
- `eq:v9-conditional-transfer`, `eq:v9-main-bound`.

The generator certificate is

\[
\mathcal L_t V(u)\le -\lambda(t)F(u)-\Phi(u)+g(t),\qquad V=F-B.
\]

The global conclusion is

\[
\begin{aligned}
\mathbb EF(U_N)+\sum_{k<N}\alpha_kR(t_{k+1},t_N)\mathbb E\Phi(U_k)
&\le R(0,t_N)\mathbb EF(U_0)
 +\int_0^{t_N}R(s,t_N)g(s)\,ds\\
&\quad+\sum_{k<N}R(t_{k+1},t_N)
  \mathbb E[B(U_{k+1})-B(U_k)]\\
&\quad+\sum_{k<N}R(t_{k+1},t_N)\mathbb Ee_k.
\end{aligned}
\]

The exact continuous forcing is justified by the discount-aware primitive test. In particular, define

\[
\omega_k=\int_{t_k}^{t_{k+1}}R(s,t_{k+1})\,ds.
\]

The local reserve condition contains `(alpha_k - omega_k)(L_k V + Phi)`. Do not omit that term when `lambda` is nonzero.

### Why the proof has a new explicit hypothesis

The derivative tests bound the defect by `d_k`, where one may use either

\[
d_k=\frac{\alpha_k^2}{2}\bigl(T_{2,k}-A_k:D^2V\bigr)
\]

or

\[
d_k=\frac{\alpha_k^2}{2}(M_k-A_k):D^2V
      +\frac{\alpha_k^3}{6}T_{3,k}.
\]

Here `T_2,T_3` are the conditional directional derivative bounds defined in the proof, and `M_k = E[H H^T | F_k]` is a raw second moment. Its difference from the chosen diffusion covariance includes the mean-squared contribution even when the covariance is matched. These formulas and their proof are essential, not explanatory material to be cut.

### Simpler endpoint-forcing variant

Section `sec:v9-endpoint` also proves the earlier unweighted formulation. It produces endpoint-weighted forcing and the nonnegative correction `Q_N` in `eq:v9-forcing-correction` when rewritten as a continuous convolution. It can be kept as an appendix remark. Do not mix its hypotheses with the exact-forcing conclusion of the principal theorem.

## 4. Create a clean V9 baseline

1. Record `git rev-parse HEAD`, `git status --short`, and relevant diffs. Confirm the V8 theorem and proof labels below.
2. Inspect the tracked V8 source/dependency inventory. Create `V9/` from those files, preserving the source, bibliography, class/style files, and required local template files. Do not copy auxiliary build products or unrelated files.
3. Keep relative references to `../writing-guidance/` valid. Preserve that pinned shared directory without changing it.
4. Compile the unmodified V9 copy into an isolated build directory, using the actual V8 build command as the template:

   ```sh
   cd V9
   latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/tmp/sgd-sde-v9-baseline main.tex
   ```

5. Record pre-existing warnings. This baseline build distinguishes old warnings from introduced ones. Do not silently fix unrelated warnings.
6. Record hashes of the tracked V8 sources before and after integration, or verify their diff is empty.

The research proof itself has been built as a standalone article. That is not evidence that a V9 integration already compiles.

## 5. Integration map: statements and notation

### A. Preserve the classical branch

File: `V9/main.tex`  
Regions: `assum:v3-primitive-finite-window`, `thm:main-rate-transfer`, `eq:main-rate-transfer-bound`  
Action: **KEEP**, then add a precise cross-reference to the new result.

For the first minimal-change V9 pass, retain the old theorem's formal statement and stable labels, and insert its compensated extension immediately afterwards. Explain that the original conclusion is a classical specialisation verified by `cor:v9-v8-recovery`. Do not globally renumber or relabel the old theorem in this pass. LaTeX may update displayed numbers automatically; all prose references must use labels.

This preserves every existing application reference and avoids unnecessary changes to the old proof chain. Consolidating the public theorem numbering can be a later author-approved presentation edit.

Suggested marked text immediately before the new formulation:

> The preceding theorem uses a nonnegative potential and a uniform state-moment bound. We now permit a signed potential `V=F-B`, where `F` is a nonnegative energy and `B` is a nonnegative compensating budget. The additional primitive comparison conditions allow the approximation error to depend on the current state. They give the same discounted propagation rule, with the budget increments retained explicitly.

Mode: CONSTRAINED EXPOSITION. Preserve this mathematical meaning without making claims of whole-window weak approximation for AdaGrad.

### B. Add the compensated primitive assumptions

File: `V9/main.tex` and, where needed for length, a new supporting subfile  
Anchor: `sec:v3-first-order-standing-assumptions` / `sec:main-rate-transfer-theorem`  
Action: INSERT a new subsection before the compensated theorem.

Use Section 1 of the proof as the exact mathematical source. Retain:

- the open state domain and admissible update segments;
- the chosen diffusion covariance, which may differ from the full augmented oracle covariance;
- both `C^2` and `C^3` tests as alternatives;
- the finite-prefix integrability conditions;
- the quantitative reserve inequality;
- the single running cost and general budget.

Do not strengthen the old Assumption 1 to require `C^3` regularity of the old rate potential. Do not replace its uniform moment assumption globally with an unsupported assertion: the new branch uses finite-prefix integrability plus an explicit error bound, while the classical branch still obtains its old conclusion through `M_p`.

### C. Insert the compensated theorem

Action: INSERT `thm:v9-compensated-transfer` and `eq:v9-main-bound` from the proof, together with the zero-contraction specialisation `eq:v9-undiscounted-bound`.

The conditional version can be placed in the proof appendix, but must remain proved and clearly referenced. Do not add coordinate functions `D_i` or a second independently specified running cost to the general statement.

### D. Notation register

Audit the current notation register and update only affected roles. Retain:

- `V`: the possibly signed rate potential;
- `F`: nonnegative compensated energy;
- `B`: nonnegative budget function;
- `Phi`: one running cost;
- Brownian motion: the existing bold notation, or `mathcal W` in the new material, kept distinct from scalar `B`;
- `U_k`: augmented recursion in the new theorem, typographically distinguished from a scalar Foster certificate elsewhere.

`omega_k`, `d_k`, `T_{2,k}`, and `T_{3,k}` can remain local to the new primitive subsection. The generator slack is defined only inside the proof; it is not a second public objective.

## 6. Integration map: proof body

Keep the supplied standalone `.tex` as a research master. Do not directly `\input` its article preamble, title, table of contents, or research bibliography into the manuscript.

Create manuscript body subfiles using the repository's pinned instructions in `writing-guidance/latex-support/subfiles-and-standalone.md`. Inherit `V9/main.tex` through the appropriate relative `subfiles` path, use the existing proof wrappers, and check macro collisions before importing any new definitions. Preserve the supplied standalone master as a separately buildable mathematical reference.

Place the long proof immediately after the existing mixed-transfer proof block in the appendix, before unrelated application or future-research material. Locate it by actual labels, not remembered line numbers.

### V8-to-V9 proof correspondence

| Existing V8 anchor | Action in V9 | New proved component |
|---|---|---|
| `lem:v8-mixed-sde-envelope` | Retain; add signed extension | `lem:v9-sde-envelope` |
| `lem:v8-weighted-running-cost-quadrature` | Retain for original class | New branch uses discount-aware generator quadrature in `eq:v9-reserve-test` |
| `prop:v8-one-step-mixed-comparison` | Retain; add new verification | `lem:v9-directional-comparison` and `lem:v9-one-step-envelope` |
| `prop:v8-mixed-window-envelope` | Retain; add compensated conditional statement | `eq:v9-conditional-transfer` and `sec:v9-windows` |
| `prop:v8-mixed-block-residual-transfer` | Preserve unchanged | Exact budget/error sums use the same scalar composition, without forcing signed budgets into a nonnegative block residual |
| `thm:v8-abstract-mixed-transfer` | Preserve unchanged | New theorem's window/restart proof, including the last partial window |
| `thm:main-rate-transfer` | Preserve classical statement and labels | `cor:v9-v8-recovery` proves recovery from new tests |
| Original stochastic-flow/semigroup lemmas | Preserve unchanged | No new augmented-flow claim is made |

Import proofs in this order:

1. `lem:v9-sde-envelope`: localisation with domination of the negative part through `B`.
2. `lem:v9-directional-comparison`: both primitive Taylor tests, including raw-moment/covariance mismatch and conditional integral remainder.
3. `lem:v9-one-step-envelope`: exact discount-aware algebra.
4. Proof of `thm:v9-compensated-transfer`: conditional telescope and forcing identity.
5. `sec:v9-windows`: conditional fixed-window and restart composition; budget summation by parts.
6. `sec:v9-endpoint`: optional unweighted formulation and forcing correction.
7. `cor:v9-v8-recovery` and `lem:v9-window-moments`: full verification of the legacy class and corrected comparison of endpoint errors with the continuous convolution.
8. AdaGrad verification and compatibility results below.

Avoid a duplicated theorem or proof in the compiled manuscript. If the public theorem appears in the main text, retain only its proof in the corresponding appendix location. The standalone research master retains the complete statement and proof together.

## 7. Add the AdaGrad application only in its proved scope

Use `sec:v9-adagrad` and the formal statements in the proof, without changing the algorithm to directly preconditioned SGD.

The main-text application can be brief: define the augmented recursion, state the SDE, define `F,B,V`, give its generator identity, and state the resulting objective bound. Put the full primitive verification in the appendix.

Required appendix sequence:

- `lem:v9-adagrad-wellposed`: global coefficient bounds, local regularity, positive domain, finite-prefix integrability, and square-integrable Itô martingale;
- `lem:v9-adagrad-generator`: exact SDE identity;
- `prop:v9-adagrad-primitive`: state-dependent directional third-derivative verification;
- `lem:v9-adagrad-summability`: reciprocal telescoping;
- `thm:v9-adagrad-rate`: application of the general theorem and Jensen averaging;
- `prop:v9-hindsight`: exact realised weighted-diagonal identity.

### Exact assumptions

State all of the following, not just “bounded gradients”:

- unbiased conditional gradient mean;
- conditional covariance and second-moment functions;
- `|G_{k+1,i}| <= L_i` along the recursion;
- global coefficient bounds `|m_i(x)| <= L_i`, `0 <= a_i(x) <= L_i^2` at all SDE states;
- locally Lipschitz `m`, `a_i`, and an explicitly assumed locally Lipschitz covariance factor;
- `h=eta^2`, `Y_0=0`, `Z_{0,i}=h delta_i^2`;
- `delta_i>0` and `delta_i^2 >= 2 L_i^2`;
- the exact dual-averaging update and correct gradient evaluation index.

There is no independence assumption across coordinates and no uniform full-state moment bound.

### Exact error and rate

The proof establishes

\[
\sum_{k<N}\mathbb E e_k
 \le C_A h^{3/2}\sum_i\frac{L_i^2}{\delta_i},\qquad
C_A=\frac{189}{64}(1+\sqrt{3/2})\sqrt{3/2}.
\]

The final rate keeps the SDE leading coefficients and the actual random squared-gradient accumulators. Use `eq:v9-adagrad-final`, including the favourable negative initial correction. A simpler main-text version may drop both favourable negative terms and state the explicit `C_A eta/N sum_i L_i^2/delta_i` correction.

Do not replace realised accumulators by expected conditional second moments, move the hindsight minimum outside expectation, or claim an unweighted comparator when coordinate coefficients differ. Do not claim the correction is lower order on every trajectory: when accumulators stay bounded, the leading adaptive term can itself have order `N^{-1}`.

The proof uses the accumulator identity to sum the error, but does not use the exact discrete **energy** identity as its primitive verification.

## 8. Existing examples and manuscript-wide compatibility

### Strongly convex SGD

Anchor: `sec:v3-strongly-convex-worked-verification`.

Retain the V8 model and its old proof. The new recovery corollary uses `B=0`, `F=V`, `Phi=0`, `lambda=2 mu`, and `g=alpha tr Sigma`. The proof document independently supplies an auxiliary stability check under the original moment assumptions. No bounded-gradient condition is imported from AdaGrad. Preserve the old schedule corollaries and contraction exponent.

### Heavy Ball

Anchor: `sec:v6-heavy-ball`.

Retain the V8 energy and damping notation. The proof's local renaming of the damping parameter to `gamma` only avoids collision with AdaGrad in the standalone discussion; do not rename it throughout the manuscript without a separate reason. The new recovery uses `B=0`, `Phi=0`, `lambda_HB=sqrt(mu)/2` and retains the geometric transient plus `O(h)` floor under the old small-step and third-moment conditions.

### Convex SGD

The inspected active main text has no separate general-convex SGD subsection corresponding to the strongly convex and Heavy Ball sections. Do not claim otherwise. Add the short calibration `cor:v9-convex-sgd` only where it helps explain the single running-cost case, preferably in an appendix. It assumes a uniformly bounded oracle second moment and obtains the classical weighted-average bound through the new theorem with zero additional comparison error. It does not assert that convexity alone implies uniform state moments.

### Variance-reduced kinetic subspace method

Anchors: `sec:vrksd-motivating-example`, `sec:vrksd-appendix`, and existing VRKSD theorem labels.

Preserve the model, proof, assumptions, and rate unchanged. Its existing classical transfer interface remains available. The new research proof is not a fresh audit of that full application.

### Abstract, introduction, and application recipe

Update only statements that would otherwise incorrectly insist that every rate potential is nonnegative or that every application requires a uniform moment of the entire augmented state. Distinguish the original branch from the compensated extension. Keep broad novelty, optimality, and related-work claims unchanged.

Suggested exact mathematical message:

> The compensated extension allows `V=F-B` with nonnegative energy `F` and budget `B`. A derivative-and-moment comparison transfers the SDE inequality while retaining the realised budget increments. For the stated diagonal dual-averaging AdaGrad model, the comparison error is summable and the resulting bound preserves the SDE's leading coordinatewise coefficients.

Do not call this a new unrestricted stochastic-flow approximation theorem.

## 9. Corrections that must survive implementation

1. **Discount direction.** The endpoint error sum is at least the continuous convolution. The valid upper comparison includes `exp(bar_lambda alpha_max)`; see `eq:v9-correct-discount-comparison`.
2. **Forcing.** The principal theorem uses the discount-aware reserve test and exact continuous forcing. The unweighted alternative requires `Q_N`; do not silently identify the two.
3. **Signed localisation.** The continuous proof controls `sup B` before applying Fatou to nonnegative quantities. Do not apply Fatou directly to signed `V`.
4. **Contraction/budget.** Contraction acts on `F`. The SDE envelope includes the negative integral of `lambda R E B`. The discrete budget is the exact weighted increment sum; it need not be monotone for the algebra.
5. **Moments.** `M_k` is a raw second moment, not a covariance. The mean-squared term remains even when the covariance matches.
6. **Constants and restrictions.** Retain the checked polynomials, the state-dependent `r_{k,i}`, the regularisation restriction, and the factors of `h`.

## 10. Verification and delivery checklist

Before reporting implementation complete:

- Confirm that V8 and its predecessors have no changes.
- Verify every label imported from the standalone proof exists exactly once in the compiled manuscript.
- Search for stale claims that all rate potentials are nonnegative, all augmented states have uniform moments, or the new AdaGrad result is a whole-window weak-SDE comparison.
- Check every instance of the reserve condition, forcing integral, budget sign, and endpoint index against the supplied proof.
- Check that the old `C^2` route remains present and no unnecessary third derivative is imposed on legacy potentials.
- Check all AdaGrad assumptions and the actual update timing.
- Verify that existing schedule, strongly convex SGD, Heavy Ball, and VRKSD conclusions remain unchanged.
- Build the revised V9 with `latexmk` in a separate output directory. Resolve introduced errors, undefined references, duplicated labels, and overflowing displayed formulas.
- Build the standalone research proof separately. Follow the pinned subfile convention for new manuscript-body files.
- Inspect a rendered PDF, especially the new theorem, reserve test, Taylor bounds, and final AdaGrad inequality.
- Review both the normal review-markup output and a clean preview without accepting existing author edits.
- Inspect the source diff and classify every substantive mathematical change.

Successful compilation is not proof of correctness. The implementation agent should compare formulas against the established research proof, not independently invent replacements to make a build pass.

Stop and report if a missing source anchor, incompatible newer edit, mathematical discrepancy, or notation collision would require changing the proved assumptions or result. Do not silently repair mathematics.

### Final implementation report

Report the starting commit; any authorised ending commit; files created/modified; new result labels; whether V8 remained unchanged; compilation results and introduced/resolved warnings; scope of PDF inspection; and any unresolved mathematical concern. If no commit was authorised, say that the result is local only. Do not claim a repository update or publication that did not occur.
