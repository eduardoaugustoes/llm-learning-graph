# Lab currency audit: NVIDIA

Audit date: 2026-12-05. The proposals are in `proposals_nvidia.json`: 25 in total (14 confirms, 7 contests, 3 missing, 1 supersedes). Every node id in them was checked against the subgraph files and `aliases.json`. All of them are canonical. `opt.low-precision-training` is an alias, so that proposal is filed under its canonical node, `sys.mixed-precision-training`.

## Publications reviewed

The tag shows how I read each one:

- **fetched**: I read the page or the PDF text myself.
- **abstract**: I read only the arXiv abstract page.

| Date | Publication | How read |
|---|---|---|
| Jun 2024 | Nemotron-4 340B Technical Report (2406.11704) | abstract. Only the claim that ">98% of alignment data is synthetic" was verified. Its DPO/RPO details were **not** verified, so I did not use them. |
| Dec 2024 (v2 May 2025) | Nemotron-CC (2412.02595) | abstract |
| Apr 2025 (v4 Sep 2025) | Nemotron-H (2504.03624) | abstract |
| May 2025 | ProRL (2505.24864) | abstract |
| May 2025 (v2 Oct 2025) | HelpSteer3-Preference (2505.11475) | abstract |
| Aug/Sep 2025 | Nemotron Nano 2 (2508.14444) | abstract |
| 23 Dec 2025 | Nemotron 3 Nano (2512.20848) | abstract |
| 24 Dec 2025 | Nemotron 3 white paper (2512.20856v1) | fetched (HTML, full) |
| Jan 2026 (v3 Mar 2026) | Quantization-Aware Distillation for NVFP4 (2601.20088) | abstract |
| Mar 2026 | Scalable Training of MoE Models with Megatron Core (2603.07685) | abstract |
| Apr 2026 | Nemotron 3 Super technical report (2604.12374) | fetched (HTML, about the first 200K of 215K characters) |
| 9 Jun 2026 | Nemotron 3 Ultra technical report (research.nvidia.com PDF) | fetched. I extracted the PDF text with pdftotext and read the sections on architecture, NVFP4, hyperparameters, long context, stability, RLVR, MOPD, GenRM and serving. |
| 28 Oct 2026 | Nemotron 3.5 Super and Lightning (2610.38095) | fetched. I extracted the PDF text and read the sections on MTP, distillation, RL, MOPD and QAD. |
| Oct 2025 (non-NVIDIA, used as corroboration) | Thinking Machines, "On-Policy Distillation" | fetched |
| 2025 (non-NVIDIA) | "On the Rollout-Training Mismatch in Modern RL Systems" (NeurIPS 2025) | **snippet** only |

## What I checked against the graph, and what the reports show

**Superseded (strict reading).** Only one proposal: the PPO-with-critic solver in `pt.rlhf-ppo`.

- NVIDIA runs its preference stage as asynchronous GRPO against a pairwise generative reward model (GenRM). This is true for Super, Ultra and 3.5.
- None of the Nemotron 3 reports I read mentions a critic or DPO.
- The node is already `declining`, so this proposal strengthens an existing judgement rather than overturning one.

I did not file a supersedes for `pt.learned-reward-models` (Bradley-Terry scalar heads). Only one lab is evidenced as having moved away from them. Instead, I put this inside the `pt.llm-judges` confirm as a suggested qualification.

**Notes that are now out of date.** These are filed as contests:

- **`sys.low-precision-numerics`**: the note says FP4 pretraining is "claimed in no frontier pretraining report". That no longer holds:
  - Super (120B, 25T tokens) and Ultra (550B, 20T tokens) were both pretrained in native NVFP4.
  - Ultra reports a relative train-loss gap to BF16 below 0.4%.
  - This is still only NVIDIA, the lab that sells the FP4 hardware.
- **`opt.low-precision-training`** (an alias of `sys.mixed-precision-training`): the note says "BF16 is the settled default". Since 2025, NVIDIA has trained in FP8 (Nemotron-H 56B; Nano 2, 20T tokens) and then in NVFP4.
- **`opt.muon-orthogonalised-updates`**: the note says adoption is "not disputed". NVIDIA's 120B and 550B runs use AdamW, and Muon is not mentioned anywhere.
- **`arch.mixers.linear-time-hybrids`**: NVIDIA's whole flagship line, up to 550B-A55B, is a Mamba-2 hybrid. This shifts the balance toward "frontier ingredient". The throughput claims (1.6–5.9x) are self-reported, and the comparators NVIDIA cites (DeepSeek, Kimi, GLM) are still attention-only.
- **`arch.context.long-context-design`**: Nemotron 3 shows a third route. Its attention layers use no positional encoding (NoPE), and it reaches 1M tokens by plain continued pretraining at that length, with no RoPE rescaling.

**Missing from the graph.** Three new nodes, each with definition, parent, prerequisites, competence check and learning sources:

