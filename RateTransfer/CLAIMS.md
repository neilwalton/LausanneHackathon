# RT claims — own branch, developer-only status

| Claim | Exact owned source | Precise scope and proof status |
|---|---|---|
| **RT-LEM-001** | \`PROOFS/RT_S01_1_Nonnormal_Covariance_Sharp_Window.md\` eqs (A)–(C), (1)–(7) | Generic \(e^{-\lambda\tau}(h^2V+h^3)\) true backward-semigroup defect + harmonic \(a\lambda>1\) and SDE envelope imply uniform \(O(n^{-1})\) moments, and \(\;o(n^{-1})\) weak error for controlled tests. **Developer candidate; NOT independently audited.** |
| **RT-THM-003** | same eqs (8)–(37) | Nonnormal positive-stable linear SA (H eigenvalues in right half-plane), \(a\rho>1/2\), deterministic bounded conditional covariance, only second moments, exact matched OU, \(O(h_mV(X_m)+h_m^2)\) conditional fixed-window transfer and \(O(h_m^2)\) mean transfer; \(o(n^{-1})\) all-horizon quadratic weak error and Lyapunov limit if \(Q_k\to Q_\infty\). **Developer candidate; NOT independently audited.** |
| **RT-OBS-003** | same | Positive stable nonnormal H violates favourable Euclidean one-sided Euler/flow sign but still falls under the two-sided theorem. **Developer-sourced example; independent audit open.** |

**Inherited, not new:** RT-THM-001/002 and RT-OBS-001/002 from historical \`rp/RT/dev\`, and earlier ASTRA E1/E2 one-sided quadratic transfer.

**Novelty boundary:** No claim to a new stochastic-approximation asymptotic covariance or global rate, no full-law weak convergence or nonlinear theorem. Independent auditor (another session) required. This file is not the shared coordination claim register.
