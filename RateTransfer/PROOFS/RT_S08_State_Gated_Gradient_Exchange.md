# RT-S08 — A novel-algorithm candidate for the V7 finite-window paper

**Status:** source-level mathematical development, not independently audited and NOT priority-certified as a new algorithm.  
**Date:** 2026-11-01. **Programme:** RT — Rate Transfer Paper.  
**Owner:** Papers/RateTransfer/. **Version safeguard:** V1–V9 preserved; V7 remains frozen submission candidate, no manuscript edits.

## Why this stage

A credible *new algorithm + complete finite-window rate transfer* may be a stronger contribution to V7 than adding another generic rate refinement. Seek an exact sampled stochastic update not already appearing as a named stochastic-approximation algorithm, one with genuine computational motivation, explicit oracle cost, smooth covariance-matched SDE, Lyapunov certificate, and rate under the existing V7 theorem.

One-gradient inertial/auxiliary proposals are **high collision risk**: constant-coupling \(\dot x=-\nabla f(x)-\omega u,\ \dot u=\omega\nabla f(x)-\gamma u\) eliminates \(u\) to give \(\ddot x+(\nabla^2f(x)+\gamma I)\dot x+(\gamma+\omega^2)\nabla f(x)=0\). This is a Hessian-damped inertial system, already a significant literature (Attouch et al., stochastic versions). Therefore *do not* present that constant-rotation feedback as a new optimizer.

Our chosen trial is a **state-gated, two-task reciprocal gradient exchange (SGX)**. It has an auditable fixed-oracle budget and a nontrivial robust Lyapunov performance guarantee. It is still a member of the broader class of skew-preconditioned/port-Hamiltonian gradient algorithms, so publication novelty remains an explicit open gate.

---

## RT-ALG-001 — The literal stochastic algorithm

Let \(f_1,f_2:\mathbb R^d\to\mathbb R\) be distinct objectives and \(z=(x,y)\in\mathbb R^{2d}\). At step \(n\) draw **one stochastic gradient from each objective**:
\[
G_{1,n}=\nabla f_1(x_n)+\xi_{1,n+1},\qquad
G_{2,n}=\nabla f_2(y_n)+\xi_{2,n+1}.
\]
Given a positive deterministic step \(\alpha_n\), set
\[
\omega_n = 1+\frac1{1+\|x_n\|^2+\|y_n\|^2},\qquad
\boxed{\begin{aligned}
x_{n+1}&=x_n-\alpha_n(G_{1,n}+\omega_nG_{2,n}),\\
y_{n+1}&=y_n-\alpha_n(G_{2,n}-\omega_nG_{1,n}).
\end{aligned}}
\tag{A1}
\]
The two gradient samples are *simultaneous*: both updates use the same sampled \(G_{1,n},G_{2,n}\), with no additional oracle calls. The two oracles may be correlated; their joint conditional covariance is named below.

Memory is \(2d\) state numbers (exactly the parameters of the two problems), not an extra momentum vector. Cost is two stochastic gradient evaluations per joint step (one per task), two scaled vector additions, and an \(O(d)\) gate evaluation; this compares fairly to *two independent SGD updates* with the same two samples. This is not a method for optimizing a single shared parameter vector and should not be silently compared to ordinary one-gradient single-task SGD at unequal cost.

The gate \(\omega(z)\in(1,2]\) is smooth and nonlinear. It is a specific *candidate* update, not a claim that the broad nonreversible/skew-gradient principle was invented here. There is no universal superiority claim.

In matrix form, with \(F(z)=f_1(x)+f_2(y)\),
\[
J_0=\begin{bmatrix}0&I_d\\-I_d&0\end{bmatrix},\quad
B(z)=I_{2d}+\omega(z)J_0,\quad
z_{n+1}=z_n-\alpha_n B(z_n)\{\nabla F(z_n)+\xi_{n+1}\}.
\tag{A2}
\]
Since \(J_0^\top=-J_0\), \(B(z)^\top B(z)=(1+\omega(z)^2)I\).

