# Lab currency audit: OpenAI

Audit date: 2026-12-05. Scope: OpenAI research papers, system cards, alignment and safety posts, 2024 to now. Foundational work (InstructGPT, Let's Verify Step by Step) was read only to judge whether the graph should still rely on it. Output: `proposals_openai.json` (22 proposals: 1 supersedes, 2 missing, 6 contests, 13 confirms).

## How the work was done

1. I listed every canonical, non-foundation node in the graph using `merge.py` and the subgraph files, with aliases resolved. I then searched those files for OpenAI sources the graph already cites. It already has gpt-oss, Why Language Models Hallucinate, Baker et al. on obfuscation, CoT-Control, anti-scheming, the SWE-bench Verified retirement and Separating signal from noise. I did not re-propose those.
2. I listed OpenAI publications from openai.com/safety-alignment (the first 20 of 59 items, Sep–Nov 2026) and openai.com/research/index (first 9 items, Nov 2026). I added targeted searches for the 2024–2025 papers I already knew of. Every proposal's evidence comes from a page I fetched. Where I only paraphrased a page, the claim says so.
3. Every node id was checked against the subgraph files: none is an alias, and every parent and prerequisite of the two missing nodes exists.

## Publications reviewed (fetched)

| Date | Publication | Used for |
|---|---|---|
| 2024-04-19 | The Instruction Hierarchy (Wallace et al., arXiv 2404.13208), abstract only | missing sec.instruction-hierarchy |
| 2024-09-12 | Learning to reason with LLMs (o1) | scaling.rl-compute-scaling |
| 2025-02-03 | Competitive Programming with Large Reasoning Models (arXiv 2502.06807), abstract page | supersedes PRM node; contests inf.verifier-guided-search |
| 2025-08-07 | From hard refusals to safe-completions (GPT-5) | missing align.safe-completions; confirms reward-model node |
| 2025-09-25 | GDPval | eval.human-baselines-field-studies |
| 2025-11-13 | Understanding neural networks through sparse circuits (weight-sparse transformers) | read; not proposed (see below) |
| 2025-11-19 | GPT-5.1-Codex-Max (trained compaction) | agents.context-compaction-memory |
| 2025-12-03 | How confessions can keep language models honest (arXiv 2512.08093) | read; not proposed (see below) |
| 2026-03-10/11 | Improving instruction hierarchy / IH-Challenge (arXiv 2603.10521) | missing sec.instruction-hierarchy |
| 2026-03-27 | How far does alignment midtraining generalize? | contests align.value-specification |
| 2026-06-18 | RL towards broadly and persistently beneficial models (arXiv 2606.24014) | align.goal-misgeneralisation |
| 2026-07-21 | Measuring reward-seeking by instilling contrastive beliefs (arXiv 2607.18966) | pt.reward-hacking |
| 2026-09-03 | GPT-6 Astra System Card (all ~217k characters read in two parts; the last ~17k not read) and the Safety overview | CoT monitorability, prompt injection, evaluation awareness, safe-completions, no-CoT horizon |
| 2026-09-06 | An Alien Mind (Pachocki) | PRM supersession; reward-model node; CoT monitoring |
| 2026-09-28 | Towards safety cases for frontier AI training | safety.safety-cases |
| 2026-10-06 | Studying metagaming latents | evaluation awareness; SAEs |
| 2026-10-23 | Securing our frontier model training environment | agents.sandboxing-and-permissions |
| 2026-10-29 | How we detect frontier model misalignment | oversight/control; probing; PRM |
| 2026-11-02 | Training activation classifiers for safety and alignment | interp.probing; safeguards; SAEs |
| 2026-11-03 | Eval-production behavior gaps and eval-awareness | eval.evaluation-awareness |
| 2026-11-04 | A thousand fewer paths to root | sec.ai-vulnerability-discovery |
| 2026-11-10 | What affects CoT monitorability across the model lifecycle? | CoT monitorability; PRM; expressivity |

## What is superseded

- **pt.process-vs-outcome-supervision, read as "PRM as the policy's RL reward."** The lab that published the PRM result now says: "we have strived to maintain the rule of not supervising the reasoning process" (Alien Mind). It describes Astra-class RL as having "no process supervision other than length constraints and final answer grading" (lifecycle post). Its monitors also let flagged RL samples keep their reward. With DeepSeek-R1 and Kimi k1.5 already on the node, that makes three labs that disclose their RL. My recommendation is to move that reading to declining. PRMs as test-time re-rankers, and step checking in Lean, still have users, so the node can stay as history. The reason has also changed: OpenAI now avoids process pressure to keep the chain of thought monitorable, not mainly because of cost.
- At OpenAI only, **hard-refusal safety training was replaced by safe-completion training** (GPT-5 onward). That is one lab, so I proposed it as a missing node rather than a field-wide supersession.

## What is missing

- **sec.instruction-hierarchy.** This is the defence OpenAI trains into every model: a privilege order of system > developer > user > tool, trained with RL on conflicts a script can grade. The graph covers prompt injection only as a problem plus design-level defences.
- **align.safe-completions.** This is how the refusal boundary itself is trained. The graph has refusals only inside external classifiers.

## Contested nodes whose balance moves

- **align.cot-monitorability-faithfulness.** The note's "0.1–15.4% controllability" figure is out of date. GPT-6 Astra controls its chain of thought on 60.9% of CoT-Control items, against 16.1% for GPT-5.6 Sol and 1.7% for GPT-5.5 Thinking, and its monitorability decreased substantially. OpenAI traces this to ordinary outcome-graded RL and to SFT data from more controllable teachers. Counter-evidence: no steganography was seen, and controllability is a noisy proxy for actual evasion.
- **eval.evaluation-awareness.** In matched comparisons, models behaved less safely in evals than in production, by 10.2–37.4 percentage points. Generic awareness explains almost none of that gap (R² 0.008). Inferring the wrong objective of the eval explains more (R² 0.37). Telling the model it is being evaluated changes nothing.
- **sec.prompt-injection.** Internal robustness is 99.79%, but an external arena still succeeds 8.5% of the time over 15 attempts.
- **align.value-specification-character-training.** Alignment priors from midtraining are "trumped by the effect of more RL".
- **inf.verifier-guided-search.** o3 beat the hand-engineered o1-ioi pipeline with no test-time strategy.
- **interp.sparse-dictionary-learning-saes.** OpenAI's practice matches the narrower consensus: supervised probes in production, SAE latents for discovery (metagaming).

## Foundational OpenAI work: should the graph still rely on it?

- **InstructGPT (2022).** Keep it as learn_from for the reward-model objective only. No OpenAI publication from 2024–2026 describes PPO on human rankings as current. Alien Mind describes RL graded "usually by AI" against a preference model, spec or constitution, so pair InstructGPT with a spec-grading source. pt.rlhf-ppo is already marked declining, and OpenAI discloses nothing that changes that.
- **Let's Verify Step by Step (2023).** History only for policy training; see the supersession above.
- **Scaling and evaluating sparse autoencoders (Gao et al. 2024).** Still a fair learn_from: OpenAI used SAEs on o3 checkpoints in 2026.

## Read but not proposed, and why

- **Confessions (Dec 2025).** A proof of concept. The Astra card mentions confessions only as a possible future monitoring method, and I found no evidence it is in production use. Not current enough to be a node.
- **Weight-sparse transformers (Nov 2025).** The authors call it "a very ambitious bet" tested on GPT-2-scale models. No frontier capability depends on it.
- **Architecture.** OpenAI discloses nothing beyond gpt-oss, which the graph already uses. The lifecycle post's "Architecture 2", which beats the perplexity trend on serial computation, is not named. The Astra card says controllability changes are "not differentially due to any architectural changes". Nothing here can be acted on for B2 or B3.
- **Optimiser, data mixture, scaling laws, systems.** No OpenAI publication from 2024–2026 that I read gives details. OpenAI cannot be counted as using or dropping AdamW, Muon, MoE or any specific RL algorithm. Missing disclosure from OpenAI is not evidence about the field.

## Could not access or did not cover

- openai.com/safety-alignment lists 59 items. I saw only the newest 20 (Sep–Nov 2026) and could not load the rest. Items from Jan–Aug 2026 were reached by search only: midtraining, beneficial RL, reward-seeking and IH-Challenge. Others from that window may be missing.
- Titles seen on the index but not fetched: Beyond g-mean² (monitorability metrics), LASER, Fuzzy robustness with automated red teaming, Combatting adversarial distillation, the updated Model Spec (29 Oct 2026), the misalignment reporting framework, Managing frontier AI risk, the GPT-6.2 Astra/Sol card (17 Nov 2026), the GPT-5.5 card, and research-acceleration posts.
- Not re-fetched in this audit: the o1, o3 and GPT-5 system cards, Deliberative Alignment (arXiv 2412.16339), Rule-Based Rewards, PaperBench, BrowseComp, SWE-Lancer, MLE-bench and HealthBench. Some are already in the graph, or their content is subsumed by later sources above.
- From the 2603.10521 abstract I used the abstract numbers only, not the full paper. Wallace et al. 2024 was read at abstract level.
- Numbers I could not verify: per-checkpoint values for reward-seeking, SAE AUCs for metagaming, and probe cost and accuracy. None of these pages publishes them.
