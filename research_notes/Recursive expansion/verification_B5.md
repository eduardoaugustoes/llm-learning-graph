# Verification of B5: Scaling science

Verifier: independent agent, 2026-12-05. Files changed in place: `subgraph_B5.json`, `notes_B5.md` (corrected figures plus a pointer to this file). Node IDs untouched. Pre-verification copies: `<scratchpad>/verify-1/backup/`.

## Method

- **Sources.** Every `in_the_world` entry was re-opened (100%, not a sample): arXiv abstract and HTML/PDF where a number lived in the body, lab and course pages directly, LessWrong through its greaterwrong.com mirror (LessWrong returns 403 to automated fetches). Each number, date, model name and strong qualitative claim was checked against page text. Verdicts and the quoted evidence are in `<scratchpad>/verify-1/verdicts_*.json`. Every surviving entry is now tagged `fetched`, because the verifier read it.
- **learn_from.** Every unique URL was requested with `curl -s -o /dev/null -L --max-time 30 -w "%{http_code} %{url_effective}"` (browser user-agent), and each page's `<title>` was compared with the title claimed in the JSON. Non-200 answers were followed up by WebFetch and web search.
- **Outdated, actionable, edges.** Read every node's status and note, every competence check and every edge reason against the brief.

## Counts

| Category | Checked | Confirmed | Corrected | Removed / replaced |
|---|---|---|---|---|
| `in_the_world` sources | 64 of 64 | 55 | 6 | 3 unsupported, each replaced with a source the verifier read |
| tag changes | 24 `snippet` and 3 `memory` -> `fetched` | | | |
| `learn_from` (81 entries, 39 unique URLs) | 39 | 38 | 1 URL replaced (Stat 110 old host) | 0 |
| status / outdated | 47 nodes | 47 | 0 | 0 |
| competence checks | 47 | 47 | 0 | 0 |
| edges | 101 | 101 | 0 | 0 |
| nodes | 47 | 47 | | 0 dropped |

After verification: 47 nodes, 101 edges, 11 exclusions, JSON valid (same checks as B1); no depth changed.

## What was wrong, in short

- **A version drift with a big number.** DeepSeek-R1's AIME 2024 pass@1 for R1-Zero was quoted as 15.6% -> 71.0%. The arXiv URL now serves v2 (January 2026), which reports 77.9%; 71.0% is the v1 figure. Two entries were fixed to give both numbers.
- **Wrong count.** Step Law trains over 3,700 models, not 120. 120 is the LR×BS grid of one 1B/100B-token setting (Fig. 1). Also fixed in `notes_B5.md`.
- **Overstated law.** Step Law: only the learning rate is a power law in N and D; the optimal batch size depends mainly on D. The gradient-descent foundation entry said both were power laws in N and D.
- **Wrong section and wording in Llama 3.** The data-mix laws are in §3.1.2, and the annealing remark is in §3.1.3: annealing is "more efficient than" scaling-law runs per small dataset. The original said "§3.2.1" and "too costly".
- **Misattributed mechanism.** The Chinchilla-fit issue raised by Besiroglu et al. is premature optimiser stopping (poor loss scale) plus over-rounded estimates, not "optimiser precision".
- **Three entries cited a page that does not say the claim.**
  - The (Mis)Fitting survey never splits C≈6ND into forward and backward passes; it was cited for that twice. Both entries now cite Kaplan et al. 2020 §2.1, read by the verifier.
  - CS336 was cited for "every run is trained by reverse-mode differentiation in PyTorch". The page says nothing of the kind, so the entry now cites the PyTorch autograd notes, read by the verifier.
- **The numbers in the notes were confirmed, not corrected:** 51 surveyed papers, 45 quantifying a law, 19 of 42 with code, 13 of 51 above 2B parameters, Lourie's 39%, Llama 3's 3.8e25 FLOPs, 402B on 16.55T tokens, IsoFLOPs from 6e18, and ScaleRL's 400,000 and 100,000 GPU-hours.

## learn_from

