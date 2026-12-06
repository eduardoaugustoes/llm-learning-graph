# Currency audit: Chinese labs (DeepSeek, Qwen, Moonshot, Zhipu, MiniMax)

Proposals: `proposals_chinese-labs.json`. That file has 26 entries: 4 missing, 6 contests, 16 confirms and 0 supersedes.

## Publications reviewed

"Fetched" means the page was read with WebFetch. For arXiv abstract pages, only the abstract was read. "HTML" means the full HTML was read up to about 100k characters.

| Lab | Publication | Date | Read |
|---|---|---|---|
| DeepSeek | DeepSeek-V3.2 (arXiv 2512.02556, HTML) | 2 Dec 2025 | fetched, sec. 2-4 |
| DeepSeek | DeepSeek-V4 (HF papers mirror of 2606.19348), post-training part incl. second half | 2026 | fetched |
| DeepSeek | DeepSeekMath-V2 (2511.22570) | 27 Nov 2025 | abstract |
| DeepSeek | DeepSeek-Prover-V2 (2504.21801) | 30 Apr 2025 | abstract |
| DeepSeek | Inference-Time Scaling for Generalist Reward Modeling / DeepSeek-GRM (2504.02495) | 3 Apr 2025 | abstract |
| Qwen | Qwen3 Technical Report (HTML), sec. 4.3 and 4.5 | May 2025 | fetched |
| Qwen | GSPO (2507.18071) | 24 Jul 2025 | abstract |
| Qwen | Gated Attention for LLMs (2505.06708) | 10 May 2025 | abstract |
| Qwen | The Lessons of Developing PRMs (2501.07301) | 13 Jan 2025 | abstract |
| Qwen | Qwen3-Next-80B-A3B-Instruct model card | Sep 2025 | fetched |
| Qwen | Qwen3-235B-A22B-Instruct-2507 model card; QwenLM/Qwen3 GitHub README | Jul 2025 | fetched |
| Qwen | Qwen3.5-397B-A17B model card | Feb 2026 | fetched |
| Moonshot | Kimi K2.5 tech report (2602.02276, HTML, first 100k chars) | 2 Feb 2026 | fetched |
| Moonshot | Kimi Linear (2510.26692) | 30 Oct 2025 | abstract |
| Moonshot | Kimi-K2-Thinking model card | Nov 2025 | fetched |
| Zhipu | GLM-4.5 (2508.06471, HTML) | 8 Aug 2025 | fetched |
| Zhipu | GLM-5 (2602.15763v2, HTML, first 100k chars) | Feb 2026 | fetched |
| MiniMax | MiniMax-M1 (2506.13585, HTML) | Jun 2025 | fetched |
| MiniMax | "Why did M2 end up as a full attention model?" (HF blog) | 30 Oct 2025 | fetched |
| MiniMax | The MiniMax-M2 Series (2605.26494v2, HTML, first 100k chars) | May 2026, revised Jul 2026 | fetched |
| (secondary) | Raschka, MiniMax M2 technical report notes | May 2026 | fetched; used only to cross-check |

The graph already cited these and they were not re-read: DeepSeek-V3, R1, V2, the ISCA hardware paper (abstract), mHC, Kimi K2, Muon is Scalable, and the parts of GLM-5 and Qwen3 it already used.

## What I found

**Superseded: none.** I found no node that the field has stopped using, by the strict rule. The candidates and why I did not mark them:
- `pt.rlhf-ppo` is already marked declining. None of the five labs uses PPO with a learned critic. I proposed it as a confirms of the declining status.
- `rl.kl-regularised-rl`: most of these labs' reasoning-RL recipes drop the KL penalty to the reference model (GLM-4.5, GLM-5, CISPO). DeepSeek-V3.2 keeps it with a corrected estimator, and the objective still underlies DPO. I proposed it as contests.
- `pt.learned-reward-models`: for non-verifiable tasks, DeepSeek and MiniMax use generative reward models where a scalar Bradley-Terry head used to go. That is one region's recipes, not the whole field, so I proposed contests.
- `pt.process-vs-outcome-supervision`: no lab trains its policy with a step-level PRM. The live alternative is a verifier that judges the whole solution (DeepSeekMath-V2), so I proposed contests and suggested recasting the node.