## RT-THM-004 — Rate transfer for nonlinear state-gated stochastic gradient exchange

**Assumptions.** For \(i=1,2\), \(f_i\in C^4\) is \(\mu_i\)-strongly convex, has \(L_i\)-Lipschitz gradient, and \(D^3f_i\) is globally bounded. Let \(\mu=\min_i\mu_i>0,\ L=\max_i L_i\), and \(z^*=(x_1^*,x_2^*)\) be the minimizer of \(F\). Conditional on \(\mathcal F_n\),
\[
\mathbb E[\xi_{n+1}\mid\mathcal F_n]=0,\quad
\mathbb E[\xi_{n+1}\xi_{n+1}^{\top}\mid\mathcal F_n]=\Sigma
\quad(\text{fixed PSD }2d\times2d\text{ matrix}),\quad
\mathbb E[\|\xi_{n+1}\|^3\mid\mathcal F_n]\le\nu_3.
\tag{A3}
\]
No independence across tasks is assumed; cross-covariance blocks of \(\Sigma\) may be nonzero. Suppose \(E\|z_0\|^3<\infty\), \(\alpha_n>0\) is deterministic, nonincreasing and tends to zero (and its total sum diverges when convergence is claimed).

**Claim.** Applying the actual V7 theorem to SGX, with no change to the theorem or replacement by a bespoke discrete convergence proof, yields
\[
\boxed{
\mathbb E[F(z_n)-F(z^*)]
\le e^{-2\mu t_n}\mathbb E[F(z_0)-F(z^*)]
+C\int_0^{t_n}e^{-2\mu(t_n-s)}\alpha(s)\,ds
}
\tag{A4}
\]
with \(t_n=\sum_{k<n}\alpha_k\), piecewise \(\alpha(t)=\alpha_k\) on \([t_k,t_{k+1})\), and \(C<\infty\) depending on the indicated model and moment constants.

Consequently, \(\mathbb E\|x_n-x_1^*\|^2+\mathbb E\|y_n-x_2^*\|^2=O(n^{-\theta})\) for \(\alpha_n=a/(n+n_0)^\theta\), \(0<\theta<1\), and \(O(1/n)\) for harmonic \(\alpha_n=a/(n+n_0)\) when \(2\mu a>1\). At the harmonic threshold \(2\mu a=1\), the generic bound is \(O((\log n)/n)\); below it, \(O(n^{-2\mu a})\). The same true finite-window semigroup comparison guaranteed by V7 applies to the augmented \(2d\)-dimensional sampled process.

### Development proof of RT-THM-004

**Exact continuous reference and its generator.** The conditional mean increment in (A2) is \(-\alpha_n B(z)\nabla F(z)\), while its **centred** conditional increment covariance is \(\alpha_n^2B(z)\Sigma B(z)^\top\). Hence the covariance-matched SDE is
\[
 dZ_t=-B(Z_t)\nabla F(Z_t)\,dt
       +\sqrt{\alpha(t)}\,B(Z_t)\Sigma^{1/2}\,dW_t .
\tag{A5}
\]
The sign of the Brownian factor does not affect the generator; the centred oracle covariances are preserved including any two-task cross terms. Both SDE coefficient fields are globally Lipschitz, as proved below, so a nonexplosive strong solution exists for every initial state.

