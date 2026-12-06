# Alias and edge-direction pass over subgraph_B1–B11

Date: 2026-12-05. Inputs read, not edited: `subgraph_B*.json`, `notes_B*.md`, `BRIEF.md`. Outputs: `aliases.json`, `edge_removals.json`, this file.

## The question

Eleven branches were expanded in parallel, so one concept often has several IDs. Map each duplicate ID to one canonical ID (same concept, same granularity only), then remove the edges that make the merged graph cyclic, keeping the direction that is conceptually right.

## Result

- **49 aliases in 33 groups.** Merged graph: 328 → 279 nodes, 1107 → 1021 edges after aliasing and deduplication, 1018 after removals.
- **3 edges removed.** No cycles, self-loops or two-way edges remain.
- Checks run:
  - `python3 ~/llm-learning-graph/merge.py` with `aliases.json` in place reports 3 cycles. Its DFS reports back-edges, not every cycle. It does not read `edge_removals.json` yet.
  - My own Tarjan SCC check (`<scratchpad>/alias/check.py`: aliasing, then dedup, then removals) reports 0 SCCs, 0 self-loops and 0 two-way pairs.
  - I also ran a copy of `merge.py` that drops the listed edges before deduplication (`<scratchpad>/alias/merge_sim.py`). It reports **Problems: 0**: every node reaches ROOT, no cycles, required fields present, max depth 4.

## How canonical IDs were chosen

1. Use an ID from the BRIEF shared list if it fits. No group needed this: every shared ID was already used consistently.
2. Otherwise use the ID from the branch that owns the prefix: arch→B2, opt→B3, data→B4, scaling→B5, rl/post-training→B6, sys→B7, agents/se/sec→B8, interp→B9, eval→B10, align→B11.
3. Concepts with no owning prefix (`lm.*`, `llm.*`, `ml.*`, `stats.*`) keep the most complete definition or the ID already shared by most branches.

The script asserts three things: no canonical ID is itself an alias, no ID maps onto a `B#` node, and every ID exists in some subgraph.

Each pair below was checked by reading both nodes' `definition`, prerequisites and dependents (`<scratchpad>/alias/show.py`). The crosswalk tables in notes_B3, B6, B7 and B8 were the starting list, not the verdict.

## Groups merged (canonical ← aliases; branches in brackets)

