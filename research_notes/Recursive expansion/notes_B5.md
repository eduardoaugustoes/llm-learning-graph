# B5 Scaling science: recursive expansion notes

Date: 2026-12-05. Output: `subgraph_B5.json` (47 nodes, 101 edges, 13 foundations, maximum depth 6).
Generated and validated by a script (no cycles, every node reachable from B5, every non-foundation node has 2–6 prerequisites, foundations have none).

## How the branch decomposes

B5 has six direct prerequisites (level 2). They follow the four candidates in `graph.json`, with two changes.

| Level-2 node | From candidate | Change |
|---|---|---|
| `scaling.compute-optimal-allocation` | Kaplan/Chinchilla | Kept as the decision (how to split a budget), not as two papers. Inference-aware allocation merged in. |
| `scaling.validity-and-replication` | Replication disputes | Widened: includes the reporting checklist and the loss-to-capability limit. Status contested. |
| `scaling.hyperparameter-laws` | Laws for hyperparameters, mixtures, sparsity | Split in three: each has a different prerequisite outside B5 (optimiser, MoE, data mix). |
| `scaling.sparsity-moe-laws` | same | |
| `scaling.data-mixture-and-constrained-laws` | same | Repeated-data (epochs) laws merged in. |
| `scaling.rl-compute-scaling` | RL compute scaling | Kept. Different functional form (sigmoid), different budget unit (GPU-hours). |

Level 3 holds what the six share, which is the actual method:

- `scaling.parametric-loss-laws`: the forms L(N, D) (Kaplan with interaction, Hoffmann additive with irreducible E).
- `scaling.law-fitting-procedure`: robust non-linear fit, many initialisations, bootstrap, validation by extrapolation.
- `scaling.compute-accounting`: parameters, FLOPs, C≈6ND, GPU-hours.
- `scaling.isoflop-sweep-design`: the grid of small runs.
- `scaling.loss-to-capability`: the contested link from loss to benchmark score.

Below that, the paths leave B5 through eleven interface nodes owned by other branches
(B1: `ml.next-token-cross-entropy-objective`; B2: `arch.transformer-block`, `arch.mixture-of-experts`, `data.tokenisation`;
B3: `opt.adamw`, `opt.lr-schedules-warmup`; B4: `data.pretraining-mixtures`; B6: `rl.rlvr-for-llms`, `rl.policy-gradient`, `rl.mdp-bellman`;
B10: `eval.benchmark-score-statistics`). They are kept shallow (2–4 prerequisites, straight to foundations) so the owning branch can replace them at merge.

Two statistics nodes are specific to this branch and are not in the shared ID list:
`math.stats.nonlinear-regression-robust-loss` and `math.stats.bootstrap-resampling`.
Two foundations were added in the shared style: `math.calculus.exponentials-logarithms` and `math.opt.constrained-optimisation-lagrange`.

The 13 foundations are calculus (5), linear algebra (2), probability (3), floating point, operation counting and Python.
The heaviest foundation use is statistics, not deep learning: this branch is mostly curve fitting done carefully.

## Key sources

Tags as in the JSON: fetched = page read in this run; snippet = search result only, or taken from the branch research note.