Take \(V(z)=F(z)-F(z^*)\). This is nonnegative, \(C^2\), and equivalent to \(\|z-z^*\|^2\):
\[
\frac{\mu}{2}\|z-z^*\|^2\le V(z)\le\frac L2\|z-z^*\|^2,\quad
\|\nabla V(z)\|\le L\|z-z^*\|,\quad
\|\nabla^2V(z)\|\le L .
\tag{A6}
\]
Its generator is
\[
\begin{aligned}
\mathcal L_tV(z)
&=-\nabla F(z)^\top B(z)\nabla F(z)\\
&\quad+\frac{\alpha(t)}2
\operatorname{tr}\{\nabla^2F(z)B(z)\Sigma B(z)^\top\}\\
&=-\|\nabla F(z)\|^2
 +\frac{\alpha(t)}2
 \operatorname{tr}\{\nabla^2F(z)B(z)\Sigma B(z)^\top\}\\
&\le -2\mu V(z)
+\frac L2(1+\omega_{\max}^2)\operatorname{tr}\Sigma\,\alpha(t),
\end{aligned}
\tag{A7}
\]
where \(\omega_{\max}=2\). The identity follows from the exact skew cancellation \(v^\top J_0v=0\); the inequality \(\|\nabla F\|^2\ge 2\mu(F-F^*)\) follows from strong convexity. The noise bound uses \(B^\top B=(1+\omega^2)I\) and \(\Sigma\succeq0\). Thus the SDE has \(g(t)=g_0\alpha(t)\) and \(\lambda=2\mu\).

**Primitive smoothness.** Write \(r^2=\|z\|^2\) and \(\omega(z)=1+(1+r^2)^{-1}\). Direct differentiation shows all derivatives of \(\omega\) through order three are bounded, and for \(j=1,2\) the quantities
\(\sup_z(1+\|z\|)\|D^j\omega(z)\|\) are finite. (For example \(D\omega=-2z(1+r^2)^{-2}\), \(D^2\omega=-2I(1+r^2)^{-2}+8zz^\top(1+r^2)^{-3}\).)
Because \(\|\nabla F(z)\|\le L\|z-z^*\|\le C(1+\|z\|)\) and \(D^2F\) is bounded, the product rule gives
\[
 b(z):=-B(z)\nabla F(z)\in C^3,\qquad
 \sup_z\|Db(z)\|<\infty,\qquad
 \sup_z\|D^2b(z)\|<\infty
\tag{A8}
\]
(the last uses globally bounded \(D^3F\)). The factor \(\sigma(z)=B(z)\Sigma^{1/2}\in C^3\) has globally bounded \(D\sigma,D^2\sigma\); in particular both \(b,\sigma\) are globally Lipschitz. Thus V7's primitive second-derivative exponent is \(\kappa=0\).

The Lyapunov derivative-growth exponent from (A6) is \(v=1\), so V7 requires \(p\ge v+\kappa+2=3\). The exact increment direction is
\(H_{n+1}=-B(z_n)(\nabla F(z_n)+\xi_{n+1})\); \(B(z)\) is uniformly bounded. Conditional Minkowski or the elementary \(p=3\) inequality gives
\[
 \mathbb E[\|H_{n+1}\|^3\mid\mathcal F_n]
 \le C(1+\|z_n\|^3)
 \le C'\langle z_n\rangle^3 .
\tag{A9}
\]
This verifies every primitive assumption, including the exact one-sample cross-task covariance. Initial finite third moment propagates to each finite index, addressing the V7 first-window finiteness qualification.

**Global third moment via the SDE, not a separate discrete rate proof.**
Set \(\Phi=(1+V)^{3/2}\). From (A6),
\(\Phi\asymp\langle z\rangle^3\),
\(\|D\Phi\|\le C\langle z\rangle^2\),
\(\|D^2\Phi\|\le C\langle z\rangle\).
The SDE bound (A7) gives the lower-order Foster inequality
\(\mathcal L_tV\le-2\mu V+g_0\alpha_0\). The covariance factor \(\sigma\) is bounded (stronger than merely Lipschitz), so the generator chain-rule correction for \(\Phi\) is \(O(\alpha(t)(1+V)^{1/2})\), absorbable into the negative \(-(1+V)^{3/2}\) term on a small-step tail. Concretely, V7's Power-Lifting Lemma and Foster–Lyapunov Stability Transfer Proposition then yield
\[
 \sup_{n\ge0}\mathbb E\Phi(z_n)<\infty,\qquad
 M_3:=\sup_{n\ge0}\mathbb E\langle z_n\rangle^3<\infty.
\tag{A10}
\]
Only the auxiliary moment-closure argument within V7 is used; no independent convergence-rate recursion is substituted for the rate-transfer proof.

