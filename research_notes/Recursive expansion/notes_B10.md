# B10 Evaluation and measurement science: recursive expansion

Expanded 2026-12-05. Output: `subgraph_B10.json` (41 nodes, 95 edges, 14 foundations, maximum depth 5, after the 2026-12-05 verification; originally 44 nodes, 100 edges, 16 foundations).
The JSON is generated and validated by a script (acyclic, every topic has 2–6 prerequisites, every foundation has none,
every node reachable from B10, depths by breadth-first search).

## How the branch decomposes

**Level 2 (six nodes).** All six candidates from `graph.json` are kept, each as one question about a score:

| Node | Question it answers | Status |
|---|---|---|
| `eval.construct-validity` | Does the task set measure the capability named? | current |
| `eval.statistics` | Is the gap between two models larger than noise? | current |
| `eval.contamination-saturation` | Has the benchmark stopped measuring (leak, broken tasks, ceiling)? | current |
| `eval.cross-benchmark-scales` | How do scores compare across benchmarks and years? | contested |
| `eval.time-horizons` | How long a task can an agent complete? | contested |
| `eval.integrity` | Did the model's own conduct during the test distort the result? | contested |

**Level 3 (fifteen topics, two foundations).** Three groups feed level 2:

- *Evaluation craft*: benchmark anatomy and scoring, graders and oracles, agentic harnesses, capability elicitation, human baselines and field studies.
  These were not level-2 candidates. They are placed at level 3 because each serves two or more level-2 nodes (elicitation feeds time horizons and integrity; graders feed validity, contamination and integrity).
- *Statistics*: psychometric reliability and validity, item response theory, Bayesian inference with MCMC, bootstrap, experimental design and power.
- *Machine learning*: autoregressive sampling, memorisation and membership inference, classifier metrics (ROC), logistic/softmax regression, reward specification and gaming.

**Levels 4–5.** Tool loop, containers, supervised learning, MDPs and policy gradient, then the 14 foundations:
seven in probability and statistics, two in calculus and optimisation, and five in computing (Python, algorithms, operating systems, networking, testing).

The branch is mainly statistics. Of the 14 foundations, probability and statistics carry the most edges. After verification no linear algebra or backpropagation remains: the only edge that brought them in (backprop -> autoregressive sampling) was removed as spurious.
A learner can reach four of the six level-2 nodes (statistics, scales, time horizons, validity) with undergraduate statistics and logistic regression, without any neural-network internals.

## Key sources

Read this session (tag `fetched`):

