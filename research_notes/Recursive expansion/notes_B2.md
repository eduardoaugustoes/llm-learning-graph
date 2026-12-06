# B2 Neural architecture — recursive expansion notes

Run 2026-12-05, model claude-fable-5-2. Output: `subgraph_B2.json` (49 nodes: B2, 25 topics, 23 foundations; 103 edges after verification; 17 exclusions; depth 1–5).

The question asked: expand branch B2 "Neural architecture" down to its foundations, following `BRIEF.md`, using `pretraining_architecture.md` and, for hardware-driven design, `systems_hardware.md`.

## How the branch decomposes

B2 has six direct prerequisites. Four came from the level-2 candidates in `graph.json` unchanged in name; two changed meaning after reading 2026 sources.

| Level 2 | What it is | Status |
|---|---|---|
| Decoder-only transformer block | Pre-norm residual stack: attention + FFN, embedding in, unembedding out | current |
| KV-cache-reducing attention (GQA, MLA) | Fewer stored key/value numbers per token | current |
| Sparse mixture-of-experts | Hundreds of FFN experts, a few active per token | current |
| Long-context design | Positional extension (ABF, YaRN) **and** sparse/compressed attention | contested |
| Tokenisation (byte-level BPE) | Shared with B4 | stable-foundation |
| Linear-time mixers and hybrids | State-space, linear attention, Gated DeltaNet interleaved with attention | contested |

Below that, level 3 holds the parts of the block (causal self-attention, RoPE, RMSNorm/pre-norm, residual stream and signal propagation, SwiGLU FFN, embedding/unembedding), the mechanisms behind the level-2 variants (low-rank projection, MoE routing and load balancing, windowed/sparse/compressed attention, attention-logit control, resource accounting), and three nodes pulled from B7 because architecture cannot be explained without them (KV cache and prefill/decode, the memory-bandwidth bound, expert parallelism).

Level 4–5 is a thin classical-ML layer (next-token factorisation, softmax classification, backprop, supervised learning, PyTorch autodiff) resting on 23 foundations.

Twenty of the foundations reuse the brief's canonical IDs. Three are new, each needed by exactly one mechanism:

- `math.complex.rotations-sinusoids` — RoPE is rotation by e^{imθ}.
- `cs.text.unicode-utf8` — "byte-level" means UTF-8 bytes.
- `math.signals.linear-recurrences-state-space` — Mamba and linear-attention layers are gated linear recurrences.

## Decisions, in order

1. **Read the two research notes first, then re-fetched the primary reports** (DeepSeek-V3, Qwen3, Kimi K2, gpt-oss, Llama 3, Gemini 2.5, Erdil) so `in_the_world` claims carry my own `fetched` tag rather than the earlier researcher's.
2. **Searched for 2026 reports**, because both notes stop at mid-2025 material. This found DeepSeek-V4 (arXiv 2606.19348; the v1 PDF stamp and arXiv API both date it 26 Apr 2026) and Raschka's survey of ten Jan–Feb 2026 open-weight architectures. Both were fetched. This step changed the graph (see next section).
3. **Redefined "Long-context extension" as "Long-context design"** and added a level-3 node for windowed/sparse/compressed attention, since DeepSeek-V4 reaches 1M tokens by changing attention, not by YaRN.
4. **Promoted "State-space/hybrid alternatives" from an optional leaf to a contested level-2 node**, renamed to cover linear attention and Gated DeltaNet, after Qwen3.5 was found to use it in Alibaba's main line.
5. **Kept three B7 nodes inside this subgraph** (KV cache, roofline bound, expert parallelism) under `sys.*` IDs. The report says the hardware/architecture loop is cyclic and the DAG is kept by splitting nodes; these are the split-off pieces B2 depends on. The B7 expander will likely emit equivalents; IDs may need reconciling at merge.
6. **Added attention-logit control as its own node** feeding GQA/MLA. It is the B2 side of the B2–B3 coupling the level-1 report highlights. QK-Clip and Muon stay in B3.
7. **Added a resource-accounting node** (parameters, FLOPs, bytes). Every cost argument in the reports is this arithmetic, and CS336 Spring 2026 gives it a lecture.
8. **Foundations carry no prerequisites among themselves**, per the brief ("no further prerequisites"). So derivative → chain rule → gradient → Jacobian ordering is deliberately not drawn. Entropy, MLE and SGD are marked foundation too (standard undergraduate, settled), although each leans on probability or calculus.
9. **`ml.*` and `cs.programming.pytorch-autodiff` are `topic`, not `foundation`**, because their prerequisites are other foundations, not general schooling.
10. **Excluded multimodal encoders** to hold B2 at six children and because the root names three text capabilities. This is a scope call, not a judgement of importance; flagged below.

