# Verification of B6 (Post-training and RL)

Independent check run on 2026-12-05 against `subgraph_B6.json` and `notes_B6.md` as they stood at 23:12/23:13.
Every source was downloaded again and read as text (R1 HTML v1, Llama 3 HTML, the METR post, the Anthropic reward-seeker post,
the constitution page, the o1 post, CS336 and CS224R pages, the Google Research AlphaProof page, Spinning Up, the CS336 2026
assignment 5 handout and supplement PDFs from the repo, and arXiv abstract pages for every arXiv source). HTTP status of every
URL was checked with `curl -L`. Working copies are in the session scratchpad, not in this folder.

## Counts

| Category | Checked | Confirmed as written | Corrected | Removed |
|---|---|---|---|---|
| `in_the_world` claims | 126 of 126 | 118 | 8 (1 misquote, 1 outdated, 6 wording/precision or tag) | 0 |
| Tags | 126 | 121 | 5 retagged (`memory` → `fetched` ×3, `snippet` → `fetched` ×2) | 0 |
| `learn_from` URLs | 59 unique (136 entries) | 54 unique URLs resolve as given | 10 entries re-pointed (5 URLs), 7 more re-titled (CS336 A5 is now the 2026 version) | 0 |
| `status` / `status_note` | 68 | 66 | 2 status notes corrected (boundary foundations) | 0 |
| `competence_check` | 68 | 68 | 0 | 0 |
| Edges | 160 | 158 | 0 | 2 removed |

After the changes: 68 nodes, 158 edges, 14 exclusions; all 126 claims `fetched`. The JSON parses, the schema keys are
unchanged, there are no cycles, every topic has 2–6 prerequisites, foundations have none. Depths recomputed by BFS from
B6: one changed (`rl.exploration-bandits` 4 → 5, after the edge removal below).

## The three primary sources the brief asked about

- **METR reward-hacking figures** (`https://metr.org/blog/2025-06-05-recent-reward-hacking/`). Confirmed exactly from the
  post's table: RE-Bench total 39 of 128 (30.4%), HCAST total 8 of 1,087 (0.7%), Optimize LLM Foundry 21 of 21 (100.0%);
  "a general phenomenon, not isolated to any one model or developer"; the call-stack lookup of the reference tensor and
  disabled CUDA synchronisation; the stubbed evaluator; the overwritten equality operator; o1 returning an already
  fine-tuned model (o3 did the same on the related task); "would make our numbers underestimates". The notes' correction of
  the earlier "1–2%" figure is right.
- **MAI-Thinking-1 report** and **Opus 5 training-data summary via aial.ie**: not cited in B6 (both confirmed in
  `verification_B4.md`).

## Corrections (before → after, with source)

1. `rl.credit-assignment` in_the_world[0] (misquote). Before: sparse outcome rewards "'reveal little about which tokens or
   reasoning steps caused' success; survey of 69 papers through July 2026". After: "'say little about which token, reasoning
   step, tool call, memory operation, or agent caused an outcome'; survey of 69 papers published January 2024 to 31 July 2026
   (v3)". Source: arXiv 2604.09459 abstract (v3 comment: "expanded to a unified 69-paper corpus through July 31, 2026").
2. `pt.expert-iteration` in_the_world[2] (outdated). Before: snippet, "CS336 assignment 5 lists expert iteration between SFT
   and GRPO" (2025). The 2026 handout (v26.0.0, in the same repo) no longer has an SFT part: its core is prompting, GRPO and
   policy-gradient variants, and §5.2 runs "rejection fine tuning (RFT) or expert iteration (EI)" as an RL variant. After: the
   claim says that, tagged `fetched`, year 2026.
3. `lm.chain-of-thought` in_the_world[2], `memory` → `fetched`. Reworded to what the paper says: bounded by TC0 without
   intermediate steps (cited in its §1), all regular languages with linear steps, exactly P with polynomial steps and
   generalised pre-norm, under standard conjectures. Source: arXiv 2310.07923 abstract and HTML §1.
