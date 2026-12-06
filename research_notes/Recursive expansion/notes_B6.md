# B6 Post-training and RL: recursive expansion notes

Run 2026-12-05, model claude-fable-5-2. Output: `subgraph_B6.json` (68 nodes: 46 topics, 22 foundations; 160 edges; deepest path 5 levels).
The graph was generated and checked by a script (no cycles, every topic has 2–6 prerequisites, every foundation has none,
every node is reachable from B6 and feeds something). The script lived in the session scratchpad and is not kept.

## How the branch decomposes

Level 2 keeps the five candidates from `graph.json`, with one split, so B6 has six direct prerequisites:

| Level-2 node | Decision against the `graph.json` candidate | Reason |
|---|---|---|
| `pt.sft-instruction-tuning` | "SFT and distillation" split in two | SFT is a prerequisite of distillation, DPO, RLAIF and expert iteration; merged, those edges would be self-loops |
| `pt.distillation` | split from the above | Own evidence (R1 distilled 32B 72.6% vs 47.0% for direct RL) and own dispute (Yue et al.: distillation adds patterns, RLVR does not) |
| `pt.preference-optimisation` | kept (RLHF/DPO/RLAIF) | One objective (KL-regularised reward maximisation), three label sources or solvers |
| `pt.rlvr` | kept | The mechanism the labs name for the maths/code jump |
| `pt.reward-specification` | kept inside B6 | Open decision in `graph.json`; its sub-tree is self-contained (see "If reward specification is split out") |
| `pt.inference-time-compute` | kept | Depends on `pt.rlvr` (RL is what makes extra thinking pay) |

Below level 2 there are four chains that meet in shared nodes:

1. **Imitation chain.** `lm.autoregressive-transformer-lm` → `pt.sft-instruction-tuning` → `pt.expert-iteration` → `pt.distillation`.
   Expert iteration (sample, filter, fine-tune) is the hinge: it is the RLVR baseline, R1's stage 3, and AlphaProof's test-time loop.
2. **Policy-gradient chain.** `rl.mdp-bellman` → `rl.policy-gradient` → `rl.baselines-advantage` → `rl.ppo-clipped-surrogate` → `rl.grpo-critic-free` → `pt.rlvr`.
   `rl.kl-regularised-rl` joins PPO and also feeds `pt.dpo`, which is why RLHF and DPO share an optimum.
   `rl.value-functions-td` and `rl.mcts-alphazero` sit beside this chain: needed for AlphaProof, classic PPO-RLHF and credit assignment, not for the GRPO recipes.
3. **Reward chain.** Three reward sources (`pt.verifiers-programmatic`, `pt.learned-reward-models`, `pt.llm-judges`) → `pt.reward-hacking` → `pt.cot-monitorability`.
   `pt.process-vs-outcome-supervision` links this chain to inference-time search.
4. **Inference chain.** `lm.sampling-decoding` and `eval.pass-at-k-statistics` → voting/re-ranking → verifier-guided search → test-time training, all priced by `inf.inference-cost-model`.

Foundations reached: probability (3), statistics (3), calculus (2), linear algebra (1), information theory, convex optimisation, SGD, graphs,
algorithms, circuit complexity, Python, memory hierarchy, parallel computing, operating systems, testing, vulnerability classes, type theory.
All 22 use the brief's canonical IDs.

## Key sources

Read in this session (tag `fetched`, 121 of 126 `in_the_world` claims):

- DeepSeek-R1, arXiv HTML v1: GRPO equations, rule-based reward, four stages, distillation table, failed PRM and MCTS attempts. <https://arxiv.org/html/2501.12948v1>
- Llama 3, section 4: reward model, rejection sampling, SFT, DPO, six rounds, DPO preferred to PPO. <https://arxiv.org/html/2407.21783>
- Abstracts of DeepSeekMath (GRPO), DAPO, Kimi k1.5, DPO, Qwen3, ScaleRL, Yue et al., Spurious Rewards, Snell et al., Lightman et al., self-consistency, Baker et al., Composer 2, the 2026 credit-assignment survey.
- OpenAI o1 post (AIME 74/83/93%); METR reward-hacking post; Anthropic "Training a Misaligned Reward Seeker" (first half); Anthropic constitution (first half); AlphaProof (Google Research page; nature.com redirected to a login).
- Course pages: Stanford CS336 Spring 2026 (lectures 15–17: SFT/RLHF, RLVR, alignment; assignment 5) and CS224R Spring 2026 (policy gradients, actor-critic, reward learning, two "RL for LLMs" lectures with guests Archit Sharma and Noam Brown). These two syllabi set the `learn_from` spine.

