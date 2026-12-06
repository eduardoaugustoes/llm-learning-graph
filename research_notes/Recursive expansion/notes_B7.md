# B7 Systems and hardware: recursive expansion notes

Date: 2026-12-05. Output: `subgraph_B7.json` (55 nodes, 112 edges, 15 exclusions). Depths: 1 branch, 7 at level 2, 24 at level 3, 21 at level 4, 2 at level 5. 34 topics, 21 foundations. The file was generated and validated by a script (unique ids, every edge endpoint exists, no cycle, every topic has 2+ prerequisites, every foundation has none, every node reachable from B7).

## How the branch decomposes

The branch splits into seven level-2 nodes. Each one answers a "why is the model like this?" question.

| Level 2 | Explains | Rests on (level 3) |
|---|---|---|
| Accelerators and the compute budget | GPU-hours, megawatts, cost claims | accelerator architecture; power and cooling; resource accounting; profiling and MFU |
| Memory capacity and bandwidth | MoE, sharding, tokens/s ceiling | roofline model; KV cache; resource accounting |
| Distributed training | why MoE avoids tensor parallelism, why long context is a late stage, why MFU is about 40% | data-parallel sharding; tensor/pipeline/context parallelism; expert parallelism; interconnect topology; collectives |
| Low-precision numerics | which layers stay high precision; the B7 -> B3 stability link | mixed-precision training; block-scaled quantisation; rounding and accumulation error |
| Kernels and utilisation | why exact attention survived | IO-aware attention; kernel programming and ML compilers; profiling; roofline |
| Fault tolerance at scale | run length, behaviour changes not in the weights | failure statistics; checkpoint/restart; silent data corruption; serving correctness |
| Inference mechanics and economics | input/output/cache/context prices | prefill and decode; batching and scheduling; speculative decoding; KV cache; roofline; interconnect |

Three hubs carry most of the level-3 load: **resource accounting** (FLOPs, bytes, arithmetic intensity of a transformer), the **roofline model**, and the **KV cache**. A learner who can do those three by hand can derive most of the branch's claims.

All paths end in 21 foundations: 11 mathematics, 6 computer systems and programming, testing, algorithms, plus two new ones (below).

## Decisions, in order

1. **Seven level-2 nodes instead of the six in `graph.json`.** "Accelerators and memory" was split in two, as the branch research note itself suggests. Reason: capacity/bandwidth has its own explanatory chain (roofline, KV cache) that does not depend on power or chip counts. B7 therefore has 7 prerequisites, one above the brief's 2–6 guide.
2. **Explanatory versus operational.** The research note's split was applied: material that explains a model property is a node; material that only says how to run a cluster (ECMP hashing, NCCLX internals, MAST, Tectonic) is cited as evidence and listed in `excluded`.
3. **"Inference cost model" merged into the level-2 inference node.** A separate node would have had the same prerequisites.
4. **Serving correctness placed under fault tolerance**, not inference. It also feeds B10 (evaluation); that edge is for the merge step.
5. **Bridging nodes owned by other branches are kept thin.** `arch.transformer-block`, `ml.neural-nets-backprop` and `cs.programming.pytorch-autodiff` appear with only the prerequisites this branch needs. The owning branch's definition should win at merge.
6. **Foundations were read pragmatically.** The brief's test ("own prerequisites are only general schooling") taken literally would exclude gradient descent or the chain rule. Every `math.*`, `cs.systems.*`, `cs.algorithms-complexity`, `cs.programming.python` and `se.testing-and-debugging` id from the shared list is treated as a foundation. `ml.neural-nets-backprop` and `cs.programming.pytorch-autodiff` are topics.

## IDs to check at merge

- New foundations, because no shared id fits: `cs.systems.computer-organisation` (processor internals, dynamic voltage/frequency scaling) and `phys.electric-power-heat`.
- New topic with a `math.` prefix: `math.numerics.rounding-error-accumulation` (sits on `math.numerics.floating-point`). It may be wanted by B3.
- `arch.transformer-block` is this branch's guess at B2's id for "transformer basics".
- All branch-owned nodes use the `sys.` prefix.
- The cycle hardware <-> architecture is avoided as the report prescribes: `arch.transformer-block` feeds systems; systems nodes (`sys.expert-parallelism`, `sys.kv-cache-attention-memory`) should feed B2's MoE and GQA/MLA nodes.

### Likely duplicates in sibling subgraphs (seen at 23:12 while they were still being written)

| This file | Same concept elsewhere |
|---|---|
| `arch.transformer-block` | same id in B3, B5, B9; `arch.transformer.decoder-block` in B2; `ml.transformer.self-attention-block` in B1; `ml.transformer-attention` in B8 |
| `sys.kv-cache-attention-memory` | `sys.inference.kv-cache-decoding` and `arch.attention.kv-compression-gqa-mla` in B2; `llm.kv-prompt-caching` in B8 |
| `sys.roofline-model` | `sys.inference.roofline-memory-bandwidth` in B2 |
| `sys.expert-parallelism` | `sys.parallelism.expert-parallelism` in B2 |
| `sys.mixed-precision-training` | `opt.low-precision-training` in B3 |
| `sys.data-parallel-sharding` | `sys.data-parallel-optimizer-state` in B3 |

Kind differs for three shared ids: B1 and B5 make `math.opt.gradient-descent-sgd`, `math.stats.estimation-mle` and `math.stats.hypothesis-testing-ci` topics with prerequisites; here they are foundations (B3 also makes gradient descent a topic). Ids here were not renamed to follow files that were still changing.

## Key sources and how they were read

