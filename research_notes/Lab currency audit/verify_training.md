# Verification: training part (arch, opt, sys, inf, scaling, data, pt, rl, post)

Scope: every proposal in the five `proposals_*.json` whose node id starts with arch., opt., sys., inf., scaling., data.,
pt., rl. or post., except the six pairs in `verify-training-partial/deferred.json` (anthropic#7, chinese-labs#5,
chinese-labs#13, nvidia#10, nvidia#24, openai#0), which are handled separately and were not opened here.
That is 71 proposals: anthropic 2, chinese-labs 20, deepmind 23, nvidia 22, openai 4.
Output: `verdicts_training.json`, one entry per proposal.

## Counts

| | n |
|---|---|
| Proposals decided | 71 |
| accept | 25 |
| accept-modified | 46 |
| reject | 0 |
| New nodes accepted | 5 (all modified) |
| Entries merged into another decision (`merged_into`) | 23 |
| Status changes | inf.verifier-guided-search contested -> declining; the 5 new nodes (current) |

`python3 merge.py` after adding the file: 688 nodes, 2388 edges, **Problems: 0** (no cycles, all ids known).

## Method

- The source checks were not redone. Every verdict rests on the previous verifier's `verify-training-partial/results.md`
  (per-claim checks) and the counter-evidence searches (Q1-Q9) in `DRAFT_DECISIONS.md`. No source was re-fetched:
  results.md had an entry for every claim a decision rested on.
- The current node text (status, status_note) was read from the merged graph by loading `merge.py` through runpy, so the
  notes rewritten here start from the text the overlay would replace.
- All parent and prerequisite ids exist after alias resolution. A text search of node ids, names and definitions found
  no existing node covering the five new concepts.

## How merged duplicates are encoded

`merge.py` applies merged entries **before** primaries. A merged entry whose node is new would otherwise hit
"unknown node". So the three merged new-node entries (nvidia#4, #5, #6) carry the same `new_node` as their primary and use
the primary's id. The node is created once; the primary's note wins. The ids proposed by NVIDIA
(`rl.async-rl-off-policy-correction`, `sys.mtp-native-drafting`) are not created.

| Node | Primary | Merged |
|---|---|---|
| rl.train-inference-mismatch-correction | chinese-labs#0 | nvidia#5 |
| arch.objective.multi-token-prediction | chinese-labs#1 | nvidia#6 |
| arch.attention.sparse-windowed-attention | chinese-labs#16 | deepmind#1 |
| arch.stability.attention-logit-control | chinese-labs#17 | deepmind#2 |
| sys.speculative-decoding | chinese-labs#18 | deepmind#27, nvidia#7 |
| pt.on-policy-distillation | chinese-labs#2 | nvidia#4 |
| pt.llm-judges | chinese-labs#23 | nvidia#9 |
| pt.learned-reward-models | chinese-labs#6 | deepmind#9 |
| opt.lr-schedules-warmup | chinese-labs#9 | nvidia#14 |
| scaling.rl-compute-scaling | deepmind#12 | openai#16, chinese-labs#22 |
| inf.verifier-guided-search | deepmind#14 | openai#15 |
| arch.attention.kv-compression-gqa-mla | deepmind#3 | chinese-labs#15 |
| pt.distillation | deepmind#8 | chinese-labs#12 |
| arch.mixers.linear-time-hybrids | nvidia#0 | chinese-labs#4, deepmind#6 |
| opt.muon-orthogonalised-updates | nvidia#12 | chinese-labs#14 |
| arch.context.long-context-design | nvidia#16 | deepmind#5 |
| sys.quantisation-block-scaling | nvidia#3 | chinese-labs#19, deepmind#28 |
| pt.rlhf-ppo | nvidia#8 | chinese-labs#25, deepmind#10 |

## New nodes

| Node | From | Parent (changed?) | Notes |
|---|---|---|---|
| rl.train-inference-mismatch-correction | chinese-labs#0 + nvidia#5 | pt.rlvr (proposed rl.grpo-critic-free / pt.rlvr) | One node covers sampler-trainer mismatch and asynchronous staleness. Every major open lab publishes a correction (DeepSeek, Zhipu, MiniMax, Qwen, Moonshot, NVIDIA). |
| arch.objective.multi-token-prediction | chinese-labs#1 + nvidia#6 | B2, plus an edge to sys.inference-mechanics-economics (proposed arch.objective.autoregressive-next-token, which was also a prerequisite: a cycle) | B1 exclusion "Multi-token prediction and distillation as separate nodes" removed. Gemma 4 uses a separate drafter instead; DeepSeek-V4 has MTP modules with no drafting mention. |
| pt.on-policy-distillation | chinese-labs#2 + nvidia#4 | B6 (proposed pt.distillation, also a prerequisite) | Users: Thinking Machines, Qwen3, DeepSeek-V4, GLM-5, MiMo-V2-Flash, Nemotron 3 Ultra/3.5. The note records the disagreement over full-logit vs sampled-token objectives. |
| pt.weight-averaging-merging | deepmind#11 | B6, plus an edge to B3 | Field-wide, wider than proposed (see "overturned"). B3 exclusion "Checkpoint (Polyak) averaging and weight EMA" removed. |
| inf.evolutionary-program-search | deepmind#17 | B8 (proposed pt.inference-time-compute, now a prerequisite) | It applies inference-time compute; it does not found it. Used by Google, NVIDIA (AVO), Microsoft (ThetaEvolve), Shanghai AI Lab, Sakana. OpenEvolve dropped as a source (community post). |

## Claims overturned or corrected

- **deepmind#11:** the auditor said "2026 reports read do not mention it either way". Wrong: Nemotron 3 Super and Ultra
  take the final checkpoint from a merge window, and Olmo 3, Command A and Ling 2.0 merge. The node is wider than the
  proposed two-lab case.
- **nvidia#8 (supersedes pt.rlhf-ppo):** downgraded to confirming "declining". ByteDance Seed still trains PPO with a
  value model (Seed1.5-Thinking, VAPO), so the solver is not superseded field-wide.
- **nvidia#9:** HelpSteer3's 82.4% / 73.7% are Bradley-Terry RM scores, not generative (GenRM: 84.2% / 75.1%), and its
  policies were trained with BT RMs. This feeds pt.learned-reward-models' note: scalar RMs are not gone.
- **nvidia#12:** "Muon adoption is not disputed" (the existing note) is overturned: NVIDIA, Xiaomi (309B) and Ant (1T) use AdamW at
  frontier scale.
- **nvidia#1:** "FP4 pretraining claimed in no frontier report" (the existing note) is out of date. It is production at NVIDIA only.
- **chinese-labs#9 / nvidia#14:** "practice has converged on WSD" (the existing note) is softened: GLM-4.5 chose cosine.
- **anthropic#11:** the Fable 5 constitution graders are evaluation graders, not stated to be used in training.
- **deepmind#5:** "Gemma 4 has no context-extension stage" is overreach. Its pretraining is "similar" to Gemma 3's, which
  had one.
- **chinese-labs#2:** Qwen3's "1/10 of GPU hours" and Table 21 are two different comparisons, and neither is in sec. 4.5.

## Every accept-modified, with its reason

- **anthropic#11** `pt.rlaif-constitutional` (contests): The note 'only the 2022 method is published' is outdated: Anthropic has described its 2025-26 changes to safety training data. The Fable 5 constitution graders are dropped as evidence: the card presents them as evaluation graders and does not say they were used in training.
- **anthropic#18** `scaling.loss-to-capability` (contests): Accepted as evidence for the 'loss does not track capability' side at the frontier, labelled as an opinion piece with internal numbers. The index is Anthropic's AECI, not ECI.
- **openai#11** `pt.reward-hacking` (confirms): Confirms the node with evidence from frontier checkpoints. Fixes: the paper's authors are mostly from Apollo, and the Astra card's latest revision is 30 Oct 2026, not 22 Sep.
- **chinese-labs#0** `rl.train-inference-mismatch-correction` (missing): Accepted as one node merged with nvidia#5: every major open lab now publishes a correction for the sampler-trainer gap. Parent changed from rl.grpo-critic-free to pt.rlvr to keep the graph acyclic. The definition also covers asynchronous staleness (from nvidia#5).
- **chinese-labs#1** `arch.objective.multi-token-prediction` (missing): Accepted as one node merged with nvidia#6 (which proposed sys.mtp-native-drafting). The proposed parent arch.objective.autoregressive-next-token was also a prerequisite, which is a cycle, so the node now feeds B2 and sys.inference-mechanics-economics. The B1 exclusion of MTP as 'too small to stand alone' is removed.
- **chinese-labs#2** `pt.on-policy-distillation` (missing): Accepted as one node merged with nvidia#4; used by at least six groups. Parent changed from pt.distillation (also a prerequisite) to B6. Fix: Qwen3's '1/10 of the GPU hours' and Table 21 are two different comparisons, and neither is in sec. 4.5.
- **chinese-labs#6** `pt.learned-reward-models` (contests): Primary for this node (deepmind#9 merged). Not a supersession: scalar Bradley-Terry RMs still train policies at NVIDIA (HelpSteer3) and Gemma 3 uses weight-averaged RMs. The note now records the move to generative RMs in Chinese open recipes. Fix: DeepSeek-GRM's 'beats training-time scaling' means beating larger RM models.
- **chinese-labs#7** `rl.kl-regularised-rl` (contests): Status stays current because the objective defines RLHF and DPO. The note now records that reasoning RL often drops the reference anchor, a trend wider than these labs (DAPO, Magistral, Olmo 3) but not universal (DeepSeek-V3.2, ProRL keep it). Fix: K2.5's penalty is to the old policy, and its objective departs from k1.5's.
- **chinese-labs#9** `opt.lr-schedules-warmup` (contests): Primary for this node (nvidia#14 merged). 'Converged' is softened: GLM-4.5 chose cosine decay, and merging is used in place of decay at some labs. Fix: GLM-4.5's actual words are that WSD models scored worse on general benchmarks, which it read as underfitting in the stable stage.
- **chinese-labs#10** `rl.grpo-critic-free` (confirms): Confirmed and the variants are named. Counter-evidence added: ByteDance Seed still uses value-based PPO, so 'default' is not 'universal'.
- **chinese-labs#11** `rl.value-functions-td` (confirms): Adds the 2025-26 open labs to the 'dropped' side, but absence is inferred from silence and ByteDance Seed still trains a critic. Status stays contested.
- **chinese-labs#14** `opt.muon-orthogonalised-updates` (confirms): Merged into nvidia#12. Adds GLM-4.5 and K2.5 to adoption. Fix: QK-Clip is stated for K2 only, not re-stated for K2.5.
- **chinese-labs#16** `arch.attention.sparse-windowed-attention` (confirms): Primary for this node (deepmind#1 merged). Adds primary DSA sources and MiniMax's negative sliding-window result. Fix: GLM-5's indexer-only warm-up was a GLM-4.7-Flash experiment, and its 1.5-2x figure is general DSA commentary.
- **chinese-labs#17** `arch.stability.attention-logit-control` (confirms): Primary for this node (deepmind#2 merged). The note adds Qwen's attention-output gating and Gemma's move from soft-capping to QK-norm. The definition is not changed.
- **chinese-labs#18** `sys.speculative-decoding` (confirms): Primary for this node (deepmind#27, nvidia#7 merged). The note now says drafts in open flagships usually come from the model's own MTP heads, pointing to the new MTP node.
- **chinese-labs#20** `pt.rl-environments` (confirms): 'Largely unpublished' no longer holds for open labs. Fixes: the 85,000-prompt total is from sec. 1, MiniMax's code-review tasks are not Docker environments, and DSec is described as a single cluster.
- **chinese-labs#23** `pt.llm-judges` (confirms): Primary for this node (nvidia#9 merged). Generative judges trained by RL are now a reward component at DeepSeek, MiniMax and NVIDIA. The note records the lab-reported reason (larger policies hack weaker RMs).
- **deepmind#0** `arch.moe.sparse-mixture-of-experts` (confirms): Confirmed with Google's flagship and a small open MoE. Fix: Gemma 4 26B-A4B is 25.2B total per the model card and 26B per the technical report.
- **deepmind#1** `arch.attention.sparse-windowed-attention` (confirms): Merged into chinese-labs#16. Primary Gemma sources replace the Raschka secondary. Fixes: the 1024-token span is in Gemma 3 sec. 1, and the 60%-to-under-15% memory figure is for a 1:3 configuration on the 2B model, not 5:1.
- **deepmind#3** `arch.attention.kv-compression-gqa-mla` (confirms): Primary for this node (chinese-labs#15 merged). The note names Gemma 4's cross-layer KV sharing and key-as-value reuse as further routes, seen at one lab so far. The definition is left unchanged.
- **deepmind#4** `arch.position.rope` (confirms): Confirms partial RoPE with a second lab. The note also takes NVIDIA's Nemotron 3 attention layers, which use no positional encoding (from nvidia#16).
- **deepmind#5** `arch.context.long-context-design` (contests): Merged into nvidia#16. Gemma 3's positional interpolation is kept; the claim that Gemma 4 has no extension stage is rejected as overreach, since its pretraining is 'similar' to Gemma 3's, which had one.
- **deepmind#7** `arch.objective.autoregressive-next-token` (confirms): Confirmed; the note now points to the new MTP node. Fix: the DiffusionGemma wording is paraphrased, and Gemini Diffusion's status rests on a snippet.
- **deepmind#8** `pt.distillation` (confirms): Primary for this node (chinese-labs#12 merged). The definition now covers distillation of teacher logits during pretraining, which Google uses for every small model, and points to the new on-policy node.
- **deepmind#11** `pt.weight-averaging-merging` (missing): Accepted: weight averaging is field-wide, broader than the two labs proposed. The auditor's 'no 2026 report mentions it' is overturned by Nemotron 3 Super and Ultra, Olmo 3, Command A and Ling 2.0. The B3 exclusion of checkpoint averaging as 'one line in one report' is removed, and the node also feeds B3.
- **deepmind#12** `scaling.rl-compute-scaling` (confirms): Primary for this node (chinese-labs#22, openai#16 merged). The note now separates the one fitted study from qualitative and budget-share confirmations by labs.
- **deepmind#14** `inf.verifier-guided-search` (contests): Primary for this node (openai#15 merged). Status changes from contested to declining: frontier informal systems at Google and OpenAI report whole-solution verify-and-revise, parallel candidates or learned long reasoning, not step-level verifier search. Fix: Aletheia's subagents are orchestrated Gemini calls with an attempt limit and tool use.
- **deepmind#15** `rl.mcts-alphazero` (contests): Status stays contested: Google's informal maths moved away from search plus Lean, but DeepMind still develops AlphaProof and says verified formal reasoning will become 'invaluable'. The note is recast.
- **deepmind#17** `inf.evolutionary-program-search` (missing): Accepted: used beyond one lab (Google AlphaEvolve, generally available on Google Cloud; NVIDIA AVO; Microsoft ThetaEvolve; Shanghai AI Lab Kernel-Smith; Sakana ShinkaEvolve). Parent changed from pt.inference-time-compute to B8, with inference-time compute as a prerequisite, because it applies that idea rather than founding it. OpenEvolve is dropped as a source (a community post).
- **deepmind#28** `sys.quantisation-block-scaling` (confirms): Merged into nvidia#3. Gemma 3 QAT is kept; the Gemma 4 evidence describes quantised formats but no QAT procedure, so it is not cited as QAT.
- **deepmind#30** `opt.hyperparameter-scaling-transfer` (confirms): The note is accurate; the paper is added as evidence. Fix: the authors are from Google DeepMind and MIT, not DeepMind alone.
- **nvidia#0** `arch.mixers.linear-time-hybrids` (contests): Primary for this node (chinese-labs#4, deepmind#6 merged). Status stays contested; the note adds NVIDIA's flagship hybrids and MiniMax's reversion, so the split now runs inside labs. Fixes: 2.34x/1.90x are for Super only, against Qwen3.5 122B-A10B; Ultra trails on prefill-heavy loads.
- **nvidia#1** `sys.low-precision-numerics` (contests): The note's 'claimed in no frontier pretraining report' is out of date: NVIDIA pretrained 120B and 550B models in NVFP4. Status stays current; FP4 pretraining is recorded as production at one lab only. Fix: the 'largest-scale demonstration' claim is qualified 'to our knowledge' in the source.
- **nvidia#2** `sys.mixed-precision-training` (contests): Accepted: sub-BF16 GEMMs are now in released models from two labs, so 'BF16 is the default' needs qualifying. The request to reconcile the alias node is dropped: opt.low-precision-training already resolves to this node in aliases.json.
- **nvidia#3** `sys.quantisation-block-scaling` (confirms): Primary for this node (chinese-labs#19, deepmind#28 merged). The note adds quantisation-aware distillation and the QAT routes of Google and Moonshot. Fixes: the 1024 GPU-hours is per 100 iterations, and the 99.62% figure appears as 99.52% in the conclusion.
- **nvidia#4** `pt.on-policy-distillation` (missing): Merged into chinese-labs#2; the node definition joins both proposals. The new_node is repeated here because merged entries are applied before primaries. Fix: logit matching underperformed only in preliminary experiments on some agentic benchmarks, and the authors say it should not be read as fundamentally ineffective.
- **nvidia#5** `rl.train-inference-mismatch-correction` (missing): Merged into chinese-labs#0 under its id (this proposal's rl.async-rl-off-policy-correction is not created); its asynchronous-staleness content is folded into the definition. The new_node is repeated here because merged entries are applied first.
- **nvidia#6** `arch.objective.multi-token-prediction` (missing): Merged into chinese-labs#1 under arch.objective.multi-token-prediction (sys.mtp-native-drafting is not created). Fixes: 'MTP healing' is an NLL stage, not RL; hidden-state mixing is Super-only; the 21.8% gain is under probabilistic sampling (10.1% greedy).
- **nvidia#8** `pt.rlhf-ppo` (supersedes): Primary for this node (chinese-labs#25, deepmind#10 merged). Downgraded from 'supersedes' to confirming 'declining': ByteDance Seed still trains PPO with a value model, and the node is kept for the objective. Fix: NVIDIA's GenRM is used throughout multi-environment RL too, not only in a final RLHF stage.
- **nvidia#9** `pt.llm-judges` (confirms): Merged into chinese-labs#23. The Ultra quote is kept. Fix: HelpSteer3's 82.4% / 73.7% are Bradley-Terry RM scores (GenRMs: 84.2% / 75.1%), and its policies were trained with BT RMs.
- **nvidia#11** `pt.rlvr` (contests): ProRL is accepted as evidence on the 'adds' side, with its limits (1.5B, authors' evaluation, narrowing where the base is already strong). The Ultra MOPD data point is dropped: it concerns distillation, not RLVR.
- **nvidia#12** `opt.muon-orthogonalised-updates` (contests): Primary for this node (chinese-labs#14 merged). 'Adoption is not disputed' is wrong: NVIDIA, Xiaomi and Ant train at frontier scale with AdamW. Status stays contested.
- **nvidia#14** `opt.lr-schedules-warmup` (confirms): Merged into chinese-labs#9, which softens 'converged'. Fix: the merge-vs-decay comparison was run on Nemotron 3 Nano 30B-A3B, not Super.
- **nvidia#16** `arch.context.long-context-design` (contests): Primary for this node (deepmind#5 merged). Adds two routes: NoPE hybrids extended by plain continued pretraining, and windowing plus partial RoPE. Fix: RULER 71.0 at 1M is the base model; post-trained Super scores 91.64.
- **nvidia#17** `arch.moe.routing-load-balancing` (confirms): Adds NVIDIA's combination as another data point for 'no convergence'. Fix: the MaxVio-instability link is a correlation the report hedges.
- **nvidia#23** `data.quality-filtering` (confirms): Confirms model-based filtering and adds a counterpoint inside it: aggressive cutoffs cost too many unique tokens for long horizons.

## Rejections

None. Several individual claims were dropped inside accepted entries: the Fable 5 graders as training evidence
(anthropic#11), Ultra's MOPD passage as RLVR evidence (nvidia#11), Gemma 4 as a QAT source (deepmind#28), OpenEvolve
as a source (deepmind#17), and the alias-reconciliation request (nvidia#2), which is moot because `opt.low-precision-training`
already resolves to `sys.mixed-precision-training`.

## What could not be checked

- Nebius (cited by chinese-labs#13) returns 404. That proposal is deferred and was not used here.
- ShinkaEvolve's ICLR 2026 acceptance is from a search snippet only.
- The NeurIPS 2025 rollout-training mismatch poster (nvidia#5 e4) was checked from its abstract only and stays tagged `snippet`.
- That Kimi K2 and DeepSeek-V4 use WSD-like schedules (chinese-labs#9) was not checked. It is not used in the new note.
- PRM absence (Q2), critic absence for most open labs (chinese-labs#11, #25) and the no-PRM reading behind the
  verifier-guided-search downgrade rest on silence in the reports, not on explicit statements.
- Closed labs (OpenAI, Anthropic, Google) do not disclose their RL solver, KL use or optimiser. Statements about "the field"
  cover published reports only.
- NVIDIA's throughput and NVFP4-parity figures, and Anthropic's AECI numbers, are self-reported.

## Open, and whose call

- Whether `inf.evolutionary-program-search` meets the "frontier capability depends on it" bar, or belongs folded into
  pt.inference-time-compute (the auditor raised this itself). Accepted here on multi-lab use; the graph owner decides.
- Whether `pt.process-vs-outcome-supervision` should move with `inf.verifier-guided-search` (now declining). It belongs to the
  deferred trio (openai#0, chinese-labs#5, nvidia#10).

