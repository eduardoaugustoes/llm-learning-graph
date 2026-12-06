# B8 "Agents acting in environments": recursive expansion notes

Compiled 2026-12-05. Companion to `subgraph_B8.json` (64 nodes, 24 foundations, 126 edges, maximum depth 5).
Security is covered at the level of published methods, oracles and validation only. No exploit technique appears in either file.

## The question

Expand branch B8 down to foundations, including the domain substrates (software engineering, program analysis, security), following `BRIEF.md`. Starting material: `graph.json` (B8 with four level-2 candidates) and the branch note `agents_coding_security.md`.

## How the branch decomposes

B8 has six direct prerequisites. Three are the cores the level-1 report called irreducible, one is the mechanism, two are domain substrates.

| Level 2 | What sits under it | Where it bottoms out |
|---|---|---|
| `agents.tool-loop` | function calling and constrained decoding, autoregressive decoding | formal languages, conditional probability, OS processes, MDPs |
| `agents.harness-context-engineering` | agent-computer interface, compaction and memory, sub-agent orchestration, sandboxing and permissions, MCP; below them long-context behaviour, prompt caching, code search, containers, prompt injection | algorithms, networking, parallel computing, dot product |
| `agents.training-in-executable-environments` | policy gradient, verifiable rewards, reward hacking, environment construction, rollout infrastructure, long-horizon credit assignment | MDPs, backprop foundations, test oracles |
| `eval.agent-evaluation` | execution-graded benchmarks, validity and contamination, time-horizon method, human uplift trials | regression, confidence intervals and bootstrap, experimental design |
| `se.agentic-software-engineering` | builds and CI, static analysis, code search, test oracles | testing and debugging, version control, compilers |
| `sec.ai-vulnerability-discovery` | fuzzing, sanitizers, static analysis, symbolic execution, vulnerability classes, triage and disclosure | machine-level programming, compilers, graphs, SAT/SMT logic |

One node is shared by four of the six: `se.test-oracles-adequacy`. A test suite is the RL reward, the benchmark grader, the thing reward hacking exploits and the thing the 2026 audits found broken. This is the concrete form of the branch note's inference that "oracles and verification" should be a shared parent of coding and security. The security side has the same shape with a different oracle (`pl.dynamic-analysis-sanitizers`).

## Decisions, in order

1. **Level-2 candidates from `graph.json`.** Kept "Tool loop", "Harness and context engineering", "Training in executable sandboxes". Split "Domain substrates" into a software-engineering node and a security node, because their prerequisite chains differ (builds and version control versus sanitizers and disclosure). Added "Agent evaluation" as a sixth: the report names it as an irreducible core but the candidate list omitted it.
2. **Where to put what other branches own.** The transformer, backprop, softmax and policy gradient belong to B2, B3 and B6. They are included at interface level with the brief's shared IDs so the merge deduplicates them, and their `status_note` says who owns them. After the first build I compared IDs with the sibling subgraphs already in the folder and renamed four nodes to the sibling's ID where the concept was the same: `eval.time-horizons` and `cs.systems.containers-sandboxing` (B10), `rl.credit-assignment` and `pt.reward-hacking` (B6). The remaining near-duplicates are listed under "Merge table" below.
3. **Foundation or topic.** `rl.policy-gradient`, `ml.neural-nets-backprop`, `ml.softmax-classification` and `sec.vulnerability-classes` are in the brief's shared list but have prerequisites beyond school level, so they are `topic` nodes with edges below them. `rl.mdp-bellman` and `se.testing-and-debugging` are foundations.
4. **New foundation IDs** (no canonical ID fitted): `cs.systems.machine-level-programming`, `pl.compilers-program-representation`, `se.version-control-code-review`, `math.stats.experimental-design`, `logic.propositional-predicate-sat-smt`. The last is kept separate from `logic.formal-proof-type-theory`, which this branch does not use.
5. **Symbolic execution** is marked `declining` and kept, because two current published systems name it or SMT solving (ATLANTIS, CodeMender). *[Verification 2026-12-05: changed to `stable-foundation`; no source supported "declining", and MIT 6.566 Spring 2026 still runs a symbolic-execution lab.]*
6. **Multi-agent orchestration is not a direct prerequisite of the security node**, to stay within six prerequisites. The Mythos scaffold does use parallel agents plus a reviewer; that dependency runs through the harness node at B8 level.
7. **Cross-branch edges are not in the JSON**, since their endpoints are outside this file: B6 → `agents.training-in-executable-environments`; B7 → `agents.rollout-infrastructure`; B10 → `eval.agent-evaluation`; `pt.reward-hacking`, `sec.prompt-injection` and `agents.sandboxing-and-permissions` → B11; B2 → `ml.transformer-attention`, `llm.long-context-behaviour`.

