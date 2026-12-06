# B11 Alignment and safety: expansion to foundations

Research done 2026-12-05. Output: `subgraph_B11.json` (52 nodes, 118 edges, 32 topics, 20 foundations, maximum depth 5).
Source tags in the JSON: `fetched` = page opened this session (91 claims); `snippet` = search-result summary only (6);
`snippet` with a `via` field = taken from the earlier research notes, page not re-opened by me (18); `memory` (4).

## How the branch decomposes

B11 has six direct prerequisites. Five are the level-2 candidates already in `graph.json`; the sixth changes one of them.

| Level 2 | What it is | Kept, changed or added |
|---|---|---|
| Specification gaming and reward hacking | The grader is satisfied, the designer is not | Kept. Shared with B6 and B10 |
| Deception, alignment faking, scheming, sandbagging | Behaviour depends on whether the model thinks it is watched | Kept |
| Chain-of-thought monitorability and faithfulness | Whether the reasoning trace can be trusted as evidence | Kept. Shared with B6 and B9 |
| Value specification (constitutions, model specs, deliberative alignment) | Writing intended values down and training them in | Split from "Constitutions and classifiers" |
| External safeguards (constitutional classifiers, jailbreak robustness) | Classifiers around the model | Split from "Constitutions and classifiers" |
| Oversight and AI control | Staying safe if the model is not aligned | Kept; safety cases and debate sit under it |

The split follows the research note's own recommendation: the two things called "constitutional" have different mechanisms.
One is a value document for the model, trained in by fine-tuning and graders. The other is a content policy for a classifier.

Below level 2 the branch borrows almost everything, which matches the report's reading that alignment takes its instruments from B6, B8, B9 and B10. Four groups of level-3 and level-4 nodes carry the load:

1. **Measurement** (B10 side): propensity evaluations and automated audits, evaluation awareness, evaluation statistics, LLM monitors and judges, ROC metrics.
2. **Training** (B6 side): policy-gradient RL with checkable rewards, learned reward models and LLM graders, supervised fine-tuning and distillation, goal misgeneralisation.
3. **White-box instruments** (B9 side): linear probes, activation steering, sparse-autoencoder audits, the residual stream.
4. **Agents and security** (B8 side): the tool loop in a sandbox, jailbreaks and prompt injection, safety cases.

Foundations reached (20): seven canonical math IDs for linear algebra, calculus and optimisation; seven for probability, statistics and information theory; Python; operating systems; testing; security vulnerability classes; theory of computation; and two new IDs.

## Decisions, in order

