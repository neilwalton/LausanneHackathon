# Transport-Corrected Momentum GTD status

**Status:** source-level application; algebra and stated stability comparison checked for the finite-support IID model. The convergence conclusion is conditional on the existing V7 Rate Transfer Theorem and Foster--Lyapunov Stability Transfer Proposition. This note is not an independent external audit or a formal proof of V7.

## Algorithm and assumptions

For finite-support IID samples, independent of the initialization, let $A_i=\phi_i(\phi_i-\rho\phi_i')^\top$, $b_i=r_i\phi_i$, $A=\mathbb EA_I$ nonsingular, and $b=\mathbb Eb_I$. Set $\theta^\star=A^{-1}b$. With $\gamma,\tau>0$ and $\alpha_n=a/(n+n_0)$, the recursion in `main.tex`, Section~\ref{sec:transport-momentum-gtd}, adds the same-sample critic transport $-A_{I_{n+1}}v_n$. It uses no population $A$ or inverse. It targets the norm-of-expected-update objective $\frac12\|A\theta-b\|^2$, not GTD2's covariance-weighted MSPBE.

## Checked claims

The coordinate $x=\theta-\theta^\star$, $u=w+Ax$ gives $\dot u=-\tau u$ and $\dot v=-A^\top Ax-\gamma v+A^\top u$: the mean $Av$ term cancels. The corrected mean matrix is Hurwitz for every positive $\gamma,\tau$. Removing only the transport gives mode polynomial $\lambda^3+(\gamma+\tau)\lambda^2+\gamma\tau\lambda+\tau s_j^2$ and Routh--Hurwitz condition $\gamma(\gamma+\tau)>\|A\|_2^2$; the corrected mode polynomial factors as $(\lambda+\tau)(\lambda^2+\gamma\lambda+s_j^2)$. This compares only the matched momentum recursion and does not imply universal superiority.

For $a\mu>1/2$, the shifted quadratic Lyapunov certificate and finite-support affine covariance give a constant-rate SDE drift after choosing sufficiently large $n_0$. The appendix retains the full same-sample covariance, verifies fourth-moment stability and checks the primitive transfer moment order $p=4\geq v+\kappa+2=3$. Proposition~\ref{prop:transport-momentum-gtd-rate} states the resulting $O(n^{-1})$ mean-square rate.

## Scope and prior work

The theorem covers finite-support IID linear policy-evaluation samples only, not Markov trajectories or general off-policy sampling. Related references are Sutton et al. (2009), Deb and Bhatnagar (2022), and Lim and Lee (2023); see the bibliography keys `suttonetal2009gtd`, `deb2022gradientmomentum`, and `limlee2023backstepping`. The specific sampled transport correction is proposed here, but its novelty and priority remain unsettled. No universal acceleration, improved asymptotic covariance, or superiority over optimally tuned methods is claimed.

**Source:** `Papers/RateTransfer/V7_1/main.tex`, Section~\ref{sec:transport-momentum-gtd}, Proposition~\ref{prop:transport-momentum-gtd-rate}, Appendix~\ref{sec:transport-momentum-gtd-verification}, equation~\ref{eq:transport-momentum-gtd-fourth-generator}. Build command: `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` from V7_1.

## Build and provenance

The 65-page `main.pdf` was built successfully with `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`; the new main-text application and Appendix D.2 were visually inspected. Source baseline: V7_1 repair commit `561f611234f287cf2b2fd1b1ae1eefbfd0e9e375`. The implementation commit and remote branch are reported in the task completion message. The build retains pre-existing style/overfull warnings and a BibTeX `volume`/`number` warning in the Deb--Bhatnagar entry; no unresolved references/citations or duplicate labels were reported.
