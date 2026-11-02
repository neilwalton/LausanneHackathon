# RT-AUD-002 — Adversarial audit: nonnormal covariance-sharp genuine finite-window transfer

**Source:** \`Papers/RateTransfer/PROOFS/RT_S01_1_Nonnormal_Covariance_Sharp_Window.md\`. **Branch:** \`rp/RT/finite-window-20261101\`; read exact final SHA in handoff at audit time. Audit must be performed by a separate session/model from the RT-S01.1 developer. No self-audit certification.

## Mandatory separate verdicts: PASS / CONDITIONAL / FAIL / NOT CHECKED

- RT-LEM-001(A)+(B) -> (1): harmonic weighted self-closing moment bootstrap without circular \(M_p\).
- RT-LEM-001(C) -> (2): exact weak backward telescope and \(o(n^{-1})\), including \(\delta=2\) critical logarithm.
- RT-THM-003(i): conditional finite-window \(O(h_mV(X_m)+h_m^2)\) for all symmetric quadratic tests and all terminal indices through \(N_T(m)\).
- RT-THM-003(ii): global \(O(1/n)\) and window \(O(h_m^2)\) mean estimates.
- RT-THM-003(iii): nuclear-norm global weak estimate, noncommuting covariance, Jordan blocks.
- RT-THM-003(iv): OU Riemann integral and exact matrix Lyapunov constant; centered covariance deduction.
- RT-OBS-003: minimal 2x2 sign failure while remaining within theorem's spectral assumptions.

## Independent falsification

1. Recompute exact OU transition in eq (22), including orientation \(e^{-H^{\mathsf T}r} M e^{-Hr}\) and deterministic initial random variable.
2. Check all constants are uniform in \(k,n,m\), even if initial Euler step is unstable, and \(h_m\) not assumed \(<1/\|H\|\).
3. Test lemma assumption (A) for all \(n\) and use of \(C_0\); is \(C_0\) carried through?
4. Derive harmonic estimate (5); check feedback \(\epsilon_n\to0\), early finite-prefix maxima and arbitrary \(n_0>0\).
5. In fixed-window (29), check conditional filtration tower and stopping index \(N_T(m)\) is deterministic.
6. Confirm \(\sup_k\operatorname{tr}Q_k\) alone controls every covariance trace, including \(Q_k\) not diagonal in H's Jordan basis.
7. Re-derive prefix-smallness eq (34) for \(\beta\in(1/(2a),\rho)\) without spectral diagonalization; \(Q_k\to Q_\infty\) may be arbitrarily slow.
8. Verify Lyapunov equation (17) and the factor \(a^2\), plus the mean \(O(n^{-a\beta})\) proof with singular early Euler factors.
9. Check classical SA literature and prior source duplication (V3/V4 Z16, ASTRA E1/E2, Fabian, Mou et al.).
10. Attempt a counterexample at \(\delta=1\), biased/Markov noise, random \(Q_k\), and nonlinear drift; keep outside stated theorem scope.

**Required output:** an independent report written **only** under \`Papers/RateTransfer/PLANNED_AUDITS/\` or \`Papers/RateTransfer/AUDITS/\` on the auditor's own RT audit branch, documenting all verdicts and exact audited SHA. Developer may not write a PASS report. An audited Green status requires exact commit/source match and integration authorisation.