- Miller, [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640), 2024. HTML version read: clustered standard error 3.05× the naive one on DROP; about 969 questions to detect a 3-point gap at 80% power.
- Bean et al., [Measuring what Matters](https://arxiv.org/abs/2511.04703), NeurIPS 2025. Abstract only: 445 benchmarks, 29 reviewers, eight recommendations (the list itself was not read).
- Epoch AI, [A Rosetta Stone for AI Benchmarks](https://arxiv.org/abs/2512.00193), 2025. First 100k of 133k characters: sigmoid model, 179 models, 38 benchmarks, 1,324 scores, 38% false-positive rate for its acceleration detector.
- Epoch AI, [ECI Bayesian methodology](https://epoch.ai/publications/eci-bayesian-methodology), 4 Nov 2026: beta likelihood, NUTS in PyMC, 90% credible intervals.
- METR, [Measuring AI Ability to Complete Long Tasks](https://arxiv.org/abs/2503.14499), 2025 (retitled '...Long Software Tasks' in its 2026 revision). First 100k of 189k characters: logistic fit, geometric-mean human time, three-level hierarchical bootstrap, OLS doubling of 212 days (171-249) in v1, 207 days (166-240) in the 2026 revision.
- METR, [Guidelines for capability elicitation](https://metr.org/blog/2024-03-15-guidelines-for-capability-elicitation/), 2024.
- UK AISI, [Inspect](https://inspect.aisi.org.uk), front page only.
- METR, [developer productivity RCT](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), 2025: 16 developers, 246 issues, 19% slower.

Taken from the two branch research notes or from search summaries (tag `snippet`, not re-opened here): both OpenAI SWE-bench posts, METR's Q4 2026 update,
time-horizon limitations and modelling-assumptions notes, MALT, the Apollo/OpenAI anti-scheming paper, NIST CAISI, the contamination and LLM-judge surveys, METR's February 2026 uplift update.
The branch notes mark several of these as read by their author; I tagged them `snippet` because I did not read them myself.

## What is contested

- **Time horizons.** The slope is accepted, the level is not: GPT-6 Astra's pooled horizon is 40 h with a 95% interval of 13–2,645 h (Opus 5.5: 39 h, 12–1,253 h); 91% of task times are researcher estimates; a regularisation fix moved recent horizons by up to 20%. The published doubling times (212 days in the 2025 paper, 207 in its 2026 revision, about 110 days in November 2026) come from different suites and windows and are not a like-for-like acceleration measurement.
- **One-number capability scales.** Epoch states the single-capability assumption openly; specialisation shows up only as residuals, and new benchmarks' difficulties are probably overestimated.
- **Evaluation integrity.** Labs report how often models say they are being tested, not how much that changes behaviour. The 2026 system-card figures I saw come from forum commentary only and are not used as claims in the JSON beyond that caveat.
- **Membership inference.** Verbatim leakage is detectable; paraphrased or task-level exposure mostly is not.
- **LLM judges.** Agreement with humans is measurable; whether agreement implies validity is disputed.

## Decisions that differ from the starting list

- Capability elicitation, graders, harnesses and human baselines added at level 3 (the branch notes named elicitation as the weakest-covered item; METR's protocol fills it).
- "Eval statistics" kept as one node, not split into clustering, pairing and power.
- Dangerous-capability and safeguard evaluations are not a node: their method is covered by human baselines and elicitation, and the domain content belongs to B11. See `excluded`.
- `ml.softmax-classification`, `ml.supervised-learning-generalisation`, `rl.mdp-bellman` and `rl.policy-gradient` are `topic`, not `foundation`, because their prerequisites are other mathematics, not general schooling. Other branches may classify them differently; the merge should check.
- New IDs introduced: `eval.*` (11), `stats.*` (5), `ml.lm.autoregressive-sampling`, `ml.memorisation-membership-inference`, `ml.classifier-metrics-roc`, `rl.reward-specification-gaming`, `agents.tool-loop`, `cs.systems.containers-sandboxing`. The last four probably overlap with B6, B8 and B11 under other names.

## Gaps

- `learn_from` URLs were written from memory except where the same URL appears in the fetched list above. Not link-checked: Baker & Kim (Springer), the AERA Standards open-access page, BetterBench (arXiv 2411.12990), tinyBenchmarks (arXiv 2402.14992), Fawcett's ROC paper DOI, the Anthropic summary of Miller's paper, METR's June 2025 reward-hacking post.
- (Superseded 2026-12-05: the three memory-tagged foundation entries belonged to backpropagation, chain rule and matrix multiplication, which the verifier dropped; see `verification_B10.md`.) The networking entry is an inference from how Inspect's Docker sandbox is configured.
- The eight recommendations of the construct-validity review and the last 30–90k characters of the Rosetta Stone and METR papers were not read.
- Epoch's criterion for calling a benchmark saturated was not found (same gap as in the branch notes).
- No peer-reviewed external critique of the time-horizon method was found; critiques located are METR's own notes, forum posts and press.
- Human-preference ratings (arena-style Elo) are excluded; if the learner wants them, they attach under cross-benchmark scales with the same IRT prerequisite.
- Model names in 2026 sources (GPT-6 Astra, Opus 5.5) are reported as the sources wrote them.

## Independent verification (2026-12-05)

An independent verifier re-read every `in_the_world` source, link-checked every `learn_from` URL, and reviewed statuses, competence checks and edges. Every source now carries tag `fetched` because the verifier read it. Corrections, removals and what remains unverified are listed in `verification_B10.md`; where this note and that file disagree, that file is the later record.