| Canonical | Aliases |
|---|---|
| `arch.transformer.decoder-block` (B2) | `arch.transformer-block` (B3,B5,B7,B9), `ml.transformer.self-attention-block` (B1), `ml.transformer-attention` (B8), `llm.transformer-residual-stream` (B11) |
| `arch.attention.causal-self-attention` (B2) | `arch.attention-mechanism` (B9) |
| `arch.objective.autoregressive-next-token` (B2) | `ml.lm.autoregressive-mle-objective` (B1), `ml.next-token-cross-entropy-objective` (B5), `ml.autoregressive-language-modelling` (B4), `lm.autoregressive-transformer-lm` (B6) |
| `lm.sampling-decoding` (B6) | `llm.sampling-and-decoding` (B4), `llm.autoregressive-decoding` (B8), `ml.lm.autoregressive-sampling` (B10), `llm.autoregressive-lm-prompting` (B11) |
| `arch.embedding.token-embedding-unembedding` (B2) | `arch.token-embeddings-unembedding` (B9) |
| `arch.tokenisation.byte-level-bpe` (B2) | `nlp.tokenisation-bpe` (B4), `data.tokenisation` (B5) |
| `arch.moe.sparse-mixture-of-experts` (B2) | `arch.mixture-of-experts` (B5) |
| `arch.moe.routing-load-balancing` (B2) | `arch.mixture-of-experts-routing` (B3) |
| `opt.adaptive-methods-adamw` (B3) | `opt.adamw` (B5) |
| `sys.mixed-precision-training` (B7) | `opt.low-precision-training` (B3) |
| `sys.data-parallel-sharding` (B7) | `sys.data-parallel-optimizer-state` (B3) |
| `sys.kv-cache-attention-memory` (B7) | `sys.inference.kv-cache-decoding` (B2) |
| `sys.roofline-model` (B7) | `sys.inference.roofline-memory-bandwidth` (B2) |
| `sys.expert-parallelism` (B7) | `sys.parallelism.expert-parallelism` (B2) |
| `sys.inference-mechanics-economics` (B7) | `inf.inference-cost-model` (B6) |
| `sys.resource-accounting` (B7) | `arch.accounting.params-flops-memory` (B2), `scaling.compute-accounting` (B5) |
| `pt.rlvr` (B6) | `rl.rlvr-for-llms` (B5), `rl.verifiable-rewards` (B8), `rl.rlvr-policy-optimisation-llm` (B11) |
| `pt.reward-hacking` (B6,B8) | `rl.reward-specification-gaming` (B10), `align.specification-gaming-reward-hacking` (B11) |
| `align.cot-monitorability-faithfulness` (B11) | `pt.cot-monitorability` (B6) |
| `pt.llm-judges` (B6) | `align.llm-monitors-judges` (B11) |
| `pt.sft-instruction-tuning` (B6) | `post.sft-finetuning-distillation` (B11) |
| `lm.chain-of-thought` (B6) | `llm.reasoning-models-cot` (B11) |
| `scaling.rl-compute-scaling` (B5) | `pt.rl-compute-scaling` (B6) |
| `eval.statistics` (B10) | `eval.statistics-error-bars` (B11), `eval.benchmark-score-statistics` (B5) |
| `agents.tool-loop` (B10,B8) | `agents.tool-loop-sandbox` (B11) |
| `eval.contamination-saturation` (B10) | `eval.benchmark-validity-contamination` (B8) |
| `ml.classifier-metrics-roc` (B10) | `ml.binary-classification-roc` (B11) |
| `stats.resampling-bootstrap` (B10) | `math.stats.bootstrap-resampling` (B5) |
| `stats.experimental-design-power` (B10) | `math.stats.experimental-design` (B8), `math.stats.experimental-design-causal-inference` (B11) |
| `interp.probing` (B9) | `interp.linear-probes` (B11) |
| `interp.sparse-dictionary-learning-saes` (B9) | `interp.sparse-autoencoders-audits` (B11) |
| `data.memorisation-extraction` (B4) | `ml.memorisation-membership-inference` (B10) |
| `eval.human-baselines-field-studies` (B10) | `eval.human-uplift-studies` (B8) |

Judgement calls inside the merged groups:

- **`llm.autoregressive-lm-prompting` (B11) → `lm.sampling-decoding`.** The B11 node is "an LM defines next-token probabilities; text is produced by sampling", plus a sentence on chat templates. The chat template is a detail, not a separate concept.
- **`lm.autoregressive-transformer-lm` (B6) → `arch.objective.autoregressive-next-token`.** Both describe a prefix mapped to a softmax over the next token, with a tractable log-probability. B6's notes call its node a stand-in for B2's.
- **`sys.resource-accounting` absorbs B2's and B5's accounting nodes.** All three count parameters, FLOPs per token and bytes from the config. B5's 6ND is the forward+backward count that B7's definition already states. B7 was chosen as canonical because its definition also covers arithmetic intensity.
- **`opt.low-precision-training` (B3) → `sys.mixed-precision-training` (B7), not `sys.low-precision-numerics`.** The last one covers inference and FP4 as well, so it is broader.
- **`eval.benchmark-score-statistics` (B5) → `eval.statistics`.** Same concept: score as a sample mean with a standard error. B5 treats it more shallowly, but it is not a narrower concept.
- **`math.stats.experimental-design` (B8) and `...-causal-inference` (B11) → `stats.experimental-design-power` (B10).** The first two were foundations and B10's is a topic. `merge.py` recomputes `kind`, so this is harmless.
- **`post.sft-finetuning-distillation` (B11) → `pt.sft-instruction-tuning`.** B11 defines distillation as "the case where the data comes from a teacher", that is, a kind of SFT. `pt.distillation` stays as a separate, narrower B6 node.
- **`interp.sparse-autoencoders-audits` (B11) → the B9 SAE node.** Same method; B11 only adds the audit use.
- **`agents.tool-loop-sandbox` (B11) → `agents.tool-loop`.** The concept is the loop. `agents.sandboxing-and-permissions` (B8) stays separate.