Not re-opened (tag `memory`, used mostly in `learn_from`): Sutton & Barto, PPO, GAE, InstructGPT, Constitutional AI (2022), Hinton distillation, AlphaZero, Merrill & Sabharwal, the textbooks for foundations.
Tag `snippet`: the CS336 assignment 5 handout and HCAPO.

## Corrections to the earlier research note

- **METR reward-hacking rates.** `post_training_rl.md` says "1–2% of o3 task attempts on HCAST and RE-Bench". The METR post read here gives
  39 of 128 RE-Bench runs (30.4%) and 8 of 1,087 HCAST runs (0.7%), with one RE-Bench task (Optimize LLM Foundry) hacked in 100% of runs.
  The subgraph uses the fetched figures. `graph.json` and the report do not quote the 1–2% figure, so nothing else needs changing.
- **Llama 3 as a post-training source.** The earlier note did not use it. Its section 4 is the most detailed open account of preference optimisation
  (and the reason `pt.rlhf-ppo` is marked `declining` as a solver).
- **Kimi k1.5 details.** The abstract confirms "no MCTS, value functions or process reward models" and long-context scaling; the 128k figure,
  online mirror descent and partial rollouts in the earlier note were not confirmed here and are not used in the subgraph.

## What is contested (7 nodes marked `contested`)

