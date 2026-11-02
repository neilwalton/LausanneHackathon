# RT progress — November 1, 2026

**Programme:** RT — Rate Transfer Paper. **Owned directory:** \`Papers/RateTransfer/\`.
**Branch:** \`rp/RT/finite-window-20261101\`, based on \`research/CO-coordination-20261101\` at \`5c2d614a7223045f9aa60817a3207c3cd60b99ce\`; main checked at \`0e05f15a9ed6857728f8cb0f449c6fb3bf73ae77\`.

## Stage record

- **RT-S00 — initial reconstruction completed:** V7 core proof/applications, older V3 SME2, V8 mixed theory, previous RT-S01, legacy one-sided quadratic literature, central coordination migration checked. New owner root was absent in checked branches; *created only in our branch*, without relocating historical files.
- **RT-S01 — active, mathematical source candidate:** \`PROOFS/RT_S01_1_Nonnormal_Covariance_Sharp_Window.md\` contains RT-LEM-001 and RT-THM-003 with line-by-line derivations. Removes symmetry/normality of H; applies to all Hurwitz \(H\) with harmonic \(a\min\Re\sigma(H)>1/2\). No IID/Gaussian/higher moments. Exact covariance-matched OU semigroup, self-closing \(O(n^{-1})\) moment bootstrap, global quadratic \(o(n^{-1})\) weak comparison and \(O(h_m^2)\) unconditional fixed-window comparison (conditional \(O(h_mV(X_m)+h_m^2)\)), covariance Lyapunov limit. Non-normal favorable-sign failure retained as scope warning.
- **Independent mathematical audit:** NOT performed. No claim promoted to established/Green. A separate audit brief is present under \`PLANNED_AUDITS/\`.
- **RT-S02–RT-S07:** planned, not started.

## Important limitations

The exact harmonic limiting covariance and nonnormal linear-SA rate are classical. Earlier RT-S01 already derived the SPD one-sided case. The specific semigroup proof architecture is the candidate contribution, not a verified novelty claim. The full finite-window estimate applies to **quadratic observables**, not arbitrary \(C^2\) or path functionals. Uniform moment stability is **derived**, not assumed. The natural OU reference is covariance matched but state-independent (time-varying Q allowed). No V1–V9 files edited.

## Immediate continuation

Independent RT-AUD-002 must recompute exact backward quadratic defect, prove the bootstrap genuinely closes, verify conditional finite-window estimate and Riemann asymptotic with nonnormal Jordan blocks, and compare with existing classical linear-SA literature. If it passes, investigate nonlinear state-dependent covariance at RT-S02. If it fails, write obstruction + minimal repair in RT-owned folder.

**Next stage to complete:** RT-S01 only after independent audit. **Last GitHub push:** See verified terminal branch commit in chat; do not infer a SHA from this file.