## Edges removed (edge_removals.json)

After aliasing, there were exactly two strongly connected components. Each is a two-way conflict between branches.

1. **`cs.programming.pytorch-autodiff → ml.neural-nets-backprop` (B1, B2) dropped.** This is the known cycle. Autograd mechanises reverse-mode backprop, so backprop comes first. B3 and B6 draw that direction, with the reason "using it well needs the manual version first", and their edge is kept.
2. **`pt.rlvr → lm.chain-of-thought` dropped.** This cycle was created by the merge: B11's `rl.rlvr-policy-optimisation-llm → llm.reasoning-models-cot` became the reverse of B6's `lm.chain-of-thought → pt.rlvr`. Chain of thought as serial computation can be understood without RLVR, and it is what RLVR optimises. B11's reason ("long traces are produced by RL") describes how today's models came to be, not what a learner needs first. The B11 nodes that need RLVR, such as `align.cot-monitorability-faithfulness`, still have a direct edge from `pt.rlvr`.
3. **`scaling.rl-compute-scaling → pt.rlvr` dropped.** This cycle was also created by the merge: B6's `pt.rl-compute-scaling → pt.rlvr` became the reverse of B5's `rl.rlvr-for-llms → scaling.rl-compute-scaling`. RL compute curves are fitted to RLVR runs, so RLVR comes first. Using the curves to plan runs is an application of the scaling node.

## Near-duplicates deliberately kept separate (broader vs narrower, or different angle)

| Kept | Kept | Why not an alias |
|---|---|---|
| `opt.adaptive-methods-adamw` (B3) | `opt.adamw-finetuning` (B6) | B6 adds learning-rate choices for fine-tuning, so it is narrower. Suggested edge: adamw → adamw-finetuning. |
| `opt.logit-growth-control` (B3) | `arch.stability.attention-logit-control` (B2) | B3 also covers output logits (z-loss) and clamping; B2 covers attention sinks. They overlap without matching. |
| `opt.signal-propagation-init` (B3) | `arch.residual.residual-stream-signal-propagation` (B2) | B2's node is a component of the block (residual stream). B3's is an analysis that builds on the block. Merging them would create the cycle decoder-block ↔ residual node, which confirms they sit at different levels. |
| `llm.kv-prompt-caching` (B8) | `sys.kv-cache-attention-memory` (B7) | B8's is reuse and billing across API calls; B7's is memory sizing. |
| `arch.context.long-context-design` (B2) | `llm.long-context-behaviour` (B8) | Design versus measured behaviour. |
| `theory.expressivity.transformers-chain-of-thought` (B1) | `lm.chain-of-thought` | B1 is the complexity-class theory (TC0, P), so it is narrower and formal. |
| `sec.prompt-injection` (B8) | `sec.jailbreaks-prompt-injection` (B11) | B11's also includes jailbreaks, so it is broader. |
| `pt.learned-reward-models` (B6) | `post.reward-models-llm-graders` (B11) | B11's bundles reward models, DPO and LLM graders, so it is broader. |
| `pt.llm-judges` | `data.llm-annotation-judging` (B4), `eval.graders-oracles` (B10) | B4 adds distilling judges into small classifiers. B10 covers all grader types (executable, model, human). |
| `pt.rl-environments` (B6) | `agents.environment-construction`, `agents.rollout-infrastructure` (B8) | B6's single node covers both of B8's, so it is coarser. |
| `pt.reward-hacking` | `pt.reward-specification` (B6) | The second covers how the signal is built as well as its failures, so it is broader. |
| `pass@k` (`eval.pass-at-k-statistics`, B6) | `eval.statistics` | One specific estimator, so narrower. |
| `eval.contamination-saturation` | `data.eval-decontamination` (B4) | The phenomenon versus the procedure that removes it. |
| `eval.agentic-harness` (B10) | `eval.agent-benchmarks` (B8) | Scoring machinery versus task suites. |
| `math.stats.bayesian-inference` (B1) | `stats.bayesian-inference-mcmc` (B10) | B10 adds MCMC computation. Suggested edge: B1 → B10. |
| `stats.experimental-design-power` | `stats.causal-inference-interventions` (B9) | B9 covers causal graphs, mediation and causal abstraction. |
| `data.mixtures-and-curricula` (B4) | `data.pretraining-mixtures` (B5) | B4 adds staging and annealing, so it is broader. |
| `data.mixture-scaling-laws`, `data.data-constrained-scaling` (B4) | `scaling.data-mixture-and-constrained-laws` (B5) | B5's node covers both of B4's. |
| `opt.hyperparameter-scaling-transfer` (B3) | `scaling.hyperparameter-laws` (B5) | B3 adds parameterisations such as muP; B5 is fitted LR/batch laws only. |
| `sys.prefill-decode` (B7) | `sys.kv-cache-attention-memory` | B2's old KV node covered both, but B7 splits them. |
| `align.oversight-control-safety-cases` | `safety.safety-cases-frontier-policies` (B11) | Same branch; one contains the other. |
| `pt.rlaif-constitutional` (B6) | `align.value-specification-character-training` (B11) | Training method versus value specification. |
| `cs.systems.machine-level-programming` (B8) | `cs.systems.computer-organisation` (B7) | C memory model versus processor internals. |
| `math.discrete.logic-boolean-functions` (B1) | `logic.propositional-predicate-sat-smt` (B8) | Boolean functions and proofs versus SAT/SMT. |

