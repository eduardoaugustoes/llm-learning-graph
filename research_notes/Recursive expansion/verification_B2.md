# Verification of B2 (Neural architecture)

Verifier: independent pass, 2026-12-05. Scope: `subgraph_B2.json` and `notes_B2.md`, checked against `BRIEF.md`.

Method: every `in_the_world` and `learn_from` URL was downloaded with curl (status and final URL recorded). arXiv HTML and PDF pages were converted to text, and every claim was matched against the passage that supports it. The Qwen3.5 model card was opened with WebFetch. mHC-lite and the Llama 4 context dispute were checked with web search. Edits were applied with a script that loads the JSON, applies the changes, and checks the schema before writing. The checks are: field sets per node, every edge endpoint exists, every node is reachable from B2, depth equals the BFS distance, and each topic has 2–6 prerequisites. Formatting is unchanged (indent 1, UTF-8).

**`build_B2.py` is now stale.** It was not edited, so re-running it would undo these corrections.

## Counts

| Category | Checked | Confirmed as is | Corrected | Removed | Added |
|---|---|---|---|---|---|
| `in_the_world` claims | 119 of 119 (18 distinct sources) | 110 | 9 (text) + 4 retagged | 0 | 1 |
| `learn_from` entries | 98 of 98 (49 distinct URLs) | 89 | 9 (2 URLs replaced in 4 entries; 5 title/year fixes) | 0 | 0 |
| status / outdated | 49 nodes | 46 | 3 status notes | 0 | – |
| `competence_check` | 49 | 46 | 3 rewritten | – | – |
| edges | 104 | 102 | – | 1 | 0 (1 flagged, kept) |

Tags after verification: 120 `fetched`, 0 `snippet`, 0 `memory` (before: 115 / 2 / 2).

## Primary-source existence (2026 claims)