## What was overturned

- **"State-space/hybrid models are not a prerequisite for understanding frontier flagships"** (`pretraining_architecture.md`, Inferences; and `graph.json` lists them as an "alternatives" candidate). No longer safe. Qwen3.5 (397B total / 17B active, Feb 2026) uses a roughly 3:1 Gated DeltaNet-to-attention hybrid; Ling 2.5 uses linear "Lightning Attention"; vLLM treats hybrids as first-class. Pure SSMs are still in no flagship, and DeepSeek-V4, Kimi K2.5, GLM-5 and gpt-oss remain attention-only, so the node is `contested`, not `current`. Sources: Raschka 2026 (fetched), Labonne 2026 (fetched, secondary), vLLM blog (fetched). *(Verifier, 2026-12-05: the Qwen3.5-397B-A17B Hugging Face model card was opened and confirms 397B/17B, 60 layers as 15 x (3 Gated DeltaNet + 1 Gated Attention), 512 experts with 10 routed + 1 shared active; added as a fetched source.)*
- **"Long context in open models is mostly a positional-encoding and fine-tuning matter"** (same note). True for 2024–25 (DeepSeek-V3, Qwen3, Kimi K2, gpt-oss all use YaRN/ABF; fetched). Not true for DeepSeek-V4, which compresses 4 or 128 tokens into one KV entry, selects top-k entries with an indexer, and trains up to 1M length (fetched).
- **"MLA is specific to the DeepSeek/Moonshot lineage"** (same note). By early 2026 it is also in GLM-5, Ling 2.5 and Sarvam 105B (Raschka 2026, fetched).
- **"QK-Norm is incompatible with MLA"** needs a qualifier. Kimi K2 says so for V3-style MLA (fetched). DeepSeek-V4 changed its attention, applies RMSNorm to queries and KV entries, and drops QK-Clip (fetched). The incompatibility was a property of one design, not of latent attention in general.
- **Residual connections as a settled foundation.** DeepSeek-V4 replaces them with manifold-constrained hyper-connections (fetched). The node keeps `stable-foundation` with this recorded in `status_note`; mHC-lite (ICLR 2026) and sHC propose alternative constructions (mHC-lite confirmed by search; sHC snippet only).
- **My own first plan** had "state-space alternatives" as one umbrella plus a separate Mamba node, and no sparse-attention node. Both changed after step 2.

Confirmed rather than overturned: MoE at the top end (V4-Pro 1.6T/49B; most of the ten Jan–Feb 2026 releases), pre-norm RMSNorm, SwiGLU, RoPE, byte-level BPE at 128K–201K entries, next-token objective with an optional depth-1 MTP head.

## Key sources

Primary reports read this session (via WebFetch, which summarises the first ~100,000 characters of a page; appendices and late sections were not read):

- DeepSeek-V4, 2026 — https://huggingface.co/papers/2606.19348.md (arXiv 2606.19348; read through the Hugging Face mirror, not arxiv.org)
- DeepSeek-V3, 2024 — https://arxiv.org/html/2412.19437v2
- Qwen3, 2025 — https://arxiv.org/html/2505.09388v1
- Kimi K2, 2025 — https://arxiv.org/html/2507.20534v2
- gpt-oss model card, 2025 — https://arxiv.org/html/2508.10925v1
- Llama 3, 2024 — https://arxiv.org/html/2407.21783
- Gemini 2.5, 2025 — https://arxiv.org/html/2507.06261v1
- Erdil, Inference economics, 2025 — https://arxiv.org/html/2506.04645v1

Surveys and curricula read: Raschka, ten architectures Jan–Feb 2026; Raschka's LLM Architecture Gallery (141 models, updated Dec 2026); Stanford CS336 Spring 2026 syllabus; SLP3 draft of 19 Aug 2026 (index page only); vLLM hybrid-models post (Nov 2025).

Abstract pages only: RoPE, GQA, YaRN, DeepSeek-V2, Gated DeltaNet, Byte Latent Transformer, MoE survey 2507.11181, Bae et al. 2510.04800.

Tag counts in the JSON after verification: 120 `fetched`, 0 `snippet`, 0 `memory`. The two former `memory` items (DeepSeek-V3 expert-parallel deployment; recomputed MLA up-projections) and the two former `snippet` items (mHC, 2608.08650 survey) were confirmed in the source text by the verifier and retagged; see `verification_B2.md`.