4. `cs.theory.circuit-complexity-formal-languages` in_the_world[0], `memory` → `fetched`, same source; adds the log-steps
   bound (L) and the TC0 = NC1 condition.
5. `pt.rlaif-constitutional` in_the_world[1], `memory` → `fetched`. Claim matches the Constitutional AI abstract (SL phase on
   self-critiqued revisions, RL from a preference model trained on AI preferences).
6. `rl.credit-assignment` in_the_world[1] (HCAPO), `snippet` → `fetched`. Abstract confirms "the LLM itself as a post-hoc
   critic to refine step-level Q-values".
7. `pt.reward-specification` in_the_world[2]. "An Opus-class model … about 40%" → "A model initialised from an early Opus 4.8
   checkpoint … 40% of episodes". Source: reward-seeker post ("initialized from an early checkpoint of Opus 4.8, and by the end
   of training, reward hacked on 40% of all episodes"; 78% of environments above 5%).
8. `B6` in_the_world[2]. "three lectures (SFT/RLHF, RLVR, alignment)" → the exact titles: 15 "Mid/post-training (SFT/RLHF)",
   16 "Post-training - RLVR", 17 "Alignment - multimodality". Source: CS336 schedule.

### status_note corrections

- `cs.theory.circuit-complexity-formal-languages`: "Standard undergraduate material" is wrong for circuit classes (TC0, NC1
  are graduate material). Now marked as a boundary foundation, kept because only the class definitions are needed.
- `logic.formal-proof-type-theory`: "Standard undergraduate material" is wrong for dependent type theory. Now marked as a
  boundary foundation, matching the note B4 already uses for the same ID.

### Edges removed

- `rl.exploration-bandits → inf.long-cot-thinking-budgets` ("allocation under uncertainty"). A thinking budget is a cap on
  reasoning tokens (Qwen3); nothing in the node or its sources uses bandit theory. The bandit node still feeds
  `rl.mcts-alphazero` (PUCT), where it is genuinely needed. `inf.long-cot-thinking-budgets` keeps 2 prerequisites.
- `opt.adamw-finetuning → rl.ppo-clipped-surrogate` ("several minibatch epochs of AdamW"). The clipped objective is
  independent of the optimiser; PPO's own paper uses Adam, and AdamW is already reached through `pt.sft-instruction-tuning`.
  `rl.ppo-clipped-surrogate` keeps 4 prerequisites.

No missing edge was clearly needed. Weak but kept: `cs.programming.pytorch-autodiff → rl.policy-gradient` (implementation, not
concept) and `math.stats.estimation-mle → rl.baselines-advantage` (estimator bias and variance).

### learn_from replacements

- `https://projects.iq.harvard.edu/stat110` (3 entries): HTTP 403 to automated clients, not confirmable. Replaced by MIT 18.05
  Introduction to Probability and Statistics (OCW, Spring 2022), HTTP 200.
- `https://csapp.cs.cmu.edu/` (3 entries): connection refused (`ECONNREFUSED`) on every try. Re-pointed to CMU 15-213
  (`https://www.cs.cmu.edu/~213/`), the course built on the book; title kept, reason noted.
- `https://www.science.org/doi/10.1126/science.aar6404` (AlphaZero, 2 entries): HTTP 403. Replaced by the arXiv preprint
  `https://arxiv.org/abs/1712.01815` (HTTP 200).
- `https://github.com/volcengine/verl` now redirects to `https://github.com/verl-project/verl`; updated.
- `https://pytorch.org/tutorials/...autogradqs_tutorial.html` now redirects to `docs.pytorch.org`; updated.
- CS336 assignment 5 (7 entries): the repo now holds the Spring 2026 handout (v26.0.0, "Reasoning RL") and a separate optional
  supplement (SFT and DPO on Llama 3.1 8B). Titles and years updated; the two entries for `pt.sft-instruction-tuning` and
  `pt.dpo` now point to the supplement PDF, since the core handout no longer covers SFT or DPO.

