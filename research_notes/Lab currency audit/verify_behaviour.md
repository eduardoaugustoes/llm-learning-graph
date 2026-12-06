# Verification: behaviour part (agents, interp, eval, align, sec, safety, formal, theory)

Scope: every proposal in the five `proposals_*.json` whose node id does not start with arch., opt., sys., inf.,
scaling., data., pt., rl. or post. That is 48 proposals: anthropic 18, chinese-labs 4, deepmind 8, nvidia 1, openai 17.
Output: `verdicts_behaviour.json`, with one entry per proposal, using the lab and the index within that lab's file.

## Counts

| | n |
|---|---|
| Proposals checked | 48 |
| accept | 18 |
| accept-modified | 30 |
| reject | 0 |
| New nodes accepted | 6 (all modified) |
| Merged cross-lab decisions | 12 nodes. Secondary entries carry `merged_into` |

No proposal was rejected outright. One central claim was **contradicted** (anthropic#19), and I kept only a weaker,
corrected form of it. Many claims had wrong numbers, sections or quotes; those are listed below.

## Method

- Each of the 66 evidence URLs was re-opened. Six checker agents split the URLs between them, and a seventh ran cross-lab adoption searches.
- The two Anthropic system cards, FSF v3.1, the Gemini 3 Pro card and all arXiv papers were read as full text with `pdftotext` or HTML. Abstracts were not used alone where a claim needed the body.
- I re-fetched two pages myself to settle open points: the Claude Code auto-mode escalation thresholds and OpenAI's monitor recall tables.
- Graph checks were run against the merged graph (`merge.py` loaded via runpy, 677 nodes, 2326 edges):
  - every parent and prerequisite id exists, after alias resolution;
  - a text search found no existing node or alias covering any of the six new concepts;
  - all 33 proposed edges added together leave the graph acyclic.

## Cross-lab merges (one decision each)

| Node | Primary entry | Merged |
|---|---|---|
| interp.sparse-dictionary-learning-saes | anthropic#1 | deepmind#18, openai#20 |
| interp.probing | anthropic#4 | deepmind#19, openai#2 |
| align.safeguards-classifiers-jailbreaks | anthropic#5 | openai#3 |
| sec.prompt-injection | anthropic#6 | openai#7 |
| align.cot-monitorability-faithfulness | openai#1 | anthropic#8, deepmind#21 |
| eval.evaluation-awareness | anthropic#9 | openai#10 |
| agents.context-compaction-memory | anthropic#14 | openai#9 |
| agents.sandboxing-and-permissions | anthropic#16 | openai#18 |
| agents.rollout-infrastructure | chinese-labs#21 | nvidia#21 |
| formal.lean-verification | deepmind#16 | chinese-labs#24 |
| safety.safety-cases-frontier-policies | deepmind#20 | openai#5 |
| align.oversight-control-safety-cases | openai#4 | deepmind#24 |

The value-specification contest (openai#13) and the new synthetic-document node (anthropic#10) bear on the same
dispute. The dispute now lives in the new node's note, and the value-specification note points to it.

The duplicates named in the brief (on-policy distillation, MTP drafting, train-inference mismatch, process-supervision
decline) all fall under pt./rl./post. prefixes, so they belong to the other verifier.

## New nodes

| Proposal | Node | Verdict | What changed |
|---|---|---|---|
| anthropic#0 | interp.activation-verbalisers | accept-modified | Status set to **contested**, not current: only Anthropic uses it in production, and elsewhere it exists only in research (LatentQA 2024, Patchscopes 2024). GRPO is stated only for the open-model NLAs. The reward is negative squared reconstruction error. The Jacobian lens is defined over token likelihood. LatentQA added to learn_from. **The B9 exclusion "Activation oracles / activation verbalisers" must be removed** (`remove_excluded`). |
| anthropic#10 | align.synthetic-document-finetuning | accept-modified | Status set to **contested**. Used beyond one lab: Anthropic in production, a GDM test on Gemini 3 Flash (Jun 2026), an OpenAI test, and Tice et al. But OpenAI finds the effect is overridden by later RL, and MSM's baseline converges at high compute. Fixes: the 65%→19% figure is for an unnamed model; the MSM convergence was seen on Qwen3-32B, not Qwen2.5-32B. |
| anthropic#12 | align.inoculation-prompting | accept-modified | **Cycle fixed**: the proposal made pt.reward-hacking both parent and prerequisite, so the parent is now B11. Independent replication found (Tan et al., UCL/CLR/UK AISI). The GRAFT claim "≤8B only" is wrong: an SFT run used Qwen3-32B. |
| chinese-labs#3 | agents.interleaved-preserved-thinking | accept-modified | **Cycle fixed**: agents.tool-loop was both parent and prerequisite, so the parent is now agents.harness-context-engineering. This is field-wide: four Chinese labs, plus the Anthropic, OpenAI and Gemini APIs, which all require reasoning to be returned with tool results (docs quoted). GLM-5 credits Claude only for interleaved thinking, not for preserved thinking. |
| openai#6 | sec.instruction-hierarchy | accept-modified | Definition widened beyond OpenAI's ordering: Anthropic's principal hierarchy, Gemini's adversarial IPI training and Meta SecAlign are equivalents. The 0.71→0.66 win-rate figure was dropped as a "cost" (OpenAI files it under "No capability regressions"). The grader is per-datapoint. The 8.5% figure is for the safeguards-enabled checkpoint. |
| openai#8 | align.safe-completions | accept-modified | Framed as output-centric safety training. Gemini and Anthropic state the same goal but publish no equivalent recipe, so there is no field-wide "supersedes" claim. "Gains largest on dual-use" is not in the source. |

## Status changes

- interp.transcoders-replacement-models: current → **contested**. This is a dispute, not a supersession: Gemma Scope 2 and circuit-tracer are still in use.
- interp.superposition-polysemanticity: current → **contested**. The neuron-basis evidence comes only from dense 8–32B models. The B9 exclusion "Individual-neuron analysis…" is reworded, not removed (`revise_excluded`).
- All other nodes keep their status. Only notes, definitions and sources change.

## Corrections applied in accept-modified verdicts

- **anthropic#19 (contradicted).** Kaplan does not call ECI/AECI the "primary" measure: pretraining loss is central and ECI/AECI is one measure among several. The quoted sentence does not exist. Only a weaker confirmation was kept.
- **anthropic#1.** The neuron 20.8% vs SAE 7.9% steering comparison leaves out that SAE latents chosen with J-lens readouts reached 17.6%. The gap is mostly a selection effect, so it is not cited against SAEs.
- **anthropic#4/#5.** The Fable 5 cyber probe is in §3.1.2, not "Section 2". The Opus 5.5 cyber cascade has **three** stages, not the same two-stage design.
- **anthropic#6.** 11.13% (adaptive coding, against 54.61% unsafeguarded) and 0.04% (computer use) come from different evaluations. All of the residual attack success comes from the Opus 4.8 fallback. The "stripped" quote is a figure-caption paraphrase.
- **anthropic#8.** The quoted card sentence goes on: Mythos 5's monitorability is "similar to, or slightly better than" Mythos Preview's.
- **anthropic#9 / openai#10.** The Fable steering test used 200 scenarios and produced "modest" increases. The 91.6%/17.6% figures are for GPT-6.1 Sol only.
- **anthropic#15.** "Shifts rather than shrinks" is not in the source. The actual text: "doesn't shrink as models improve. Instead, it moves."
- **anthropic#16.** "Synchronous" is not in the source. Only rules granting arbitrary code execution are dropped. The escalation thresholds (3 consecutive or 20 total denials) were verified by my own fetch.
- **anthropic#20.** The J-lens measures the effect on the likelihood of a token, not on "future logits".
- **openai#1.** 60.9% is for one CoT length bucket (750–1,250 tokens). The card's latest revision is 30 Oct 2026, not 22 Sep.
- **openai#17.** 948 is the count after variant analysis (from 1,169). "61 patched within 10 days" is really 61 patched, 43 staged and 299 in discussion at the end of the scan.
- **openai#19.** GDPval grading is blind comparison, not "pairwise". The comparison group is "humans" (the task writers).
- **deepmind#20.** Gemini 3 Pro was evaluated under the **Sep 2025 FSF (v3.0)**, not v3.1. The Substack review was fetched and can be retagged as `fetched`.
- **deepmind#22.** Kenton's debate>consultancy result holds when the consultant is randomly assigned. Prover-estimator v2 has six authors and says "mitigate", not "solve".
- **chinese-labs#21 / nvidia#21.** GLM-5 section numbers corrected. Nemotron uses "ground-truth tests", not hidden tests. Its OpenCode/Codex classes mimic Claude Code and Codex CLI.
- **chinese-labs#24.** DeepSeekMath-V2 does not say "without a formal checker". It uses an LLM verifier and scaled test-time compute.
- **openai#4.** At first my checker found only the L2-escalation table and could not match the auditor's Sol 79.6% / Terra 63.4% / Luna 20.4% figures. I re-fetched the page: a second table, "Monitor capability is important", confirms them. **The auditor was right.**

## What could not be opened or was not verified

- Every evidence URL opened.
- Not verified:
  - anthropic#2's clause about AI assistants doing the analysis;
  - the "to our grading during RL" half of the Astra values quote (openai#13);
  - the 20-of-200 exploit-validation failure in openai#17 (it is not in the evidence claim);
  - the "Pearce et al." author on the workspace paper;
  - external current use of cross-layer transcoders.
- Cross-lab searches that found nothing rest on one or two searches each, not an exhaustive review: no inoculation prompting at OpenAI or GDM, no instruction hierarchy at Qwen or DeepSeek, no activation decoding at OpenAI after 2023.
- The Google affiliation of Patchscopes is assumed, not checked.
- Gemini quotes from the "Lessons from defending Gemini" paper were read from the abstract only.

## For whoever applies this

- `apply` uses the brief's keys, plus four extras where the brief's schema had no slot:
  - `definition`: replacement node definition;
  - `add_learn_from`;
  - `remove_excluded` / `revise_excluded`: edits to B9 exclusion entries;
  - `remove_sources_tagged_snippet`: drop the unopened LessWrong snippet in eval.evaluation-awareness.
- New nodes need `in_the_world` (use `add_sources`) and a branch file. Suggested files:
  - B9: interp.activation-verbalisers
  - B11: align.*
  - B8: agents.*, sec.*
- After applying, run `python3 merge.py`. I checked acyclicity offline, but not the "every leaf is a foundation" rule.