- 38 URLs answered 200 with matching titles.
- `https://projects.iq.harvard.edu/stat110` (5 entries) -> `https://stat110.hsites.harvard.edu/`. That is the current Stat 110 site per web search, and the same URL B1 and B10 use. Both hosts answer 403 to scripts, so neither was opened. **Not opened by the verifier.**

## Outdated check

Nothing is presented as current that the field has moved past. Kaplan's exponents and the "20 tokens per parameter" rule are already excluded as facts. `scaling.validity-and-replication`, `scaling.law-fitting-procedure` and `scaling.loss-to-capability` are `contested` with sourced disputes. `opt.adamw` already flags Muon as the 2025 challenger.

Caveat for the merge: `rl.policy-gradient` is `stable-foundation` here and `current` in B10. That is a cross-branch inconsistency, not an error in either branch.

## Edges

All 101 were read; none was clearly spurious. Weakest kept:
- `math.numerics.floating-point -> math.stats.nonlinear-regression-robust-loss`. It is justified by the log-sum-exp form of the Chinchilla fit, now confirmed in Hoffmann eq. 3.
- `cs.algorithms-complexity -> data.tokenisation`.

No missing edge was clear enough to add.

## Competence checks

All 47 are concrete tasks with a checkable output (derive, fit, plot, count, implement). None was rewritten.

## Could not verify / left open

- ScaleRL as "ICLR 2026 oral" (from the branch note) was not re-checked.
- Kimi K2's active parameters are 32.6B in its table, against "about 32B" in claims. Left as approximate.
- Llama 3 picks the data mix by a "similar" method to model sizing, not "the same". This is within the confirmed entry's tolerance.
- The survey abstract says all 45 law-quantifying papers use power laws, which is stronger than the claim's "most". Left; it is not wrong.
- Stat 110 was not opened (bot-blocked).

## Full correction log (before -> after, with the evidence read)

### Source corrections

