# Track 3: Finding gaps in LLM-written agent policies by comparing several drafts

**Motivation.** AWS Greenlight and Bedrock AgentCore Policy let an LLM turn natural-language business rules into formal policies, which a gateway then enforces on an agent's tool calls. Formal verification can prove a policy is internally consistent. It cannot prove the policy says what the human meant. In one published review, a "$500 refund cap" policy verified correctly but still allowed **refunding the same order twice**.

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
