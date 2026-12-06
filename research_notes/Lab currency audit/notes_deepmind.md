# Lab currency audit: Google DeepMind / Google Research

Audit date: 2026-12-05. Output: `proposals_deepmind.json` (31 proposals: 22 confirms, 7 contests, 2 missing, 0 supersedes).
Node ids were checked against the canonical ids (after `aliases.json`) of the subgraphs as merged by `merge.py`.

## Publications reviewed (read = page or PDF opened; "snippet" = search summary only)

| Date | Publication | Read? |
|---|---|---|
| 2024-01 | WARM: weight-averaged reward models (arXiv 2401.12187) | read (abstract) |
| 2024-06 | WARP: weight-averaged rewarded policies (arXiv 2406.16768) | read (abstract) |
| 2024-07 | Kenton et al., scalable oversight with weak LLM judges (arXiv 2407.04622) | read (abstract) |
| 2024-07 | Everett et al., Scaling exponents across parameterizations and optimizers (arXiv 2407.05872) | read (abstract) |
| 2025-01 | MONA (arXiv 2501.13011) | read (abstract) |
| 2025-03 | Gemma 3 Technical Report (arXiv 2503.19786) | read (HTML, sections 2, 2.2, 2.3, 3, 5.2, 5.3, 6) |
| 2025-03 | GDM mech-interp update #2: negative SAE results, SAE research deprioritised (Alignment Forum) | read |
| 2025-04 | An Approach to Technical AGI Safety and Security (arXiv 2504.01849) | read (abstract) |
| 2025-05 | Evaluating frontier models for stealth and situational awareness (arXiv 2505.01420) | read (abstract) |
| 2025-05 | AlphaEvolve blog; 2025-06 AlphaEvolve paper (arXiv 2506.13131) | read (blog; paper abstract) |
| 2025-06 | Prover-estimator debate (arXiv 2506.13609; v2 2026-07-21) | read (abstract); AF critique snippet only |
| 2025-07 | Gemini 2.5 technical report (arXiv 2507.06261) | read first ~100k chars (sections 1-2.7); section 5.7 (FSF detail) not reached |
| 2025-07 | Emmons et al., When CoT is necessary (arXiv 2507.05246) | read (abstract) |
| 2025-07 | Gemini Deep Think IMO gold blog | read |
| 2025-09 / 2026-04 | FSF v3.0 blog; FSF v3.1 PDF (17 Apr 2026) | read (blog; PDF via pdftotext, overview and section 3) |
| 2025-12 | A Pragmatic Vision for Interpretability (GDM mech-interp team) | read (first 100k chars) |
| 2025-12 | Gemini 3 Flash model card | read (PDF via pdftotext; it defers to 3 Pro) |
| 2026-05 (last update; first release date not checked) | Gemini 3 Pro model card | read (PDF via pdftotext) |
| 2026-02/03 | Towards Autonomous Mathematics Research (Aletheia, arXiv 2602.10177v3) | read (first 100k chars) |
| 2026-05 | Gemini 3.5 Flash model card | read (defers architecture to 3 Flash/3 Pro) |
| 2026-06 | DiffusionGemma blog | read |
| 2026-07 | Gemma 4 Technical Report (arXiv 2607.02770v2) and Gemma 4 model card | read |
| 2022 | Chinchilla (Hoffmann et al.) | not re-read; judged from how current reports use it |

Non-DeepMind items opened to test adoption: ShinkaEvolve (Sakana, arXiv 2509.19349, abstract), the local Llama 3 copy (model averaging).

## What I found superseded

Nothing in the graph qualifies as superseded on DeepMind evidence alone. Candidates that were checked and rejected:

- **Logit soft-capping → QK-norm.** Gemma 3 states "we replace the soft-capping of Gemma 2 with QK-norm", and Gemma 4 keeps QK-norm. The graph never mentions soft-capping, so there is nothing to remove. This is filed as a `confirms` on `arch.stability.attention-logit-control`.
- **PPO-RLHF.** Gemma 3's RL names BOND/WARM/WARP, not PPO. That supports the existing `declining` status of `pt.rlhf-ppo` but is not a new supersession.
- **MCTS / formal search for olympiad maths.** Between 2024 and 2025 DeepMind's IMO route changed from AlphaProof (Lean plus expert translation plus days of compute) to Gemini Deep Think (natural language, end-to-end). DeepMind still develops AlphaProof, so the case is filed as `contests` on `rl.mcts-alphazero`, not `supersedes`.
- **Chinchilla.** It stays, as the origin of the method and the proportional-scaling result, but not as a prescription. DeepMind's own Gemma 3 trains 27B on 14T tokens (about 520 tokens/parameter). No 2024-2026 DeepMind report read publishes a new compute-optimal fit. The node `scaling.compute-optimal-allocation` already says this. Hoffmann et al. should remain in its `learn_from`. The contested parametric fit is handled in `scaling.validity-and-replication`.
- **SAEs.** GDM deprioritised fundamental SAE research (March 2025) and moved to "pragmatic" interpretability (December 2025). Even so, it shipped Gemma Scope 2, and Anthropic still relies on dictionary methods. One lab dropping a method is not the field dropping it, so this is filed as `contests`.