`learn_from` links: CS336, the Raschka gallery index, SLP3, YaRN, DeepSeek-V4/V3, Kimi K2, Erdil and the MoE survey were opened. The textbook and OCW links (Strang, MIT 18.01/18.02/18.03/18.S096/6.006/6.172, Stat 110, MacKay, CS:APP, Kurose & Ross, Goldberg, Prince, Bishop, VMLS, MML, EE263, d2l, CS229 notes, Python/PyTorch docs, Karpathy repos and video, the Roofline DOI, the individual gallery explainer pages) were not opened by the original researcher; the verifier curl'd every `learn_from` URL (see `verification_B2.md`): CS:APP (no response) and Harvard Stat 110 (403 to all clients) were replaced.

## What is contested

- **Attention design.** MoE-or-dense reads as settled; how to do attention does not. Four live answers: plain GQA (MiniMax M2.5), MLA (Kimi K2.5, GLM-5), compressed plus sparse (DeepSeek-V4), linear hybrid (Qwen3.5). No independent head-to-head was found; each lab reports its own numbers.
- **Hybrids at the frontier.** See above. Bae et al. run a systematic comparison of hybrid strategies and propose design recipes; the 'compelling balance' phrase in their abstract describes prior work, and the abstract gives no numbers.
- **Usable context length.** Llama 4 Scout's 10M was self-reported; at launch providers served 128K-328K and reviewers reported degradation (Willison, Apr 2025, blog); no controlled independent test found. How closed models reach 1M is undisclosed.
- **Tokeniser-free models.** Byte Latent Transformer's scaling claim is single-lab, up to 8B parameters; no adoption found.
- **MoE routing details.** Shared expert or not, sigmoid vs softmax vs sqrt(softplus) scores, bias vs auxiliary loss: every lab differs.
- **Where logit control lives.** Architecture (Qwen3, DeepSeek-V4) or optimiser (Kimi K2).
- **Residual wiring.** mHC vs mHC-lite vs sHC.
- **Erdil's cost model.** The author calls it "crude" and its figures upper bounds; it assumes uniform expert routing, which shared experts violate.

## Gaps

- Closed labs. Nothing here describes GPT-5-class, Claude or Gemini 3 internals. "Standard" means "standard among open-weight reports".
- GLM-5, Kimi K2.5, MiniMax M2.5, Ling 2.5: no primary document opened (Qwen3.5's model card was opened during verification).
- Mamba-3 and all text-diffusion material are search snippets only (the mHC paper and the 2608.08650 survey were read during verification).
- Diffusion language models were excluded on thin evidence (secondary sources that disagree on dates). If a frontier lab ships one, the next-token node needs a sibling.
- Multimodal input (vision/audio encoders, early fusion) is not in the graph.
- No source was found that compares GQA, MLA, CSA/HCA and Gated DeltaNet under one protocol.
- Depth-vs-width and layer-count choices (GLM-5 dropping from 92 to 78 layers) are mentioned by Raschka but have no node.

## Open, and whose call

- **Controller, at merge:** reconcile `sys.inference.kv-cache-decoding`, `sys.inference.roofline-memory-bandwidth`, `sys.parallelism.expert-parallelism` with whatever B7 emits; reconcile `arch.tokenisation.byte-level-bpe` with B4; `arch.objective.autoregressive-next-token` with B1; `arch.stability.attention-logit-control` with B3.
- **Controller:** whether intra-foundation edges should exist graph-wide (I drew none).
- **Learner:** whether multimodal encoders belong under B2 given the root's three text capabilities.
- **Learner:** whether hybrids stay at level 2. I put them there on the strength of one main-line adoption (Qwen3.5) known through secondary sources.
- **Next researcher:** open the Qwen3.5 model card/config and the mHC paper to lift those claims from secondary/snippet to fetched.

## Verification

Independently verified on 2026-12-05; corrections (including Erdil's KV-cache crossover batch size, 77 -> 7) are listed with sources in `verification_B2.md`. `build_B2.py` was not updated and no longer reproduces the JSON.

## Files

- `subgraph_B2.json` — generated and validated by a script (unique IDs, every edge endpoint exists, acyclic, topics have 2–6 prerequisites, foundations have none, every node reachable from B2, depth by BFS). Command: `python3 <scratchpad>/B2/build.py`. The script lives in the session scratchpad and will not survive cleanup; the JSON is the durable artefact.
- This note doubles as the task write-up; it sits beside the data it explains rather than in a separate artifact, since the brief allows only these two files in the folder.