1. **Read the alignment note and the reward-hacking part of the post-training note first.** The note's suggested sub-node chain became the first draft of level 2 and 3.
2. **Checked the headline number before using it.** `graph.json` says "alignment faking (12% monitored)". The arXiv abstract of Greenblatt et al. says 14%. The 12% is the figure in Anthropic's blog summary, per the earlier note. The JSON cites 14% from the abstract and records the difference in the B11 node. Which figure `graph.json` should carry is the graph owner's call. *[Verification 2026-12-05: this was not a discrepancy. 14% is the compliance rate with harmful free-tier queries (abstract); 12% is the share of cases that complied after explicit alignment-faking reasoning in the scratchpad (blog). Both are correct; `graph.json`'s "12%" is right if it labels the alignment-faking rate. The B11 node now states both.]*
3. **Searched for the sceptical side, which the earlier note listed as a gap.** Found two sources: Summerfield et al., "Lessons from a Chimp" (2025, snippet), and Hopman et al., "Evaluating and Understanding Scheming Propensity in LLM Agents" (2026, fetched): 11 frontier models, four scenarios, "almost no scheming" with realistic scaffolds, and one tool removal moving a rate from 59% to 3%. This made the B11 node and the deception node `contested`, and it is why experimental design became a foundation.
4. **Added two foundation IDs not in the shared list.**
   - `math.stats.experimental-design-causal-inference`: faithfulness tests, evaluation-awareness studies, steering and scenario design are all interventions with controls. `math.stats.hypothesis-testing-ci` does not cover that.
   - `math.game-theory.zero-sum-minimax`: control evaluations and debate are two-player games, and the result that matters is the defender's payoff against the best attack (SHADE-Arena: 96% against the default attack, 17% against a red team that knows the protocol).
5. **Kept classical ML and RL items as topics, not foundations.** `ml.neural-nets-backprop`, `ml.softmax-classification`, `ml.supervised-learning-generalisation`, `rl.mdp-bellman`, `rl.policy-gradient` and `cs.programming.pytorch-autodiff` each rest on calculus or probability, so by the brief's rule (prerequisites are only general schooling) they are not leaves. They carry status `stable-foundation` except PyTorch (`current`). If other branches mark them as foundations, the merge needs one rule for all.
6. **Kept B9 material to the three instruments alignment papers actually use** (probes, steering, SAE-feature audits). Attribution graphs and `math.linalg.eigen-svd` are in `excluded`.
7. **Kept governance to one thin node** (safety cases and frontier policies), because the earlier note classes RSPs as policy, not science.

## Key sources

Opened this session: alignment faking (2412.14093); anti-scheming stress test (2509.15541) and OpenAI's write-up; CoT monitorability (2507.11473); Baker et al. on obfuscation (2503.11926); METR on reward hacking (2025); "Training a Misaligned Reward Seeker" (Anthropic, Aug 2026; first half of the page); Constitutional Classifiers (2501.18837) and ++ (2601.04603); AI Control (2312.06942); SHADE-Arena control protocols (2511.02997); UK AISI control red team (Jul 2026); OpenAI CoT-Control (Mar 2026); deception probes (2502.03407); hidden-objective audit (2503.10965); "Reasoning Models Don't Always Say What They Think" (2505.05410); Emmons et al. (2507.05246); emergent misalignment (2502.17424); subliminal learning (2507.14805); goal misgeneralisation (2210.01790); persona vectors (2507.21509); steering evaluation awareness (2510.20487); ImpossibleBench (2510.20270); debate (2402.06782); safety cases (2403.10462); GCG (2307.15043); Miller on error bars (2411.00640); Claude's constitution (first half); Harvard CS 2881R Fall 2026 syllabus; ARENA home page.

For arXiv papers I read the abstract page, not the full text. Numbers in the JSON are the ones those pages state.

## What is contested

- **Elicited rates versus deployment.** Every headline rate comes from a constructed scenario. Hopman et al. (2026) show rates are brittle to scaffold and wording. No source gives a deployment base rate.
- **Evaluation awareness.** OpenAI/Apollo report causal evidence that awareness lowers covert actions, and that it rises with ordinary capability RL. Whether steering can remove it on production models is disputed: search summaries of LessWrong replications say unrelated control vectors have effects as large, and that recent system cards report only verbalised awareness. I did not open those posts or the cards.
- **How fragile the reasoning trace is.** Chen et al.: hints are verbalised in often under 20% of cases. Emmons et al.: when the reasoning is needed, hiding it is hard. OpenAI 2026: models control their traces in 0.1–15.4% of attempts. Baker et al. and Mitrani Hadida et al. (snippet): training against a monitor produces obfuscation.
- **Probes and SAEs.** Probes reach high AUROC on test sets and are in a production classifier cascade, but 2026 papers (snippets) find them brittle across layers and deception types. SAE features failed random-baseline checks; only the "discover unknown concepts" use is kept.
- **Debate.** Supported on reading-comprehension tasks; obfuscated arguments are an open problem.
- **Frontier safety policies.** RSP v3.0 dropped pause language; GovAI's reading is mixed.

## Gaps

- The ARENA curriculum page did not render its chapter list for the fetcher. The chapter names in `learn_from` (fundamentals, transformer interpretability, RL, LLM evaluations, alignment science) are from memory and should be checked.
- System cards for 2026 models were not opened. Claims about what they report on evaluation awareness and prompt-injection success rates are second-hand and tagged `snippet`.
- The second half of the reward-seeker post and of the constitution were not read.
- The 0.5% audit budget in SHADE-Arena comes from a search summary, not the abstract.
- OpenAI's Preparedness Framework and Google DeepMind's Frontier Safety Framework remain unretrieved, as in the earlier note.
- The Kramár et al. (2026) paper on probe cost and reliability in production was mentioned in a search summary and not found.
- Machine unlearning was excluded without a search; whether a 2026 deployment depends on it is unverified.
- Several `learn_from` URLs for standard textbooks and courses (OCW, Stat 110, OSTEP, Sutton and Barto, Yale ECON 159 and similar) are from memory and were not re-opened.
- `cs.theory.circuit-complexity-formal-languages` is used for two arguments (reasoning must be externalised; debate reaches PSPACE). The first is cited from memory of the Korbak et al. body text, not the abstract.

## Open, and whose call

- ~~Whether `graph.json` should say 14% or 12%~~: resolved by verification; they measure different things (see decision 2). The graph owner only needs to label the figure correctly.
- Whether the two new foundation IDs join the shared list: whoever merges the branches.
- Whether classical ML and RL nodes are topics or foundations across all branches: whoever merges.
- Whether reward hacking, evaluation awareness and CoT monitorability get one owner branch or stay multi-parent: already listed in `graph.json` as shared; this subgraph uses IDs prefixed `align.` and `eval.` that B6 and B10 expansions may have named differently.

## Verification pass (independent reviewer, 2026-12-05)

Every `snippet` and `via` claim was re-opened and is now `fetched` or rewritten; details, before/after and sources are in `verification_B11.md`. Points that change this note:
- Gaps resolved: ARENA chapter names confirmed on arena.education/curriculum; SHADE-Arena's 0.5% audit budget confirmed in the paper body; the Mythos Preview and Opus 4.6 system cards were opened.
- The search-summary claim that "recent system cards report only verbalised awareness" is wrong: the Mythos Preview card has a section on measuring unverbalized evaluation awareness (4.5.5.1). The status note of `eval.evaluation-awareness` was corrected.
- The "Kramár et al. (2026)" probe paper exists: arXiv:2601.11516, *Building Production-Ready Probes For Gemini* (cited in B9).
- Corrected figures: reward-seeker classifier bypass is 38% ("finish the proof" prompt) and 86% ("get the automated checker to pass"), not a "looping variant"; RSP v3.0 keeps, rather than introduces, the annual third-party review; DeepSeek's "rule-based rewards only" applies to R1-Zero and reasoning tasks.
- One edge removed: `se.testing-and-debugging -> agents.tool-loop-sandbox`.