**Apply V7 genuinely over finite windows.**
V7's primitive finite-window comparison now applies to the \((x,y)\) chain and SDE:
\[
\big|\mathbb EV(z_n)-\mathbb E[P_{t_m,t_n}V(z_m)]\big|
 \le C_T\mathbb E\langle z_m\rangle^3
       \int_{t_m}^{t_n}\alpha(s)\,ds,
\quad m\le n\le N_T(m).
\tag{A11}
\]
The constant is uniform in \(m\); (A10) supplies the all-iteration moment required for V7's discounted-restart propagation. Combine with the continuous Lyapunov envelope from (A7) to get (A4). The harmonic/power-rate assertions are the paper's existing step-size corollaries, not a new hand-built discrete rate argument. \(\square\)

---

## RT-THM-005 — A nontrivial fixed-gain improvement for the new algorithm (two scalar quadratics)

This is stronger and more informative than the generic theorem: **a common quadratic Lyapunov certificate gives globally faster contraction for every state-dependent gate in the range \(1\le\omega\le2\)**, despite no added oracle calls.

Take \(d=1\) and two statistical quadratic objectives
\[
 f_1(x)=\tfrac12(x-\theta_1)^2,\quad
 f_2(y)=\tfrac92(y-\theta_2)^2,
\tag{B1}
\]
where \(\theta_1,\theta_2\) are unknown and only the noisy gradients in (A1) are queried. Set \(e=(x-\theta_1,y-\theta_2)^\top\). Let \(G=\operatorname{diag}(1,9)\) and
\[
 B(w)=\begin{pmatrix}1&w\\-w&1\end{pmatrix},\qquad
 A(w)=B(w)G=\begin{pmatrix}1&9w\\-w&9\end{pmatrix}.
\tag{B2}
\]
The centred drift is \(\dot e=-A(\omega(z))e\) and the covariance-matched SDE has factor \(\sqrt{\alpha} B(\omega(z))\Sigma^{1/2}\), including the (potentially correlated) stochastic gradients.

Define
\[
 \boxed{P=\begin{pmatrix}1&-2\\-2&9\end{pmatrix}\succ0,\qquad
 V_P(e)=e^\top P e.}
\tag{B3}
\]
The principal minors are \(1>0\) and \(\det P=5>0\). Direct multiplication, with no linearisation, gives the exact identity
\[
 A(w)^\top P+P A(w)-4P
 =\begin{pmatrix}4w-2&-12\\-12&126-36w\end{pmatrix}
 =:M(w).
\tag{B4}
\]
For \(w=1\), the diagonal entries are \(2,90\) and determinant \(36\); for \(w=2\), the diagonals are \(6,54\) and determinant \(180\). Both matrices are positive definite. Since \(M(w)=(2-w)M(1)+(w-1)M(2)\) for \(1\le w\le2\),
\[
 \boxed{A(w)^\top P+P A(w)\succeq4P
 \quad\text{uniformly for every }w\in[1,2].}
\tag{B5}
\]
Importantly, this remains true for a **nonconstant** state gate, since the generator differentiates \(V_P\), not the coefficient \(w(z)\). No \(\dot w\) term arises in the first-order Lyapunov drift.

The reference SDE therefore satisfies
\[
 \mathcal L_t V_P(e)
 =-e^\top\{A(\omega(z))^\top P+PA(\omega(z))\}e
 +\alpha(t)\operatorname{tr}\{P B(\omega(z))\Sigma B(\omega(z))^\top\}
 \le -4V_P(e)+C_\Sigma\alpha(t),
\tag{B6}
\]
where
\(C_\Sigma=\sup_{1\le w\le2}\operatorname{tr}(P B(w)\Sigma B(w)^\top)<\infty\).

