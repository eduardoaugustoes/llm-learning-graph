# B1 "Learning theory and the LM objective": expansion to foundations

Run on 2026-12-05 (model claude-fable-5-2). Task as given: "Expand branch B1 recursively down to its
foundations", following `BRIEF.md`, starting from `theory_curricula.md`. Output: `subgraph_B1.json`
(48 nodes, 109 edges after the 2026-12-05 verification (originally 110), 15 foundations, 13 exclusions; depths 1/6/19/18/4 at levels 1–5).

## How the branch decomposes

B1 has six direct prerequisites. Five were the level-2 candidates in `graph.json`; one is new.

| Level-2 node | Kind of claim | Status |
|---|---|---|
| Prediction as compression (cross-entropy is code length) | theorem + measurement | stable |
| Statistical limits of next-token prediction: calibration and the hallucination floor (**new**) | theorem | current |
| Generalisation in over-parameterised models | phenomena + rival explanations | contested |
| Theory of in-context learning | four rival accounts | contested |
| Expressivity and chain of thought | theorems on idealised models | current |
| Emergence: abrupt abilities or metric artefact | dispute | contested |

Below them sit 14 research-level nodes: the autoregressive MLE objective; source coding and
arithmetic coding; Kolmogorov complexity/MDL; proper scoring rules; uniform-convergence bounds; PAC-Bayes and
compression bounds; double descent and benign overfitting; implicit bias and lazy-vs-feature-learning regimes;
grokking; the two mathematical ICL accounts (regression/gradient descent, Bayesian); induction heads and task
vectors; the transformer block; circuit complexity and formal languages. Then 12 classical-ML and
applied-maths nodes (softmax classification, entropy/KL, MLE, Bayesian inference, concentration inequalities,
supervised learning, backprop, gradient descent, convex basics, regression, hypothesis testing, PyTorch), and
15 foundations (linear algebra ×4, calculus ×3, probability ×3, floating point, graphs, Boolean logic,
algorithms/complexity, Python).

The most-shared nodes are the next-token objective (feeds 6), entropy/cross-entropy/KL (5), and among
foundations probability distributions (8) and expectation (6). The branch needs two foundation areas no LLM
syllabus lists: theory of computation (for expressivity) and concentration inequalities (for every bound).

## Decisions, in order, and why

1. **Objective placed at depth 3, not 2.** The report calls the objective "the conceptual root" of B1. It feeds
   five of the six level-2 nodes, so a direct edge to B1 would be a seventh prerequisite (the brief caps at 6)
   and transitively redundant. It is reached through every level-2 node except generalisation.
2. **Added a level-2 node for hallucination/calibration theorems.** B1's definition includes "what can be
   proved about it". Kalai & Vempala (STOC 2024) and Kalai et al. (OpenAI, 2025) prove results about any
   log-loss minimiser, independent of architecture. The earlier note did not cover them.
3. **Filled the gap the earlier note flagged** (optimisation-side theory): one node, "implicit bias; lazy (NTK)
   versus feature learning", as a prerequisite of generalisation and grokking. Its current use is μP
   hyperparameter transfer (Yang et al. 2022; u-μP 2025). Mode connectivity was left out (no source read).
4. **Filled the second flagged gap** (non-vacuous LLM bounds): PAC-Bayes/compression node, sourced from
   Lotfi et al. 2023 and 2024.
5. **Scaling laws kept out** (B5), per the report's warning against mixing fitted laws with theorems. They
   appear only as evidence.
6. **Foundation rule applied by the letter.** A node is `foundation` only if its prerequisites are school
   mathematics or basic programming. So canonical IDs such as `math.info.entropy-cross-entropy-kl`,
   `math.stats.estimation-mle`, `math.stats.regression`, `math.opt.gradient-descent-sgd`,
   `math.opt.convex-basics`, `math.stats.hypothesis-testing-ci` and all `ml.*` IDs are `topic` nodes with
   status `stable-foundation` and one more layer under them. Other branches may have marked the same IDs
   `foundation`; the merge must pick one rule.
7. **Two nodes owned by other branches kept as interfaces**: `ml.transformer.self-attention-block` (B2) and
   `interp.circuits.induction-heads-task-vectors` (B9). Both are new IDs; rename to the owners' IDs at merge.
8. **New IDs** (none of the canonical ones fitted): the `theory.*` family,
   `ml.lm.autoregressive-mle-objective`, `math.stats.proper-scoring-rules-calibration`,
   `math.stats.bayesian-inference`, `math.prob.concentration-inequalities`,
   `math.discrete.logic-boolean-functions`.

