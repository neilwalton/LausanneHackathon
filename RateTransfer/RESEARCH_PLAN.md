# RT — Finite-window Rate Transfer research plan

**Owner:** RT only. **Canonical write root:** \`Papers/RateTransfer/\`. **Date:** 2026-11-01.
**Isolation:** This plan and every associated proof/audit recommendation is confined to this folder. Other research areas, manuscript versions V1–V9, shared project/Kanban and root files are read-only. V7 remains the author's stable submission candidate and is not to be substantively edited without explicit approval.

## Sources and migration

The owner-root \`Papers/RateTransfer/\` was not present on main \`0e05f15a9ed6857728f8cb0f449c6fb3bf73ae77\` or branch \`research/CO-coordination-20261101\` when checked on 1 November 2026. This owner-specific directory is being created on branch \`rp/RT/finite-window-20261101\`, based on coordination SHA \`5c2d614a7223045f9aa60817a3207c3cd60b99ce\`. No relocation or deletion of historical RT sources was made. Earlier RT-owned history remains read-only at \`RESEARCH_PROGRAMME/WORK/RT/\` on \`rp/RT/dev\`, commit \`93dac103a27f6f176b8ab03212c7cb2dea8f9d38\`.

V7 finite-window theorem \`V7/main.tex:573–603\`; backward test and local/finite-window steps \`:259–291,2811–3191\`; discounted restart \`:3417–3603\`. Related V8 adds mixed dissipation and is separate. Legacy source audits \`MATH_AUDIT.md\`; existing quadratic one-sided comparison \`AI_Output/Pro_Outputs/ASTRA_FLAGSHIP_APPLICATION_AUDIT.md\` §8. The prior RT-S01 symmetric result and sign obstruction are not newly invented here.

## Programme (8 stages)

| ID | Mathematical target / motivation | Assumptions and dependencies | Falsification, completion test and deliverable |
|---|---|---|---|
| **RT-S00** | Reconstruct V7 finite-window, earlier V3 SME2, V8 mixed and exact existing audits to avoid duplicated research | Main and coordination Git history, source SHAs, literature; no manuscript edit | Source map and this plan; distinguish legacy independently audited, candidate and open. |
| **RT-S01** | Derive covariance-sharp true semigroup transfer beyond the V7 \(O(h_m)\) comparison; full leading covariance from an OU reference | Initially SPD drift, deterministic bounded conditional second covariance; RT-S01.1 extends to Hurwitz nonnormal H, \(2a\min\Re\sigma(H)>1\), harmonics | Full proof with no circular moment hypothesis, and finite-window estimates; audit must check \(\delta=2\), noncommuting Q, Jordan blocks. \`PROOFS/RT_S01_1_Nonnormal_Covariance_Sharp_Window.md\`. |
| **RT-S02** | Test nonlinear strong-convexity covariance-sharp transfer genuinely requiring the diffusion | \(C^4\) vector field, state-dependent covariance, weighted flow derivative and moment closure; may use SME2 *without confusing local with window* | Exact fixed-window \(O(h_m^2)\) quadratic observable theorem or minimal counterexample. |
| **RT-S03** | Derive moment stability from SDE Foster–Lyapunov certificates rather than assume \(M_p\) | V7 moment construction; coordinate with GC C5 *read-only* | Counterexample or noncircular weighted bootstrap; only record in RT folder. |
| **RT-S04** | Sharpness of restart error propagation and weighted signed defects | V7 block recursion, sign/Loewner assumptions, nonnormal obstruction | Abstract optimal residual theorem and matching adversarial example; independent audit. |
| **RT-S05** | Transfer for variable deterministic clocks and mixed-rate schedules | Finite-window constants uniform in start time; no random-clock claims | Precise schedule conditions, critical logs and a failure case. |
| **RT-S06** | Adversarial submission audit of V7 and first-order novelty value | Exact V7 SHA, genuine first-window theorem and three main applications; published precedents | Referee-grade conditional/PASS/FAIL findings plus author-only repair recommendations (no edits to paper). |
| **RT-S07** | Cross-programme interface + final submission decision | Independently audited RT theorem and V7 integrity | Point other programmes to exact RT-owned SHA and hypothesis list, never write their folders; author chooses manuscript content. |

**Parallel avenues:** RT-S01, S05 and S06 can proceed without each other. S02 requires rechecking V3 SME2; S03 checks GC C5 without editing GC; S04 follows first S01 audit. All later claims require independent proof audit, preferably separate agent/model. Discrete-generator-only replacements are not accepted as genuine finite-window proofs.

## Immediate mathematical work

Developer candidate RT-LEM-001 and RT-THM-003: an exact semigroup defect \(O(e^{-\lambda\tau}(h^2V+h^3))\), a noncircular moment bootstrap, and nonnormal harmonic covariance limit. This is a classical covariance limit with a potentially useful new proof route; prior-art comparison is not yet finished.