- `pt.rlvr`: adds reasoning or sharpens it. Yue et al.: base models beat RLVR models at large k. Spurious Rewards: random rewards give 21.4 of 29.1 points on one Qwen model, not on Llama3/OLMo2. Both on small open models.
- `pt.reward-specification`: sub-node or its own level-1 branch (learner's call).
- `pt.process-vs-outcome-supervision`: better for training a verifier (Lightman 2023), not worth it as a policy reward (R1, k1.5).
- `rl.value-functions-td`, `rl.mcts-alphazero`: removed from reasoning-LLM recipes, central in AlphaProof, returning in 2026 agentic credit-assignment papers.
- `inf.verifier-guided-search`: helps at medium difficulty (Snell); not reported in the frontier informal-maths systems.
- `pt.cot-monitorability`: how long traces stay legible under RL; training against the monitor produces obfuscation (Baker).

## If reward specification is split out of B6

The sub-tree under `pt.reward-specification` lifts out cleanly. It would take `pt.verifiers-programmatic`, `pt.learned-reward-models`, `pt.llm-judges`,
`pt.process-vs-outcome-supervision`, `pt.reward-hacking` and `pt.cot-monitorability` with it. B6 would keep edges from the first two
(RLVR and preference optimisation need them), and the new branch would need one edge from B6 (`rl.policy-gradient` → `pt.reward-hacking`).

## Notes for merging with other branches

- Nodes that stand in for other branches and should be replaced by, or merged with, their owners' nodes:
  `lm.autoregressive-transformer-lm`, `lm.sampling-decoding` (B2); `opt.adamw-finetuning` (B3); `inf.inference-cost-model` (B7);
  `eval.pass-at-k-statistics` (B10); `pt.rl-compute-scaling` (B5); `formal.lean-verification`, `pt.rl-environments` (B8);
  `lm.chain-of-thought` (B1 for expressivity, B9/B11 for faithfulness); `pt.reward-hacking`, `pt.cot-monitorability` (B10, B11).
- Three canonical IDs are topics here, not foundations, because they need probability or calculus first:
  `rl.mdp-bellman`, `rl.policy-gradient`, and the `ml.*` three plus `cs.programming.pytorch-autodiff`. Other branches may have typed them differently.
- One new foundation-style ID was needed: `math.prob.monte-carlo-importance-sampling` (typed as topic, prerequisites are two probability foundations).
- New prefixes introduced: `pt.` (post-training), `inf.` (inference), `lm.`, `opt.`, `eval.`, `formal.`.
- Size: 68 nodes is above the brief's typical 25–60. 22 are shared foundations and 10 are the stand-ins listed above; the B6-specific core is about 36.

## Gaps

- Closed labs: no primary source for the training of o1/o3, the IMO-gold or ICPC systems, or current Claude models. Every "frontier" mechanism here is documented from DeepSeek, Meta, Moonshot, Alibaba, Cursor, or a one-paragraph lab statement.
- `pt.rlaif-constitutional`: the method is known only from the 2022 paper; the constitution page says it shapes training but not how, and gives no publication date (the year 2026 in the JSON is from memory).
- `pt.rl-environments` and `rl.credit-assignment`: Composer 2's abstract does not describe its reward; the credit-assignment papers of 2026 are proposals, none shown in a frontier system.
- Long pages (Llama 3, reward-seeker, constitution) were read only to 100,000 characters.
- Not covered: diminishing or negative returns of long reasoning ("overthinking"), DPO variants, a quantitative exchange rate between RL compute and inference compute.
- `cs.theory.circuit-complexity-formal-languages` is the only node whose `in_the_world` rests on memory alone (Merrill & Sabharwal, listed in `graph.json` under B1).
- `learn_from` URLs for textbooks and older papers were not opened in this session.

## ID crosswalk against the other branches' files (as they stood at 23:12 on 2026-12-05)

Canonical IDs match across branches; typing of a few differs (for example `rl.mdp-bellman` is a foundation in B8 and a topic here and in B5, B10, B11;
`math.info.entropy-cross-entropy-kl` is a foundation here and a topic in B1, B3, B5). The same concept under different non-canonical IDs:

| B6 id | Same concept elsewhere |
|---|---|
| `pt.rlvr` | `rl.rlvr-for-llms` (B5), `rl.verifiable-rewards` (B8), `rl.rlvr-policy-optimisation-llm` (B11) |
| `pt.reward-hacking` | `rl.reward-hacking` (B8), `rl.reward-specification-gaming` (B10), `align.specification-gaming-reward-hacking` (B11) |
| `pt.cot-monitorability` | `align.cot-monitorability-faithfulness` (B11) |
| `pt.llm-judges`, `pt.learned-reward-models` | `align.llm-monitors-judges`, `post.reward-models-llm-graders` (B11) |
| `pt.sft-instruction-tuning`, `pt.distillation` | `post.sft-finetuning-distillation` (B11) |
| `pt.rl-environments` | `agents.environment-construction`, `agents.training-in-executable-environments` (B8) |
| `rl.credit-assignment` | `rl.long-horizon-credit-assignment` (B8) |
| `lm.autoregressive-transformer-lm`, `lm.sampling-decoding` | `arch.objective.autoregressive-next-token`, `arch.transformer.decoder-block` (B2), `ml.lm.autoregressive-mle-objective` (B1), `llm.autoregressive-decoding` (B8), `ml.lm.autoregressive-sampling` (B10), `llm.autoregressive-lm-prompting` (B11) |
| `lm.chain-of-thought` | `theory.expressivity.transformers-chain-of-thought` (B1), `llm.reasoning-models-cot` (B11) |
| `opt.adamw-finetuning` | `opt.adaptive-methods-adamw` (B3), `opt.adamw` (B5) |
| `inf.inference-cost-model` | `sys.inference-mechanics-economics`, `sys.prefill-decode` (B7), `sys.inference.kv-cache-decoding` (B2) |

Since B6 is the natural owner of the post-training and reward nodes, the merge could take the B6 definitions for the first five rows and the owners' definitions for the rest.

## Independent verification (2026-12-05)

See `verification_B6.md`. METR figures confirmed. Main fixes: misquote in the credit-assignment survey corrected; CS336 assignment 5 is now the Spring 2026 handout (GRPO plus rejection fine-tuning; SFT and DPO moved to an optional supplement); three `memory` and two `snippet` claims re-read and retagged `fetched`; two edges removed (`rl.exploration-bandits -> inf.long-cot-thinking-budgets`, `opt.adamw-finetuning -> rl.ppo-clipped-surrogate`), so the graph now has 158 edges; dead or blocked learn_from links replaced.
