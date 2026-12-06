## g6 Gemma (23 claims: 15 CONFIRMED, 8 PARTIAL)
- dm0 e1 OK (card 25.2B; tech report says 26B total)
- dm1 e0 PARTIAL: 1024 span in sec 1 not 2; 5.2 memory figure is for 1:3 config on 2B, not 5:1. e1,e2 OK
- dm2 OK (Gemma3 sec2 "replace soft-capping ... with QK-norm"; Gemma4 QKNorm, no softcap)
- dm3 OK (KV share 20/35, 18/42; K=V in global layers except E2B/E4B)
- dm4 OK
- dm5 e0 OK; e1 PARTIAL/OVERREACH: Gemma4 sec 2.4 "similar pre-training as Gemma 3" (which had RoPE rescale stage) -> absence of extension stage not shown; RULER 32k/128k Table 9; MRCR in Table 5; MTOB ~256k
- dm6 e0 PARTIAL minor (no recurrent/linear layers confirmed)
- dm7 e0 PARTIAL paraphrase (high-QPS cloud: diminishing returns, higher cost); e1 OK experimental demo, no GA found
- dm8 OK; dm9 e1 OK (cites WARM paper); dm10 OK, e1 sec "3 Instruction Tuning" no algorithm named
- dm11 e1 OK; dm27 OK (sec 2.6 MTP drafter); dm28 e0 OK ("typically 5,000"); e1 PARTIAL no QAT procedure described in Gemma4 2.5
- dm29 OK
## g1 Nemotron Ultra PDF + 3.5 (2610.38095) (28: 22 OK, 6 PARTIAL)
- nv0 e0 OK but Ultra trails on prefill-heavy (3.2x FLOPs penalty vs Qwen3.5, sec 5.1); e2 PARTIAL: 2.34x/1.90x are Super only, vs Qwen3.5 122B-A10B
- nv1 e0 OK ("To our knowledge" dropped); NVFP4 20T; BF16 switch did not fix divergence (~16T continuation)
- nv2 e2 OK; nv3 e2 PARTIAL: 1024 GPU-h per 100 iters; 99.62% in abstract/4.1 (conclusion says 99.52%)
- nv4 e0 OK (MOPD, >10 teachers, two iterations, reverse KL, PPO clip around proximal); e1 PARTIAL: logit-matching underperformed "in preliminary experiments ... on some agentic benchmarks", "should not be interpreted as fundamentally ineffective"; HLE in 3.3.4; e2 OK (frozen student snapshot)
- nv5 e2 OK (one-step off-policy, sec 3.6.1); e3 OK verbatim (router replay + FP32 LM head, >order of magnitude KL reduction)
- nv6 e0 OK; e3 PARTIAL (hidden-state mixing Super only; 21.8% under probabilistic sampling, 10.1% greedy)
- nv7 OK 2.89x DL=6; nv8 e1,e2 OK; nv9 OK verbatim; nv10 e1,e2 OK; nv11 e1 OK verbatim
- nv12 e1,e2 OK; nv13 e1 PARTIAL ("with a few adjustments"); nv14 e1 OK; nv15 OK; nv16 e2 OK; nv17 OK (max layer MaxVio, correlated hedge); nv18 e1 OK (author assertion); nv19 e1 OK (sec 5.2); nv20 OK
## g7 Gemini/DeepMind (25: 22 OK, 3 PARTIAL)
- dm0 e0 OK (Gemini 3 Pro sparse MoE; 3 Flash/3.1 Pro/3.5 Flash based on it); dm5 e2 OK 1M no method; dm6 e1 OK; dm9 e2 OK; dm13 e2 OK
- Gemini2.5: dm8 e1 OK (k-sparse, Flash and below); dm9 e0 OK; dm12 OK; dm13 e0 OK; dm25 OK; dm26 OK
- Llama3 dm11 e0 OK (3.4.3 Polyak averaging annealing; 4.1.5 averaging at RM/SFT/DPO stages); WARM OK; WARP OK
- IMO blog: dm13 e1 OK; dm14 e1 OK (absence); dm15 e0 OK (+ "verified reasoning in formal languages will become invaluable" cuts against)
- Aletheia: dm13 e3 OK (100x); dm14 e0 PARTIAL (subagents orchestrate multiple Gemini calls, attempt limit, uses tools); dm15 e1 OK
- AlphaEvolve blog+paper OK; ShinkaEvolve OK (ICLR 2026 via snippet only); OpenEvolve PARTIAL (community post by A. Sharma, "implementation")
- Everett dm30 PARTIAL minor (GDM+MIT)
## g5 MiniMax/Qwen (36: 34 OK-ish)
- cl0 e2 OK (FP32 LM head 0.9x->0.99x); cl4 e0,e1,e2,e4 OK (SWA better on retail/XBench/IFBench; degradation >32K)
- cl5 e4 PARTIAL (GenRM also for ground-truth STEM; no PRM by silence); cl5 e2 PARTIAL (r_process includes rewards for well-structured intermediate steps)
- cl6 e2 OK nuance; cl7 e2 OK verbatim; cl10 e1,e2 OK; cl22 e1 OK; cl25 e0 PARTIAL (no critic via GRPO inheritance)
- cl1 e2,e3,e4 OK; cl11 e0 PARTIAL (no value net by silence); cl15,16 e2 OK; cl16 e3 PARTIAL not verbatim; cl18 e1 OK; cl20 e1 PARTIAL (code review not Docker); cl20 e3 OK; cl17 e1 OK
- cl2 e1 PARTIAL: Qwen3 1/10 vs four-stage (sec 4 intro) and Table 21 (sec 4.7, OPD vs RL from same 8B ckpt, math+code: 17,920 vs 1,800 GPU-h) are different comparisons; not in 4.5
- cl13 e0,e1 OK; e4 Nebius 404 -> primary: https://x.com/Alibaba_Qwen/status/1947344511988076547 (21 Jul 2025) verbatim
## g4 DeepSeek etc (21: 17 OK, 4 PARTIAL)
- cl0 e0 OK (Keep Routing since V3-0324, off-policy seq masking negative adv, keep sampling mask); cl0 e3 OK (GSPO: GRPO needs Routing Replay for MoE; GSPO obviates it)
- cl7 e3 OK; cl12 e0 OK; cl16 e0 OK; cl20 e0 PARTIAL (85k quote is sec 1); cl22 e0 OK
- V4 arXiv 2606.19348 exists, submitted 26 Apr 2026 (HF mirror says 19 Jun); cl2 e0 OK (mixed RL replaced by OPD, >10 teachers, full-vocab logit distillation, reverse KL); cl6 e1 OK (+ "dispense with conventional scalar-based reward models"); cl10 e3 OK; cl13 e2 OK; cl20 e2 PARTIAL (single DSec cluster); cl23 e1 OK
- cl5 e0 PARTIAL: Qwen team paper; real wording "shift from process to outcome-based assessment"
- cl5 e1 OK DSMath-V2 (IMO 2025 + CMO 2024 gold, 118/120 Putnam with scaled test-time compute); cl23 e2 OK
- cl6 e0 PARTIAL: beat training-time scaling = model size scaling; cl23 e0 OK; cl17 e0 OK (gated attention)
## g8 OpenAI/Anthropic (16: 14 OK, 2 PARTIAL)
- an7 e0 OK (stage1 FNR lower: 6.6%/1.8%); e1 PARTIAL not verbatim ("LLM judges can change their labels when the label's downstream consequence ... conflicts with values the judge holds"); e2 OK
- an11 e0 OK; e1 OK verbatim but sec 6.3.2.2 these are EVALUATION graders ("concrete enough to serve as a direct training signal") - not stated used in training
- an18 OK (AECI not ECI; o3 loss 0.902)
- oa0 e0 OK verbatim but "process" = CoT content, PRMs never mentioned; "strived to maintain"; tool interactions supervised blur boundary
- oa0 e1 PARTIAL: no-process-supervision is a purpose-built experimental RL config on model A; tool-supervision comparison on model B (Terra); implies production RL has process supervision on tool use
- oa0 e2 OK; oa0 e3 OK; oa15 OK; oa11 e0 OK (mostly Apollo authors); e1 OK (sections 9.1.2.1 & 8.2.3; published 3 Sep, latest rev 30 Oct)
- oa14 e0 OK verbatim (+ brittle); e1 OK; oa16 OK verbatim
## g3 GLM/Kimi (29: 20 OK, 9 PARTIAL)
- cl0 e1 OK (GLM-5 4.1.2 double-sided masking, stale discard, IcePop beta=2, topk/frozen indexer); cl0 e4 OK (K2.5 log-ratio band regardless of adv sign; Eq.1 inconsistency)
- cl1 e1 OK (private prompt set); cl1 e0 OK
- cl2 e2 OK (GLM-5 3.5 cross-stage OPD, adv = sg log teacher/student; group size 1)
- cl7 e1 OK; cl7 e0 PARTIAL (not verbatim; curves on smaller model); cl7 e4 PARTIAL: K2.5 "departs from" K1.5 (token-level clipping); squared log-ratio penalty to old policy confirmed
- cl10 e4 OK; cl15 e2 OK (+MLA decode cost); cl15 e1 OK; cl16 e1 PARTIAL (indexer-only warmup is GLM-4.7-Flash expt; 1.5-2x general DSA commentary)
- cl18 e0 OK; cl25 e1 OK; cl4 e5 OK (K2.5 on K2; no mention of Kimi Linear); cl4 e3 OK (Kimi Linear is KDA/MLA hybrid)
- cl11 e1 OK; cl13 e3 OK (budget only when accuracy > threshold); cl14 e1 PARTIAL (QK-Clip stated for K2 only, sec 4.1); cl14 e0 OK
- cl5 e3 PARTIAL (sec 3.3.2 agentic: "Outcome Supervision with Process Action Format Penalty")
- cl9 e0 PARTIAL quote not verbatim: "models trained with WSD perform worse on general benchmarks (SimpleQA, MMLU), indicating underfitting in the stable stage"
- cl12 e1 OK; cl17 e2 OK; cl19 e1 OK; cl19 e0 OK (INT4 weight-only QAT MoE)
## g2 NVIDIA other (34: 24 OK, 10 PARTIAL)
- WP 2512.20856: nv0 e1 OK; nv1 e2 PARTIAL (40% on Nano); nv5 e0 OK; nv6 e2 OK; nv16 e0 OK; nv18 e0 OK; nv24 e0 OK
- Nemotron-H v4: nv0 e3 OK (3x best case 8B @65k; 56B 2.4x); nv2 e0 OK (first/last 4 layers BF16)
- Super 2604.12374: nv1 e1 OK; nv3 e1 OK; nv5 e1 OK; nv6 e1 PARTIAL (MTP healing is NLL stage, not RL); nv8 e0 PARTIAL (GenRM used throughout multi-env RL too; no KL/critic absent confirmed); nv10 e0 OK (no PRM by grep); nv12/13 OK; nv14 e0 PARTIAL (merge-vs-decay on Nano 30B-A3B); nv16 e1 PARTIAL (RULER base model; post-trained 91.64 @1M); nv17 OK; nv22 e1 OK; nv24 e1 OK
- Nano2 nv2 e1 OK (DeepSeek blockwise FP8); QAD nv3 e0 OK (QAT can match for single-stage)
- TM blog nv4 e3 OK; neurips nv5 e4 OK from abstract: Yao, Liu, Zhang, Dong, Shang, Gao; OPT 2025 workshop poster, openreview xsonlP8DRV; TIS fix
- HelpSteer3 nv9 e1 PARTIAL/WRONG: 82.4/73.7 are Bradley-Terry RMs; GenRMs 84.2/75.1; policy RLOO with BT RMs; GenRMs "much less practical for RLHF"
- ProRL nv11 e0 OK (+ narrowing where base already strong)
- Megatron nv19 e0 OK (256 GPUs MXFP8); Nemotron-CC nv22/23 OK
## g9 counter-evidence (summary)
Q1 PPO+critic: ByteDance Seed1.5-Thinking (2504.13914 sec 4.2, value-pretraining, PPO), VAPO 2504.05118. Critic-free: Magistral 2506.10910, Olmo 3 2512.13961, DS-V3.2, MiniMax-M1. Llama 4/OpenAI/Anthropic undisclosed. Agentic critic: SWEET-RL 2503.15478 (Meta FAIR+Berkeley).
Q2 PRM as RL reward: none in ~16 reports grepped (Olmo3, DS-V3.2, V4, DSMath-V2, Qwen3, Kimi K2, MiniMax-M1, GLM-4.5/5, MiMo-V2-Flash, Ling 2.0, LongCat, Trinity, gpt-oss, Nemotron 3 Super/Ultra) -> absent by silence; ReasonFlux-PRM 2506.18896 academic.
Q3 KL kept: DS-V3.2, ProRL. Dropped: DAPO 2503.14476, Magistral ("remove the KL penalty entirely"), Olmo 3 ("as a common practice"), GLM-4.5, GLM-5, MiniMax-M1.
Q4 merging: Olmo 3 (multiple merges), Nemotron Nano 2 (linear interp), Nemotron 3 Super sec 2.5 / Ultra sec 2.4 (final ckpt from merge window), Cohere Command A 2504.00698, Ling 2.0 2510.22115 (WSM replaces LR decay), ByteDance 2505.12082. Avoided: DS-V4 OPD (sec 5.1.2), MiMo-V2-Flash.
Q5 evo search: NVIDIA AVO 2603.24517; Microsoft ThetaEvolve 2511.23473 (ICML 2026); Shanghai AI Lab Kernel-Smith 2603.28342; AlphaEvolve GA on Google Cloud 9 Jul 2026.
Q6 FP4 pretrain: only NVIDIA in production; AMD+PSU MXFP4 8B (2605.09825), Graphcore emulated 8B 190B tok (2609.02846); DS-V4 FP4 is post-training QAT.
Q7 AdamW at scale: Xiaomi MiMo-V2-Flash 309B/27T (2601.02780), Ant Ling 2.0 1T (2510.22115); Trinity confirmed Muon hidden + AdamW emb.
Q8 OPD: TM, Qwen3, DS-V4, GLM-5, MiMo-V2-Flash (MOPD reverse KL, 2601.02780 sec 4.1), Nemotron 3 Ultra.
Q9 MTP drafting: GLM-4.5, GLM-5, MiMo-V2-Flash (3.6 accept, 2.6x), LongCat-Flash (2509.01322, >90%), Nemotron 3, Qwen3-Next, Gemma 4 (separate 4-layer drafter); DS-V4 has MTP modules, no drafting mention.