## Claims tested against sources, and what changed

- **R2E-Gym size.** The branch note says "more than 8.1K" tasks and names the recipe "SweGen". The arXiv abstract read this session says "more than 8.7K tasks" and "SYNGEN". The subgraph uses the fetched values.
- **SWE-smith.** The branch note listed its primary paper as not found. It is arXiv:2504.21798: 50k instances from 128 repositories, 40.2% on SWE-bench Verified with a 32B model.
- **Time-horizon fit.** I intended to cite "logistic regression on log human time". METR's limitations note confirms a two-parameter logistic and bootstrap but does not state the log scale in the text read, so the `in_the_world` claims omit it; it appears only in the competence check, as the standard method (unverified here).
- **ImpossibleBench.** Only the abstract was read; it gives the method (pass rate on contradictory tasks is the cheating rate) but no per-model rates, so none are quoted.
- **OSS-Fuzz counts** on the documentation page are dated August 2023 (10,000 vulnerabilities, 36,000 bugs, about 1,000 projects). No newer figure was found on that page.
- **Terminal-Bench.** The leaderboard page gave version (4.1), hosts and top score (71.2% ± 2.9%) but not task count or packaging; the node does not claim those.
- **Confirmed as written in the branch note** by re-fetching: Mythos scaffold and 89%/98% severity agreement; METR Q4 2026 horizons and 3.61-month doubling; OpenAI's two audits (59.4% of 138; about 30%); Big Sleep tools and the 150 CPU-hour AFL comparison; METR RCT (16 developers, 246 issues, +19%); 2026 uplift follow-up (57 developers, 800+ tasks, −18% and −4%), which the branch note had only from a secondary source.

## Evidence quality

118 `in_the_world` entries: 108 `fetched`, 2 `snippet`, 8 `memory`.

