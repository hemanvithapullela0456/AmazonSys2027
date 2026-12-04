# Track 3: Finding gaps in LLM-written agent policies by comparing several drafts

**Motivation.** AWS Greenlight and Bedrock AgentCore Policy let an LLM turn natural-language business rules into formal policies, which a gateway then enforces on an agent's tool calls. Formal verification can prove a policy is internally consistent. It cannot prove the policy says what the human meant. For example, AgentCore's documented refund example caps the refund *amount*, and a "refund at most once per order" rule needs session history that a per-call policy does not see. (Sources: https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents ; https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-natural-language.html ; the earlier claim about a published double-refund review was unsourced and has been removed.)

**Idea (the same principle as Track 1).** Have the LLM write several independent formalizations of each rule: one greedy draft, which is the policy that would be deployed, plus N sampled drafts. Then search **every** bounded agent session (up to 3 tool calls; 43,582 sessions) for places where the drafts **disagree**. A disagreement is a candidate gap, and finding it needs no correct reference policy. For a reviewer, the disagreements are reduced to short witness sessions, grouped into patterns of tool calls and orders, so they read one example per pattern.

**Evaluation.** There are 12 rules from an e-commerce support domain: refund caps, refunding at most once, cumulative refund limits, requiring a lookup within 24 hours before large refunds, no cancelling shipped orders, a cooldown between an address change and a refund, coupon limits, and others. Each has a hand-written reference policy (`rules.py`), used only for scoring. For the deployed draft we measure:
- whether its gaps are detected;
- what share of the sessions where it disagrees with the reference are flagged;
- how many patterns a reviewer must read;
- how well a majority vote over the drafts repairs the policy;
- how likely random testing is to find a gap with the same review budget.

```
track3/domain.py    tools, world state, enumeration of bounded sessions
track3/rules.py     12 business rules and their reference policies
track3/engine.py    compiles policy code under an AST whitelist; computes the set of permitted sessions
track3/draft.py     the LLM writes 1 greedy + N sampled formalizations per rule (GPU)
track3/evaluate.py  disagreement search and metrics
track3/run_t3.sh    runs all four models (queued after the HinglishActs v2 runs)
```

## Related work (to position against)
- Autoformalization of Agent Instructions into Policy-as-Code, arXiv:2606.26649. An LLM generator with hard and soft critics produces Cedar policies.
- NOMOS: Compiling Written Policies into Statically Verified Tool-Call Gates for LLM Agents, arXiv:2610.11030. An offline compiler plus static repair, but humans still maintain the gates.
- Solver-Aided Verification of Policy Compliance in Tool-Augmented LLM Agents, arXiv:2603.20449. Tool calls are checked with SMT and Z3. The authors note that implicit assumptions lead to under-constrained models, which is exactly the gap we target.
- A verification harness for in-car LLM agents, arXiv:2608.23282. It takes a majority vote over sampled *actions*, not over policy formalizations.
- N-version programming with LLMs: Galápagos, arXiv:2408.09536; N-Version Programming with Coding Agents, arXiv:2606.20158. Disagreement between versions is used as a signal of errors in *code*, not of gaps in the specification.

**Our difference:** the drafts are policy formalizations. We search all bounded sessions exhaustively for where the drafts disagree, which surfaces gaps between a policy and its intent without needing a correct reference policy. We then reduce the disagreements to a few minimal witnesses that a person can review.

### More related work (checked 2026-12-05)
- *One Requirement, Many Specifications* (NeurIPS 2026, https://neurips.cc/virtual/2026/171488): repeated sampling of Dafny contracts yields provably inequivalent specs on about half of the tasks. It is the closest work on instability. We differ in three ways: (i) we target **agent tool-call policies** over stateful sessions, (ii) we turn disagreement into **reviewable minimal witnesses** and measure whether a reviewer finds the deployed draft's gap within k reads, and (iii) we compare against targeted random testing.
- *Incoherence as an oracle-less measure of error* (arXiv 2507.00057): disagreement between sampled programs bounds error. It is used to rank models; we use it to rank test cases for a human reviewer.
- Mokav (arXiv 2406.10375) and DiffCodeGen (arXiv 2605.20473) do differential testing of LLM code. Neither handles spec ambiguity or policy rules.

### Ranked review (new)
Witnesses are **signature-minimal**: a shorter session subsumes a longer one only if it shows the same per-version permit vector. Plain deletion-minimality discarded true gaps whose shorter variants disagreed for a different reason. We keep one representative per tool/order pattern and rank by the fraction of other versions that outvote the deployed draft d0. The metric is hit@k: does any of the first k examples a reviewer reads exhibit a true gap in d0? Baselines are uniform random sessions and random sessions ending in the rule's tool.

### Heterogeneous N-version and a state-mutation hazard (2026-12-05)
- `evaluate.py ... --cross` pools the drafts of *all* models as versions. The deployed draft is still each model's own greedy draft. With 3 models (Qwen2.5, Llama-3.1, Gemma-2), hit@1 rises from 58% (own samples only) to **88%** (uniform random 11%, targeted random 23%), and every gapped (rule, model) pair is flagged. Own-model samples share blind spots: Gemma's 7 drafts agreed on the wrong behaviour for 4 of its 9 gapped rules. Majority-vote repair of the deployed draft also improves, from 1/8 to 7/8 rules for Qwen2.5 and from 1/9 to 6/9 for Gemma.
- **Hazard found:** one Gemma draft for `refund_cumulative` *mutated its `orders` argument* (`orders[h.order]["total"] -= h.amount`). In a shared-state policy engine this silently changes the verdicts of every later policy, gold included. The engine now passes a fresh copy of `orders` to each call. Policy engines that run LLM-written rules must enforce purity.

### Final 4-model results (Qwen2.5-7B, Llama-3.1-8B, Gemma-2-9B, Qwen3-8B; 12 rules)
30 of the 48 deployed (greedy) drafts have a spec gap. The table gives the fraction of gapped (rule, model) pairs whose gap appears among the first k examples a reviewer reads.

| version pool | versions | k=1 | k=5 | k=20 | gaps never surfaced |
|---|---|---|---|---|---|
| own samples (1 greedy + 6 sampled) | 7 | 60% | 63% | 70% | 8 |
| own + other models' greedy drafts | 10 | 70% | 70% | 80% | 3 (all big_refund_lookup) |
| all models' drafts | 28 | **90%** | 93% | 93% | 0 |
| random sessions | - | 12% | 39% | 69% | - |
| random sessions ending in the rule's tool | - | 23% | 52% | 70% | - |

Even at a matched budget, versions from *different* models beat more samples from the same model, because a model's own samples share its blind spots. Reproduce with `python track3/evaluate.py <4 tags> [--cross | --cross-greedy]`.

### Prompt diversity vs model diversity (2026-12-05)
Same models, meaning-preserving paraphrases of the rules (`rules_para.py`, `run_t3_para.sh`). The table gives hit@1:
- own model's 7 drafts + own drafts from the paraphrased rule (14 versions): **77%**;
- own drafts + one other model's drafts (14, averaged over partners): **74%**;
- all four models on both rule texts (56): **93%**, and majority vote reduces the deployed draft's gap on 24/30 gapped pairs.

Diversity matters more than the number of samples, and rewording the rule is about as useful as adding a second model.
