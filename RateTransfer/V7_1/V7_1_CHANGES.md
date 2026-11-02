# V7.1 changes

- Replaced the transported Momentum-GTD2 example with matrix-free Transport-Corrected Momentum GTD.
- Added the critic-equilibrium cancellation, matched untransported stability comparison, covariance-matched SDE, Lyapunov rate argument, and verification appendix.
- Corrected the fourth-moment order to $p=4\geq v+\kappa+2=3$ and verified the Sutton et al., Deb--Bhatnagar, and Lim--Lee references.
- Accepted the existing V7_1 review markup for the fourth application.
- Source-level audit found no blocking issue, conditional on V7's transfer and Foster--Lyapunov results. Formal verification of V7 and algorithmic novelty remain outside the audit. The 65-page PDF builds successfully.