All the V7 primitive assumptions hold with \(\kappa=0,v=1,p=3\), as in RT-THM-004; also \(\Phi_P=(1+V_P)^{3/2}\) yields the uniform third moment through the same V7 power-lifting and stability proposition. Hence, by **V7 genuine finite-window transfer**,
\[
 \boxed{
 \mathbb EV_P(e_n)
 \le e^{-4t_n}\mathbb EV_P(e_0)
 +C\int_0^{t_n}e^{-4(t_n-s)}\alpha(s)\,ds .}
\tag{B7}
\]
For harmonic \(\alpha_n=a/(n+n_0)\) with \(4a>1\) and \(n_0\) sufficiently large to avoid problematic initial steps (the theorem needs only a small-step tail), this gives
\[
 \mathbb E[(x_n-\theta_1)^2+(y_n-\theta_2)^2]=O(n^{-1})
\tag{B8}
\]
by positive definiteness of \(P\).

**Same-gain benchmark, a real mathematical distinction.**
For **independent SGD** on the same two objectives, using exactly the same number of stochastic gradient evaluations (one from each task per iteration), the slow coordinate's conditional mean evolves as
\[
\mathbb E[x^{\mathrm{SGD}}_n-\theta_1]
 =(x_0-\theta_1)\prod_{k<n}(1-\alpha_k).
\tag{B9}
\]
Take \(1/4<a<1/2\), \(n_0>a\), and any \(x_0\ne\theta_1\).
Then the exact harmonic product is \(\asymp n^{-a}\), so Jensen gives
\[
 \mathbb E[(x^{\mathrm{SGD}}_n-\theta_1)^2]
 \ge |\mathbb E[x^{\mathrm{SGD}}_n-\theta_1]|^2
 =\Omega(n^{-2a}).
\tag{B10}
\]
By contrast, (B8) gives \(O(n^{-1})\) for the state-gated SGX algorithm with exactly the **same harmonic gain** \(a\) and **same two sampled-gradient calls**. For example \(a=1/3\) gives \(O(n^{-1})\) versus \(\Omega(n^{-2/3})\). This is a strict *fixed-gain* rate comparison, **not** a theorem that SGX beats optimally tuned independent SGD. Ordinary SGD can also achieve \(O(n^{-1})\) by choosing a larger harmonic gain, with different transient and variance constants. No statistical sample-complexity or information-theoretic gain is asserted.

**Local linear spectral explanation.**
For \(\theta_1=\theta_2=0\), \(\omega(0)=2\) and
\(A(2)=\begin{psmallmatrix}1&18\\-2&9\end{psmallmatrix}\)
has eigenvalues \(5\pm i\sqrt{20}\), versus \(1,9\) for separate gradient flows.
At a common constant Euler step \(h=0.1\), the linearised SGX eigenvalues are
\(0.5\pm 0.1i\sqrt{20}\), modulus \(\sqrt{0.45}\approx0.671\),
versus \(\max(|1-0.1|,|1-0.9|)=0.9\) for independent gradients.
This is **only local** for the nonlinear gate, not a global fixed-step variance result.

The proof is not an independent discrete convergence-rate analysis: the decisive matrix inequality is a continuous SDE generator certificate and the sampled result uses V7's finite-window comparison and restart theorem. \(\square\)

---

## Originality, equivalence and prior-art kill tests

**A. Existing broad mechanism.** \(z^+=z-\alpha(I+\omega(z)J_0)G\) is a specific *state-dependent nonsymmetric/skew preconditioned stochastic gradient method*; the underlying skew cancellation is a port-Hamiltonian/nonreversible-gradient principle and is NOT claimed new. A reviewer could treat SGX as an unsurprising special case. This is a serious risk, regardless of whether the exact gate formula has been printed elsewhere.

**B. Existing close baselines.** RotoGrad (arXiv:2103.02631) rotates task representations to align shared-task gradients; PCGrad (NeurIPS 2020) projects conflicting shared gradients; CAGrad (NeurIPS 2021) trades average descent against individual-task improvement. These differ from two independently parametrised objectives coupled by equal-and-opposite gradient exchange, but they establish extensive multi-task gradient-routing prior art. More directly relevant are port-Hamiltonian gradient methods, nonreversible skew perturbations and nonsymmetric preconditioning. See sources below.