- `snippet`: both under `rl.credit-assignment` (SWE-MILE, a 2026 survey). This is the weakest-sourced topic node.
- `memory`: the eight entries where a fetched source establishes a fact and the link to the foundation is my own inference (for example, that a prompt cache stores key and value matrices, or that Composer 2's pretraining phase minimises cross-entropy).
- Several fetched items are abstracts or partial pages and are labelled so in the source title: METR Q4 (first 100k of 230k characters), the Claude prompt-caching and sub-agent pages (first 100k characters), and arXiv abstracts for ATLANTIS, CaMeL, Cybench, CyberGym, SWE-agent, Kimi K2, DeepSeek-R1, ImpossibleBench.
- `learn_from` URLs were written from memory and not opened, except where they coincide with a fetched source.

## What is contested (12 nodes carry `contested`)

- **B8 itself**: science or integration layer.
- **Scaffold value**: SWE-agent's custom interface (2024) versus the same group's bash-only mini-swe-agent above 74%. Affects `agents.agent-computer-interface`, `agents.harness-context-engineering`, `llm.structured-output-function-calling`.
- **Code search**: grep-style agentic search versus an embedding index (Cursor reports +12.5% accuracy from adding semantic search; vendor self-report).
- **Multi-agent**: +90.2% on a research eval at about 15x tokens, but Anthropic says it fits most coding work poorly.
- **Verifiable-reward RL**: whether it generalises beyond SWE-bench-shaped tasks.
- **Benchmarks**: SWE-bench Verified and SWE-bench Pro both withdrawn by OpenAI in 2026; no agreed successor.
- **Time horizons**: slope accepted, levels not (40 h with a 13–2,645 h interval; 9% of task times from human baselines).
- **Uplift**: the 2025 slowdown is out of date; the 2026 estimate is biased by developers refusing to work without AI.
- **Prompt injection**: no accepted model-level fix; by-design defences cost task success (CaMeL 77% versus 84%).
- **Fuzzing versus agents**: Project Zero's 2024 caveat that a target-specific fuzzer would likely do at least as well has not been retested in a source read here.

## Gaps

- No Anthropic, OpenAI or Google source states how their own agent models were trained; `agents.training-in-executable-environments` rests on Cursor, Moonshot and open-weights papers.
- All large vulnerability counts are lab self-reports; the only external check found is the 94.2% confirmation rate by firms Anthropic contracted.
- Computer-use (GUI) agents were excluded as dependent on visual perception; METR puts their horizons 40–100x lower. If the merged graph has a multimodal branch, a node belongs there.
- Human factors beyond uplift trials (delegation, oversight interfaces) were excluded for lack of a current resource and a checkable competence.
- SWE-Gym, the AIxCC result figures and the 2026 scaffold taxonomy papers were not re-fetched; where used they are in `learn_from` or carry the note's snippet status.
- The last 130k characters of METR's Q4 2026 post remain unread.

## Merge table (IDs as found in sibling files on 2026-12-05 23:13; siblings were still being written)

| This file | Same or near concept elsewhere | Note |
|---|---|---|
| `agents.tool-loop` | `agents.tool-loop-sandbox` (B11) | B11 bundles the loop with its sandbox; here they are two nodes |
| `agents.sandboxing-and-permissions` | `agents.tool-loop-sandbox` (B11) | as above |
| `sec.prompt-injection` | `sec.jailbreaks-prompt-injection` (B11) | B11's is wider (includes jailbreaks) |
| `pt.reward-hacking` | `pt.reward-hacking` (B6), `align.specification-gaming-reward-hacking` (B11) | B6 and B11 disagree with each other |
| `eval.benchmark-validity-contamination` | `eval.contamination-saturation` (B10), `data.eval-decontamination` (B4) | mine also covers flawed tests |
| `eval.agent-benchmarks` | `eval.agentic-harness`, `eval.benchmark-design-scoring` (B10) | |
| `llm.autoregressive-decoding` | `lm.sampling-decoding` (B6), `llm.sampling-and-decoding` (B4) | |
| `llm.kv-prompt-caching` | `sys.inference.kv-cache-decoding` (B2), `sys.kv-cache-attention-memory` (B7) | mine is the API-level cache |
| `llm.long-context-behaviour` | `arch.context.long-context-design` (B2) | B2 is design; mine is measured behaviour |
| `ml.transformer-attention` | `arch.attention.causal-self-attention` (B2), `ml.transformer.self-attention-block` (B1), `arch.attention-mechanism` (B9) | |

Kind disagreements on shared IDs: `rl.mdp-bellman` and `ml.supervised-learning-generalisation` are foundations here and topics in most siblings; `sec.vulnerability-classes` is a topic here and a foundation in B6 and B11; `math.stats.regression`, `math.stats.hypothesis-testing-ci`, `math.info.entropy-cross-entropy-kl` and `math.opt.gradient-descent-sgd` are foundations here and topics in B1, B3, B4 or B5. The merge needs one rule.

## Open, and whose call

- Whether B8 stays a level-1 branch (already in `graph.json` `open_decisions`): graph owner. This expansion gives 40 topic nodes: 23 with agent, evaluation, LLM-interface or RL prefixes and 13 imported from software engineering, program analysis, security, retrieval and systems (the rest are B8 itself and three ML interface nodes). That supports keeping the branch for navigation while drawing the substrates as shared.
- ID and kind reconciliation per the merge table: whoever merges the subgraphs.
- Whether the five new foundation IDs join the canonical list: graph owner.

Build script (temporary, validates acyclicity, 2–6 prerequisites per topic, zero per foundation, no orphans): `<scratchpad>/B8/build.py`.

## Verification pass (independent reviewer, 2026-12-05)

Details, before/after and sources are in `verification_B8.md`. Points that change this note:
- **MCP is outdated in two claims.** The current spec revision (2026-07-28) replaced stateful connections with stateless, self-contained requests and per-request capability negotiation; client features now list only elicitation. The `agents.tool-protocols-mcp` and `cs.systems.networking` claims and the MCP `learn_from` link were updated. The trust-boundary sentences used by `sec.prompt-injection` are unchanged in the new revision.
- **Reward-hacking counts are o3's**, not "mid-2025 models" in general (METR's table is titled "Tasks where o3 displayed reward-hacking behavior").
- **The Anthropic multi-agent quote 'such as most coding work' does not occur on the page**; replaced with the page's sentence.
- **METR's 13-2,645 h interval** is bootstrapped over task families and runs; only the doubling-time interval also resamples models.
- **2026 uplift**: -18% / -4% are changes in task time (a speed-up); "30-50%" is the share of developers who withheld tasks.
- Two edges removed (`rl.mdp-bellman -> agents.tool-loop`, `math.prob.random-variables-expectation -> sec.fuzzing`); `rl.mdp-bellman` depth is now 4.
- Evidence counts after verification: 119 `in_the_world` entries (one added), 113 `fetched`, 6 `memory`, 0 `snippet`. All `learn_from` URLs were checked by HTTP status.