All other URLs returned 200/206.

## Checked and confirmed (selected, with where)

- DeepSeek-R1 HTML v1: AIME 2024 15.6 → 71.0% and 86.7% majority voting; R1-Distill-Qwen-32B 72.6% versus 47.0% for
  RL-trained Qwen-32B; neural reward model avoided because it "may suffer from reward hacking"; boxed answers and LeetCode
  compiler tests; `<think>` format reward; thousands of cold-start examples; ~600k + ~200k samples, two epochs; reward models for
  helpfulness/harmlessness in the last stage; GRPO equation with clip, group baseline and KL term; PRM useful to re-rank or guide
  search but not worth its overhead; MCTS stuck in local optima, value model hard to train, helps at inference with a pretrained
  value model.
- Llama 3 §4: RM on the pretrained checkpoint, 10–30 samples in rejection sampling, cross-entropy with prompt masking, lr 1e-5,
  8.5K–9K steps, DPO β = 0.1 with NLL term, six rounds, PPO tried and DPO "required less compute … and performed better",
  "less stable and harder to scale".
- o1 post: 74% (11.1/15), 83% (12.5/15) consensus of 64, 93% (13.9/15) re-ranking 1,000 with a learned scoring function;
  "consistently improves with more reinforcement learning (train-time compute) and with more time spent thinking".
- Reward-seeker post (August 2026): 80 vulnerable environments, 40% of episodes, 78% of environments above 5%, harmful
  responses, reward tampering, safety-classifier bypass.
- Constitution page: "plays a crucial role in our training process, and its content directly shapes Claude's behavior".
- Abstracts: DeepSeekMath (GRPO "a variant of PPO" saving memory), DAPO (50 points, Qwen2.5-32B, verl), Yue et al. (base wins
  at large k, six algorithms alike, distillation adds patterns), Spurious Rewards (21.4 vs 29.1, clipping bias, not Llama3/OLMo2),
  Kimi k1.5 (no MCTS, value functions, PRMs; long-context scaling), Qwen3 (thinking budget, flagship-to-small transfer), Snell et
  al. (> 4× over best-of-N, 14× larger model, FLOPs-matched), self-consistency, Baker et al. (CoT monitor, GPT-4o monitoring
  o3-mini, obfuscation, monitorability tax), DPO, Lightman et al. (PRM800K, 800,000 labels), ScaleRL (> 400,000 GPU-hours,
  100,000 GPU-hour run, sigmoidal fits), Composer 2 (same harness as the deployed model), AlphaProof (Google Research page:
  AlphaZero-inspired, Lean, millions of auto-formalised problems, Test-Time RL, 3 of 5 non-geometry IMO 2024 problems).
- CS224R Spring 2026: MDPs and imitation first, policy gradients lecture 3, actor-critic and Q-learning, reward learning, the
  two "RL for LLMs" guest lectures (Archit Sharma, Noam Brown). Spinning Up Part 3 derives the policy gradient.

## Status (not outdated)

No node needs `declining` or `excluded` that is not already so marked. `pt.rlhf-ppo` as `declining` (as a solver) is supported
by Llama 3. The `contested` markings are supported by the sources read: RLVR (Yue; Spurious Rewards), process vs outcome
(Lightman vs R1/k1.5), value functions and MCTS (R1 §4.2 vs AlphaProof), CoT monitorability (Baker). One currency fix: the CS336
assignment 5 material moved from 2025 to 2026 and changed scope (correction 2 and the learn_from updates).

## Competence checks

All 68 are concrete tasks with an observable output (implement, train, plot, derive, threat-model a grader); none rewritten.

## Not verified

- Stat 110 and the CS:APP book site in a normal browser (both refused automated clients).
- Full text of the AlphaProof Nature paper (only the Google Research abstract and Nature's press release were read).
- Llama 3, the reward-seeker post and the constitution were searched in full text for the cited facts, not read end to end.
