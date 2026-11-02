# RT-S01.1 developer handoff (not an audit)

**Exact proof commit:** `2a5bc8aa2efb1564027a5f1a5efbf45a318c25ff` (`Papers/RateTransfer/PROOFS/RT_S01_1_Nonnormal_Covariance_Sharp_Window.md`).
**Pre-handoff branch head:** `1169ec070eb5e7405b7b95ebf55ad53c564b24f1`.
**Base:** `research/CO-coordination-20261101` at `5c2d614a7223045f9aa60817a3207c3cd60b99ce`.
**No edits outside owner folder.**

**Claims handed for independent adversarial audit:** RT-LEM-001 (abstract harmonic semigroup bootstrap and weak comparator), RT-THM-003 (nonnormal linear OU transfer parts i–iv), RT-OBS-003 (favorable-sign obstruction). Hypotheses and numbered equations are in the source.

**Imports:** Matrix exponential and continuous Lyapunov equation, conditional quadratic moments, harmonic integral comparison, nuclear-norm duality, elementary semigroup/telescoping. Prior repository sources on V7 and ASTRA E1/E2 are read-only references; no substantive manuscript material was moved or edited.

**Not attempted:** Independent audit, state-dependent covariance, nonlinear drift, CLT/full weak law, numerical simulation, priority certification, edits to V7–V9.

**Method category:** RT-THM-003 is a genuine finite-window (quadratic-observable) weak semigroup comparison; the rate comes from a globally discounted exact backward telescope and a noncircular moment bootstrap. It is not merely local-generator transfer.

**Status:** Developer's internally checked candidate ONLY. Independent evaluator requested under `PLANNED_AUDITS/RT_AUD_002.md`; developer has not and must not write that audit or promote claims to PASS.

**Next gate:** Audit exact source SHA/commit and record independent verdict on a dedicated audit branch. The author alone may approve manuscript incorporation.