- **DeepSeek-V4, arXiv 2606.19348.** The paper exists, titled "DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence". All 20 B2 claims drawn from it matched the PDF text (https://arxiv.org/pdf/2606.19348):
  - 1.6T/49B, 61 layers, d = 7168, 1 shared + 384 routed experts with 6 active, hash routing in the first 3 MoE layers;
  - CSA: compression 4, 64 indexer heads, top-k 1024 for Pro; HCA: compression 128; 128-token sliding-window branch;
  - RoPE on the last 64 dimensions plus position −i on outputs; mHC with n_hc = 4 and 20 Sinkhorn-Knopp iterations;
  - RMSNorm on queries and KV entries, so no QK-Clip; learnable sink logits;
  - KV cache in BF16 for RoPE dimensions and FP8 elsewhere ("nearly half"); FP4 indexer and expert weights;
  - Muon with 10 Newton-Schulz iterations, momentum 0.95, weight decay 0.1; AdamW for embeddings, head and RMSNorm weights;
  - learning rate 2.0e-4 → 2.0e-5; context 4K → 16K → 64K → 1M; 27% of FLOPs and 10% of KV cache vs V3.2, about 2% vs a BF16 GQA8 baseline; 33T tokens (Pro), "more than 32T" overall.
- **Date anomaly, unresolved.** The PDF stamp reads "arXiv:2606.19348v1 [cs.CL] 26 Apr 2026", and the arXiv API also returns 2026-04-26. That conflicts with the 2606 (June) ID prefix. The notes' "June 2026" was changed to cite the stamped date. I could not determine why the ID and the date disagree.
- **Qwen3.5.** Confirmed from its primary source, which the original researcher had not opened. The model card at https://huggingface.co/Qwen/Qwen3.5-397B-A17B gives 397B/17B, 60 layers = 15 × (3 × Gated DeltaNet→MoE, 1 × Gated Attention→MoE), 512 experts (10 routed + 1 shared), and 262,144 native context. Added as a new fetched source.
- **GLM-5, Kimi K2.5, MiniMax M2.5, Trinity Large, Sarvam 105B.** B2 uses these only through Raschka's Jan–Feb 2026 survey (https://magazine.sebastianraschka.com/p/a-dream-of-spring-for-open-weight). Every figure matched the survey: GLM-5 744B/40B with MLA + DSA; MiniMax M2.5 "just plain Grouped Query Attention"; Trinity 3:1 local:global with a 4096 window; Sarvam 105B uses MLA; Step 3.5 Flash uses MTP-3 at inference. I did not open these models' own reports; their existence as arXiv/HF artefacts belongs to the B3 check (GLM-5 is arXiv 2602.15763 and exists).
- **mHC (arXiv 2512.24880).** Exists. Its 6.7% overhead at n = 4 is confirmed in sec. 4.3.
- **MoE survey arXiv 2608.08650.** Exists: Jiguo Li, Aug 2026, single author, gmail address, not peer-reviewed. The "four control planes" wording is confirmed. Treat it as a weak source.
- **Bae et al. arXiv 2510.04800.** v3 is dated 21 Apr 2026, as claimed. The attribution was wrong (see below).

## Corrections: `in_the_world`

1. **Wrong figure.** `sys.inference.kv-cache-decoding`, Erdil source.
   - Before: "…exceeding the 244 GB weight read above batch size about 77."
   - After: "…above batch size about 7."
   - Source: https://arxiv.org/html/2506.04645v1, "Since the model size itself is only 244 GB, KV cache reads become a bigger bottleneck than parameter reads at batch sizes larger than 7."
2. **Misattributed quote.** `arch.mixers.linear-time-hybrids`, Bae et al.
   - Before: "Bae et al. (Meta, v3 Apr 2026): hybrids … give a 'compelling balance between modeling quality and computational efficiency'."
   - After: the paper runs a systematic comparison of inter- and intra-layer hybrids and proposes design recipes. The "compelling balance" phrase summarises prior work, and the abstract reports no numbers of its own.
   - Source: https://arxiv.org/abs/2510.04800. The abstract opens "Recent progress in large language models demonstrates that hybrid architectures… can achieve a compelling balance…", and only then says "In this work, we present a holistic evaluation…".
   - The "Meta" affiliation is not stated on the abstract page, so it was dropped.
3. **Inference presented as fact.** `arch.mixers.linear-time-hybrids`, Qwen3.5 claim via Raschka.
   - Before: "uses the Gated DeltaNet hybrid from Qwen3-Next, about three linear layers per full-attention layer."
   - After: "adopts the Gated DeltaNet + gated-attention hybrid of Qwen3-Next / Qwen3-Coder-Next (which Raschka describes as a 3:1 ratio)."
   - Reason: Raschka states the 3:1 ratio for Qwen3-Coder-Next, not for Qwen3.5. The 3:1 figure for Qwen3.5 is now carried by the new model-card source.
4. **Imprecise.** SwiGLU clamp (`arch.ffn.swiglu-mlp` and `math.calculus.derivatives`).
   - Before: "clamps SwiGLU to [-10, 10]".
   - After: "clamps the linear component of SwiGLU to [-10, 10] and caps the gate component at 10".
   - Source: DeepSeek-V4 PDF, sec. 4.2, "we clamped the linear component of SwiGLU to the range of [−10, 10], while capping the upper bound of the gate component at 10."
5. **Overstated.** `cs.programming.pytorch-autodiff`, vLLM source.
   - Before: "vLLM's Mamba and linear-attention kernels are implemented in Triton and integrated with torch.compile and CUDA Graphs."
   - After: "many of its Mamba and linear-attention variants are implemented as Triton kernels; moving hybrids to V1 lets them use torch.compile, and the team added staged CUDA Graph support to the Mamba backends."
   - Source: https://pytorch.org/blog/hybrid-models-as-first-class-citizens-in-vllm/, "many of the Mamba and linear attention variants are implemented using Triton kernels".
6. **Memory → fetched, text tightened.** `arch.lowrank.low-rank-projection`.
   - After: "recomputes all RMSNorm operations and MLA up-projections during back-propagation…".
   - Source: DeepSeek-V3 HTML, sec. 3.2.3, "We recompute all RMSNorm operations and MLA up-projections during back-propagation".
7. **Memory → fetched, provenance caveat removed.** `sys.parallelism.expert-parallelism`.
   - After: "16-way PP, 64-way EP spanning 8 nodes, ZeRO-1 DP, no TP; decode unit 40 nodes / 320 GPUs, EP320, one expert per GPU."
   - Source: https://arxiv.org/html/2412.19437v2, secs. 3.2 and 3.4.2, "64-way Expert Parallelism (EP) spanning 8 nodes", "The minimum deployment unit of the decoding stage consists of 40 nodes with 320 GPUs… each GPU hosts only one expert".
8. **Snippet → fetched.** `arch.residual…`, mHC, 6.7% at n = 4. Confirmed at https://arxiv.org/html/2512.24880v2.
9. **Snippet → fetched, reworded to state the source's weakness.** `sys.parallelism.expert-parallelism`, 2608.08650 survey. Confirmed at https://arxiv.org/pdf/2608.08650.

**Added:** the Qwen3.5-397B-A17B model card (fetched) in `arch.mixers.linear-time-hybrids`.

**Confirmed unchanged.** These spot values were all checked against the text:
- DeepSeek-V3: MLA dimensions, YaRN s = 40 / α = 1 / β = 32, init std 0.006, bias speed 0.001, balance loss 0.0001, MTP weights 0.3 / 0.1, 4-node limit.
- Llama 3: GQA-8, 126 / 16,384 / 53,248, RoPE base 500,000, 3.17 → 3.94 characters per token.
- Qwen3: 64/4 heads, 151,669 vocabulary, ABF 1e4 → 1e6, tying up to 4B, no shared experts.
- Kimi K2: 83% FLOPs, 0.5–1.2% loss, 1.69× / 1.39× / 1.15×, τ = 100, QK-Norm not applicable to MLA.
- gpt-oss: 116.8B / 5.1B, 4.25 bits, 90+%, 60.8 GiB, 201,088 tokens, 2880 width, 128-token band, sink bias, softmax over the top-4.
- Erdil: 60 KB vs 360 KB, below 1% without GQA, 24 ms / 41 tok/s, PaLM 4 / 13 / 32 ms, 17% vs 50%, inputs priced 3× cheaper.
- DeepSeek-V2: 93.3% and 5.76×.
- BLT: 8B parameters and 4T bytes.
- Gemini 2.5: MoE wording and signal-propagation quote.
- CS336 Spring 2026: prerequisites and lecture 2.

## Corrections: `learn_from`

All 49 distinct URLs were requested.

| Node(s) | Before | After | Evidence |
|---|---|---|---|
| `cs.systems.memory-hierarchy` | https://csapp.cs.cmu.edu/ (CS:APP 3e, 2015) | https://www.cs.cmu.edu/~213/ (CMU 15-213, Fall 2026; textbook CS:APP 3e ch. 6) | csapp.cs.cmu.edu gave no response on https or http (curl status 000, twice); 15-213 returns 200 and the page reads "Fall 2026" |
| `math.prob.distributions`, `math.prob.random-variables-expectation`, `math.prob.conditional-bayes` | https://projects.iq.harvard.edu/stat110 | https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/ | Harvard returns 403 "Access Denied" even with a browser user-agent, and stat110.net redirects to the same blocked host. The page may still be live for humans, but it cannot be verified. MIT 18.05 returns 200 |
| 4 CS229 entries | year 2023 | year 2026, "Aug 2026 revision" | PDF header: "CS229 Lecture Notes, Tengyu Ma and Andrew Ng, August 23, 2026" |
| `math.opt.gradient-descent-sgd` | "Dive into Deep Learning, ch. 12 Optimization Algorithms" | "… Optimization Algorithms chapter (ch. 9 in the current online edition)" | The page title reads "9 Optimization Algorithms" |

Other URLs that looked suspicious:
- https://doi.org/10.1145/1498765.1498785 (Roofline) returns 403 from ACM's bot wall. Crossref confirms the DOI resolves to "Roofline", *Communications of the ACM*, April 2009. Kept.
- udlbook (a JS page, but the title is right), the YouTube video (title right) and the Raschka gallery ("141 models, Dec 4 last updated", which matches the title) are fine.
- Every other URL returns 200 with matching content.

## Status / outdated

- `arch.context.long-context-design`, status note. Before: "Llama 4 Scout's 10M was self-reported and questioned" (no source). After: cites Willison's April 2025 notes (providers served 128K–328K at launch; reviewers reported degradation) and states that no controlled independent test was found. This rests on a blog and search results, which is weak evidence.
- `arch.residual…`, status note. Before: "follow-ups (mHC-lite, sHC) dispute the construction". After: mHC-lite (ICLR 2026, arXiv 2601.05732) builds an exactly doubly stochastic matrix from permutation matrices instead of 20 Sinkhorn iterations; sHC (2603.20896) is a snippet only. "Dispute" overstated what these papers do; they propose alternatives.
- `arch.mixers.linear-time-hybrids`, status note. "a Meta study finds hybrids on the quality/efficiency frontier" was replaced (see correction 2), and the Qwen3.5 claim is now attributed to the model card.
- **Not changed, but flagged.**
  - Gemini 2.5 (2025) is used as evidence for MoE and signal propagation. The claims are true, but Gemini 2.5 is no longer Google's current frontier model. A Gemini 3 report, if one discloses architecture, would be the better citation.
  - `arch.residual…` stays `stable-foundation` even though DeepSeek-V4 replaced plain residuals. That is defensible, since every other report uses them, but `current` would also be defensible.
- No node is superseded to the point of being dropped.

## Competence checks rewritten

Every check was read against the "concrete task" bar. Three were rewritten:
- `arch.norm.rmsnorm-prenorm`. Before: "…demonstrate on a 48-layer toy model that pre-norm trains without warmup tricks where post-norm diverges". That outcome is not guaranteed, so the task could "fail" for a learner who understands the topic. After: measure per-layer gradient norms at init, and the loss over the first 1,000 steps without warmup, for pre-norm vs post-norm at the same learning rate, then explain the difference.
- `math.linalg.vectors-dot-product`. Before: "…explain geometrically why a larger dot product means 'more attention'" (vague). After: compute softmax attention weights for one query and three keys, then show how they change when one key is scaled by 2.
- `arch.tokenisation.byte-level-bpe`. Before: "…predict a prompt's token count and how it changes for a non-English language" (no method or criterion). After: measure how many more tokens the same passage needs in a second language than in English.

## Edges

- **Removed:** `cs.programming.pytorch-autodiff → ml.neural-nets-backprop` ("in practice backprop is run by autograd"). This is backwards: backprop is the concept that autodiff mechanises, and the dependent's check (derive and implement backprop in NumPy without autograd) does not need PyTorch. Depths are unchanged, because pytorch-autodiff remains at depth 4 via `arch.attention.causal-self-attention`.
- **Flagged, kept:** `arch.stability.attention-logit-control → arch.attention.kv-compression-gqa-mla`. The dependence runs mostly the other way: which logit fix is possible depends on the attention variant. The dependent's competence check (KV bytes, implementing GQA/MLA, the decoupled RoPE key) does not use logit control. It is kept because it is the node's only link to B2. Re-attaching it to B2 would give B2 seven prerequisites, over the brief's limit of 6. **Controller's call** whether to re-home it, for example to B3, which owns QK-Clip.
- **Remaining 102 edges:** each reason was read and the prerequisite is used by the dependent's definition or competence check. No missing obvious edge was found.

## Not verified

- **Not verifiable from here:** the ID/date mismatch of DeepSeek-V4 (2606 prefix vs 26 Apr 2026).
- **Not opened:**
  - Primary reports for GLM-5, Kimi K2.5, MiniMax M2.5, Trinity Large and Sarvam. B2 cites only Raschka for these, and his statements were confirmed.
  - sHC (2603.20896): search result only.
  - Willison's Llama 4 post: search summary only.
- **Not opened past the landing page:** textbook and course URLs. Each was confirmed to resolve with the right title, but the chapter or section contents were not checked.
- **Erdil's 17% decode utilisation** for Llama 3 70B is inferred from market prices in the paper, not measured. The claim reproduces the paper faithfully, but the number is the author's estimate.
- **Excluded list (17 items):** read, not re-researched. The exclusion of diffusion LMs rests on the original researcher's secondary sources.
