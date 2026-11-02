# V9 proof-status ledger

This ledger separates inherited V8 results, source-level audited material and
candidate V9 mathematics. Inclusion in the consolidated manuscript is not
independent proof certification and does not imply Lean verification.

| Result | Classification | Current evidence | Remaining review obligation |
|---|---|---|---|
| V8 mixed rate-transfer theorem | Established prior V8 result | Main V8 manuscript and existing audit records | Preserve inherited hypotheses and references. |
| Compensated rate-transfer theorem | Stage 1 source-level audited | `V9_BASELINE_AUDIT.md` and original recovered source | Independent adversarial review; no Lean certificate. |
| Restricted diagonal dual-averaging AdaGrad | Stage 1 source-level audited | Same audit and source | Confirm scope does not extend to directly preconditioned AdaGrad. |
| Frozen geometry / exact resets | Interim Stage 2 candidate | Split-generator note and findings | Establish the precise whole-window comparison, if claimed. |
| Bounded metric, AMSGrad, fixed momentum and bias correction | Stage 2 source-level candidates | Rate-closure and obstruction-resolution sources | Check memory, reset, martingale, bias-correction and uniformity estimates. |
| Restricted, projected and coupled-convex primal AdaGrad | Stage 2 source-level candidates | Rate-closure and obstruction-resolution sources | Check algorithm-specific assumptions; general unprojected coupled case remains open. |

The consolidated appendix is a review container for these arguments. No new
entry is formally Lean-verified. The flat-objective example is an obstruction
to an unstated horizon-uniform moment claim, not a convergence result.
