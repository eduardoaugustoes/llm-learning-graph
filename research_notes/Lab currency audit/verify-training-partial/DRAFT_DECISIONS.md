# Decisions the stopped training verifier had drafted (from its final report, 05/12/2026)

Source checks for all 77 proposals are in results.md beside this file (every source re-opened; Nebius page is 404).

Corrections found:
- openai#0: Pachocki's "not supervising the reasoning process" is about chain-of-thought content; PRMs not mentioned.
  "No process supervision other than length constraints and final answer grading" describes an experimental RL setup.
- anthropic#11: Fable 5 constitution graders are evaluation graders; not stated as used in training.
- nvidia#9: HelpSteer3 82.4% / 73.7% are Bradley-Terry RM scores, not generative.
- chinese-labs#2: Qwen3 "1/10 of the GPU hours" and Table 21 are two different comparisons; neither in sec. 4.5.
- chinese-labs#7: Kimi K2.5 objective "departs from" k1.5.
- chinese-labs#13: Nebius link dead; primary source https://x.com/Alibaba_Qwen/status/1947344511988076547 (21 Jul 2025).
- deepmind#5: overreach; Gemma 4 pretraining is "similar" to Gemma 3's, which had a context-extension stage.
- Scope: checkpoint-merge-vs-decay is a 30B model, not Super; RULER 71.0 at 1M is base (post-trained 91.6);
  2.34x/1.90x is Super only; DeepSeek-V4 FP4 is post-training QAT.

Counter-evidence:
- PPO with critic still used by ByteDance Seed (Seed1.5-Thinking, VAPO).
- PRMs as RL reward: absent in ~16 frontier/major open reports (absence by silence).
- KL to reference: dropped by DAPO, Magistral, Olmo 3, GLM-4.5/5, MiniMax-M1; kept by DeepSeek-V3.2, ProRL.
- Weight averaging/merging: Llama 3, Gemma 3, Olmo 3, Nemotron Nano 2 and 3, Command A, Ling 2.0.
- Evolutionary program search: AlphaEvolve (GA on Google Cloud Jul 2026), NVIDIA AVO, Microsoft ThetaEvolve.
- AdamW at frontier scale: NVIDIA, Xiaomi MiMo-V2-Flash (309B), Ant Ling 2.0 (1T).
- FP4 pretraining: only NVIDIA in production.
- On-policy distillation: Thinking Machines, Qwen3, DeepSeek-V4, GLM-5, MiMo-V2-Flash, Nemotron 3 Ultra.
- MTP as speculative drafter: DeepSeek, GLM, MiniMax, Qwen, NVIDIA, Xiaomi, Meituan, Gemma 4.

Drafted decisions:
- accept-modified, one merged node each: pt.on-policy-distillation (chinese-labs#2, nvidia#4; fed by pt.distillation, feeds B6);
  arch.objective.multi-token-prediction (chinese-labs#1, nvidia#6; feeds sys.inference-mechanics-economics and B2);
  rl.train-inference-mismatch-correction (chinese-labs#0, nvidia#5; feeds pt.rlvr). Proposed parents created cycles; these
  attachments keep the graph acyclic.
- pt.process-vs-outcome-supervision (openai#0, chinese-labs#5, nvidia#10): one decision, contested -> declining, recast note;
  OpenAI evidence reinterpreted (CoT content, not PRMs).
- pt.rlhf-ppo stays declining (not superseded): ByteDance still uses it.
- inf.verifier-guided-search: contested -> declining (DeepMind, OpenAI, DeepSeek-R1 evidence).
- Missing nodes weight averaging and evolutionary program search: decision not recorded before the stop.