## What was overturned

- **B3's crosswalk.** B3 listed `opt.signal-propagation-init` ≈ B2's residual/signal-propagation node and `opt.logit-growth-control` ≈ B2's attention-logit node. After reading the definitions, both were kept separate. The first merge would also have made a cycle.
- **B8's crosswalk.** B8 listed `eval.agent-benchmarks` ≈ `eval.agentic-harness`; kept separate. It listed `llm.kv-prompt-caching` as near B2/B7 KV nodes; also kept separate, as B8 itself noted.
- **B6's crosswalk.** B6 put `pt.rl-environments` with B8's environment nodes; kept separate because the granularity differs. B6 grouped `pt.sft-instruction-tuning` and `pt.distillation` together with B11's node; only SFT was merged.
- **B6's `lm.autoregressive-transformer-lm` crosswalk row** paired it with B2's decoder block. I merged it into the objective node instead, because its definition is the factorised distribution, not the layer.
- **The known cycle was not the only one.** Two more cycles appear only after aliasing (RLVR ↔ CoT, RLVR ↔ RL compute scaling). `merge.py`'s DFS printed both, but without the full component.

## Open, and whose call

- **`merge.py` owner:**
  - Read `edge_removals.json` before deduplication. The simulated patch is one line; see `<scratchpad>/alias/merge_sim.py`, line 49.
  - Prefer the canonical node's own fields. Today the first file in sort order wins, so for `arch.transformer.decoder-block` the stored name and definition come from B1's `ml.transformer.self-attention-block`, not from B2.
- **Graph owner:**
  - Whether to add the suggested edges between kept near-duplicates (adamw → adamw-finetuning, bayesian-inference → bayesian-inference-mcmc, `opt.signal-propagation-init` ← residual node). Adding these would mean editing the subgraphs or adding an `edge_additions.json`.
  - The kind rule for shared foundations versus topics. This is unchanged here and `merge.py` recomputes `kind`.
- **Unverified:** whether any branch file changed after 2026-12-05 ~23:15 (other reviewers are editing them). Re-run `merge.py` and `check.py` after their edits. `mk_aliases.py` asserts that every alias ID still exists.