## What was tested and what changed

- **Open item in the earlier note, now confirmed.** "Polynomial-step CoT gives exactly P" was unverified
  there. The abstract of Merrill & Sabharwal (arXiv 2310.07923v5) states it: polynomial steps with generalised
  pre-norm "recognize exactly the class of polynomial-time solvable problems".
- **Log-step discrepancy not resolved.** The 2024 abstract says log steps "push the limits of standard
  transformers only slightly"; neither abstract read states the class (L versus L-uniform TC0). Needs the paper
  bodies.
- **My assumption that expressivity work stops at 2024 was wrong.** 2025 added lower bounds on CoT length
  (arXiv 2502.02393), log-depth transformers (2503.03961) and pause tokens (2505.21024, title only). The node
  is `current`, not `stable-foundation`.
- **Grokking reaches real pretraining.** I expected only toy-model evidence; arXiv 2506.21551 (rev. Feb 2026)
  reports it in one-epoch MoE LLM pretraining. Single source, not replicated.
- **ICL accounts: rivals or complements?** `graph.json` says "four rival ICL accounts". A July 2026 monograph
  (arXiv 2607.01311) treats them as connected; that reading comes from a search summary, not from the text.
  The gradient-descent-versus-Newton dispute (Fu et al.) is real and sourced.
- **Two arXiv IDs I recalled were wrong** and were corrected against the arXiv API: function vectors is
  2310.15213 (2310.15916 is Hendel et al., task vectors); Raventós et al. is 2306.15063.

## Evidence and tags

- `fetched` (92 claims): I read the page this session. For arXiv this means the **abstract** via
  `export.arxiv.org/api/query?id_list=…` (three calls; raw XML in
  `<scratchpad>/B1/arxiv.xml`, `arxiv2.xml`, `arxiv3.xml`), not the paper
  body. CS336 Spring 2026 and MIT 6.7960 Fall 2026 were read with a page fetch.
- `snippet` (14 claims): a search summary this session (TabPFN in Nature; Zhou et al. survey; Kubo et al.), or
  a fact copied from this project's earlier notes without re-reading the source (DeepSeek-V3 MTP weights, FP8,
  vocabulary size; Kimi K2 QK-Clip threshold; GPT-4 objective; CS224N assignments).
- `memory`: none in `in_the_world`. `learn_from` URLs for textbooks and courses (MacKay, Sipser, Boyd,
  Vershynin, OCW, etc.) are from memory and were **not** opened; only arXiv-hosted ones were verified to exist.
- The graph was built and checked by
  `<scratchpad>/B1/build.py`: unique IDs, no cycles, every non-foundation
  has 2–6 prerequisites, every foundation has none, every node is reachable from B1, depth is shortest distance.

## What is contested

- **Generalisation**: Zhang et al. 2017 (classical theory fails) versus Wilson 2025 (PAC-Bayes plus soft
  inductive bias suffices); optimiser-side versus hypothesis-space explanations.
- **PAC-Bayes for LLMs**: whether a bound on a compressed surrogate explains the deployed model.
- **ICL**: gradient descent versus Newton-like versus Bayesian; transfer from toy settings to LLMs.
- **Bayesian ICL**: trained models leave the Bayes predictor above a task-diversity threshold (Raventós).
- **Expressivity**: representable is not learnable; transformers need scratchpads even inside TC0.
- **Emergence**: phase transition versus metric artefact.
- **Hallucination theorems**: how much of deployed-model hallucination they explain.

## Gaps and open calls

- No paper body was read; quantitative claims are as stated in abstracts.
- Mode connectivity, loss-landscape geometry and statistical-mechanics learning curves are excluded for lack
  of sources, not because they are unimportant.
- The Gan et al. 2026 survey's per-stage inventory is still unread (abstract only), so B1 may miss theory it
  lists under data mixtures or alignment dynamics.
- Tokenisation is omitted here and must be linked to the objective node at merge.
- For the graph owner to decide: (a) the foundation rule in decision 6; (b) whether the hallucination node
  stays in B1 or moves to B10/B11; (c) whether the induction-heads node lives in B1 or only in B9.
- Nothing was committed to git.

## Independent verification (2026-12-05)

An independent verifier re-read every `in_the_world` source, link-checked every `learn_from` URL, and reviewed statuses, competence checks and edges. Every source now carries tag `fetched` because the verifier read it. Corrections, removals and what remains unverified are listed in `verification_B1.md`; where this note and that file disagree, that file is the later record.