## What is missing (proposed nodes)

1. **`inf.evolutionary-program-search`** (parent `pt.inference-time-compute`). This is AlphaEvolve-style LLM-guided evolution of programs against an automated evaluator. Results: a 23% speedup on a Gemini kernel (1% of training time), up to 32.5% on FlashAttention, 0.7% of fleet compute recovered, and 4x4 complex matmul in 48 multiplications. Open re-implementations exist (ShinkaEvolve, OpenEvolve). Weakness I flagged against myself: it could be folded into the parent node instead of becoming a new node.
2. **`pt.weight-averaging-merging`** (parent `B6`). This covers checkpoint averaging and WARM/WARP. It is evidenced in Llama 3 (annealing checkpoint averaging; section 4.1.5 Model Averaging) and Gemma 3 RL (WARM/WARP). Confidence is moderate: none of the 2026 reports I read mention it either way.

Definitional gaps filed as `confirms` with suggested edits, not as new nodes:
- `pt.distillation` should cover pre-training logit distillation: Gemma 3 samples 256 logits; Gemini 2.5 uses a k-sparse teacher distribution.
- `arch.attention.kv-compression-gqa-mla` should mention cross-layer KV sharing and K=V global layers (Gemma 4).
- `arch.context.long-context-design` should name a third route: windowing plus partial RoPE with no extension stage (Gemma 4). Gemma 3 used positional interpolation ×8, not YaRN.
- `inf.verifier-guided-search` should separate step-level PRM search from the solution-level generate-verify-revise loops with LLM verifiers that frontier maths systems actually report (Aletheia, Deep Think).

## Contested-node balance changes

- `arch.mixers.linear-time-hybrids`: against. Gemma 4 stays attention-only (SWA plus global); RecurrentGemma was not continued.
- `align.cot-monitorability-faithfulness`: toward "relied on". FSF v3.1 names CoT monitoring as a safeguard.
- `align.scalable-oversight-debate`: mixed. Kenton 2024 gives mixed results with weak judges. Prover-estimator debate (v2 2026) addresses obfuscated arguments under a stability assumption; Barnes disputes this (snippet).
- `interp.sparse-dictionary-learning-saes`: adds the primary sources for the claim the node already makes without a link.

## Looked at, not proposed

- **MONA** (myopic optimisation, non-myopic approval). It is a GDM reward-hacking mitigation, but no frontier training report I read uses it. Research only.
- **Harmful-manipulation CCL** (FSF v3.0+). Policy content, and too thin for its own node. It sits inside `safety.safety-cases-frontier-policies`.
- **Gemini Diffusion / DiffusionGemma.** DeepMind's own blog says quality is lower than Gemma 4. This confirms B2's exclusion of text diffusion (filed as `confirms` on `arch.objective.autoregressive-next-token`).
- **Gemma 4 12B encoder-free multimodality and Per-Layer Embeddings.** Multimodality is a scope call B2 already left out. PLE appears only in on-device models.
- **Titans / ATLAS / nested learning; DiLoCo.** Neither shows up in any model card or report read. Gemini 2.5 says its training was synchronous data-parallel across pods. Not current.

## Could not access / limits

- **Gemini 3 Pro Frontier Safety Framework report:** not opened. I used only the model card's FSF table.
- **Gemini 2.5 report section 5.7 (FSF details):** past the fetched window.
- **FSF v3.1:** I read only the overview and section 3 (pp. 1, 13-15 of the text dump). The CBRN and cyber TCL sections were not read.
- **Gemini 3 architecture:** the model cards disclose almost nothing beyond "sparse MoE transformer, TPUs, JAX/Pathways, RL with multi-step reasoning and theorem-proving data". Closed-model architecture claims beyond that are not made.
- **Gemma 4 report gaps:** it gives no optimiser, token count, or RL algorithm. Its MoE active-parameter figures are inconsistent (3.8B in the text, 2.8B in Table 1).
- **AlphaGeometry2, Gemma Scope 2 technical paper, "Building production-ready probes for Gemini":** not re-read. The last two are already cited in the graph as fetched.
- **Snippet-only items** (tagged `snippet` in the JSON): Gemini Diffusion page, the Frontier Risk substack review of FSF 3.1, OpenEvolve, and the Barnes comment on prover-estimator debate.
