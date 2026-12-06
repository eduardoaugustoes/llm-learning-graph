# Verification of B7 (Systems and hardware)

Verifier: independent pass on 2026-12-05 over `subgraph_B7.json` and `notes_B7.md`, checked against `BRIEF.md`. The JSON was changed in place by a patch script (scratchpad `verify-2/B7/patch_B7.py`; full before/after log in `verify-2/B7/changelog.json`). **`build_B7.py` is now stale.** Re-running it would undo every correction below.

Method: every cited URL (in_the_world and learn_from) was downloaded with curl and converted to text. Each claim was then checked by searching the source text for its figures and key phrases. The full Llama 3 text came from the arXiv HTML (the JSON cites `/abs/`). DeepSeek-V4 and the OSDI'26 paper came from their PDFs. DOIs that block curl were resolved through the Crossref API.

## Counts

| Category | Checked | Confirmed unchanged | Corrected | Removed | Added |
|---|---|---|---|---|---|
| in_the_world entries | 127 of 127 (all, not a sample) | 109 | 18 entries (13 claim rewrites, 5 title/year fixes, 1 URL replacement, 12 snippet/memory → fetched retags; overlapping) | 0 | 2 |
| learn_from entries | 93 (46 unique URLs, all fetched) | 86 | 7 entries (metadata only: title/edition/year) | 0 | 0 |
| status / status_note (outdated) | 55 nodes + 15 exclusions | 52 nodes, 14 exclusions | 3 status_notes, 1 exclusion reason | 0 | 0 |
| competence_check | 55 | 54 | 1 rewritten | 0 | 0 |
| edges | 112 | 112 | 0 | 0 | 0 |

Tags after verification: 129 `fetched`, 0 `snippet`, 0 `memory`. Before verification there were 115/9/3.

Structural checks after the patch: the JSON parses; the schema is unchanged (same top-level keys, node keys and source keys); depths equal the shortest distance to B7 (recomputed by BFS, 0 mismatches); no foundation has a prerequisite; every topic has at least 2 prerequisites; there are no duplicate edges. No node IDs were renamed.

## Corrections to in_the_world (before -> after, with source)

**Wrong or misleading figures and readings**

