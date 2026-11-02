# Examples of Neil Walton's mathematical writing style

This file illustrates `neil-writing-style.md`. Consult it for structural or
stylistically difficult work, not for every local edit.

The examples below are newly written and paper-agnostic. They distil patterns
that recur in Neil's papers in *Operations Research*, *Mathematics of
Operations Research*, and *The Annals of Applied Probability*. Many of those
papers are coauthored, so no individual sentence should be treated as evidence
of authorship. The recurring patterns across papers and coauthor groups are
the useful evidence.

Use these examples as models of structure, rhythm, and level of explanation.
Do not copy their subject matter or impose every pattern on every passage.

## Sources sampled

- [Exponential Concentration in Stochastic Approximation](https://arxiv.org/abs/2208.07243),
  *Operations Research*.
- [Load Balancing in the Non-Degenerate Slowdown Regime](https://arxiv.org/abs/1707.01969),
  *Operations Research*.
- [Proportional Switching in FIFO Networks](https://arxiv.org/abs/1412.4390),
  *Operations Research*.
- [Regret Analysis of a Markov Policy Gradient Algorithm for Multi-arm Bandits](https://arxiv.org/abs/2007.10229),
  *Mathematics of Operations Research*.
- [Stability and Instability of the MaxWeight Policy](https://arxiv.org/abs/1909.10825),
  *Mathematics of Operations Research*.
- [Closed Queueing Networks Under Congestion](https://arxiv.org/abs/1207.0382),
  *Mathematics of Operations Research*.
- [Optimal Queue-Size Scaling in Switched Networks](https://arxiv.org/abs/1110.4697),
  *The Annals of Applied Probability*.
- [Proportional Fairness and Its Relationship with Multi-Class Queueing Networks](https://arxiv.org/abs/0809.2697),
  *The Annals of Applied Probability*.

## 1. A sequential abstract

### Model example

> We consider a queueing network whose service options evolve as a controlled
> Markov chain. We characterize its capacity region. We then construct a
> policy that is stable for every arrival rate in the interior of this region.
> The proof uses a fluid limit and a separation of timescales.

### What to learn

Move through the abstract in a simple order: object, question, result, and
method. Use short declarative sentences. Introduce only the notation needed to
state the contribution.

This pattern appears in the abstracts of the sampled Operations Research,
MOR, and AAP papers.

## 2. Begin with the object and the operational question

### Model example

> We consider a collection of queues that share a finite set of servers. At
> each time, the controller chooses which queues receive service. The choice
> also changes which servers will be available later. We ask whether a policy
> can stabilize the system without knowing the arrival rates.

### What to learn

Define the system in familiar language before presenting the general theory.
Then state the question the paper will answer. This lets the reader understand
why the formal model is needed.

This structure is especially clear in the openings of the MaxWeight, load
balancing, and switched-network papers.

## 3. Use "we" to show the route through the argument

### Model example

> We first describe the controlled server process. We then characterize its
> stationary service rates. Finally, we use these rates to identify the
> capacity region of the request queues.

### What to learn

Use "we" and sequence words to expose the large-scale structure. The reader
should know both the next step and why it is being taken. The Operations
Research paper on stochastic approximation uses the direct transition, “We
now summarize the background and problems where our results apply.”

Do not repeat a complete table of contents when a three-sentence roadmap is
enough.

## 4. Separate a mechanism into its distinct effects

### Model example

> A scheduling decision has two effects. It determines the service in the
> current slot. It also changes the service options available in later slots.
> A policy based only on immediate service accounts for the first effect but
> not the second.

### What to learn

When a mechanism is subtle, divide it into short statements. Name the
contrast explicitly. Do not make the reader recover the distinction from a
long formula or a sentence with several clauses.

This problem--mechanism--consequence pattern recurs in the discussions of
MaxWeight, policy gradients, load balancing, and stochastic approximation.

## 5. Use a familiar special case before the general statement

### Model example

> Consider first a single queue with a unit-rate server. Its mean queue length
> grows like the inverse of the distance to capacity. With several queues, the
> network structure also affects this scaling. This simple comparison suggests
> the quantity that the general result should control.

### What to learn

A familiar case can reveal the correct scale, obstruction, or conjecture
before the notation becomes general. State what the example teaches. Do not
leave it as an isolated illustration.

This is a prominent feature of the AAP paper on optimal queue-size scaling.

## 6. Explain equations immediately

### Model example

> The first identity gives conservation of work. The second says that service
> must lie in the feasible schedule set. The final identity routes completed
> work to the next queue.

### What to learn

After a group of important equations, explain each mathematical role in
words. Use suggestive descriptions such as “the conservation identity” or
“the scheduling constraint” later in the proof.

The FIFO-network paper follows a block of network equations with a direct
interpretation of what each equation states.

## 7. State the plan of a substantial proof

### Model example

> The proof starts with a return-time bound for the stable region. A finite-exit
> argument then shows that the process eventually remains there. The
> convergence and regret conclusions follow from these two estimates.

### What to learn

Give a roadmap when the proof contains several ideas or intermediate results.
Name stages by mathematical purpose and follow the same order later. Do not
mechanically count or number stages when their names provide better navigation.

The MOR policy-gradient paper gives this kind of staged roadmap before its
main proof, then returns to the stages in order.

For a short proof, begin directly:

> We prove the claim by induction.

Do not add a roadmap to a routine two-line argument.

## 8. Interpret a result after stating it

### Model example

> The theorem gives an exponential tail bound at the scale of the learning
> rate. Thus, the iterates remain within order $\alpha_t$ of the optimum. The
> geometry near the optimum therefore changes both the concentration and the
> convergence rate.

### What to learn

After a theorem or important display, say what the result means. Translate
the formula into its scale, mechanism, or operational consequence. Do not
repeat the theorem word for word.

The Operations Research paper on stochastic approximation repeatedly moves
from a formal bound to its geometric interpretation.

## 9. Allow a broader analogy when connecting fields

### Model example

> We can view the same network at three levels. At the microscopic level, we
> track individual jobs. At the macroscopic level, we study the average flow
> of work. At the optimization level, we ask which allocation the network
> selects. The three descriptions concern the same system, but each makes a
> different feature visible.

### What to learn

An introduction or remark may use a broader analogy and slightly more varied
sentences when it helps connect mathematical areas. Keep the levels explicit
and return from the analogy to the paper's actual objects.

The single-authored AAP paper on proportional fairness develops its
introduction through an analogy with particles, electrical current, and
energy optimization. It describes the final viewpoint succinctly: “At this
third and final level, one considers the network to be acting as an
optimizer.”

## 10. Compare methods through the mathematical distinction

### Model example

> BackPressure uses downstream queue lengths when choosing a schedule. The
> proportional policy uses only local queue information. This reduces the
> information required for implementation, although it also restricts the
> routing decisions available to the controller.

### What to learn

Compare methods by stating what information they use, what guarantee they
provide, and what tradeoff follows. Present both the advantage and the
limitation. Avoid declaring one method superior without specifying the
criterion.

This balanced comparison is used in the Operations Research paper on
proportional switching.

## 11. Give the reader practical guidance

### Model example

> The construction in the next section is lengthy. On a first reading, the
> reader may skip the details and continue with the statement of the positive
> result.

### What to learn

It is acceptable to address the reader directly when this reduces their
effort. Say which material may be skipped and what is lost by skipping it.
This is more useful than merely warning that a section is technical.

The MOR MaxWeight paper explicitly recommends that the reader skip its long
counterexample construction on a first reading.

## 12. Organize related work around the paper's claims

### Model example

```latex
\subsubsection{Foundations and the benchmark}

Early work characterizes the feasible region through a static optimization
problem. Later results extend this characterization to controlled stochastic
systems. We use the same benchmark as the starting point for our model. Our
first result shows how the benchmark changes when current decisions also alter
future service opportunities.

\subsubsection{Policies and performance guarantees}

Several policies choose an action by maximizing an instantaneous weighted
reward. These policies are throughput-optimal when actions do not change the
future feasible set. In our model, this property need not hold. The
counterexample in Section~3 isolates the obstruction, while the policy in
Section~4 accounts for the controlled state process.

\subsubsection{Computation and interpretation}

Average-reward control provides the inner optimization used by our policy.
Related methods also use prices or queue lengths to coordinate local choices.
Here this connection is an interpretation of the architecture rather than a
separate distributed-control theorem.
```

### What to learn

Use short descriptive subsection titles to make the conceptual families
visible. One or two focused paragraphs per subsection is usually enough. The
subsection should first explain the earlier work positively and then connect it
to a particular benchmark, result, mechanism, rate, or interpretation in the
present paper.

Order the subsections so they also guide the reader through the paper's claims.
The example moves from the benchmark, to the central policy distinction, to
computation and interpretation. This is not a fixed list. The correct headings
and order come from the paper's contribution ledger.

Keep each paragraph as a separate review unit. End with the exact distinction
or with a handoff to the next conceptual family. Do not collect all statements
about the present paper in one concluding paragraph.

## 13. Use earlier results to define the remaining proof obligation

### Model example

> The approximation theorem describes the scaled trajectories, and the
> draining result shows that every such trajectory reaches the stable set.
> The remaining issue is stochastic: we must convert this fluid conclusion
> into a contraction estimate for the original process. We obtain that
> estimate at regeneration times and then apply the recurrence criterion.

### What to learn

Open a long proof by saying what preceding results already give and isolating
the new obstacle. Then name the mechanisms that bridge the gap.

## 14. Give permission to skip technical machinery

### Model example

> This subsection augments the state so that the process records the memory
> carried between sampling periods. The construction is technical and may be
> skipped on a first reading. Its only later use is the return-time lemma at
> the end of the subsection.

### What to learn

Say why secondary machinery is present, whether it may be skipped, and what
result it supplies. Do not merely warn that the material is technical.

## 15. Mark a change in proof mechanism

### Model example

> The conservation and state equations have now been identified. It remains
> to establish the service bound. Since this bound uses the scheduling rule
> rather than compactness, we treat it separately.

### What to learn

A checkpoint should close one logical block and identify the next obligation,
especially when the proof changes mechanism.

## 16. Describe architecture through mathematical mechanisms

### Model example

> The proof combines a martingale estimate with a mixing argument. The
> martingale controls fluctuations over each observation window, while mixing
> replaces the time average by its stationary value. A weighted-convergence
> lemma is then needed to combine the window estimates over the full horizon.

### What to learn

Name the mechanisms, state what each controls, and explain how they fit
together. This gives the reader a mathematical map instead of a numbered
table of contents.

## 17. Use named parts for logically different claims

### Model example

> Two facts are needed. **Instability:** the workload has positive drift under
> the proposed parameters. **Feasibility:** those parameters still lie in the
> nominal capacity region. The drift calculation proves the first claim, while
> the separating inequality proves the second. Both are required for the
> counterexample.

### What to learn

Named parts are useful when a theorem requires distinct conclusions with
different proofs. State why each claim is needed, rather than labeling them
only as Part I and Part II.

## 18. Move from operational meaning to an inequality

### Model example

> A departure requires both resources to be available at the service time.
> Thus the state must belong to the set in which neither resource is occupied.
> The sample-path coupling places this event inside the corresponding event for
> the comparison process. Hence the departure indicator is bounded by the
> comparison indicator.

### What to learn

Begin with the event represented by the formula. Translate it into a state
condition, invoke the structural relation, and only then state the bound.

## 19. Close a technical argument with its consequence

### Model example

> These estimates give a uniform contraction at every return time. The sampled
> chain therefore satisfies the required drift condition, which establishes
> positive recurrence of the original process.

### What to learn

After lengthy estimates, state exactly what mathematical property has been
proved and why it yields the desired conclusion. Close on the consequence,
not the final line of algebra.

## Contrasts to avoid

### Too many steps in one sentence

Avoid:

> After defining the process and proving tightness, which follows from the
> moment bound, we identify the limit and establish stability, thereby proving
> the theorem.

Prefer:

> We first prove tightness using the moment bound. We then identify the limit.
> It remains to establish stability. Together, the limit identification and
> stability conclusion prove the theorem.

### Detached navigation

Avoid:

> It will now be demonstrated that the limit is stable.

Prefer:

> We now show that the limit is stable.

### Formula without interpretation

Avoid ending a paragraph with an important display and immediately moving to
the next lemma. Add a short sentence explaining what the display establishes
or how it will be used.

### Promotional comparison

Avoid:

> Our powerful new policy dramatically outperforms existing approaches.

Prefer:

> The new policy uses less routing information while retaining the same
> stability guarantee.