**C. Exact-rule search so far.** Targeted searches for stochastic antisymmetric cross-task gradient exchange, state-dependent skew preconditioning and two-loss coupled gradients did not surface this exact two-state, state-gated SA recursion. This is NOT proof of absence. Before making any novelty claim, seek exact sampled updates, transformations and older related convex optimisation/game/control literature.

**D. Fairness.** SGX needs both gradients each round and should be compared to two independent task oracles, not to single-objective one-gradient SGD. Its fixed-gain gain does not prove a globally optimal oracle complexity or a leading MSE-constant improvement. Noise may be amplified by \(1+\omega^2\); inspect \(C_\Sigma\) against a best-tuned baseline.

**E. Novelty gate.** Require at least one of (i) a peer-reviewed-source-supported exact-rule novelty argument, (ii) a convergence or cost property that does not follow as an immediate corollary of published skew-gradient analyses, or (iii) a genuinely different application structure that standard stochastic-preconditioner methods do not handle. Failing this gate, keep SGX as a **mathematical calibration**, not a paper flagship.

## Candidate verdict / next theorem to attack

- **Mathematics:** RT-THM-004 and RT-THM-005 complete as *developer-level proof candidates*, independently unaudited.
- **Transfer fidelity:** genuine V7 finite-window comparison, because the coefficients satisfy the manuscript's primitive assumptions and the exact sampled covariance is retained.
- **Practical motivation:** same two task gradients, possible improvement in slow task's iteration rate for a fixed gain; no cost-optimality claim.
- **Novelty:** **YELLOW, unestablished**, with substantial broad-prior-art risk.
- **Next mathematical task:** independently re-derive the common-quadratic inequality (B4)–(B6), scrutinise V7 smoothness and moment closure (especially covariance across tasks), check the fixed-gain lower bound, then search exact algorithmic equivalences against stochastic port-Hamiltonian schemes.
- **After audit:** attempt a setting with nontrivial *matched-oracle* advantage surviving optimal gain tuning, or identify an authentically new gradient-routing constraint.

## Literature checked or to check

1. Orvieto–Kohler–Lucchi (2020), *The Role of Memory in Stochastic Optimization*, UAI/PMLR 115: https://proceedings.mlr.press/v115/orvieto20a.html
2. Maulen-Soto–Fadili–Attouch–Ochs (2025/2026), *An SDE perspective on stochastic inertial gradient dynamics with time-dependent viscosity and Hessian-driven damping*: https://doi.org/10.1080/02331934.2025.2526726
3. Stillfjord–Williamson (2026), *Almost sure convergence of stochastic Hamiltonian descent methods*: https://doi.org/10.1051/cocv/2026059
4. Port-Hamiltonian Approach to Neural Network Training (2019), arXiv:1909.02702: https://arxiv.org/abs/1909.02702
5. RotoGrad (arXiv:2103.02631): https://arxiv.org/abs/2103.02631
6. PCGrad, *Gradient Surgery for Multi-Task Learning* (NeurIPS 2020): https://papers.nips.cc/paper/2020/hash/3fe78a8acf5fda99de95303940a2420c-Abstract.html
7. CAGrad, *Conflict-Averse Gradient Descent for Multi-task Learning* (NeurIPS 2021): https://papers.nips.cc/paper/2021/hash/9d27fdf2477ffbff837d73ef7ae23db9-Abstract.html
8. *Optimizing Irreversible Perturbations of the Unadjusted Langevin Algorithm* (arXiv:2606.05324): https://arxiv.org/abs/2606.05324 (sampling, different objective; relevant to skew spectral-gap improvement)
9. User's existing SDE-to-SA sandbox D0.3 nonreversible, D0.6 port-Hamiltonian and D0.7 Hamiltonian; source already warns against cosmetic novelty.
10. V7/main.tex @ main SHA \`0e05f15a9ed6857728f8cb0f449c6fb3bf73ae77\`, assumptions lines 514–555, theorem 573–603, Foster proposition 628–654, power lifting 3847–3908.