- **scaling.data-mixture-and-constrained-laws** [0] — The Llama 3 Herd of Models (Meta), section 3.2.1 Scaling Laws (https://arxiv.org/html/2407.21783)
  - before: 'Scaling laws for data mix': Meta runs scaling-law experiments to choose the pretraining data mix, and notes that this is too costly to repeat for every small dataset. [title: The Llama 3 Herd of Models (Meta), section 3.2.1 Scaling Laws, year 2024]
  - after: 'Scaling laws for data mix' (Sec 3.1.2): Meta runs scaling-law experiments to choose the pretraining data mix, and (Sec 3.1.3) evaluates small new datasets by annealing instead, which it says is more efficient than running scaling-law experiments for every small dataset. [title: The Llama 3 Herd of Models (Meta), sections 3.1.2-3.1.3 (Determining the Data Mix; Annealing Data), year 2024]
  - evidence: The data-mix scaling-law passage is in Sec 3.1.2 'Determining the Data Mix' ('Scaling laws for data mix. To determine the best data mix, we perform scaling law experiments in which we train several small models on a data mix and use that to predict the performance of a large model on that mix'), not 3.2.1. Sec 3.1.3 says 'Using annealing to evaluate new data sources is more efficient than performing scaling law experiments for every small dataset' -- 'more efficient than', not 'too costly'.
- **scaling.hyperparameter-laws** [1] — Predictable Scale: Part I, Step Law - Optimal Hyperparameter Scaling Law in LLM Pre-training (Li et al.) (https://arxiv.org/abs/2503.04715)
  - before: 120 LLMs trained from scratch: optimal learning rate follows a power law in N and D, optimal batch size depends mainly on D; the law transfers to a 6.5B MoE model. [title: Predictable Scale: Part I, Step Law - Optimal Hyperparameter Scaling Law in LLM Pre-training (Li et al.), year 2025]
  - after: Over 3,700 LLMs trained from scratch (about 1M H800 GPU-hours): optimal learning rate follows a power law in N and D, optimal batch size depends mainly on D; the law transfers to a 6.5B MoE model. [title: Predictable Scale: Part I, Step Law -- Optimal Hyperparameter Scaling Law in Large Language Model Pretraining (Li et al.), year 2025]
  - evidence: Abstract: 'training over 3,700 LLMs from scratch across 100 trillion tokens, consuming nearly one million NVIDIA H800 GPU hours'. The 120 figure is only the LR x BS grid for one 1B-model/100B-token setting (Fig 1: 'We trained 120 LLMs from scratch with different LR and BS combinations'). LR power law in N and D, BS mainly D, and 6.5B MoE test are confirmed. arXiv title reads '...in Large Language Model Pretraining'.
- **eval.benchmark-score-statistics** [1] — DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (https://arxiv.org/abs/2501.12948)
  - before: DeepSeek-R1 reports AIME 2024 pass@1 rising from 15.6% to 71.0% during RL, a curve of exactly this kind. (via the branch research note, where the page was fetched)
  - after: DeepSeek-R1 reports R1-Zero's AIME 2024 pass@1 rising from 15.6% to 77.9% during RL (71.0% in the January 2025 v1), a curve of exactly this kind.
  - evidence: The URL now serves v2 (4 Jan 2026), which says AIME 2024 average pass@1 'jumping from an initial 15.6% to 77.9%'. The 15.6% -> 71.0% figure is from v1 (22 Jan 2025), Sec 2.2.4.
- **rl.rlvr-for-llms** [0] — DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (https://arxiv.org/abs/2501.12948)
  - before: GRPO with a group-of-samples baseline, no critic, rule-based rewards; R1-Zero's AIME 2024 pass@1 rose from 15.6% to 71.0%. (via the branch research note, where the page was fetched)
  - after: GRPO with a group-of-samples baseline, no critic, rule-based rewards; R1-Zero's AIME 2024 pass@1 rose from 15.6% to 77.9% (71.0% in the January 2025 v1).
  - evidence: GRPO 'foregoes the critic model ... estimates the baseline from group scores'; rule-based accuracy/format rewards: confirmed. But the live v2 says AIME 2024 pass@1 went 15.6% -> 77.9%; 71.0% is the v1 figure.
- **math.opt.gradient-descent-sgd** [0] — Predictable Scale: Part I, Step Law - Optimal Hyperparameter Scaling Law in LLM Pre-training (Li et al.) (https://arxiv.org/abs/2503.04715)
  - before: The optimal learning rate and batch size, the two knobs of minibatch gradient descent, follow power laws in N and D.
  - after: The optimal learning rate, one of the two knobs of minibatch gradient descent, follows a power law in N and D; the optimal batch size depends mainly on D.
  - evidence: Abstract: 'The optimal learning rate follows a power-law relationship with N and D, while the optimal batch size is primarily influenced by D and remains largely invariant to N.' Only LR is a power law in both N and D.
- **math.numerics.floating-point** [0] — Training Compute-Optimal Large Language Models (Hoffmann et al.) (https://arxiv.org/abs/2203.15556)
  - before: The parametric fit minimises a Huber loss between a log-sum-exp of the three terms and the log of the observed loss; optimiser precision in this fit was part of the later replication discussion.
  - after: The parametric fit minimises a Huber loss between a log-sum-exp of the three terms and the log of the observed loss (L-BFGS); the later replication (Besiroglu et al., 2024) argued the optimiser stopped before convergence because of a poor loss scale and that the reported estimates were over-rounded.
  - evidence: Hoffmann eq. 3: min over (a,b,e,alpha,beta) of sum Huber_delta(LSE(a - alpha log N_i, b - beta log D_i, e) - log L_i), with L-BFGS: confirmed. The second clause is not on the Hoffmann page. Besiroglu et al. (2404.10102) attribute the problems to 'the optimizer used by Hoffmann et al. stopped before convergence due to a poor choice of loss scale' and to rounding of the parameter estimates reported in the paper body. That is premature stopping plus rounding, not 'optimiser precision' as such.

### Sources removed or replaced

- **ml.neural-nets-backprop** [0] unsupported: The standard compute estimate C≈6ND used across the surveyed papers assumes one forward and one backward pass per token. (https://arxiv.org/html/2502.18969v1)
  - after: removed
  - evidence: The survey only uses 'C=6ND' as 'the commonly used training FLOPs approximation' and never explains it in terms of forward/backward passes.
- **math.linalg.matrix-multiplication** [0] unsupported: The C≈6ND convention counts roughly 2 FLOPs per parameter per token forward and 4 backward, the cost of matrix products. (https://arxiv.org/html/2502.18969v1)
  - after: removed
  - evidence: The survey does not break C=6ND into forward/backward FLOPs. Kaplan et al. Sec 2.1/Table 1: C_forward = 2N + 2 n_layer n_ctx d_attn; 'Accounting for the backwards pass (approximately twice the compute as the forwards pass), we then define ... C ~ 6N floating point operators per training token'.
- **math.calculus.chain-rule** [0] unsupported: Every run in a scaling sweep is trained by reverse-mode differentiation in PyTorch. (https://cs336.stanford.edu)
  - after: removed
  - evidence: The CS336 page says nothing about reverse-mode differentiation or how scaling-sweep runs are trained. Assignment 3 runs come from a 'training API' whose internals are not described. Only PyTorch familiarity and a PyTorch lecture are mentioned.
- **ml.neural-nets-backprop** [0] replaced: The standard compute estimate C≈6ND used across the surveyed papers assumes one forward and one backward pass per token. (https://arxiv.org/html/2502.18969v1)
  - after: {"claim": "The C≈6N FLOPs-per-token convention still used to budget scaling sweeps comes from counting about 2N FLOPs for the forward pass and about twice that for the backward pass.", "title": "Scaling Laws for Neural Language Models (Kaplan et al.), Sec 2.1", "year": 2020, "url": "https://arxiv.org/abs/2001.08361", "tag": "fetched"}
  - evidence: Original cited the (Mis)Fitting survey, which uses C=6ND but never splits it into forward and backward passes (verifier read the survey). Kaplan et al. Sec 2.1 states the split.
- **math.linalg.matrix-multiplication** [0] replaced: The C≈6ND convention counts roughly 2 FLOPs per parameter per token forward and 4 backward, the cost of matrix products. (https://arxiv.org/html/2502.18969v1)
  - after: {"claim": "Forward cost is counted as 2N + 2·n_layer·n_ctx·d_attn FLOPs per token, 2 FLOPs (multiply and add) per weight of each matrix product; the backward pass is taken as about twice that, giving C≈6N per token.", "title": "Scaling Laws for Neural Language Models (Kaplan et al.), Sec 2.1, Table 1", "year": 2020, "url": "https://arxiv.org/abs/2001.08361", "tag": "fetched"}
  - evidence: Same misattribution as above; Kaplan et al. Sec 2.1/Table 1 gives C_forward = 2N + 2 n_layer n_ctx d_attn, i.e. 2 FLOPs per weight per token from matrix products.
- **math.calculus.chain-rule** [0] replaced: Every run in a scaling sweep is trained by reverse-mode differentiation in PyTorch. (https://cs336.stanford.edu)
  - after: {"claim": "PyTorch, the framework used for open scaling sweeps, describes autograd as 'a reverse automatic differentiation system' that records a DAG of operations and computes gradients 'by tracing this graph from roots to leaves ... using the chain rule'.", "title": "Autograd mechanics (PyTorch documentation, v2.15)", "year": 2026, "url": "https://docs.pytorch.org/docs/stable/notes/autograd.html", "tag": "fetched"}
  - evidence: Original cited the CS336 page, which says nothing about reverse-mode differentiation. Replaced with the PyTorch autograd notes (read by the verifier, v2.15).

### Title/year-only fixes on confirmed claims

None recorded in the log.

### Structural

- url: https://projects.iq.harvard.edu/stat110 -> https://stat110.hsites.harvard.edu/  — Old Stat 110 host; the course and free book moved to stat110.hsites.harvard.edu (both hosts answer 403 to bots; existence confirmed by web search, the same URL B1 and B10 use) (5 occurrences)
