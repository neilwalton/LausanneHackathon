# V9 adaptive-gradient research archive

**Research objective.** Develop and audit SDE rate-transfer results for
adaptive-gradient optimisation methods.

**Current status:** Research in progress. V9 results have not yet been
independently certified. This archive tracks research checkpoints; it does not
certify proofs or replace the repository's mathematical audit record.

The manuscript now lives at [`../main.tex`](../main.tex). It retains the V8
baseline and includes a derived, review-labelled appendix of candidate
arguments; the original research files in this archive remain unchanged. The
archive starts from `main`
commit [`34d6cbf561c4409d68a4200d6b2cce204392dbbe`](https://github.com/neilwalton/SGD_SDE/commit/34d6cbf561c4409d68a4200d6b2cce204392dbbe).

## Research checkpoints

| Stage | Deliverable | Proof status | Unresolved obligations | Commit SHA |
|---|---|---|---|---|
| Baseline audit | Map the V7/V8 rate-transfer results, assumptions, and proof dependencies relevant to adaptive methods. | Completed at the available-source scope; see [V9 baseline mathematical audit](V9_BASELINE_AUDIT.md). | Recover the three missing candidate sources listed below before extending the audit scope. | `835fe39b43b3cfa7f1d0030bf90e2f070a33a200` (audited source HEAD) |
| General theorem | State and prove a general adaptive-gradient SDE rate-transfer theorem. | The compensated theorem passed the source-level mathematical audit; V9 results are not independently certified. | The reserve condition remains application-specific; assess further theorem extensions and recover missing source provenance. | `835fe39b43b3cfa7f1d0030bf90e2f070a33a200` |
| AdaGrad | Establish and audit the AdaGrad specialization. | Restricted diagonal dual-averaging AdaGrad proof passed the source-level mathematical audit; directly preconditioned AdaGrad remains unverified. | Extend beyond bounded coordinate gradients and the stated regularisation condition; audit the actual directly preconditioned update. | `835fe39b43b3cfa7f1d0030bf90e2f070a33a200` |
| AMSGrad | Establish and audit the AMSGrad specialization. | Candidate source-level proofs are archived for AMSGrad without momentum and bias-corrected fixed-momentum AMSGrad; independent mathematical audit pending. | Resolve the max, memory, budget, reset-loss, and bias-correction obligations before certification. | — |
| Momentum | Extend the transfer framework to momentum methods. | Unverified for adaptive momentum methods. | Establish the actual momentum recursion, kinetic estimates, and noise cross-term bounds. | — |
| Integration | Integrate accepted results into a coherent V9 manuscript and audit record. | Pending; no V9 result independently certified. | Complete the preceding audits, reconcile notation and assumptions, and validate the integrated manuscript. | — |

## Exact-corrector dual-averaging AdaGrad candidate (25 October 2026)

- [Standalone LaTeX research note](V9_ADAGRAD_EXACT_CORRECTOR_NOTE.tex) proposes a reciprocal-accumulator corrector and an exact one-step identity that bypasses the earlier third-order Taylor bound. The candidate has a zero-residual local generator comparison and relaxes the initial-regularisation restriction to `delta_i > 0` under the stated bounded-coordinate assumptions.
- **Status:** provisional research candidate; symbolic algebra checked and LaTeX compiled, but no independent mathematical audit or Lean verification. This is specifically the diagonal **dual-averaging** algorithm, not directly preconditioned primal AdaGrad or AMSGrad. It does not claim two-sided finite-window SDE weak-semigroup comparison.
- Standalone build: `latexmk -pdf -interaction=nonstopmode V9_ADAGRAD_EXACT_CORRECTOR_NOTE.tex` from `V9/research/`. The original archived proof is left unchanged.

## Related V7 and V8 materials

- [V7 README](../../V7/README.md) and [V7 manuscript](../../V7/main.tex) — preserved predecessor.
- [V8 README](../../V8/README.md) and [V8 manuscript](../../V8/main.tex) — current rate-transfer framework.
- [Mathematical audit record](../../../../Resources/Legacy/MATH_AUDIT.md) — includes the scope and limits of the V8 source-level audit; it is not independent certification of V9.

## Stage 2 research documents

- [`V9_STAGE2_SPLIT_GENERATOR_NOTE.tex`](V9_STAGE2_SPLIT_GENERATOR_NOTE.tex) — INTERIM / PARTIAL standalone note.
- [`V9_STAGE2_FINDINGS.md`](V9_STAGE2_FINDINGS.md) — INTERIM / PARTIAL findings; no independent certification.
- [`V9_STAGE2_RATE_CLOSURE_PROOFS.tex`](V9_STAGE2_RATE_CLOSURE_PROOFS.tex) — NEW STAGE 2 CANDIDATE RESULTS; source-level checks completed, independent mathematical audit pending.
- [`V9_STAGE2_RATE_CLOSURE_FINDINGS.md`](V9_STAGE2_RATE_CLOSURE_FINDINGS.md) — NEW STAGE 2 CANDIDATE RESULTS; source-level checks completed, independent mathematical audit pending.

The Stage 1 audit and the Stage 2 documents are research evidence with
different scopes. Neither establishes full standard AdaGrad or AMSGrad
guarantees. The bias-corrected fixed-momentum AMSGrad result remains a
candidate pending independent audit.

## New Stage 2 candidate results

The rate-closure documents record source-level checks, with independent
mathematical audit pending, for a bounded-metric finite-variation transfer
theorem; candidate rate proofs for AMSGrad without momentum and fixed-momentum
AMSGrad; a restricted coordinatewise-alignment rate proof for unprojected
primal AdaGrad; and a general convex bounded-domain rate proof for projected
primal AdaGrad. General unprojected coupled-convex AdaGrad remains an
unresolved proof obligation. These are research candidates, not certified
mathematical results.

## Obstruction-resolution continuation

- [`V9_STAGE2_OBSTRUCTION_RESOLUTION.tex`](V9_STAGE2_OBSTRUCTION_RESOLUTION.tex)
  — candidate source-level analysis of bias-corrected fixed-momentum AMSGrad
  and coupled convex primal AdaGrad with a bounded minimizer set under the
  specified smoothness and bounded-oracle assumptions; independent audit
  pending.
- [`V9_STAGE2_OBSTRUCTION_AUDIT.md`](V9_STAGE2_OBSTRUCTION_AUDIT.md) — targeted
  source-level audit and unresolved obligations; not certification.
- [`V9_NEXT_CHAT_HANDOFF_2026-10-22.md`](V9_NEXT_CHAT_HANDOFF_2026-10-22.md) —
  provenance and next-step handoff.

The unbounded-minimizer-set case and stronger whole-window comparison remain
unresolved. The earlier Stage 2 candidate results and the Stage 1 audit are
preserved above.

## Stage 3 consolidation

- [Theorem-dependency inventory](V9_STAGE3_THEOREM_DEPENDENCY_MAP.md) records overlaps, extensions and distinct obligations across the candidate proofs.
- [Proof-status ledger](V9_PROOF_STATUS.md) separates inherited V8 results, Stage 1 audited material and unaudited Stage 2 candidates.
- The manuscript uses the derived integration wrapper [`../appendix/adaptive_candidates.tex`](../appendix/adaptive_candidates.tex); the original research files above are preserved byte-for-byte.
- The consolidated appendix contains the compensated theorem, frozen-geometry resets, bounded-metric finite variation, martingale stability, AMSGrad variants, and restricted/projected/coupled-convex AdaGrad candidates. Their statuses remain source-level candidate or Stage 1 audited. None is newly certified by this consolidation.

## V9 baseline audit

The [V9 baseline mathematical audit](V9_BASELINE_AUDIT.md) records a
source-level audit of the compensated theorem and the restricted diagonal
dual-averaging AdaGrad proof. It found no blocking mathematical error in those
checked arguments. This finding is limited to the available sources and is not
formal verification or independent proof certification. Directly preconditioned
AdaGrad, AMSGrad, and adaptive momentum remain unverified.

## Original V9 candidate source register

The statuses below record exact-filename searches of the project workspace,
its parent directory, and local research-output locations under `Documents`.
Recovered files are archived byte-for-byte. Archiving does not constitute a
mathematical audit.

| Original filename | Archived repository path | Original local location | SHA-256 | Recovery status |
|---|---|---|---|---|
| `compensated_mixed_rate_transfer_proof.tex` | [`original_sources/compensated_mixed_rate_transfer_proof.tex`](original_sources/compensated_mixed_rate_transfer_proof.tex) | `AI_Output/Pro_Outputs/compensated_mixed_rate_transfer_proof.tex` on `research/v9-adaptive-transfer` | `25b1fc0a847e48519fbfa50ee0cd480df2de17df33d44c22ff0faff0c257568d` | Recovered unchanged at the new V9 location; compensated theorem and restricted dual-averaging AdaGrad proof passed the source-level audit recorded in [V9_BASELINE_AUDIT.md](V9_BASELINE_AUDIT.md). Not formal verification or independent certification. |
| `ADAPTIVE_GRADIENT_SDE_RATE_TRANSFER.tex` | — | Not located in the searched project and local research-output locations. | — | NOT YET RECOVERED. |
| `ADAPTIVE_GRADIENT_TRANSFER_FINDINGS.md` | — | Not located in the searched project and local research-output locations. | — | NOT YET RECOVERED. |
| `ADAPTIVE_GRADIENT_TRANSFER_AUDIT.md` | — | Not located in the searched project and local research-output locations. | — | NOT YET RECOVERED. |

Do not reconstruct missing candidate files from summaries or derivative
documents. Record a checksum and the original location when additional original
sources are recovered.