Tags in the JSON as first written: 115 `fetched`, 9 `snippet`, 3 `memory`. After independent verification (see `verification_B7.md`) every snippet/memory source was re-opened and retagged, two sources were added: 129 `fetched`.

- **Read this session (`fetched`):** Llama 3 from the local text copy (sections 3.3 and 6, Tables 4 and 5); DeepSeek-V3 section 3 (arXiv HTML v2, first 100K characters); Erdil 2025 (first 100K characters); Anthropic postmortem; CS336 Spring 2026 page; CMU 11-868 Spring 2026 syllabus; NVIDIA NVFP4 paper v2; Epoch compute trends and power pages; Google Ironwood post; Claude prompt-caching docs.
- **Abstract only (`fetched`, flagged in the title):** FlashAttention-3, FP4 All the Way, Kokolis et al., Ma et al., DeepSeek ISCA 2025.
- **Search summaries only (`snippet`) when first written:** MegaScale-MoE, Megatron Core MoE, Prefill-as-a-Service, the disaggregation benchmark (2601.08833, a Nov 2025 paper), NVIDIA Dynamo docs, Gundlach et al. "The Price of Progress" and AEGIS. All were re-read in verification; the Dynamo page had moved (old URL 404) and its claimed RDMA warning is not on the current page, so that claim was rewritten.
- **From memory (`memory`) when first written:** vLLM/PagedAttention and Leviathan et al. speculative decoding; both abstracts were re-read in verification.
- `learn_from` URLs were checked for HTTP 200 with curl. In verification the ACM roofline DOI and the Daly DOI still answer 403 to curl (bot block) but resolve to the right papers in Crossref; OpenIntro answered 200.

## What was overturned or corrected against the branch research note

- **CS336 Spring 2026 is now confirmed** (the note had only Spring 2025). Systems is still Assignment 2; "resource accounting" is lecture 2.
- **MoE systems work beyond DeepSeek exists.** The note listed this as a gap. Found: MegaScale-MoE (EuroSys 2026) and NVIDIA's Megatron Core MoE report (2026). Both were re-read in verification (MegaScale-MoE: 1.88x MFU over Megatron-LM on a 352B MoE, 1,440 Hopper GPUs).
- **DeepSeek accumulation precision.** The note says the paper asks for "at least 34-bit accumulation". The fetched text says Hopper FP8 GEMM keeps about 14 bits and DeepSeek promotes partial sums to FP32 every 128 elements. Both may be in the paper; the 34-bit sentence was not seen and is unverified. The JSON uses the 14-bit statement.
- **FP4 All the Way venue.** The note calls it a NeurIPS 2025 spotlight; the arXiv page lists no venue. The abstract says up to 200 billion tokens. Venue unverified.
- **Epoch power figures** are not on the trends page; they are on the power publication (2.2x per year, largest runs above 100 MW, 4–16 GW by 2030). The note's "stock of AI compute tripled in 2025" was not found on the page as fetched.
- **Llama 3 Table 5 is internally inconsistent.** 148 faulty-GPU interruptions out of 419 is 35.3%, but the table prints 30.1%. The other rows match (72/419 = 17.2%). The JSON quotes counts, not that percentage.
- **NVFP4 at scale is stronger than the note records.** NVIDIA trained a 12B model on 10T tokens (v2, 2026), with a visible weakness on code (about 56.7 versus 59.5).

## Contested

- **Science or engineering.** No source arguing "engineering only" was found, here or in the earlier note. B7's status is `contested` for that reason.
- **Inference economics** (`contested`): Erdil's numbers are upper bounds from a simplified model; Epoch and Gundlach et al. (2025) disagree on whether inference is getting cheaper in the sense that matters; a late-2025 benchmark finds disaggregated prefill/decode is not always a gain.
- **FP4 for production training.** FP4 pretraining is shown at 7–12B parameters and claimed in no frontier pretraining report. FP4 for deployment weights is not contested any more: gpt-oss (2025) post-trains MoE weights in MXFP4 and DeepSeek-V4 (2026) uses FP4 quantisation-aware training for routed experts.
- **MoE versus dense.** Llama 3 chose dense for stability in 2024, DeepSeek-V3 chose MoE. Recorded on `sys.expert-parallelism`; the architectural side belongs to B2.
- **Headline cost.** DeepSeek-V3's $5.576M is final-run rental cost only, by the paper's own caveat.
- **What bounds serving speed.** Erdil argues network latency times depth, not memory bandwidth, is the tighter limit at scale.

## Gaps

- No infrastructure disclosure from OpenAI, Anthropic, Google DeepMind or xAI comparable to the two open reports. The evidence base is still Meta 2024 and DeepSeek 2024–2025.
- Kokolis et al. MTTF values by job size were not read (abstract only).
- The last 73K characters of the DeepSeek-V3 HTML and the last 9K of Erdil were not read; nothing cited comes from them.
- Trainium2 and Rubin chip specifications were not checked against a datasheet.
- The Young/Daly formula and the roofline paper are cited from memory of standard results; no 2024–2026 frontier report was found that states its checkpoint interval.
- The B7 -> B8 edge (sandbox fleets for agent RL) was not expanded; it is left to B8.
- Hardware fit of state-space and diffusion language models was not researched.

## Open, and whose call

- Whether B7 may keep 7 level-2 children or should re-merge accelerators with memory: the graph owner's call at merge.
- The final id for the transformer-basics node and the home of `math.numerics.rounding-error-accumulation`: decided when B2 and B3 subgraphs are merged.
- Whether foundations should follow the brief's strict test (only general schooling beneath) or the pragmatic one used here: the learner's call; it changes `kind` on a few nodes, not the edges.