| Source | Used for | Tag |
|---|---|---|
| [(Mis)Fitting: A Survey of Scaling Laws, 2025](https://arxiv.org/html/2502.18969v1) | Functional forms, fitting practice, accounting, checklist; 51 papers, 19 of 42 with code | fetched (first 100,000 of 156,582 characters) |
| [Porian et al., 2024](https://arxiv.org/abs/2406.19146) | Kaplan–Chinchilla gap = last-layer cost, warmup, tuning; hyperparameter laws | fetched (abstract page) |
| [Besiroglu et al., Epoch, 2024](https://arxiv.org/abs/2404.10102) | Chinchilla parametric fit not reproduced | fetched (abstract page) |
| [Schaeffer et al., 2025](https://arxiv.org/abs/2509.23963) | Chinchilla prescription robust to perturbation | fetched (abstract page) |
| [ScaleRL, Khatri, Madaan et al., 2025](https://arxiv.org/abs/2510.13786) | Sigmoidal RL compute curves, 400,000 GPU-hours | fetched (abstract page) |
| [Llama 3, 2024](https://arxiv.org/html/2407.21783) | Operational use: IsoFLOP from 6e18, budget 3.8e25, two-stage loss-to-benchmark, data-mix laws | fetched (local copy in `sources/`, lines 72–75, 282, 346–366, 399) |
| [Abnar et al., 2025](https://arxiv.org/abs/2501.12370) | MoE optimal sparsity | snippet |
| [Shukor et al., 2025](https://arxiv.org/abs/2507.09404), [Ye et al., 2024](https://arxiv.org/abs/2403.16952) | Mixture laws | snippet |
| [Step Law, 2025](https://arxiv.org/abs/2503.04715) | Learning-rate and batch-size laws, over 3,700 models (120 is the LR×BS grid of one 1B setting) | snippet |
| [Lourie et al., 2025](https://arxiv.org/abs/2507.00885), [Krajewski et al., 2025](https://arxiv.org/abs/2512.08894) | Downstream scaling dispute | snippet |
| [Muennighoff et al., 2023](https://arxiv.org/abs/2305.16264), [Sardana et al., 2024](https://arxiv.org/abs/2401.00448) | Repeated data; inference-aware allocation | snippet |
| Kimi K2, Qwen3, DeepSeek-V3, DeepSeek-R1 | In-the-world uses | snippet (from the branch research notes, fetched there) |
| [CS336, Spring 2026](https://cs336.stanford.edu) | Two scaling-laws lectures and a scaling assignment | snippet |

## What was corrected against the earlier note

- The branch note listed arXiv 2509.23963 as "title and authors not verified". Now verified: Schaeffer, Levi, Kirsch, Guenais, Miranda, Obbad, Koyejo, "Evaluating the Robustness of Chinchilla Compute-Optimal Scaling" (2025). Its claim is that three readings of Chinchilla's ambiguous parameter counts do not change the prescription.
- The branch note listed "scaling laws for MoE", "data-constrained scaling", "inference-cost-aware scaling" and "loss to downstream capability" as not researched. Each now has at least one source, all at snippet level.
- The note's claim "none of the sources read establishes a law from loss to benchmark capability" needs a qualifier: Llama 3 does use a two-stage loss-to-benchmark method, and two 2025 papers disagree on whether such laws hold. It is a contested node, not an absent one.

## Contested

1. **The Chinchilla constants.** Epoch could not reproduce the parametric fit; Schaeffer et al. say the prescription survives. Both can be true: the fit is poor and the conclusion is robust. Carried in `scaling.validity-and-replication`.
2. **How to fit.** Log-linear regression is common and advised against; results move with initialisation, loss and checkpoint choice. Carried in `scaling.law-fitting-procedure`.
3. **Loss versus capability.** Linear fit in 39% of cases (Lourie et al.) against a direct power law at fixed tokens-per-parameter (Krajewski et al.). Carried in `scaling.loss-to-capability`.
4. **Peer branch or method.** This expansion supports the "method" reading: only 11 of 34 non-foundation nodes are B5's own; the rest are interfaces to B1–B4, B6 and B10 or shared statistics. The learner's call, already listed in `graph.json` open decisions.

## Gaps and unverified items

- Abstract pages only for Porian, Epoch, Schaeffer and ScaleRL; full texts not read. No revised exponents from Epoch were retrieved.
- Step Law coefficients appeared in a search fragment and are not quoted in the JSON.
- MoE sparsity, mixture and RL scaling results each rest on one or two lab papers; no independent replication was found.
- ScaleRL's venue (ICLR 2026 oral) comes from the branch note, not re-checked.
- Not found in use in any frontier report: precision- or quantisation-aware scaling laws. Excluded and listed.
- `learn_from` URLs for textbooks and courses (MIT OCW, ISL, Sutton and Barto, MacKay, Nocedal and Wright, Goldberg, PyTorch tutorials, Miller 2024) are given from memory and were not opened in this run. Three `in_the_world` claims are tagged `memory` (Chinchilla's own fitting details, twice; the MDP framing of ScaleRL).
- Interface node IDs outside the shared list (`arch.*`, `opt.*`, `data.*`, `eval.*`, `rl.rlvr-for-llms`) are this branch's guesses. `subgraph_B3.json` existed but was empty when checked, so no alignment was possible; the merge step must reconcile them.
- Strict reading of the foundation rule: `math.stats.regression`, `math.stats.estimation-mle`, `math.stats.hypothesis-testing-ci`, `math.opt.gradient-descent-sgd`, `math.info.entropy-cross-entropy-kl`, `rl.mdp-bellman` are marked `topic` with status `stable-foundation`, because they need calculus or probability first. Other branches may mark them `foundation`; the merge should pick one.

## Process record

- Question as asked: expand B5 recursively to foundations, following BRIEF.md, using `pretraining_architecture.md` and `post_training_rl.md`.
- B5 first had eight direct prerequisites; the brief caps a node at six, so the parametric form and the fitting procedure moved to level 3 (shared by several level-2 nodes) and loss-to-capability moved under validity.
- Calculus, linear algebra and probability basics were first drafted as chained topics; they were made foundations to stop sprawl, as the brief's own shared-ID list implies.
- No write-up artifact was published: the brief fixes the two output files, and this note sits beside the graph it documents. The build script is temporary, at `<scratchpad>/B5/build.py`.

## Independent verification (2026-12-05)

An independent verifier re-read every `in_the_world` source, link-checked every `learn_from` URL, and reviewed statuses, competence checks and edges. Every source now carries tag `fetched` because the verifier read it. Corrections, removals and what remains unverified are listed in `verification_B5.md`; where this note and that file disagree, that file is the later record.