1. **`pt.on-policy-distillation`** (single- and multi-teacher; NVIDIA's version is called MOPD). The student generates its own rollouts and is trained on the teacher's per-token log-probabilities by minimising reverse KL.
   - It is a main post-training stage in Ultra and in 3.5 Super. In Ultra it is how a redesigned pipeline consolidates its RL-trained specialist teachers into one student.
   - It is also used outside NVIDIA: Qwen3, per the Thinking Machines post.
   - `pt.distillation` does not cover the on-policy form or its failure mode: it is weak when the student rarely samples the teacher's reasoning paths.
2. **`rl.async-rl-off-policy-correction`**. Open RL recipes now run rollouts and training concurrently, which makes nominally on-policy training off-policy. The corrections are:
   - bounded staleness (e.g. one step);
   - masked or truncated importance sampling between the trainer's and the rollout engine's log-probs;
   - a decoupled proximal policy as the trust-region centre;
   - router replay for MoE models, and an FP32 LM head.

   The non-NVIDIA corroboration for this node is snippet-only.
3. **`sys.mtp-native-drafting`**. This reverses a B1 exclusion ("multi-token prediction too small to stand alone"). MTP heads are now:
   - trained during pretraining;
   - re-tuned on on-policy outputs after RL ("MTP healing" or "MTP boosting");
   - used to speed up RL rollouts;
   - shipped as the speculative-decoding drafter. Ultra reports a 2.89x speedup at draft length 6.

   DeepSeek-V3/V4 also use MTP; they are already cited in the graph.

**Confirms with newer sources:**

- Quantisation with block scaling: adds QAD (quantization-aware distillation) and NVFP4 post-training quantisation results.
- Speculative decoding.
- Prefill/decode split: disaggregation gives about 10% on prefill-heavy loads, and hybrid models must also transfer the Mamba state.
- Expert parallelism: Megatron Core MoE.
- Rollout infrastructure: NeMo Gym and NeMo RL now publish what the node says is unpublished.
- MoE routing and load balancing, and LatentMoE under `arch.lowrank.low-rank-projection`.
- AdamW, the WSD learning-rate schedule, and training stability: Ultra's divergence at 11T tokens was not fixed by switching to BF16.
- Rephrasing and quality filtering: Nemotron-CC.
- Thinking budgets.

**Contested nodes whose balance changes:**

- **`pt.process-vs-outcome-supervision`**: NVIDIA uses outcome rewards only, with no process reward models. Dense per-token signal now comes from teacher log-probabilities in on-policy distillation.
- **`pt.rlvr`**: ProRL supports the "RL adds capability" side (pass@k gains beyond the base model), but the evidence is at 1.5B parameters only. Ultra's MOPD limitations section points the other way, toward reweighting what the student can already sample.

## Considered and not proposed

- **Minitron / MiniPuzzle pruning combined with distillation.** NVIDIA used it for Nemotron-H 47B and Nano 2 9B. But the 2026 flagships are trained directly rather than pruned: 3.5 Lightning is initialised from Nano 3 Base and distilled. Pruning shows up only in the MTP-head initialisation. One lab, and not in its current main line, so B7's exclusion of pruning stands.
- **RLP (reinforcement as a pretraining objective, ICLR 2026).** I read only a search snippet, and I found no Nemotron 3 or 3.5 report that uses it. Not current by the brief's definition.
- **PivotRL** (turn-level RL on SFT expert trajectories, used in Ultra's agentic training). Single lab, and I did not read the primary paper. Worth revisiting if other labs adopt it.
- **Checkpoint merging as a replacement for LR decay.** Super found merging no better than decay at 1T–1.5T horizons. I folded this into the learning-rate schedule confirm rather than proposing a node.
- **Dynamo and TensorRT-LLM.** Dynamo is already a source on `sys.batching-serving-scheduling`. Ultra benchmarks with TRT-LLM and vLLM, but these are tools, not concepts the graph is missing.

## Could not access or only partially read

- **Nemotron 3 Super HTML**: the last ~15K characters (appendices) were not read.
- **Ultra and 3.5 PDFs**: read through extracted text. Figures and tables (e.g. the layer-pattern figures, Table 5 of MOPD results) did not come through cleanly, so I did not cite their numbers.
- **2024 Nemotron-4 340B alignment details (DPO/RPO)**: abstract only, so I made no claim about them.
- **Non-NVIDIA evidence on train/inference mismatch**: snippet only, and author attribution was inconsistent across sources. Verify before the `rl.async-rl-off-policy-correction` node is accepted.

## Self-check

**NVIDIA self-report bias.** Every throughput, "on-par accuracy" and FP4 loss-gap claim is NVIDIA measuring on NVIDIA hardware and software. Where a claim would change a node's status, I filed it as a contest, not a supersedes. Each such proposal names the labs that do the opposite.

**Scale of the ProRL evidence.** ProRL is a 1.5B-parameter result and should not be weighted like a frontier run.