1. `sys.model-parallelism`, DeepSeek-V3 DualPipe. Before: "at the cost of two parameter copies and P+1 peak activation memory". After: "two copies of the parameters and PP+1 micro-batches of activations (versus PP for 1F1B), i.e. peak activation memory grows by only 1/PP". Source: https://arxiv.org/html/2412.19437v2 Table 2 and §3.2.1 ("only increasing the peak activation memory by 1/PP times").
2. `sys.memory-capacity-bandwidth`, Erdil. Before: "reading 80 GB at 3.3 TB/s takes about 24 ms, capping one H100 near 41 tokens/s". After: above about 41 tokens/s per sequence, memory capacity no longer shapes the cost-speed Pareto frontier. The paper does not call 41 tokens/s a cap. Source: https://arxiv.org/html/2506.04645v1 ("the Pareto fronts … must be identical for H100s with infinite memory and with 80 GB of memory past a speed of (24 ms/token)^-1 ≈ 41 tokens/sec").
3. `sys.low-precision-numerics`, DeepSeek-V3 0.25%. Before: the claim read as V3's own result. After: "in validation runs at DeepSeek-V2-Lite/V2 scale (about 1T tokens) the relative loss error versus BF16 stayed below 0.25%". Source: DeepSeek-V3 §3.3 intro and Appendix B.1.
4. `sys.low-precision-numerics`, Llama 3 FP8 inference. Before: "inference uses FP8 for feed-forward matmuls only". After: FP8 covers most feed-forward parameters and activations (about 50% of inference compute); self-attention and the first and last layers are left unquantised. Source: https://arxiv.org/html/2407.21783 §6.2 ("we quantize most parameters and activations in the feedforward network layers … roughly 50% of the inference compute … do not quantize parameters in the self-attention layers"; "do not perform quantization in the first and last Transformer layers").
5. `sys.resource-accounting`, Llama 3 MFU. Before: "a figure defined by model FLOPs per token times tokens/s over peak FLOP/s" (presented as Meta's definition). After: the definition is attributed to PaLM (Chowdhery et al.), which Llama 3 cites, and the full 380-430 TFLOPs/GPU range is given. Source: Llama 3 §3.3.2 and Table 4.
6. `math.prob.distributions`, Llama 3. Before: "419 unexpected interruptions in 54 days is the kind of count a Poisson model describes". The paper says nothing about a Poisson model. After: the count is cited to Table 5, and the Poisson reading is labelled as this graph's modelling step (one interruption every ≈3.1 h).

**Wrong titles, years or attributions (snippets that had never been opened)**

7. `sys.inference-mechanics-economics`, arXiv 2511.23455.
   - Title before: "The Price of Progress: Algorithmic Efficiency and the Falling Cost of AI Inference (MIT FutureTech)". Title after: "Gundlach, Lynch, Mertens, Thompson, The Price of Progress: Price Performance and the Future of AI (v2)". The original title does not exist. The page does not state the "MIT FutureTech" affiliation, so the attribution was dropped.
   - Claim before: "per-token prices fell, but the cost … rose roughly exponentially". Claim after: the abstract's figures, a 5-10x per year price fall for a fixed level of performance and a 3-18x per year rise in the price of running frontier models.
   - Tag changed from snippet to fetched. Source: https://arxiv.org/abs/2511.23455
8. `sys.prefill-decode`, arXiv 2601.08833.
   - Title before: "Benchmark of performance and energy of prefill/decode disaggregation", which is not the paper's title. Title after: "Revisiting Disaggregated Large Language Model Serving for Performance and Energy Implications".
   - Year changed from 2026 to 2025 (v1 is dated 14 Nov 2025).
   - The claim now adds the energy finding. Tag changed from snippet to fetched. Source: https://arxiv.org/abs/2601.08833
9. `sys.silent-data-corruption`, OSDI'26 PDF.
   - Title before: "AEGIS, OSDI 2026 … taken from the branch research note". Title after: the real title, "Safeguarding LLM Training at Scale: Online SDC Detection and Insights from 35 Million GPU Hours" (Lei et al., Tsinghua/ByteDance). "AEGIS" is correct as the system's name.
   - The claim now gives the paper's figures: 18 real SDC incidents, 13 faulty GPUs, 0.86% overhead, jobs of about 10,000 GPUs, 3.5×10^7 GPU-hours.
   - Tag changed from snippet to fetched. Source: https://www.usenix.org/system/files/osdi26-lei.pdf (abstract, §1)
10. `sys.batching-serving-scheduling`, NVIDIA Dynamo.
    - URL before: https://docs.nvidia.com/dynamo/latest/design-docs/disaggregated-serving (HTTP 404). URL after: https://docs.nvidia.com/dynamo/latest/knowledge-base/concepts/system-architecture/disaggregated-serving (HTTP 200).
    - Claim before: "warns the transfer becomes the bottleneck without RDMA". The current page has no such warning. Claim after: NIXL moves the KV cache directly from prefill-GPU memory to decode-GPU memory over NVLink or InfiniBand/UCX, without blocking.
    - Tag changed from snippet to fetched.
11. `sys.collective-communication`, arXiv 2603.07685. Title before: "NVIDIA, Megatron Core MoE report". Title after: "Scalable Training of Mixture-of-Experts Models with Megatron Core (v2)". The claim is confirmed verbatim ("EP requires all-to-all collectives to dispatch tokens … and collect results"). Tag changed from snippet to fetched.

**Confirmed, made more precise, and retagged from snippet/memory to fetched**

12. MegaScale-MoE, arXiv 2505.11432v3, ×3 entries. The 1.88x MFU figure was scoped to "352B MoE on 1,440 Hopper GPUs". "Two extra all-to-all in both forward and backward passes" is confirmed. EuroSys '26 is confirmed.
13. Prefill-as-a-Service, arXiv 2604.15039. The +54% figure is confirmed. The claim adds −64% P90 TTFT and the fact that the case study used an internal 1T-parameter hybrid model.
14. PagedAttention, arXiv 2309.06180, ×2 entries. Confirmed from the abstract ("inspired by the classical virtual memory and paging techniques in operating systems"). One claim was reworded to match the abstract.
15. Leviathan et al., arXiv 2211.17192. "2X-3X on T5-XXL, identical outputs" is confirmed from the abstract.

**Added (both read in this verification)**

- `sys.quantisation-block-scaling`: DeepSeek-V4 applies FP4 (MXFP4) quantisation-aware training to MoE expert weights and the indexer QK path, and its routed experts ship in FP4. Source: https://arxiv.org/pdf/2606.19348 §5.2.1.
- `sys.low-precision-numerics`: gpt-oss post-trains its MoE weights in MXFP4 at 4.25 bits per parameter. Source: https://arxiv.org/html/2508.10925v1 §2.1.

**Spot-confirmed without change (examples of the 109)**

- Llama 3:
  - Interruptions: 466/419/47, about 78% hardware, manual intervention 3 times, Table 5 counts 148/72/35/6.
  - Cluster: 24K GPUs, 3,072-GPU pods, 1:7 oversubscription, 16 flows per GPU pair with E-ECMP, 700 W, diurnal 1-2% variation.
  - Storage and checkpoints: 240 PB, 2/7 TB/s, 1 MB-4 GB per GPU, >90% effective training time.
  - Numerics and parallelism: FP8 scale cap 1200, 100,000 responses compared, FSDP does not reshard after forward, [TP, CP, PP, DP] order.
- DeepSeek-V3: 2,788K GPU-hours and $5.576M; 180K GPU-hours per trillion tokens; 20 of 132 SMs; 14-bit accumulation; N_C=128; 160 vs 50 GB/s; at most 4 nodes per token; prefill 4 nodes/32 GPUs; decode 40 nodes/320 GPUs, EP320, 64 redundant/shared-expert GPUs; EMA kept in CPU memory.
- Erdil: 17% vs 50%+ utilisation and the 3x price ratio; 360 KB→36 GB and 60 KB; 83/99/122 tokens/s; 26%; 66% and about 2x; acceptance rates 0.7-0.9; 2g FLOP/byte and <1% utilisation without GQA; 6.8 µs.
- NVFP4 v2 (v2 dated 4 Mar 2026): 12B model on 10T tokens; <1% loss gap rising to about 1.5%; 15% of layers kept high precision; 2x/3x speed on GB200/GB300; MXFP4 needs 36% more tokens; 16×16 RHT; code score 59.52 vs 56.67.
- Ironwood: 192 GB, 7.37 TB/s, 9,216 chips, nearly 10 MW, liquid cooling sustains up to twice air-cooled performance.
- Epoch: 5x/year training compute, 49%/year performance per dollar since 2023, 1.5M H100e (page updated 5 Nov 2026); 2.2x/year power growth, >100 MW, 4-16 GW by 2030.
- Claude prompt-caching multipliers: 0.025x/0.05x/0.1x, 1.25x and 2x.
- Anthropic postmortem: 16% of Sonnet 4 requests on Aug 31, the XLA:TPU approximate top-k bug, bf16 vs fp32-native hardware, Thai/Chinese characters in replies.
- Other papers: FA-3 (35% → 740 TFLOPs/s at 75%, about 1.2 PFLOPs/s, 2.6x lower FP8 error); Kokolis (11 months, 4M jobs, 150M A100-hours); Ma et al. (SDC); FP4 All the Way (√3 threshold); CS336 Spring 2026 (Assignment 2, lecture 2 on 1 Apr); CMU 11-868 (Pallas/Splash, Triton).

## learn_from

All 46 unique URLs were fetched. There are no dead links in B7. The Dynamo 404 and the csapp.cs.cmu.edu timeout in the shared crawl belong to other branches or to in_the_world.

- 403 or bot-blocked, confirmed real through Crossref:
  - doi:10.1016/j.future.2004.11.016 is Daly, FGCS 2006.
  - doi:10.1145/1498765.1498785 is Roofline, CACM 2009.
  - The Springer "Datacenter as a Computer" page is confirmed (Crossref dates it 2019; the JSON says 2018, left as is because the 3rd edition was first published in 2018).
- Thin or JavaScript-only pages, confirmed:
  - The OpenStax University Physics Vol. 2 page is a JavaScript app; the OpenStax CMS API lists the book as `live`.
  - Stanford CS149 Fall 2025 has an empty `<title>`, but the content is right.
  - probabilitybook.net redirects to the authors' Google Drive PDF of Blitzstein & Hwang. It is kept, and noted here as a raw PDF rather than a course page.
- Metadata corrected:
  - "Dive into Deep Learning, ch. 13.4 Hardware" changed to "ch. 13.2 Hardware" (the live page numbers it 13.2), in 2 entries.
  - "Kurose and Ross … 8th ed. (2021)" changed to "9th ed. (2025)". The authors' site says the 9th edition was published in summer 2025. 2 entries.
  - CMU 15-213 year changed from 2025 to 2026 (the page shows Fall 2026), in 3 entries.

## Outdated material (status)

- `sys.low-precision-numerics` status_note: "FP4 training is contested … no frontier lab report claims it" is **superseded in part**. FP4 *pretraining* is still unclaimed at frontier scale. FP4 *deployment weights* now ship in gpt-oss (MXFP4, 2025) and DeepSeek-V4 (FP4 QAT for routed experts, 2026). The note was rewritten to separate the two. The status stays `current`.
- `sys.quantisation-block-scaling` status_note: added that MXFP4 now ships for MoE expert weights.
- `sys.inference-mechanics-economics` status_note: "MIT FutureTech" changed to "Gundlach et al. (2025, rev. 2026)" with the 3-18x/year figure. "2026 benchmarks" changed to "a late-2025 benchmark (arXiv 2601.08833)". The status stays `contested`.
- The exclusion "Inference price-trend series as a node" had the same attribution fix.
- No other node is superseded. The exclusions (FP16 with loss scaling declining; linear/approximate attention; parameter servers) remain correct for 2026.

## competence_check

54 of 55 are concrete, checkable tasks. One was rewritten:

- `cs.programming.python`. Before: "You can write and time a vectorised numerical routine and a small test for it." After: "You can write a NumPy-vectorised softmax over a (batch, vocab) array, time it against a pure-Python loop with timeit, and add a pytest that checks the two agree to 1e-6 and that each row sums to 1."

## Edges

All 112 edges were reviewed. None was removed or added. Judgement calls left as they are:

- `sys.serving-correctness -> sys.fault-tolerance-at-scale` is a part-of edge rather than a strict prerequisite. It is kept because the fault-tolerance node's definition explicitly includes "keeping served outputs correct". Moving it directly under B7 would give B7 8 children, further outside the brief's 2-6 guide. Whether to move it is the graph owner's call at merge.
- `math.prob.distributions -> sys.prefill-decode` is weak for the concept, but the node's competence check requires sampled decoding, so it was kept.

## notes_B7.md

Updated where the notes repeated corrected material: the tag counts, the snippet/memory list (and what verification found), the 403 list, MegaScale/Megatron "snippet-level", the MIT FutureTech attribution, the "2026 benchmark" date, and the FP4 "contested" paragraph. Claims in the notes that were checked and found correct:

- Llama 3 Table 5's 148 faulty-GPU interruptions do not match its printed 30.1%: 148/419 = 35.3%, while the other rows match.
- The DeepSeek-V3 HTML contains no "34-bit" accumulation sentence; only the 14-bit statement is there.
- FP4 All the Way shows no venue on arXiv and trains on up to 200B tokens.

## Could not verify

- `sys.memory-capacity-bandwidth` status_note: the HBM figures "192 GB (B200) → 288 GB" have no source and no datasheet was opened. They are plausible but unverified.
- `sys.accelerators-compute-budget` status_note: the chip lineage (Rubin, Trainium2) is unsourced, and the notes already flag it.
- The "34-bit accumulation" request may be in the DeepSeek ISCA'25 paper (2505.09343). Only its abstract was read.
- FP4 All the Way's NeurIPS 2025 venue is still unverified; the arXiv page lists none.
- The publication date of DeepSeek-V4 (arXiv 2606.19348) is unclear: the arXiv API reported 2026-04-26 for an ID that would normally mean June 2026. The year 2026 is safe either way. Not investigated further; it belongs to the B2/B3 verification.
