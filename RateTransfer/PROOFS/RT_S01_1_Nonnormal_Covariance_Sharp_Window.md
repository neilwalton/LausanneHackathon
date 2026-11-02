# RT-S01.1 — Nonnormal covariance-sharp transfer by a self-closing finite-window semigroup estimate

**Date:** 1 November 2026. **Developer status:** SOURCE-LEVEL PROOF CANDIDATE; NOT independently audited. **Programme:** RT / Rate Transfer Paper. **Only owned path:** Papers/RateTransfer/. **Do not edit manuscripts V1–V9.**

**Base:** main commit \`0e05f15a9ed6857728f8cb0f449c6fb3bf73ae77\`; coordination baseline \`5c2d614a7223045f9aa60817a3207c3cd60b99ce\`. **Earlier RT derivation:** \`RESEARCH_PROGRAMME/WORK/RT/dev/RT_S01_Covariance_Sharp_Linear_Transfer.md\` on \`rp/RT/dev\` at \`93dac103a27f6f176b8ab03212c7cb2dea8f9d38\` (read-only historical source). Earlier RT-S01 covers symmetric positive-definite H using a favorable sign, and a 2x2 obstruction to that sign for nonnormal H. This note independently derives a transfer without the sign.

**Provenance/novelty boundary.** The exact harmonic covariance/Lyapunov limit is classical in linear stochastic approximation. The repository already treats nonnormal linear SA as an application (Zoo Z16) and includes signed first-order quadratic transfer for symmetric H (ASTRA flagship §8.3). Neither the \(O(1/n)\) rate nor the Lyapunov formula is presented as new. The candidate reusable contribution is the *self-closing, all-iteration, covariance-sharp weak-semigroup argument*, which requires no assumed global iterates' moment bound and upgrades to a conditional genuine finite-window statement. Literature priority remains open.

---

## RT-LEM-001 — Abstract self-closing finite-window transfer

Let \(h_k=a/(k+n_0)\), \(a,n_0>0\), \(t_0=0\), \(t_n=\sum_{k<n}h_k\) and \(h(t)=h_k\) on \([t_k,t_{k+1})\). Let \(P_{s,t}\) be a Markov transition system (time-inhomogeneous allowed), \(V\geq0\) a measurable Lyapunov observable and \(X_k\) a filtered algorithm. Assume \(\mathbb EV(X_k)<\infty\) for every finite \(k\). Write
\[
 u_{k,n}=P_{t_k,t_n}V,\quad
 D_{k,n}(V):=\mathbb E[u_{k+1,n}(X_{k+1})\mid\mathcal F_k]-u_{k,n}(X_k).
\]
All quantities are integrable for finite \(k,n\). Suppose there exist \(\lambda,q,C_0,C_1>0\), with \(\delta=a\lambda>1\), such that:

**(A) Continuous envelope**
\[
 P_{0,t_n}V(x)\leq
 C_0e^{-\lambda t_n}V(x)+q\int_0^{t_n}e^{-\lambda(t_n-s)}h(s)\,ds
\quad\text{for all }x,n.
\tag{A}
\]

**(B) True backward-semigroup defect, uniform in terminal time**
\[
 D_{k,n}(V)\leq
 C_1e^{-\lambda(t_n-t_{k+1})}\bigl(h_k^2V(X_k)+h_k^3\bigr)
\quad (0\leq k<n)
\tag{B}
\]
almost surely. In particular (B) concerns the *evolved terminal test* \(P_{t_{k+1},t_n}V\); a local-generator bound alone is not (B).

Then
\[
 \boxed{\sup_{n\geq0}(n+n_0)\mathbb EV(X_n)<\infty.}
\tag{1}
\]
The constant depends on the finite-prefix moments, \(a,n_0,\lambda,C_0,C_1,q\), but does NOT assume a global moment bound.

Suppose further that a class of test functions \(f\) has integrable evolved tests and the two-sided terminal backward defect
\[
 |D_{k,n}(f)|\leq C_f
 e^{-\lambda(t_n-t_{k+1})}
 (h_k^2V(X_k)+h_k^3),\qquad
 D_{k,n}(f)=\mathbb E[(P_{t_{k+1},t_n}f)(X_{k+1})\mid\mathcal F_k]
          -(P_{t_k,t_n}f)(X_k).
\tag{C}
\]
Then, for every such \(f\),
\[
 |\mathbb Ef(X_n)-\mathbb E(P_{0,t_n}f)(X_0)|
 \leq C_f'
 \begin{cases}
 (n+n_0)^{-\delta},&1<\delta<2,\\
 (n+n_0)^{-2}\log(2+n),&\delta=2,\\
 (n+n_0)^{-2},&\delta>2,
 \end{cases}
 =o(n^{-1}).
\tag{2}
\]

### Proof of RT-LEM-001

For \(k<n\) define \(w_{k,n}=e^{-\lambda(t_n-t_{k+1})}\) and \(N=n+n_0\).
The harmonic clock satisfies
\[
 e^{-\lambda t_n}\leq C N^{-\delta},
 \qquad
 w_{k,n}\leq C\left({k+n_0\over N}\right)^\delta.
\tag{3}
\]
Indeed \(t_n/a=\sum_{j<n}(j+n_0)^{-1}=\log N+O(1)\);
and \(\sum_{j=k+1}^{n-1}(j+n_0)^{-1}\geq
\log[N/(k+1+n_0)]-O(1/(k+n_0))\).
The factor \((k+1+n_0)/(k+n_0)\) is uniformly bounded since \(n_0>0\).

Backward telescoping, taking conditional expectations in (B), gives exactly
\[
 U_n:=\mathbb EV(X_n)
 \leq\mathbb E(P_{0,t_n}V)(X_0)
 +C_1\sum_{k<n}w_{k,n}(h_k^2U_k+h_k^3).
\tag{4}
\]
The reference forcing in (A) is at most
\(q\sum_{k<n}h_k^2w_{k,n}\), since \(h(s)=h_k\) and
\(e^{-\lambda(t_n-s)}\leq w_{k,n}\) on each step.
By (3),
\[
 \sum_{k<n} w_{k,n}h_k^p
 \leq C N^{-\delta}\sum_{k<n}(k+n_0)^{\delta-p}
 =\begin{cases}
 O(N^{-\delta}),&\delta<p-1,\\
 O(N^{-(p-1)}\log(2+n)),&\delta=p-1,\\
 O(N^{-(p-1)}),&\delta>p-1 .
 \end{cases}
\tag{5}
\]
For \(p=2\), since \(\delta>1\), the expression is \(O(N^{-1})\).
For \(p=3\), it is \(o(N^{-1})\). The initial term is \(O(N^{-\delta})=O(N^{-1})\).
Thus (4) implies
\[
 U_n\leq {A\over N}+
 C_1\sum_{k<n}w_{k,n}h_k^2 U_k.
\tag{6}
\]
Put \(z_k=(k+n_0)U_k\) and multiply by \(N\):
\[
 z_n\leq A+D N^{1-\delta}
  \sum_{k<n}(k+n_0)^{\delta-3}z_k
 \leq A+\epsilon_n\max_{k<n}z_k,\quad
 \epsilon_n=D N^{1-\delta}
   \sum_{k<n}(k+n_0)^{\delta-3}.
\tag{7}
\]
By (5) at \(p=3\), \(\epsilon_n\to0\). Choose \(n_*\) so
\(\epsilon_n\leq\frac12\) for \(n\geq n_*\).
With \(M=\max\{2A,\max_{k<n_*}z_k\}<\infty\),
induction yields \(z_n\leq A+\frac12 M\leq M\) for every \(n\geq n_*\).
This proves (1), *without* assuming (1) to justify the telescope.

Finally sum (C) over \(k<n\) by the same exact telescoping identity.
From (1), \(U_k\leq K/(k+n_0)\). Hence
\(h_k^2U_k+h_k^3\leq C(k+n_0)^{-3}\),
so the absolute weak defect is bounded by a constant times
\(\sum_{k<n}w_{k,n}h_k^3\).
Equation (5) with \(p=3\) proves (2).
\(\square\)

**Noncircularity warning.** This lemma assumes only finite *prefix* moments, not uniform-in-\(k\) stability. An application must independently verify (B), with constants uniform in *both* \(k,n\), and that its evolving test is integrable. These are substantive conditions and not automatic consequences of generator matching.

---

## RT-THM-003 — Nonnormal linear SA, covariance-sharp finite-window transfer

Let \(H\in\mathbb R^{d\times d}\) be any real matrix with
\[
 \rho:=\min_{\zeta\in\sigma(H)}\operatorname{Re}\zeta>0,
 \qquad a\rho>\tfrac12 .
\tag{8}
\]
It need not be symmetric, normal, diagonalizable, or Euclidean-monotone. Take \(h_k=a/(k+n_0)\), \(n_0>0\), with **no** small-initial-step requirement. On a filtered probability space let
\[
 X_{k+1}=(I-h_kH)X_k+h_k\varepsilon_{k+1},\qquad
 \mathbb E[\varepsilon_{k+1}\mid\mathcal F_k]=0,\quad
 \mathbb E[\varepsilon_{k+1}\varepsilon_{k+1}^{\mathsf T}\mid\mathcal F_k]=Q_k,
\tag{9}
\]
where \(Q_k\) are deterministic symmetric PSD matrices,
\(\bar q=\sup_k\operatorname{tr}Q_k<\infty\) and
\(\mathbb E\|X_0\|^2<\infty\). Neither IID sampling, Gaussian noise, nor higher conditional moments are needed.

Set \(Q(t)=Q_k\) for \(t\in[t_k,t_{k+1})\) and compare with the true covariance-matched OU process
\[
 dZ_t=-HZ_t\,dt+\sqrt{h(t)}\,Q(t)^{1/2}\,dB_t,\qquad
 Z_0\stackrel d=X_0\text{ independent of }B.
\tag{10}
\]
Choose any \(\beta\in(1/(2a),\rho)\), write \(\delta=2a\beta>1\), let
\[
 G:=\int_0^\infty e^{-(H-\beta I)^{\mathsf T}s}
 e^{-(H-\beta I)s}\,ds,\qquad V(x)=x^{\mathsf T}Gx.
\tag{11}
\]
The integral converges and \(G\succ0\).

Then:

**(i) Finite-window conditional comparison, all quadratic tests.**
For each fixed physical window \(T>0\), define
\(N_T(m)=\min\{n>m:t_n-t_m\geq T\}\).
There is \(K_T<\infty\), independent of \(m\), such that for every \(m\leq n\leq N_T(m)\) and every symmetric real \(C\),
\[
 \boxed{
 \left|\mathbb E[X_n^{\mathsf T}CX_n\mid\mathcal F_m]
 -(P_{t_m,t_n}f_C)(X_m)\right|
 \leq K_T\|C\|_{\rm op}
 \{h_mV(X_m)+h_m^2\},\quad f_C(x)=x^{\mathsf T}Cx.}
\tag{12}
\]
This is a genuine *conditioned finite-window backward-semigroup* comparison (not a local-generator statement). Constants may depend on \(H,G,a,n_0,\bar q,T\).

**(ii) Bootstrap and improved unconditional window.**
The same continuous OU reference gives
\[
 \boxed{\mathbb EV(X_n)=O((n+n_0)^{-1}).}
\tag{13}
\]
As a consequence, taking expectations in (12) gives, uniformly for
\(m\leq n\leq N_T(m)\),
\[
 \left|\mathbb Ef_C(X_n)-\mathbb E(P_{t_m,t_n}f_C)(X_m)\right|
 \leq K'_T\|C\|_{\rm op}h_m^2.
\tag{14}
\]
This genuinely improves the generic \(O(h_m)\) fixed-window comparison, for this *quadratic class only*.

**(iii) Covariance-sharp global weak comparison.**
Let
\(\Delta_n=\mathbb E[X_nX_n^{\mathsf T}]
-\mathbb E[Z_{t_n}Z_{t_n}^{\mathsf T}]\).
Then
\[
 \boxed{
 \|\Delta_n\|_*
 \leq K
 \begin{cases}
 (n+n_0)^{-\delta},&1<\delta<2,\\
 (n+n_0)^{-2}\log(2+n),&\delta=2,\\
 (n+n_0)^{-2},&\delta>2,
 \end{cases}}
\tag{15}
\]
and \(n\Delta_n\to0\) in nuclear norm. No symmetry or normality of \(H\) is assumed; a favorable one-sided sign is NOT claimed.

**(iv) Leading covariance carried by the unmodified OU reference.**
If in addition \(Q_k\to Q_\infty\succeq0\), in any finite-dimensional matrix norm, then
\[
 \boxed{
 n\,\mathbb E[X_nX_n^{\mathsf T}]\longrightarrow
 C_\infty:=a^2\int_0^1
 u^{aH-I}Q_\infty u^{aH^{\mathsf T}-I}\,du.}
\tag{16}
\]
The integral converges and is the unique PSD solution of
\[
 \boxed{(aH-\tfrac12I)C_\infty+
 C_\infty(aH^{\mathsf T}-\tfrac12I)=a^2Q_\infty.}
\tag{17}
\]
The same limit holds for \(n\,\operatorname{Cov}(X_n)\).
This is a classical linear-SA asymptotic **derived here via a finite-window covariance-matched SDE comparison**; it is not a new asymptotic-variance formula.

### Proof of RT-THM-003

**1. Lyapunov geometry and continuous envelope.**
Set \(K=H-\beta I\). Since every eigenvalue of \(K\) has positive real part,
\(e^{-Ks}\) decays exponentially up to a polynomial Jordan factor, so the integral in (11) converges. Differentiating under the integral gives
\[
 K^{\mathsf T}G+GK=I,\qquad
 H^{\mathsf T}G+GH=2\beta G+I\succeq 2\beta G.
\tag{18}
\]
Consequently, for all \(t\geq0\),
\[
 e^{-H^{\mathsf T}t}G e^{-Ht}\preceq e^{-2\beta t}G,\qquad
 \|e^{-Ht}\|_{\mathrm{op}}\leq\kappa_G e^{-\beta t},
 \quad\kappa_G=\sqrt{\lambda_{\max}(G)/\lambda_{\min}(G)}.
\tag{19}
\]
This holds for nondiagonalizable and strongly nonnormal matrices.

The OU mild solution and (19) give, for \(s\leq t\),
\[
 (P_{s,t}V)(x)
 \leq e^{-2\beta(t-s)}V(x)
 +\bar q\|G\|_{\rm op}
   \int_s^t e^{-2\beta(t-r)}h(r)\,dr .
\tag{20}
\]
Thus RT-LEM-001(A) holds with \(\lambda=2\beta\), \(C_0=1\).

**2. Exact quadratic backward-semigroup defect.**
For a symmetric \(C\), let \(f_C(x)=x^{\mathsf T}Cx\).
For any \(0\leq k<n\), set
\[
 \tau=t_n-t_{k+1},\quad S=I-h_kH,\quad E=e^{-h_kH},\quad
 M=e^{-H^{\mathsf T}\tau}Ce^{-H\tau}.
\tag{21}
\]
The evolved test \(u_{k+1,n}=P_{t_{k+1},t_n}f_C\) is \(x^{\mathsf T}Mx+c\), where the *future covariance* contributes only a constant. From conditional centering and the exact sampled covariance,
\[
 \mathbb E[u_{k+1,n}(X_{k+1})\mid\mathcal F_k]-u_{k,n}(X_k)
 =X_k^{\mathsf T}(S^{\mathsf T}MS-E^{\mathsf T}ME)X_k
 +h_k^2\operatorname{tr}(MQ_k)
 -h_k\int_0^{h_k}\operatorname{tr}
 (e^{-H^{\mathsf T}r}Me^{-Hr}Q_k)\,dr.
\tag{22}
\]
This formula is **exact**. In particular, replacing the OU step covariance by \(h_k^2Q_k\) would discard the order-\(h_k^3\) term incorrectly.

Let \(\bar h=a/n_0<\infty\). Since \(h_k\leq\bar h\),
\[
 \|S\|_{\rm op}+\|E\|_{\rm op}\leq C_H,\qquad
 \|S-E\|_{\rm op}\leq C_H h_k^2,\qquad
 \|M\|_{\rm op}\leq\kappa_G^2e^{-2\beta\tau}\|C\|_{\rm op}.
\tag{23}
\]
The first pair is elementary; the middle bound follows from the
matrix exponential Taylor remainder with a constant depending on \(\bar h\);
the last follows from (19).
Writing
\[
 S^{\mathsf T}MS-E^{\mathsf T}ME
 =(S-E)^{\mathsf T}MS+E^{\mathsf T}M(S-E),
\tag{24}
\]
the deterministic defect is bounded by
\(C h_k^2e^{-2\beta\tau}\|C\|_{\rm op}\|X_k\|^2\).
Likewise
\[
 \|M-e^{-H^{\mathsf T}r}Me^{-Hr}\|_{\rm op}
 \leq C_H r\|M\|_{\rm op},\quad 0\leq r\leq \bar h;
\tag{25}
\]
by \(Q_k\succeq0\),
\(|\operatorname{tr}(AQ_k)|\leq\|A\|_{\rm op}\operatorname{tr}Q_k\).
Thus the noise defect in (22) has magnitude at most
\(C\bar q\,h_k^3e^{-2\beta\tau}\|C\|_{\rm op}\).
Using \(\|X_k\|^2\leq V(X_k)/\lambda_{\min}(G)\), obtain
\[
 \boxed{|D_{k,n}(f_C)|\leq
 C\|C\|_{\rm op}e^{-2\beta(t_n-t_{k+1})}
 \{h_k^2 V(X_k)+h_k^3\}.}
\tag{26}
\]
Uniformity is simultaneously in \(k,n\) and is independent of whether
\(C,H,Q_k\) commute. There is no need for a one-sided sign.
Taking \(C=G\) yields RT-LEM-001(B). For arbitrary symmetric \(C\),
(26) yields RT-LEM-001(C) with a constant proportional to \(\|C\|_{\rm op}\).
All evolved tests have finite expectation: the recursion has finite second
moments at every finite index by induction from (9) and \(\bar q<\infty\).

**3. Apply the self-closing bootstrap.**
The reference envelope (20) and exact backward comparison (26) meet all
RT-LEM-001 hypotheses, because
\(\lambda a=2a\beta=\delta>1\).
It follows that
\(U_n:=\mathbb EV(X_n)\leq C/(n+n_0)\), proving (13), and for each
\(\|C\|_{\rm op}\leq1\) the *global* weak quadratic-observable discrepancy
obeys (2). By symmetric-matrix duality
\[
 \|\Delta_n\|_*=
 \sup_{\substack{C=C^{\mathsf T}\\\|C\|_{\rm op}\leq1}}
 |\operatorname{tr}(C\Delta_n)|,
\tag{27}
\]
which proves (15). This is a rate transfer through the true OU semigroup:
a discrete one-step Lyapunov convergence recursion is NOT used to infer
the \(O(1/n)\) rate. Finite-prefix moment induction is only an
integrability check.

**4. Conditional finite windows.**
For any \(m\), the exact update and \(Q_k\succeq0\) imply the auxiliary
finite-horizon moment estimate
\[
 \mathbb E[V(X_{j+1})\mid\mathcal F_j]
 =V((I-h_jH)X_j)+h_j^2\operatorname{tr}(GQ_j)
 \leq (1+C h_j)V(X_j)+C h_j^2 .
\tag{28}
\]
The inequality \(\|(I-hH)x\|_G^2\leq(1+C h)\|x\|_G^2\)
holds for \(0<h\leq\bar h\), even if the matrix is strongly nonnormal.
For \(m\leq j\leq N_T(m)\), the accumulated physical horizon
\(t_j-t_m<T+\bar h\). Iterating (28) *only on this finite horizon*
and using
\(\sum_{k=m}^{j-1}h_k^2\leq h_m(T+\bar h)\),
we get
\[
 \mathbb E[V(X_j)\mid\mathcal F_m]
 \leq C_T\{V(X_m)+h_m\}.
\tag{29}
\]
Now telescope the conditional version of (26) from \(m\) to \(n\).
Use \(e^{-2\beta(t_n-t_{k+1})}\leq1\),
\(\sum_{k=m}^{n-1}h_k^2\leq h_m(T+\bar h)\) and
\(\sum_{k=m}^{n-1}h_k^3\leq h_m^2(T+\bar h)\).
Equation (29) gives exactly
\[
 |\mathbb E[f_C(X_n)\mid\mathcal F_m]
    -(P_{t_m,t_n}f_C)(X_m)|
 \leq K_T\|C\|_{\rm op}\{h_mV(X_m)+h_m^2\}.
\tag{30}
\]
This proves (12). Taking expectations and \(U_m=O(h_m)\)
established in step 3 yields (14). Note the order of logic:
the conditional finite-window estimate uses only a finite-horizon
moment bound; the unconditional \(O(h_m^2)\) improvement invokes the
previously bootstrapped global rate, not vice versa.

**5. Exact leading OU covariance.**
The mild OU solution gives
\[
 \begin{split}
 \mathbb E[Z_{t_n}Z_{t_n}^{\mathsf T}]
 ={}&e^{-Ht_n}\mathbb E[X_0X_0^{\mathsf T}]e^{-H^{\mathsf T}t_n}\\
 &+\sum_{k<n}h_k\int_0^{h_k}
 e^{-H(t_n-t_{k+1}+r)}Q_k
 e^{-H^{\mathsf T}(t_n-t_{k+1}+r)}\,dr .
 \end{split}
\tag{31}
\]
The first term is \(O(N^{-\delta})\) in operator norm by (19), and
is \(o(1/n)\) since \(\delta>1\).
Since \(h_k\leq\bar h\) and \(\operatorname{tr}Q_k\leq\bar q\),
the time-\(r\) part differs from its value at \(r=0\) by
\(O(h_k^3e^{-2\beta(t_n-t_{k+1})})\) after integration.
Summing these errors is \(o(n^{-1})\) by RT-LEM-001(5) with \(p=3\).
It therefore suffices to evaluate
\[
 n\sum_{k<n}h_k^2
 e^{-H(t_n-t_{k+1})}Q_k
 e^{-H^{\mathsf T}(t_n-t_{k+1})}.
\tag{32}
\]
For each fixed \(0<\varepsilon<1\), uniformly over \(k\geq\varepsilon n\),
\[
 t_n-t_{k+1}=a\log\!\frac{n+n_0}{k+n_0}+o(1),
 \quad Q_k=Q_\infty+o(1).
\tag{33}
\]
On this suffix, (32) is a Riemann sum converging to
\(a^2\int_{\varepsilon}^1u^{aH-I}Q_\infty
u^{aH^{\mathsf T}-I}\,du\).
On the prefix \(k<\varepsilon n\), the uniform semigroup estimate
\(\|e^{-Ht}\|\leq\kappa_G e^{-\beta t}\) yields
\[
 n\sum_{k<\varepsilon n}h_k^2
 \|e^{-H(t_n-t_{k+1})}Q_k
 e^{-H^{\mathsf T}(t_n-t_{k+1})}\|
 \leq C\varepsilon^{\delta-1}+o(1)
\tag{34}
\]
as \(n\to\infty\), because \(\delta>1\).
Let \(\varepsilon\downarrow0\). This proves that the scaled OU
raw covariance converges to the integral in (16), which is absolutely
convergent by (19). The \(o(n^{-1})\) transfer (15) gives the same
limit for the exact sampled recursion.

Setting \(A=aH-\tfrac12I\), all eigenvalues of \(A\) have positive real
parts. The change of variable \(u=e^{-s}\) gives
\[
 C_\infty=a^2\int_0^\infty e^{-As}Q_\infty e^{-A^{\mathsf T}s}\,ds.
\tag{35}
\]
Differentiating the integrand proves
\(AC_\infty+C_\infty A^{\mathsf T}=a^2Q_\infty\);
uniqueness follows from positive stability of \(A\).
This proves (16)–(17).

**6. Centring.**
The deterministic mean obeys
\[
 m_n:=\mathbb E X_n
 =\prod_{k<n}(I-h_kH)m_0.
\tag{36}
\]
Every factor is a polynomial in the same \(H\), so the factors commute.
The exact identity
\[
 \prod_{k<n}(I-h_kH)
 =e^{-Ht_n}\prod_{k<n}\{e^{h_kH}(I-h_kH)\}
\tag{37}
\]
holds. For \(0<h\leq\bar h\),
\(\|e^{hH}(I-hH)-I\|_{\rm op}\leq C_H h^2\).
Since \(\sum_kh_k^2<\infty\), the product after \(e^{-Ht_n}\) is bounded
in operator norm, even if an early factor is singular:
\(\prod_k(1+C_Hh_k^2)<\infty\).
Thus \(\|m_n\|\leq C e^{-\beta t_n}\|m_0\|
=O(N^{-a\beta})\) and
\(n\,m_nm_n^{\mathsf T}\to0\) since \(\delta=2a\beta>1\).
Consequently the raw-moment limit in (16) is also the centred
covariance limit. \(\square\)

---

## RT-OBS-003 — Nonnormal sign obstruction persists despite sharp transfer

Take \(H=\begin{psmallmatrix}1&\kappa\\0&1\end{psmallmatrix}\),
\(1<\kappa<2\), \(x=(1,-1)^{\mathsf T}/\sqrt2\).
The symmetric part \((H+H^{\mathsf T})/2\succ0\), but
\[
 \|(I-hH)x\|^2-\|e^{-hH}x\|^2
 =(\kappa-1)h^2+O(h^3)>0
\]
for sufficiently small \(h\). This is the earlier RT-S01 scope
counterexample, repeated here only to show why the present two-sided
residual and bootstrap are necessary. Since the eigenvalues of \(H\)
are both 1, RT-THM-003 applies for \(a>1/2\), e.g. \(a=1\).
Hence loss of the favorable sign **does not imply** loss of
covariance-sharp SDE-to-SA transfer.

## Falsification gates and limitations

- Check the \(\delta=2\) logarithm and every power of \(n+n_0\) in the bootstrap; ensure the small feedback coefficient is \(\epsilon_n\to0\), not a bounded but potentially >1 constant.
- Recompute the conditional variance in (22) with Q not commuting with H, and verify the orientation of \(M=e^{-H^{\mathsf T}\tau}Ce^{-H\tau}\).
- Check that (29) is a *finite-window* auxiliary moment bound, not a hidden independent discrete \(O(1/n)\) proof.
- Independently derive (34), allowing Jordan blocks and arbitrarily slow \(Q_k\to Q_\infty\).
- Check the order of \(H,H^{\mathsf T}\) in the Lyapunov equation and factors \(a^2\).
- Test \(n_0<a\|H\|\): early Euler factors may amplify (even be singular), but no asymptotic restriction should be needed.
- No claim for stochastic state-dependent \(Q_k\), biased noise, Markov sampling with nonzero conditional mean, or nonlinear drifts. Full-law weak convergence and CLTs are NOT implied by quadratic observables alone.
- **Prior art:** the covariance matrix equation is established classical SA. The candidate proof architecture must be compared with the oldest and strongest semigroup, Poisson and linear-SA results; no novelty claim until that comparison.

## Literature and repo source map

- V7/main.tex, main finite-window transfer and discounted-restart proof (main @ 0e05f15); V7 stable, not edited.
- The preceding RT-S01 symmetric transfer source on \`rp/RT/dev\` @ 93dac103a27f6f176b8ab03212c7cb2dea8f9d38, including RT-OBS-002.
- \`AI_Output/Pro_Outputs/ASTRA_FLAGSHIP_APPLICATION_AUDIT.md\`, §§8.3,8.6: existing signed-defect calculation and increasing-batch covariance asymptotics.
- \`lean/docs/zoo/INDEX.md\` Z16: nonnormal linear SA rate application; not a precedent for this exact covariance-sharp semigroup bootstrap without source verification.
- Fontaine–De Bortoli–Durmus, *COLT* 2021, https://proceedings.mlr.press/v134/fontaine21a.html (continuous-time counterpart and approximation).
- Feng–Gao–Li–Liu–Lu, *Communications in Mathematical Sciences* 2020, https://doi.org/10.4310/CMS.2020.v18.n1.a7 (uniform-time weak diffusion approximation).
- Mou–Li–Wainwright–Bartlett–Jordan, *COLT* 2020, https://proceedings.mlr.press/v125/mou20a.html (fine-grained linear-SA covariance, primarily averaged iteration).
- Classical stochastic approximation asymptotic-normality and Lyapunov-covariance theory (Fabian and successors); exact priority comparison remains outstanding.

**Author-level safeguard:** no theorem should be inserted into V7 without an independent adversarial audit and the author's explicit manuscript-scope approval. **Status:** all new claims RT-LEM-001/RT-THM-003 are developer derivations only (YELLOW).