**Missing nodes, all well-sourced across at least three of the five labs:**
1. `rl.train-inference-mismatch-correction`. Sampler and trainer compute different token probabilities, and MoE routing can differ between them. The fixes are importance-sampling masking or truncation, routing replay, GSPO, CISPO and an FP32 LM head. Sources: V3.2, GLM-5, M1, GSPO and K2.5.
2. `arch.objective.multi-token-prediction`. The model's own MTP modules serve as the speculative-decoding draft. Sources: GLM-4.5, GLM-5, MiniMax-M2, Qwen3-Next and Qwen3.5.
3. `pt.on-policy-distillation`. DeepSeek-V4 replaced its whole mixed RL stage with distillation from more than ten teachers. Qwen3 builds its small models this way, and GLM-5 uses it between stages.
4. `agents.interleaved-preserved-thinking`. Reasoning is kept in context across tool calls. Sources: V3.2, V4, GLM-5, M2 and K2 Thinking.

**Contests:**
- **Linear-time hybrids.** Kimi Linear, Qwen3-Next/3.5 and MiniMax-M1 support them. MiniMax went back to full attention in M2, citing multi-hop reasoning deficits, numerical precision and infrastructure; its sliding-window ablation also lost at 128K. DeepSeek and Zhipu chose sparse attention (DSA) instead.
- **Multi-agent orchestration.** Kimi K2.5 trains the orchestrator with RL (PARL). Self-reported BrowseComp went from 60.6 to 78.4.
- **Learning-rate schedules.** GLM-4.5 rejected warmup-stable-decay because its models underfit, which weakens the "practice has converged" note.
- KL regularisation, learned reward models and process-vs-outcome supervision, as above.

**Confirms:**
- GRPO family, which should now name GSPO, CISPO and GRPO with IcePop.
- Value functions: no lab uses a critic.
- Distillation.
- Thinking budgets. Qwen dropped the one-model thinking/non-thinking switch in July 2025 and brought it back in Qwen3.5.
- Muon adoption: GLM-4.5 and K2.5.
- GQA/MLA: primary sources for M2, GLM-4.5 and GLM-5.
- Sparse attention: primary DSA sources for V3.2 and GLM-5.
- Attention-logit control: Qwen's gated attention and QK-Norm.
- Speculative decoding.
- Quantisation: K2 Thinking INT4 QAT.
- RL environments and rollout infrastructure: V3.2 counts, slime, Forge, DSec.
- RL compute share.
- LLM judges.
- Lean verification.

## Caveats and what I could not access

- **MiniMax-M2 sec. 7.1 (interleaved thinking).** The ablation sentence literally says *stripping* gave gains, but the surrounding rationale and Raschka's notes say keeping the reasoning helps. I flagged this in the proposal and did not resolve it.
- **Kimi Linear.** The abstract gives no hybrid ratio, so I did not state one; 3:1 is commonly reported but I have not verified it. I did not read the full Kimi Linear paper.
- **Not read:**
  - DeepSeek NSA (2502.11089), the ACL 2025 paper that came before DSA.
  - DeepSeek's open-source infrastructure repos (DeepEP, FlashMLA, 3FS, DualPipe).
  - The full ISCA hardware paper.
  - DeepSeek-OCR.
  - MoBA (Moonshot).
  - QwQ-32B blog.
  - Qwen2.5-Math report.
  - Kimi k1.5 (already cited).
  - MiniMax M2.1, M2.5 and M2.7 release posts beyond the M2 series report.
  - The Qwen3-Next blog page on qwen.ai: it returned an empty JavaScript shell, so I used the Hugging Face model card instead.
  - Second halves of the K2.5, GLM-5 and M2 HTML pages (beyond 100k chars), except the targeted V4 read.
- **Weaker sources.** The Qwen "stop using hybrid thinking" quote is from a search snippet (Nebius cookbook) and is tagged `snippet`; the model cards I fetched confirm the split but not the wording. GSPO, Gated Attention, the PRM lessons paper, DeepSeek-GRM, Prover-V2 and DeepSeekMath-V2 were read at abstract level only. The Gated Attention and PRM abstract pages do not state a Qwen affiliation; they are attributed through their known authors.
- **All numbers are self-reported by the labs.** That includes Kimi Linear's "beats full attention", K2.5 swarm gains, GLM-5's DSA cost and MTP accept length, and Qwen3-Next cost. I found no independent replication.
