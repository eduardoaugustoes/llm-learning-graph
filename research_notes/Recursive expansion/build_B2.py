import json, sys, collections
OUT = "~/llm-learning-graph/research_notes/Recursive expansion/subgraph_B2.json"

S = {
 "ds3": ("DeepSeek-V3 Technical Report", 2024, "https://arxiv.org/html/2412.19437v2"),
 "ds4": ("DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence (arXiv 2606.19348, read via the Hugging Face papers mirror)", 2026, "https://huggingface.co/papers/2606.19348.md"),
 "ds2": ("DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model", 2024, "https://arxiv.org/abs/2405.04434"),
 "qwen3": ("Qwen3 Technical Report", 2025, "https://arxiv.org/html/2505.09388v1"),
 "k2": ("Kimi K2: Open Agentic Intelligence", 2025, "https://arxiv.org/html/2507.20534v2"),
 "gptoss": ("gpt-oss-120b & gpt-oss-20b Model Card", 2025, "https://arxiv.org/html/2508.10925v1"),
 "erdil": ("Inference Economics of Language Models (Erdil, Epoch AI)", 2025, "https://arxiv.org/html/2506.04645v1"),
 "llama3": ("The Llama 3 Herd of Models", 2024, "https://arxiv.org/html/2407.21783"),
 "gemini25": ("Gemini 2.5: Our most capable models (technical report)", 2025, "https://arxiv.org/html/2507.06261v1"),
 "raschka26": ("A Dream of Spring for Open-Weight LLMs: 10 Architectures from Jan-Feb 2026 (Raschka)", 2026, "https://magazine.sebastianraschka.com/p/a-dream-of-spring-for-open-weight"),
 "gallery": ("LLM Architecture Gallery (Raschka; 141 models, updated Dec 2026)", 2026, "https://sebastianraschka.com/llm-architecture-gallery/"),
 "hybrid": ("Hybrid Architectures for Language Models: Systematic Analysis and Design Insights (Bae et al., v3 Apr 2026)", 2026, "https://arxiv.org/abs/2510.04800"),
 "vllm": ("Hybrid Models as First-Class Citizens in vLLM (PyTorch blog)", 2025, "https://pytorch.org/blog/hybrid-models-as-first-class-citizens-in-vllm/"),
 "yarn": ("YaRN: Efficient Context Window Extension of Large Language Models", 2023, "https://arxiv.org/abs/2309.00071"),
 "cs336": ("Stanford CS336: Language Modeling from Scratch (Spring 2026)", 2026, "https://cs336.stanford.edu/"),
 "gdn": ("Gated Delta Networks: Improving Mamba2 with Delta Rule (ICLR 2025)", 2025, "https://arxiv.org/abs/2412.06464"),
 "rope": ("RoFormer: Enhanced Transformer with Rotary Position Embedding", 2021, "https://arxiv.org/abs/2104.09864"),
 "gqa": ("GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints", 2023, "https://arxiv.org/abs/2305.13245"),
 "moesurvey": ("Mixture of Experts in Large Language Models (survey, v2 Dec 2025)", 2025, "https://arxiv.org/abs/2507.11181"),
 "moesurvey26": ("The Evolution of Mixture-of-Experts Architectures in Large Language Models: Routing, Topology, Load Balancing, and Expert Parallelism", 2026, "https://arxiv.org/pdf/2608.08650"),
 "blt": ("Byte Latent Transformer: Patches Scale Better Than Tokens", 2024, "https://arxiv.org/abs/2412.09871"),
 "slp3": ("Jurafsky & Martin, Speech and Language Processing, 3rd ed. draft (19 Aug 2026)", 2026, "https://web.stanford.edu/~jurafsky/slp3/"),
 "mlabonne": ("Qwen3.5: Nobody Agrees on Attention Anymore (Labonne)", 2026, "https://huggingface.co/blog/mlabonne/qwen35"),
 "mhc": ("mHC: Manifold-Constrained Hyper-Connections (DeepSeek-AI)", 2025, "https://arxiv.org/html/2512.24880v2"),
 "mamba": ("Mamba: Linear-Time Sequence Modeling with Selective State Spaces", 2023, "https://arxiv.org/abs/2312.00752"),
 "mamba2": ("Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality (Mamba-2)", 2024, "https://arxiv.org/abs/2405.21060"),
 "aiayn": ("Attention Is All You Need", 2017, "https://arxiv.org/abs/1706.03762"),
 "formal": ("Formal Algorithms for Transformers (Phuong & Hutter)", 2022, "https://arxiv.org/abs/2207.09238"),
 "karpathy_gpt": ("Let's build GPT: from scratch, in code, spelled out (Karpathy)", 2023, "https://www.youtube.com/watch?v=kCc8FmEb1nY"),
 "minbpe": ("minbpe and 'Let's build the GPT Tokenizer' (Karpathy)", 2024, "https://github.com/karpathy/minbpe"),
 "udl": ("Prince, Understanding Deep Learning (MIT Press)", 2023, "https://udlbook.github.io/udlbook/"),
 "bishop": ("Bishop & Bishop, Deep Learning: Foundations and Concepts", 2024, "https://www.bishopbook.com/"),
 "mml": ("Deisenroth, Faisal & Ong, Mathematics for Machine Learning", 2020, "https://mml-book.github.io/"),
 "strang": ("MIT 18.06SC Linear Algebra (Strang)", 2011, "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/"),
 "vmls": ("Boyd & Vandenberghe, Introduction to Applied Linear Algebra (VMLS)", 2018, "https://web.stanford.edu/~boyd/vmls/"),
 "1802": ("MIT 18.02SC Multivariable Calculus", 2010, "https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/"),
 "1801": ("MIT 18.01SC Single Variable Calculus", 2010, "https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/"),
 "matcalc": ("MIT 18.S096 Matrix Calculus for Machine Learning and Beyond", 2023, "https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/"),
 "parr": ("The Matrix Calculus You Need For Deep Learning (Parr & Howard)", 2018, "https://arxiv.org/abs/1802.01528"),
 "stat110": ("Harvard Stat 110: Probability (Blitzstein)", 2019, "https://projects.iq.harvard.edu/stat110"),
 "mackay": ("MacKay, Information Theory, Inference, and Learning Algorithms", 2003, "https://www.inference.org.uk/itprnn/book.pdf"),
 "cs229": ("Stanford CS229 Machine Learning lecture notes", 2023, "https://cs229.stanford.edu/main_notes.pdf"),
 "d2lopt": ("Dive into Deep Learning, ch. 12 Optimization Algorithms", 2023, "https://d2l.ai/chapter_optimization/"),
 "goldberg": ("What Every Computer Scientist Should Know About Floating-Point Arithmetic (Goldberg)", 1991, "https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html"),
 "6006": ("MIT 6.006 Introduction to Algorithms", 2020, "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/"),
 "pytut": ("The Python Tutorial (official)", 2026, "https://docs.python.org/3/tutorial/"),
 "pytorch": ("PyTorch tutorials: Learn the Basics (tensors, autograd)", 2026, "https://pytorch.org/tutorials/beginner/basics/intro.html"),
 "micrograd": ("micrograd (Karpathy): a scalar autograd engine", 2020, "https://github.com/karpathy/micrograd"),
 "csapp": ("Bryant & O'Hallaron, Computer Systems: A Programmer's Perspective, 3rd ed. (ch. 6 The Memory Hierarchy)", 2015, "https://csapp.cs.cmu.edu/"),
 "6172": ("MIT 6.172 Performance Engineering of Software Systems", 2018, "https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/"),
 "kurose": ("Kurose & Ross, Computer Networking: A Top-Down Approach, 8th ed.", 2021, "https://gaia.cs.umass.edu/kurose_ross/index.php"),
 "1803": ("MIT 18.03SC Differential Equations (complex numbers, Euler's formula, sinusoids)", 2011, "https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/"),
 "ropeexpl": ("Understanding Positional Embeddings (Raschka)", 2026, "https://magazine.sebastianraschka.com/p/understanding-positional-embeddings"),
 "pyunicode": ("Python Unicode HOWTO", 2026, "https://docs.python.org/3/howto/unicode.html"),
 "ee263": ("Stanford EE263: Introduction to Linear Dynamical Systems (Boyd)", 2024, "https://ee263.stanford.edu/"),
 "circuits": ("A Mathematical Framework for Transformer Circuits (Anthropic)", 2021, "https://transformer-circuits.pub/2021/framework/index.html"),
 "roofline": ("Roofline: An Insightful Visual Performance Model for Multicore Architectures (Williams, Waterman, Patterson; CACM)", 2009, "https://doi.org/10.1145/1498765.1498785"),
 "g_gqa": ("LLM Architecture Gallery: Grouped-Query Attention explainer", 2026, "https://sebastianraschka.com/llm-architecture-gallery/gqa/"),
 "g_mla": ("LLM Architecture Gallery: Multi-Head Latent Attention explainer", 2026, "https://sebastianraschka.com/llm-architecture-gallery/mla/"),
 "g_swa": ("LLM Architecture Gallery: Sliding Window Attention explainer", 2026, "https://sebastianraschka.com/llm-architecture-gallery/swa/"),
 "g_hyb": ("LLM Architecture Gallery: Hybrid Attention explainer", 2026, "https://sebastianraschka.com/llm-architecture-gallery/hybrid-attention/"),
 "g_moe": ("LLM Architecture Gallery: Mixture of Experts explainer", 2026, "https://sebastianraschka.com/llm-architecture-gallery/moe/"),
 "g_qk": ("LLM Architecture Gallery: QK-Norm explainer", 2026, "https://sebastianraschka.com/llm-architecture-gallery/qk-norm/"),
 "g_rms": ("LLMs from Scratch bonus: RMSNorm (Raschka)", 2026, "https://sebastianraschka.com/llms-from-scratch/ch04/09_rmsnorm/"),
}
def W(claim, key, tag):
    t, y, u = S[key]; return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag}
def L(*keys):
    return [{"title": S[k][0], "year": S[k][1], "url": S[k][2]} for k in keys]

nodes = []; edges = []
def N(id, name, kind, definition, why, status, status_note, world, check, learn, prereqs=()):
    nodes.append({"id": id, "name": name, "kind": kind, "depth": None, "definition": definition,
                  "why_needed": why, "status": status, "status_note": status_note,
                  "in_the_world": world, "competence_check": check, "learn_from": learn})
    for p, reason in prereqs: edges.append([p, id, reason])

F, T = "foundation", "topic"
SF = "stable-foundation"

# ---------------- level 1
N("B2", "Neural architecture", T,
  "The computational form of a frontier LLM: a decoder-only residual stack whose blocks mix information across positions (attention or a cheaper mixer) and transform it per position (a sparse mixture-of-experts feed-forward), reading sub-word tokens and writing next-token logits.",
  "Level-1 branch of ROOT; feeds B5 (what N means in a scaling law), B6 (the base model that RL post-trains) and B9 (circuits are stated in terms of residual stream, attention and MLP).",
  "current",
  "Late-2026 picture: MoE is settled at the top end; the open design question has moved to attention (GQA vs MLA vs compressed/sparse vs linear-hybrid). Closed labs (OpenAI, Anthropic, Google) disclose almost nothing, so 'standard' is inferred from open-weight reports.",
  [W("DeepSeek-V4-Pro: 1.6T total / 49B active parameters, 61 layers, hidden 7168, 384 routed + 1 shared experts (6 active), hybrid compressed-sparse attention, 1M-token context.", "ds4", "fetched"),
   W("Of ten open-weight releases in Jan-Feb 2026, most are MoE; attention differs per lab (MLA in Kimi K2.5 and GLM-5, Gated DeltaNet hybrid in Qwen3.5, plain GQA in MiniMax M2.5).", "raschka26", "fetched"),
   W("Gemini 2.5 models are sparse mixture-of-experts transformers; the report says MoE decouples total capacity from per-token computation and serving cost.", "gemini25", "fetched")],
  "You can read a 2026 model card (e.g. DeepSeek-V4 or gpt-oss), draw the block diagram, compute total vs active parameters and KV-cache bytes per token from the config, and say which choices were made for cost, which for stability and which for capability.",
  L("cs336", "gallery"),
  [("arch.transformer.decoder-block", "the skeleton every disclosed model instantiates"),
   ("arch.attention.kv-compression-gqa-mla", "the attention actually shipped; sets cache bytes per token"),
   ("arch.moe.sparse-mixture-of-experts", "where 90%+ of a 2026 flagship's parameters sit"),
   ("arch.context.long-context-design", "how 128K-1M windows are reached and what they cost"),
   ("arch.tokenisation.byte-level-bpe", "the units the architecture reads and predicts (shared with B4)"),
   ("arch.mixers.linear-time-hybrids", "the non-attention layers now present in some main-line models")])

# ---------------- level 2
N("arch.transformer.decoder-block", "Decoder-only transformer block (pre-norm residual stack)", T,
  "The repeated unit x <- x + Attn(Norm(x)); x <- x + FFN(Norm(x)), stacked 24-126 times between a token embedding and an unembedding, with causal masking so each position predicts the next token.",
  "B2: every disclosed frontier model is this stack with substitutions inside it (MoE for the FFN, GQA/MLA/sparse for attention); you cannot place those substitutions without the baseline.",
  "current", "The skeleton has been stable since GPT-2; the parts inside it changed (RMSNorm, SwiGLU, RoPE). Residual wiring itself was reopened in 2026 (DeepSeek-V4's hyper-connections).",
  [W("gpt-oss: RMSNorm before each attention and MoE block (Pre-LN, 'similar to GPT-2'), residual stream dimension 2880, 36 layers (120b) / 24 layers (20b).", "gptoss", "fetched"),
   W("Llama 3 405B: 'a standard, dense Transformer architecture', 126 layers, model dimension 16,384, FFN dimension 53,248, 128 heads, SwiGLU, RoPE.", "llama3", "fetched"),
   W("Qwen3 dense models: GQA, SwiGLU, RoPE and RMSNorm with pre-normalisation.", "qwen3", "fetched")],
  "You can implement a pre-norm decoder block stack in PyTorch from memory (RMSNorm, RoPE attention with a causal mask, SwiGLU FFN, tied or untied unembedding), train it on a small corpus, and show the loss matches a reference implementation.",
  L("cs336", "formal"),
  [("arch.attention.causal-self-attention", "the block's cross-position sub-layer"),
   ("arch.position.rope", "attention is order-blind without it; RoPE is applied inside every attention layer"),
   ("arch.norm.rmsnorm-prenorm", "the Norm in x + f(Norm(x)); placement decides trainability at depth"),
   ("arch.residual.residual-stream-signal-propagation", "the x + ... wiring that lets 60-126 layers train"),
   ("arch.ffn.swiglu-mlp", "the block's per-position sub-layer"),
   ("arch.embedding.token-embedding-unembedding", "the stack's input and output interfaces")])

N("arch.attention.kv-compression-gqa-mla", "KV-cache-reducing attention: grouped-query (GQA) and multi-head latent attention (MLA)", T,
  "Attention variants that keep many query heads but store far fewer key/value numbers per token: GQA shares each key-value head across a group of query heads; MLA caches one low-rank latent per token and reconstructs per-head keys and values from it.",
  "B2: these are the attention layers of every disclosed 2024-2026 flagship; the choice sets bytes of cache per token and therefore what a long context costs.",
  "current", "GQA is the wide default (Llama 3, Qwen3, gpt-oss, MiniMax M2.5); MLA spread in 2026 from DeepSeek to Kimi K2.5, GLM-5, Ling 2.5, Sarvam 105B. Which is better at equal cost is not settled by an independent study.",
  [W("DeepSeek-V3 MLA: 128 heads of dimension 128, KV compression dimension 512, query compression 1536, decoupled RoPE key of dimension 64; only the latent and the decoupled key are cached.", "ds3", "fetched"),
   W("Llama 3 uses GQA with 8 key-value heads 'to improve inference speed and to reduce the size of key-value caches during decoding'.", "llama3", "fetched"),
   W("Qwen3-235B-A22B uses GQA with 64 query heads and 4 key-value heads.", "qwen3", "fetched"),
   W("Erdil: DeepSeek-V3's MLA stores about 60 KB of KV cache per token against about 360 KB for Mistral Large 2; 'GQA is critical for efficient long-context inference'; with no grouping, utilisation falls below 1%.", "erdil", "fetched"),
   W("Kimi K2 keeps MLA but halves heads to 64: at 128k context, 128 heads cost 83% more inference FLOPs for a 0.5-1.2% validation-loss gain.", "k2", "fetched")],
  "You can compute KV-cache bytes per token for Llama 3 405B (GQA, 8 KV heads) and DeepSeek-V3 (MLA, d_c = 512 + 64) from their configs, implement both variants, and explain why MLA needs a decoupled RoPE key.",
  L("g_mla", "g_gqa"),
  [("arch.attention.causal-self-attention", "both are restrictions of multi-head attention"),
   ("sys.inference.kv-cache-decoding", "the quantity they are designed to shrink"),
   ("arch.lowrank.low-rank-projection", "MLA is a low-rank factorisation of the key and value projections"),
   ("arch.position.rope", "RoPE does not commute with MLA's compression, forcing the decoupled rotary key"),
   ("arch.stability.attention-logit-control", "which logit control is available depends on the variant (QK-Norm works with GQA, not with V3-style MLA)"),
   ("arch.accounting.params-flops-memory", "head count and KV dimension are chosen by FLOP and byte arithmetic")])

N("arch.moe.sparse-mixture-of-experts", "Sparse mixture-of-experts feed-forward layers", T,
  "Replacing each block's single FFN with hundreds of smaller FFNs ('experts') plus a router that sends each token to a few of them, so total parameters grow while per-token compute stays near the active subset.",
  "B2: the largest architectural change of 2024-2026; explains how models reach 400B-1.6T parameters at 13-49B active, and why 'N' in scaling laws became ambiguous (B5).",
  "current", "MoE vs dense is treated as settled at the top end by 2026 commentary; sparsity ratio, shared experts and balancing method still differ by lab. Small models (3-30B) are often still dense.",
  [W("DeepSeek-V3: 671B total, 37B active; 1 shared + 256 routed experts per layer, 8 routed active; first three layers dense.", "ds3", "fetched"),
   W("Kimi K2: 1.04T total, 32.6B active, 384 experts with 8 active; at fixed active parameters, sparsity 48 cuts FLOPs to reach validation loss 1.5 by 1.69x / 1.39x / 1.15x versus sparsity 8 / 16 / 32.", "k2", "fetched"),
   W("gpt-oss-120b: 116.8B total, 5.1B active, 128 experts, top-4; MoE weights are over 90% of parameters and are stored in MXFP4.", "gptoss", "fetched"),
   W("Gemini 2.5: 'sparse mixture-of-experts (MoE)' transformers.", "gemini25", "fetched")],
  "You can replace the FFN of a small transformer with a top-k routed MoE, compute total vs active parameters for DeepSeek-V3's config to within 10%, and explain from memory bandwidth and parallelism why a 671B MoE is cheaper to serve than a 405B dense model.",
  L("g_moe", "moesurvey"),
  [("arch.ffn.swiglu-mlp", "each expert is a SwiGLU FFN"),
   ("arch.moe.routing-load-balancing", "the router and its balancing are what make sparse experts trainable"),
   ("sys.parallelism.expert-parallelism", "experts are sharded across GPUs; this replaces tensor parallelism and sets the communication cost"),
   ("arch.accounting.params-flops-memory", "the whole case for MoE is total-vs-active arithmetic"),
   ("sys.inference.roofline-memory-bandwidth", "why capacity is cheap but active compute is not: weights read per token vs weights stored")])

N("arch.context.long-context-design", "Long-context design (128K to 1M tokens)", T,
  "How a model pretrained mostly at 4K tokens is made to work at 128K-1M: rescaling rotary frequencies (ABF, YaRN) with a short extension stage, and, since 2026, making attention itself sub-quadratic by compressing, windowing or sparsifying what each token can see.",
  "B2: context length is a headline property of every frontier model and the main driver of 2026 attention redesigns; B8 agents and B6 reasoning traces live or die on it.",
  "contested", "Two eras coexist. 2024-25: dense attention plus positional extension (YaRN). 2026: architectural compression (DeepSeek-V4 CSA/HCA) or linear hybrids (Qwen3.5). Disputed: whether very long claimed windows are usable (Llama 4 Scout's 10M was self-reported and questioned), and how closed models reach 1M (undisclosed).",
  [W("DeepSeek-V3 pretrains at 4K then applies YaRN (s = 40, alpha = 1, beta = 32) in two 1,000-step phases, 4K -> 32K -> 128K, only on the decoupled rotary key.", "ds3", "fetched"),
   W("Qwen3: long-context stage at 32,768 tokens, RoPE base raised from 10,000 to 1,000,000 (ABF), plus YaRN and Dual Chunk Attention for a four-fold length increase at inference.", "qwen3", "fetched"),
   W("DeepSeek-V4 trains at 4K -> 16K -> 64K -> 1M and at 1M tokens needs about 27% of V3.2's per-token FLOPs and about 10% of its KV cache (about 2% of a BF16 GQA-8 baseline).", "ds4", "fetched"),
   W("vLLM: KV cache grows linearly with sequence length and prefill latency quadratically; RAG, agent loops and reasoning traces are named as the workloads forcing 128k+ contexts.", "vllm", "fetched")],
  "You can take a RoPE model trained at 4K, show its loss blow up at 16K, fix it with a base-frequency change or YaRN plus a short fine-tune, and compute how KV-cache bytes and prefill FLOPs at 1M tokens differ between dense GQA and a compressed scheme like DeepSeek-V4's.",
  L("yarn", "ds4"),
  [("arch.position.rope", "extension methods are edits to RoPE's frequencies"),
   ("arch.attention.sparse-windowed-attention", "the 2026 route to 1M: restrict or compress what is attended"),
   ("sys.inference.kv-cache-decoding", "cache bytes and quadratic prefill are the binding costs"),
   ("arch.attention.kv-compression-gqa-mla", "per-token cache size multiplies directly with context length")])

N("arch.tokenisation.byte-level-bpe", "Tokenisation: byte-level BPE", T,
  "A fixed, learned mapping from UTF-8 bytes to about 100K-200K sub-word ids, built by greedily merging the most frequent adjacent pairs; it defines the units the model reads, predicts and is billed in.",
  "B2 (the model's input/output alphabet and vocabulary size), the embedding node (ids index the table), and B4 (shared: sequence length per document, multilingual coverage).",
  "stable-foundation", "Unchanged in practice since GPT-2; every 2024-2026 report uses it as fixed preprocessing. Contested at the edge: the Byte Latent Transformer (2024) claims better scaling without a tokeniser, on the authors' own experiments up to 8B parameters; no frontier report read adopts it.",
  [W("DeepSeek-V3: byte-level BPE, 128K vocabulary; merged punctuation+line-break tokens cause 'token boundary bias', mitigated by randomly splitting them in training.", "ds3", "fetched"),
   W("Qwen3: byte-level BPE (BBPE) with a vocabulary of 151,669.", "qwen3", "fetched"),
   W("gpt-oss: o200k_harmony BPE tokenizer, 201,088 tokens.", "gptoss", "fetched"),
   W("Llama 3: 128K vocabulary (100K from tiktoken + 28K for non-English); compression on English improved from 3.17 to 3.94 characters per token.", "llama3", "fetched"),
   W("Byte Latent Transformer groups bytes into entropy-determined patches and reports a FLOP-controlled study up to 8B parameters and 4T bytes (authors' claim).", "blt", "fetched")],
  "You can train a byte-level BPE tokeniser on a corpus, encode and decode arbitrary Unicode losslessly, measure bytes per token, and predict a prompt's token count and how it changes for a non-English language.",
  L("minbpe", "slp3"),
  [("cs.text.unicode-utf8", "byte-level means the base alphabet is the 256 UTF-8 byte values"),
   ("cs.algorithms-complexity", "training is repeated pair-counting and merging; naive versions are too slow on real corpora"),
   ("math.info.entropy-cross-entropy-kl", "BPE is a compression scheme; characters per token and bits per byte are how tokenisers are compared"),
   ("cs.programming.python", "you learn it by implementing it")])

N("arch.mixers.linear-time-hybrids", "Linear-time sequence mixers and hybrid backbones (state-space, linear attention, Gated DeltaNet)", T,
  "Layers that carry a fixed-size recurrent state instead of a growing KV cache (Mamba-style selective state-space models, linear attention, Gated DeltaNet), usually interleaved with a minority of full-attention layers.",
  "B2: needed to read 2026 model cards that are no longer attention-only (Qwen3.5, Ling 2.5, Granite 4.0) and to judge the main rival answer to long-context cost.",
  "contested", "Disputed whether this is a frontier ingredient or a mid-tier efficiency play. For: Qwen3.5 (397B/17B MoE) put a 3:1 Gated DeltaNet:attention hybrid in Alibaba's main line in Feb 2026; a Meta study finds hybrids on the quality/efficiency frontier. Against: DeepSeek-V4, Kimi K2.5, GLM-5 and gpt-oss stayed attention-only; pure SSMs are in no flagship. The previous iteration of this graph listed it as an optional leaf; that is now too weak.",
  [W("Qwen3.5 (Feb 2026, 397B total / 17B active) uses the Gated DeltaNet hybrid from Qwen3-Next, about three linear layers per full-attention layer.", "raschka26", "fetched"),
   W("vLLM V1 supports hybrids as first-class models (Qwen3-Next, Nemotron Nano 2, MiniMax-Text-01, Granite 4.0); for a 128k sequence the KV cache can be nearly 200x larger than a Mamba state.", "vllm", "fetched"),
   W("Gated DeltaNet combines gating (fast erasure) with the delta rule (targeted updates) and reports beating Mamba2 and DeltaNet on language modelling and long-context tasks.", "gdn", "fetched"),
   W("Bae et al. (Meta, v3 Apr 2026): hybrids of attention and Mamba-type layers give a 'compelling balance between modeling quality and computational efficiency'.", "hybrid", "fetched")],
  "You can implement a linear-attention or selective state-space layer with O(1) state per generated token, interleave it 3:1 with full attention, and show on a copy/retrieval task what the full-attention layers recover and what the state size saves at 128k context.",
  L("g_hyb", "mamba2"),
  [("arch.attention.causal-self-attention", "hybrids keep some full attention and are defined against it"),
   ("math.signals.linear-recurrences-state-space", "the layer is a (gated, input-dependent) linear recurrence h_t = A_t h_{t-1} + B_t x_t"),
   ("sys.inference.kv-cache-decoding", "the cost they exist to remove"),
   ("cs.algorithms-complexity", "the claim is linear vs quadratic time and constant vs linear state")])

# ---------------- level 3+
N("arch.attention.causal-self-attention", "Causal multi-head scaled dot-product self-attention", T,
  "Each position forms a query, compares it by dot product with the keys of itself and earlier positions, turns the scores into weights with softmax, and takes the weighted sum of values; several heads do this in parallel and a mask hides the future.",
  "Decoder block (its mixing sub-layer); GQA/MLA, sparse/windowed attention and linear hybrids are all edits to it.",
  "stable-foundation", "The 2017 mechanism, unchanged in its core equation; what changed is how many keys and values are stored and attended.",
  [W("gpt-oss: 64 query heads of dimension 64 per layer; each head has a learned bias in the softmax denominator so it can attend to nothing.", "gptoss", "fetched"),
   W("DeepSeek-V3: 128 attention heads of dimension 128 in each of 61 layers.", "ds3", "fetched"),
   W("Llama 3 adds an attention mask that blocks attention between different documents packed in one sequence, 'important in continued pre-training on very long sequences'.", "llama3", "fetched")],
  "You can implement batched multi-head causal attention with einsum and a mask, verify it against torch.nn.functional.scaled_dot_product_attention, and state its time and memory cost in sequence length n and width d.",
  L("karpathy_gpt", "slp3"),
  [("math.linalg.vectors-dot-product", "attention scores are query-key dot products"),
   ("math.linalg.matrix-multiplication", "Q K^T and the weighted sum of values are batched matrix products"),
   ("ml.softmax-classification", "softmax turns scores into weights; its saturation is the stability issue"),
   ("arch.objective.autoregressive-next-token", "the causal mask exists so that every position is a valid next-token training example"),
   ("cs.programming.pytorch-autodiff", "broadcasting, masking and einsum over (batch, head, position, dim) tensors"),
   ("cs.algorithms-complexity", "the n^2 score matrix is the cost everything else tries to cut")])

N("arch.position.rope", "Rotary position embeddings (RoPE)", T,
  "Position is injected by rotating pairs of query and key coordinates through angles proportional to the token's index, at a geometric ladder of frequencies, so a query-key dot product depends only on the relative offset.",
  "Decoder block (the position signal of every disclosed flagship); long-context design (ABF and YaRN are edits to its frequencies); MLA (needs a decoupled rotary key).",
  "current", "The default since about 2023; 2026 variants apply it partially (DeepSeek-V4: last 64 dimensions; Qwen3-Coder-Next: partial RoPE) and a few models drop it in global layers (NoPE in Trinity Large).",
  [W("RoPE encodes absolute position with a rotation matrix so that self-attention depends on relative position; it is not tied to a fixed maximum length.", "rope", "fetched"),
   W("Llama 3 raises the RoPE base frequency to 500,000 to support longer contexts.", "llama3", "fetched"),
   W("Qwen3 raises the RoPE base frequency from 10,000 to 1,000,000 (ABF) in its long-context stage.", "qwen3", "fetched"),
   W("DeepSeek-V4 applies partial RoPE to the last 64 dimensions of queries and KV entries, and also rotates each attention output by position -i.", "ds4", "fetched")],
  "You can implement RoPE, prove that the rotated dot product depends only on m - n, and plot the wavelength of each frequency pair for base 10,000 vs 500,000 to explain why a higher base helps at 32K tokens.",
  L("ropeexpl", "rope"),
  [("arch.attention.causal-self-attention", "RoPE acts on queries and keys inside attention"),
   ("math.complex.rotations-sinusoids", "each coordinate pair is multiplied by e^{i m theta}; relative position falls out of angle subtraction"),
   ("math.linalg.vectors-dot-product", "the property that matters is invariance of the dot product under a common rotation")])

N("arch.norm.rmsnorm-prenorm", "RMSNorm and pre-normalisation", T,
  "Dividing each activation vector by its root-mean-square (times a learned gain), applied to the input of each sub-layer rather than to its output, so the residual path itself is never rescaled.",
  "Decoder block (the Norm in x + f(Norm(x))); attention-logit control (QK-Norm is the same operation applied to queries and keys).",
  "current", "Pre-norm RMSNorm replaced post-norm LayerNorm in essentially every disclosed model; placement details still vary (Gemma-3-style extra norms, depth-scaled gains in Trinity Large).",
  [W("gpt-oss applies RMSNorm to activations before each attention and MoE block (Pre-LN placement).", "gptoss", "fetched"),
   W("DeepSeek-V3 uses RMSNorm, including extra RMSNorm layers after the compressed latent vectors of MLA.", "ds3", "fetched"),
   W("Qwen3: 'RMSNorm with pre-normalization'.", "qwen3", "fetched")],
  "You can implement RMSNorm, show that its output is invariant to rescaling the input, and demonstrate on a 48-layer toy model that pre-norm trains without warmup tricks where post-norm diverges.",
  L("g_rms", "udl"),
  [("math.linalg.norms-projections", "RMS is the Euclidean norm divided by sqrt(d); normalising projects onto a sphere"),
   ("ml.neural-nets-backprop", "normalisation is there to keep forward activations and backward gradients at a usable scale"),
   ("math.prob.random-variables-expectation", "activation scale is a second moment; you reason about it as a variance")])

N("arch.residual.residual-stream-signal-propagation", "Residual stream, initialisation and signal propagation", T,
  "Every block adds its output to a running vector per position (the residual stream); the identity path, together with the scale of initial weights, keeps activations and gradients from exploding or vanishing across 60-126 layers.",
  "Decoder block (why depth is trainable at all); also the vocabulary B9 uses for circuits ('reads from and writes to the residual stream').",
  "stable-foundation", "Residual connections date from 2015 and were treated as fixed until recently. Now an active edge: DeepSeek-V4 replaces the single identity path with manifold-constrained hyper-connections (four parallel streams mixed by a doubly stochastic matrix); follow-ups (mHC-lite, sHC) dispute the construction.",
  [W("DeepSeek-V4 replaces standard residual connections with mHC: expansion factor 4, residual mapping projected onto doubly stochastic matrices with 20 Sinkhorn-Knopp iterations.", "ds4", "fetched"),
   W("Gemini 2.5 credits 'enhancing large-scale training stability, signal propagation and optimization dynamics' for a boost straight out of pre-training (method not given).", "gemini25", "fetched"),
   W("DeepSeek-V3 initialises all learnable parameters with standard deviation 0.006.", "ds3", "fetched"),
   W("mHC paper: constraining hyper-connection matrices restores the identity-mapping property; 6.7% extra training time at expansion 4 (authors' in-house runs).", "mhc", "snippet")],
  "You can measure activation and gradient norms per layer at initialisation in a deep transformer, predict how they change when you remove the skip path or multiply the init std by 3, and explain why a doubly stochastic mixing of streams preserves the mean signal.",
  L("udl", "circuits"),
  [("ml.neural-nets-backprop", "the problem being solved is gradients vanishing or exploding through depth"),
   ("math.calculus.jacobians", "signal propagation is the behaviour of a product of per-layer Jacobians; identity + small keeps it near 1"),
   ("math.prob.random-variables-expectation", "initialisation is chosen so activation variance is preserved in expectation"),
   ("math.linalg.eigen-svd", "exploding/vanishing is the singular-value spectrum of that product; doubly stochastic matrices have spectral norm 1")])

N("arch.ffn.swiglu-mlp", "Position-wise feed-forward layer with SwiGLU", T,
  "A two-layer MLP applied to each position independently; in the SwiGLU form the hidden activation is Swish(W1 x) multiplied elementwise by a second linear projection (a gate), then projected back.",
  "Decoder block (its per-position sub-layer, holding most parameters in a dense model); MoE (each expert is one of these).",
  "current", "SwiGLU displaced ReLU/GELU around 2023 and is in every report read; 2026 reports add clamping for stability.",
  [W("Llama 3: SwiGLU activation; FFN dimension 53,248 against model dimension 16,384 in the 405B model.", "llama3", "fetched"),
   W("gpt-oss experts use a gated SwiGLU with clamping and a residual connection.", "gptoss", "fetched"),
   W("DeepSeek-V4 clamps SwiGLU to [-10, 10] for stability.", "ds4", "fetched"),
   W("DeepSeek-V3: each MoE expert uses SwiGLU with intermediate dimension 2048.", "ds3", "fetched")],
  "You can implement a SwiGLU FFN, count its parameters (three matrices) for Llama 3 405B's dimensions, derive its gradient by hand, and explain why a 2/3 hidden-width factor keeps parameter count equal to a ReLU MLP.",
  L("cs336", "udl"),
  [("ml.neural-nets-backprop", "it is a plain MLP trained by backprop"),
   ("math.linalg.matrix-multiplication", "up-projection, gate and down-projection are matrix products; they dominate FLOPs"),
   ("math.calculus.derivatives", "Swish/SiLU and the multiplicative gate are understood through their derivatives (smooth, non-zero for negative inputs)")])

N("arch.embedding.token-embedding-unembedding", "Token embedding and unembedding (LM head)", T,
  "A table mapping each token id to a d-dimensional vector at the input, and a d-by-vocabulary matrix at the output whose product with the final residual vector gives one logit per vocabulary item; the two may share weights.",
  "Decoder block: the only places where discrete tokens meet the continuous stack; fixes the cost and precision treatment of the vocabulary-sized layers.",
  "stable-foundation", "Mechanism unchanged for a decade. Tying is a size-dependent choice, not a settled rule.",
  [W("Qwen3 ties input and output embeddings for 0.6B, 1.7B and 4B models and unties them from 8B up.", "qwen3", "fetched"),
   W("DeepSeek-V3 keeps the embedding module and output head out of FP8 (BF16/FP32), and shares both with its multi-token-prediction module.", "ds3", "fetched"),
   W("Erdil counts the unembedding separately in active parameters: N_active = N_attention + N_feedforward/s + N_unembedding.", "erdil", "fetched")],
  "You can compute the embedding and unembedding parameter counts for a 151,669-token vocabulary at d = 4096, implement both with and without weight tying, and read out the top-5 next tokens from a final hidden state by hand.",
  L("slp3", "karpathy_gpt"),
  [("arch.tokenisation.byte-level-bpe", "token ids index the table; vocabulary size sets both matrices' shape"),
   ("math.linalg.vectors-dot-product", "a logit is the dot product of the final hidden vector with a token's output vector"),
   ("ml.softmax-classification", "the LM head is a softmax classifier over the vocabulary"),
   ("arch.objective.autoregressive-next-token", "the head's output is defined as the next-token distribution")])

N("arch.objective.autoregressive-next-token", "Autoregressive next-token factorisation", T,
  "Writing the probability of a sequence as a product of next-token conditionals and training all of them at once by cross-entropy (teacher forcing); generation samples one token at a time and feeds it back.",
  "Causal attention (the mask is this factorisation made structural), the LM head (its output is one conditional), and the KV cache (decoding is sequential because of it). Shared with B1, which owns the theory.",
  "stable-foundation", "The objective in every report read. Active edges are small: multi-token-prediction auxiliaries (DeepSeek-V3/V4 depth 1; Step 3.5 Flash uses MTP-3 at inference too). Text diffusion is the non-autoregressive rival, commercially real but not at the frontier (see excluded).",
  [W("DeepSeek-V3 adds depth-1 multi-token prediction (each position also predicts one further token), loss weight 0.3 then 0.1; the module can be dropped or reused for speculative decoding.", "ds3", "fetched"),
   W("DeepSeek-V4 keeps MTP depth 1 and pre-trains on more than 32T tokens with the next-token objective.", "ds4", "fetched"),
   W("Erdil: input tokens are processed in parallel, output tokens sequentially (about 17% vs 50%+ utilisation), so 'input tokens should be priced 3 times cheaper than output tokens'.", "erdil", "fetched")],
  "You can write the sequence log-likelihood as a sum of next-token log-probabilities, compute a model's loss and perplexity on a text by hand from its logits, and explain why training is parallel over positions while generation is not.",
  L("slp3", "cs336"),
  [("math.prob.conditional-bayes", "the factorisation is the chain rule of probability"),
   ("ml.softmax-classification", "each conditional is a softmax over the vocabulary trained by cross-entropy"),
   ("math.info.entropy-cross-entropy-kl", "the loss is cross-entropy in nats or bits per token; perplexity is its exponential"),
   ("math.stats.estimation-mle", "minimising it is maximum-likelihood estimation of the conditionals")])

N("arch.stability.attention-logit-control", "Attention-logit control (QK-Norm, sinks, clipping)", T,
  "Keeping query-key dot products in a range where softmax is not saturated, by normalising queries and keys before the product (QK-Norm), giving the softmax an escape term (attention sink), or bounding the projection weights.",
  "GQA/MLA node: the attention variant decides which control is possible, and without one, trillion-parameter runs diverge. It is the documented coupling between B2 and B3.",
  "current", "Same failure, three fixes in three labs: Qwen3 normalises in the architecture; Kimi K2 could not (MLA) and clips weights in the optimiser (owned by B3); DeepSeek-V4 changed its attention so RMSNorm on queries and KV entries works and dropped QK-Clip.",
  [W("Qwen3 removes the QKV bias and introduces QK-Norm 'to ensure stable training'.", "qwen3", "fetched"),
   W("Kimi K2: exploding attention logits when scaling Muon; QK-Norm 'is not applicable to multi-head latent attention (MLA), because its Key matrices are not fully materialized during inference'; QK-Clip rescales by min(1, tau/S_max) with tau = 100.", "k2", "fetched"),
   W("DeepSeek-V4 applies RMSNorm to queries and KV entries, adds a learned sink term to the softmax denominator, and does not use QK-Clip.", "ds4", "fetched")],
  "You can reproduce softmax saturation by scaling Q and K, show the gradient through attention vanishing, add QK-Norm with a learned temperature and show the logit bound it implies, and explain why that fix needs explicit keys.",
  L("g_qk", "k2"),
  [("arch.attention.causal-self-attention", "the logits being controlled are attention's"),
   ("arch.norm.rmsnorm-prenorm", "QK-Norm is RMS/L2 normalisation applied to queries and keys"),
   ("math.linalg.norms-projections", "a dot product of unit vectors is a cosine, bounded by 1; the bound is the whole argument"),
   ("math.numerics.floating-point", "logits in the hundreds or thousands saturate exp() and lose all gradient in 16-bit arithmetic")])

N("arch.attention.sparse-windowed-attention", "Windowed, sparse and compressed attention", T,
  "Attention in which a token sees only a local window, or a selected top-k subset, or a pooled/compressed summary of distant tokens, usually alternated with or added to a dense path so that long-range information still flows.",
  "Long-context design: this is how 2026 open models reach 1M tokens and how several cut cost at 128K.",
  "current", "Sliding windows are an old idea (Longformer, 2020) that returned as a production default (Gemma 3, gpt-oss, Step 3.5 Flash, Trinity Large); learned sparse selection over compressed entries is new in 2025-26 (DeepSeek Sparse Attention, then V4's CSA/HCA; GLM-5 adopted DSA). No independent comparison of the schemes was found.",
  [W("gpt-oss alternates banded-window attention (128 tokens) with fully dense layers.", "gptoss", "fetched"),
   W("DeepSeek-V4: CSA compresses every 4 tokens into one KV entry and a 64-head 'lightning indexer' picks the top 1024 (Pro) entries; HCA compresses every 128 tokens and attends densely; both add a 128-token sliding-window branch.", "ds4", "fetched"),
   W("GLM-5 (744B / 40B active) moved to MLA plus DeepSeek Sparse Attention; Trinity Large alternates local:global attention 3:1 with a 4096 window.", "raschka26", "fetched")],
  "You can implement sliding-window attention and a top-k sparse attention over pooled keys, compute their FLOPs and cache bytes at 1M tokens against dense attention, and construct a retrieval task that the window alone fails and the dense or indexed path solves.",
  L("g_swa", "ds4"),
  [("arch.attention.causal-self-attention", "each scheme is dense attention with a restricted or compressed key set"),
   ("cs.algorithms-complexity", "the gain is from O(n^2) to O(n w) or O(n k); top-k selection is itself an algorithmic cost"),
   ("sys.inference.kv-cache-decoding", "what is compressed is the cache; what is windowed is the cache read per token")])

N("arch.lowrank.low-rank-projection", "Low-rank factorised projections", T,
  "Replacing a d-by-d linear map with a product of a d-by-r and an r-by-d map (r much smaller than d), so the intermediate r-dimensional vector is a compressed code that can be stored or shared.",
  "MLA: the cached latent is exactly this r-dimensional code (r = 512 against d = 7168), and the per-head keys and values are its up-projections.",
  "current", "The mathematics is the settled Eckart-Young theory; its use as an architectural bottleneck (MLA, LoRA adapters, LatentMoE) is current.",
  [W("DeepSeek-V3 MLA: keys and values share a latent of dimension 512 in a model of hidden dimension 7168; queries use a 1536-dimensional latent.", "ds3", "fetched"),
   W("DeepSeek-V2 introduced MLA, compressing the KV cache 'into a latent vector': 93.3% smaller KV cache and 5.76x generation throughput versus DeepSeek 67B.", "ds2", "fetched"),
   W("DeepSeek-V3 recomputes MLA up-projections during backprop instead of caching them, to save memory.", "ds3", "memory")],
  "You can factor a weight matrix by truncated SVD, state the error in terms of discarded singular values, and show that attention with W_K = U_K W_down only needs W_down x cached, absorbing U_K into the query side.",
  L("g_mla", "strang"),
  [("math.linalg.eigen-svd", "rank, and the best rank-r approximation, are defined by the SVD"),
   ("math.linalg.matrix-multiplication", "the trick is associativity: (q^T U)(W_down x) = q^T (U W_down x)")])

N("arch.moe.routing-load-balancing", "MoE routing and load balancing", T,
  "The router scores each token against every expert, keeps the top k, and weights their outputs; because top-k is discrete, training needs a mechanism (auxiliary loss or adaptive bias) that keeps experts evenly used instead of collapsing onto a few.",
  "MoE (without balanced routing most experts are dead weight) and expert parallelism (uneven load is uneven GPU load).",
  "current", "No convergence across labs: DeepSeek-V3 uses sigmoid scores, a bias-based 'auxiliary-loss-free' balancer and one shared expert; Qwen3 drops shared experts and uses a global-batch balancing loss; gpt-oss uses softmax over the selected top-4; DeepSeek-V4 switches to sqrt(softplus) scores and hash-routes its first three MoE layers.",
  [W("DeepSeek-V3: sigmoid affinity, top-K then normalise; a per-expert bias, lowered when overloaded, used for routing only (update speed 0.001); sequence-wise balance loss weight 0.0001; no token dropping.", "ds3", "fetched"),
   W("Qwen3 MoE: 128 experts, 8 active, shared experts excluded, global-batch load-balancing loss.", "qwen3", "fetched"),
   W("gpt-oss: top-4 of 128 experts, outputs weighted by a softmax over only the selected experts.", "gptoss", "fetched"),
   W("DeepSeek-V4: sqrt(softplus) affinity, auxiliary-loss-free balancing, hash routing in the first 3 MoE layers.", "ds4", "fetched")],
  "You can implement top-k routing with (a) an auxiliary balance loss and (b) a DeepSeek-style routing bias, plot per-expert load over training for each, and reproduce routing collapse by removing both.",
  L("moesurvey", "ds3"),
  [("ml.softmax-classification", "the router is a linear classifier over experts; gates are its normalised scores"),
   ("ml.neural-nets-backprop", "top-k is non-differentiable: only chosen experts get gradient, which is why collapse happens"),
   ("math.prob.distributions", "load balance is a statement about the distribution of tokens over experts (target: uniform)")])

N("arch.accounting.params-flops-memory", "Resource accounting: parameters, FLOPs and bytes", T,
  "Counting, from a config alone, how many parameters each component has, how many floating-point operations one token costs in the forward pass, and how many bytes of weights and cache must sit in memory.",
  "MoE (total vs active), GQA/MLA (head count vs FLOPs, bytes of cache per token), KV cache and roofline nodes; also the 'N' and 'C' that B5's scaling laws are stated in.",
  "stable-foundation", "Plain arithmetic, but taught as its own lecture in current courses because MoE and long context made the naive counts wrong.",
  [W("CS336 Spring 2026 lecture 2: 'PyTorch (einops) and resource accounting: FLOPs, memory, arithmetic intensity'.", "cs336", "fetched"),
   W("Kimi K2 justifies 64 heads by accounting: 128 heads cost 83% more inference FLOPs at 128k context.", "k2", "fetched"),
   W("gpt-oss-120b: 116.8B total, 5.1B active parameters; 60.8 GiB checkpoint at about 4.25 bits per MoE parameter, fitting one 80 GB GPU.", "gptoss", "fetched")],
  "You can take Llama 3 405B's published table (126 layers, d = 16,384, FFN 53,248, 128 heads, 8 KV heads) and reproduce its parameter count to within 5%, then give FLOPs per token and weight bytes at BF16.",
  L("cs336", "erdil"),
  [("math.linalg.matrix-multiplication", "a linear layer of m-by-n weights costs about 2mn FLOPs per token; everything is sums of these"),
   ("cs.algorithms-complexity", "attention's per-token cost grows with context; you need asymptotics as well as constants"),
   ("math.numerics.floating-point", "bytes = parameters x bits per number; BF16, FP8 and FP4 change the answer by 4x")])

N("sys.inference.kv-cache-decoding", "KV cache and the prefill/decode split", T,
  "During generation each layer stores the keys and values of all previous tokens so a new token costs one attention read rather than a recomputation; reading the prompt (prefill) is parallel, generating (decode) is one token at a time and reads the whole cache each step.",
  "GQA/MLA (they shrink it), long-context design and sparse attention (they bound what is read), linear hybrids (they replace it with a fixed state).",
  "current", "The mechanism is settled; its economics became a modelled subject in 2025 and its storage format is now a design variable (mixed-precision caches in DeepSeek-V4).",
  [W("Mistral Large 2 has about 360 KB of KV cache per token; at 100K context that is about 36 GB read per generated token, exceeding the 244 GB weight read above batch size about 77.", "erdil", "fetched"),
   W("DeepSeek-V4 stores the KV cache in BF16 for RoPE dimensions and FP8 for the rest, roughly halving it.", "ds4", "fetched"),
   W("vLLM manages attention state as a paged KV cache in 16-token blocks (about 64 KiB each for Nemotron-Nano-12B-v2).", "vllm", "fetched")],
  "You can add a KV cache to your own transformer's generate loop, verify identical outputs with and without it, measure the speed-up, and compute the cache size in GB for a given config at 128K context and batch 32.",
  L("erdil", "cs336"),
  [("arch.attention.causal-self-attention", "causality is what makes past keys and values reusable"),
   ("cs.systems.memory-hierarchy", "the cache lives in accelerator memory and is re-read every step; capacity and bandwidth are the limits"),
   ("arch.accounting.params-flops-memory", "its size is layers x KV heads x head dim x 2 x bytes, per token"),
   ("sys.inference.roofline-memory-bandwidth", "whether cache reads or arithmetic bound decoding speed is a roofline question")])

N("sys.inference.roofline-memory-bandwidth", "Memory-bandwidth bound on decoding (roofline reasoning)", T,
  "A token cannot be produced faster than the weights (and cache) it touches can be read from memory, nor faster than the arithmetic can run; latency is the larger of the two, and batching trades one against the other.",
  "MoE (why stored capacity is cheap but touched parameters are not), KV cache (when cache reads dominate). This is the piece of B7 that architecture cannot be understood without.",
  "current", "The roofline model is a 2009 standard; its application to LLM serving is 2025 work with a simplified model whose author calls it 'crude' and its figures upper bounds.",
  [W("Reading 80 GB of HBM takes about 24 ms at an H100's 3.3 TB/s, capping a card-filling model near 41 tokens/s per request; token latency = max(p N / B, 2 FLOP N b / C).", "erdil", "fetched"),
   W("Optimal batch size is where parameter-read time equals arithmetic time; for MoE the expected fraction of FFN parameters read is 1 - (1 - 1/s)^b.", "erdil", "fetched"),
   W("Serving speed of a dense model follows an inverse-square-root law in parameter count, matching PaLM 8B/62B/540B latencies of 4, 13 and 32 ms per token.", "erdil", "fetched")],
  "You can estimate single-stream tokens/s and the optimal batch size for a given model on a given accelerator from parameter count, precision, memory bandwidth and peak FLOP/s, and say whether it is memory-bound or compute-bound.",
  L("erdil", "roofline"),
  [("cs.systems.memory-hierarchy", "bandwidth and capacity of accelerator memory are the inputs"),
   ("cs.systems.parallel-computing", "batching and prefill are parallel work; decode is the serial part that sets latency"),
   ("arch.accounting.params-flops-memory", "the two terms are bytes to read and FLOPs to execute")])

N("sys.parallelism.expert-parallelism", "Expert parallelism and all-to-all token dispatch", T,
  "Placing different experts on different GPUs and, at every MoE layer, sending each token's activation to the GPUs holding its chosen experts and back; communication volume and its evenness are set by the router.",
  "MoE: this is what lets a trillion-parameter MoE avoid tensor parallelism, and its communication cost is what constrains expert count, routing and layer placement.",
  "current", "Documented in detail only by DeepSeek-V3 (2024); a 2026 survey treats expert parallelism as one of four MoE 'control planes'. Closed labs' practice is unknown.",
  [W("DeepSeek-V3 limits each token to experts on at most 4 nodes (node-limited routing) to bound communication.", "ds3", "fetched"),
   W("A 2026 survey organises MoE systems around expert topology, routing, balance and expert parallelism, tying routing choices to token dispatch and all-to-all communication.", "moesurvey26", "snippet"),
   W("DeepSeek-V3 trains with 64-way expert parallelism and no tensor parallelism; its decode deployment unit is 320 GPUs with one expert per GPU (from the prior systems note, not re-read this session).", "ds3", "memory")],
  "You can sketch the all-to-all exchange for one MoE layer with experts on 8 GPUs, compute bytes sent per token per layer for a given hidden size, and explain how unbalanced routing turns into a straggler.",
  L("ds3", "cs336"),
  [("cs.systems.parallel-computing", "it is a data-partitioning scheme with a communication step per layer"),
   ("cs.systems.networking", "all-to-all volume and latency over the interconnect are the price of sparsity"),
   ("arch.moe.routing-load-balancing", "the router decides who talks to whom and how evenly")])

# ---------------- classical ML layer
N("ml.neural-nets-backprop", "Neural networks and backpropagation", T,
  "A network is a composition of linear maps and nonlinearities; backpropagation computes the gradient of a scalar loss with respect to every weight by applying the chain rule from output to input, reusing intermediate results.",
  "FFN/SwiGLU, normalisation, residual/signal-propagation and MoE routing nodes: each is a statement about what flows forward and backward through a layer. Shared with B3.",
  "stable-foundation", "Algorithm from the 1980s, universal since 2012; not disputed.",
  [W("Kimi K2 recomputes LayerNorm and SwiGLU during the backward pass instead of storing their activations, to cut memory.", "k2", "fetched"),
   W("CS336 Spring 2026 Assignment 1 has students implement the Transformer and optimizer and train a minimal language model.", "cs336", "fetched")],
  "You can derive the backward pass of a two-layer MLP with softmax cross-entropy on paper, implement it in NumPy without autograd, and match PyTorch's gradients to 1e-6.",
  L("udl", "micrograd"),
  [("math.calculus.chain-rule", "backprop is the chain rule applied in reverse order"),
   ("math.calculus.multivariable-gradients", "the object computed is the gradient of the loss with respect to each weight tensor"),
   ("math.linalg.matrix-multiplication", "the forward pass is matrix products; the backward pass is products with their transposes"),
   ("math.opt.gradient-descent-sgd", "gradients exist to be used in a descent step"),
   ("ml.supervised-learning-generalisation", "supplies the loss, the data split and the reason to train"),
   ("cs.programming.pytorch-autodiff", "in practice backprop is run by autograd; you must be able to check it")])

N("ml.softmax-classification", "Softmax classification and cross-entropy loss", T,
  "Mapping a vector of real scores to a probability distribution with exp-and-normalise, and training it by minimising the negative log-probability of the correct class.",
  "Attention weights, the LM head, the next-token objective and MoE routers all use this one operation.",
  "stable-foundation", "Multinomial logistic regression; textbook material for decades.",
  [W("gpt-oss gives each attention head a learned bias in the softmax denominator, and weights experts by a softmax over the selected top-4.", "gptoss", "fetched"),
   W("DeepSeek-V4 adds a learned sink term to the attention softmax denominator.", "ds4", "fetched")],
  "You can derive that the gradient of softmax cross-entropy with respect to the logits is (p - y), implement a numerically stable log-softmax, and explain what temperature does to the distribution.",
  L("slp3", "cs229"),
  [("math.prob.distributions", "the output is a categorical distribution"),
   ("math.info.entropy-cross-entropy-kl", "the loss is the cross-entropy between the label and the prediction"),
   ("math.stats.estimation-mle", "minimising it is maximum likelihood for the categorical model"),
   ("math.calculus.multivariable-gradients", "you need the gradient with respect to a vector of logits"),
   ("ml.supervised-learning-generalisation", "it is the canonical supervised classifier")])

N("ml.supervised-learning-generalisation", "Supervised learning and generalisation", T,
  "Fitting a parametric function to input-output examples by minimising an average loss, and judging it on held-out data rather than on what it was fitted to.",
  "Backprop and softmax classification are instances of it; every architecture comparison in the reports is a held-out-loss comparison.",
  "stable-foundation", "Settled framing; what is contested (why over-parameterised models generalise) belongs to B1, not here.",
  [W("Kimi K2 chooses 64 over 128 heads from validation loss (0.5-1.2% better) against inference cost, and picks MoE sparsity from training and validation loss curves.", "k2", "fetched"),
   W("CS336 lists a machine-learning course (CS221/229/230/124/224N) as a prerequisite.", "cs336", "fetched")],
  "You can split data into train/validation/test, fit a model by minimising a loss, plot both curves, and say from them whether a change helped or merely overfit.",
  L("cs229", "bishop"),
  [("math.prob.random-variables-expectation", "the target is expected loss over a data distribution; a validation set estimates it"),
   ("math.stats.estimation-mle", "most losses are negative log-likelihoods"),
   ("math.opt.gradient-descent-sgd", "fitting is done by stochastic gradient steps")])

N("cs.programming.pytorch-autodiff", "PyTorch tensors and automatic differentiation", T,
  "Programming with n-dimensional arrays (shapes, broadcasting, einsum) in a framework that records operations and computes gradients of a scalar with respect to any tensor.",
  "Attention (a four-index tensor program) and backprop (run and checked through autograd); the working language of every architecture paper and course.",
  "current", "PyTorch has been the research default since about 2019; kernels are increasingly written in Triton beneath it.",
  [W("CS336 Spring 2026 requires PyTorch experience; lecture 2 is 'PyTorch (einops) and resource accounting'.", "cs336", "fetched"),
   W("vLLM's Mamba and linear-attention kernels are implemented in Triton and integrated with torch.compile and CUDA Graphs.", "vllm", "fetched")],
  "You can write attention with einsum without looking up shapes, use autograd to get gradients of a custom function, and check them against finite differences.",
  L("pytorch", "micrograd"),
  [("cs.programming.python", "the host language"),
   ("math.calculus.chain-rule", "autodiff is the chain rule mechanised on a computation graph"),
   ("math.linalg.matrix-multiplication", "tensors and their contractions generalise matrices and matrix products")])

# ---------------- foundations
def Fo(id, name, definition, why, world, check, learn):
    N(id, name, F, definition, why, SF, "Standard undergraduate material, settled for decades; kept because the dependents use it directly.", world, check, learn)

Fo("math.linalg.vectors-dot-product", "Vectors and the dot product",
   "Vectors as lists of numbers with addition and scaling; the dot product as a measure of alignment (|a||b|cos).",
   "Attention scores, RoPE's invariance and the LM head's logits are all dot products.",
   [W("gpt-oss: 64 query heads of dimension 64; each attention score is the dot product of a 64-dimensional query and key.", "gptoss", "fetched")],
   "You can compute dot products and cosine similarity by hand and explain geometrically why a larger dot product means 'more attention'.",
   L("vmls", "strang"))
Fo("math.linalg.matrix-multiplication", "Matrices and matrix multiplication",
   "Matrices as linear maps; multiplication as composition; shapes, transposes, associativity.",
   "Every layer (attention projections, FFN, experts, unembedding) is a matrix product; FLOP counts and MLA's absorption trick are facts about it.",
   [W("Erdil's cost model charges arithmetic per token over active parameters, N_active = N_attention + N_feedforward/s + N_unembedding, i.e. over the matrix products actually executed.", "erdil", "fetched"),
    W("DeepSeek-V3 keeps embedding, output head, MoE gating, normalisation and attention operators in BF16/FP32 while the remaining linear computation runs in FP8.", "ds3", "fetched")],
   "You can multiply matrices by hand, predict output shapes of chained products, and count the scalar multiplications in an m-by-n times n-by-p product.",
   L("strang", "vmls"))
Fo("math.linalg.norms-projections", "Norms, normalisation and projections",
   "Length of a vector (Euclidean norm, RMS), unit vectors, cosine, and projecting a vector onto a direction or subspace.",
   "RMSNorm is division by an RMS; QK-Norm bounds logits because dot products of unit vectors are cosines.",
   [W("DeepSeek-V4 applies RMSNorm to queries and KV entries, which is why it no longer needs QK-Clip.", "ds4", "fetched")],
   "You can normalise a vector, prove |a.b| <= |a||b|, and compute the projection of one vector onto another.",
   L("vmls", "mml"))
Fo("math.linalg.eigen-svd", "Eigenvalues and the singular value decomposition",
   "Eigenvalues/eigenvectors of square matrices; the SVD of any matrix; rank; best low-rank approximation; spectral norm.",
   "Low-rank projections (MLA) are rank statements; signal propagation and doubly stochastic residual mixing are spectral-norm statements.",
   [W("DeepSeek-V3's MLA caches a 512-dimensional latent in a 7168-dimensional model: a rank-512 bottleneck on the key/value maps.", "ds3", "fetched"),
    W("DeepSeek-V4's Muon optimiser orthogonalises updates with 10 Newton-Schulz steps (driving singular values toward 1 without an explicit SVD).", "ds4", "fetched")],
   "You can compute an SVD numerically, truncate it to rank r, state the approximation error from the discarded singular values, and relate the largest singular value to how much a matrix can stretch a vector.",
   L("strang", "mml"))
Fo("math.calculus.derivatives", "Derivatives of single-variable functions",
   "Rate of change, differentiation rules, derivatives of exp, log and sigmoid-like functions.",
   "Activation functions (Swish/SiLU, sigmoid gates, softplus) are chosen and clamped by the behaviour of their derivatives.",
   [W("DeepSeek-V4 clamps SwiGLU to [-10, 10] for stability and switches router scores from sigmoid to sqrt(softplus).", "ds4", "fetched")],
   "You can differentiate x*sigmoid(x) and softplus(x) by hand and sketch both functions and their derivatives.",
   L("1801", "mml"))
Fo("math.calculus.chain-rule", "The chain rule",
   "The derivative of a composition is the product of the derivatives of its parts.",
   "Backpropagation and automatic differentiation are this rule applied systematically.",
   [W("Kimi K2 trades memory for compute by recomputing LayerNorm and SwiGLU in the backward pass: a choice about which chain-rule intermediates to store.", "k2", "fetched")],
   "You can differentiate a three-deep composition by hand and draw its computation graph with local derivatives on the edges.",
   L("1801", "parr"))
Fo("math.calculus.multivariable-gradients", "Partial derivatives and gradients",
   "Derivatives of a scalar function of many variables; the gradient vector and its meaning as the direction of steepest ascent.",
   "Training is defined by the gradient of the loss with respect to each weight; softmax cross-entropy's gradient is the first one to derive.",
   [W("DeepSeek-V4 routes each parameter group's gradient to Muon (most matrices) or AdamW (embeddings, prediction head, RMSNorm weights).", "ds4", "fetched")],
   "You can compute the gradient of a scalar function of a vector by hand and verify it with finite differences.",
   L("1802", "matcalc"))
Fo("math.calculus.jacobians", "Jacobians and vector-valued derivatives",
   "The matrix of all partial derivatives of a vector-valued function; composition multiplies Jacobians.",
   "Signal propagation through a deep residual stack is the behaviour of a long product of layer Jacobians.",
   [W("Gemini 2.5 reports progress on 'training stability, signal propagation and optimization dynamics'.", "gemini25", "fetched"),
    W("DeepSeek-V4 constrains its residual mixing matrix to be doubly stochastic (Sinkhorn-Knopp, 20 iterations).", "ds4", "fetched")],
   "You can write the Jacobian of softmax and of a linear layer, and explain why the Jacobian of x + f(x) is I + J_f.",
   L("matcalc", "parr"))
Fo("math.prob.random-variables-expectation", "Random variables, expectation and variance",
   "Quantities with a distribution; their mean and variance; linearity of expectation; independence.",
   "Initialisation scale and normalisation are variance arguments; validation loss is an estimate of an expectation.",
   [W("DeepSeek-V3 initialises all learnable parameters at standard deviation 0.006.", "ds3", "fetched"),
    W("Erdil: the expected fraction of MoE feed-forward parameters read by a batch of size b at sparsity s is 1 - (1 - 1/s)^b.", "erdil", "fetched")],
   "You can compute the mean and variance of a sum of independent variables and derive the variance of a linear layer's output given its init std and fan-in.",
   L("stat110", "mml"))
Fo("math.prob.conditional-bayes", "Conditional probability and the chain rule of probability",
   "P(A|B), Bayes' rule, and factoring a joint distribution into a product of conditionals.",
   "The autoregressive objective is the chain rule of probability applied to a token sequence.",
   [W("DeepSeek-V3 trains next-token prediction plus a depth-1 multi-token-prediction head that predicts one further token.", "ds3", "fetched")],
   "You can factor P(x1, x2, x3) into conditionals in any order and compute a sequence probability from a table of next-token probabilities.",
   L("stat110", "slp3"))
Fo("math.prob.distributions", "Discrete probability distributions",
   "Categorical, Bernoulli and uniform distributions; normalisation; sampling from a distribution.",
   "Softmax outputs, attention weights and MoE gates are categorical distributions; load balance targets a uniform one.",
   [W("DeepSeek-V3 normalises the affinity scores of the selected top-K experts to form the gates.", "ds3", "fetched"),
    W("gpt-oss weights each selected expert by a softmax over only the top-4.", "gptoss", "fetched")],
   "You can normalise a vector of non-negative scores into a categorical distribution, sample from it, and compute how far an empirical expert-load histogram is from uniform.",
   L("stat110", "bishop"))
Fo("math.stats.estimation-mle", "Maximum-likelihood estimation",
   "Choosing parameters that make the observed data most probable; equivalently minimising negative log-likelihood.",
   "Pretraining is MLE of next-token conditionals; cross-entropy loss is its negative log-likelihood.",
   [W("DeepSeek-V4-Pro is pre-trained on 33T tokens by next-token prediction, i.e. maximum likelihood over that corpus.", "ds4", "fetched")],
   "You can derive the MLE of a categorical distribution from counts and show it minimises cross-entropy with the empirical distribution.",
   L("cs229", "bishop"))
Fo("math.info.entropy-cross-entropy-kl", "Entropy, cross-entropy and KL divergence",
   "Entropy as average surprise in bits; cross-entropy as the cost of coding one distribution with another; KL as their gap.",
   "The training loss is a cross-entropy; tokenisers are compared by compression; patch-based alternatives segment by entropy.",
   [W("Llama 3's tokenizer improved English compression from 3.17 to 3.94 characters per token.", "llama3", "fetched"),
    W("The Byte Latent Transformer sets patch boundaries by the entropy of the next byte.", "blt", "fetched")],
   "You can compute entropy, cross-entropy and KL for two small distributions by hand and convert a loss in nats per token to bits per byte and to perplexity.",
   L("mackay", "slp3"))
Fo("math.opt.gradient-descent-sgd", "Gradient descent and stochastic gradient descent",
   "Iteratively moving parameters against the gradient of the loss, estimated on mini-batches, with a step size (learning rate).",
   "What backprop's gradients are for; the minimum needed here before B3 takes over with AdamW and Muon.",
   [W("DeepSeek-V4-Pro: Muon (momentum 0.95, weight decay 0.1) for most parameters, AdamW for the rest; learning rate peaks at 2.0e-4 and decays to 2.0e-5.", "ds4", "fetched")],
   "You can implement mini-batch SGD with momentum for a small model and show the effect of a learning rate that is 10x too high and 10x too low.",
   L("d2lopt", "cs229"))
Fo("math.numerics.floating-point", "Floating-point arithmetic",
   "How real numbers are stored in a fixed number of bits (sign, exponent, mantissa); rounding, overflow, underflow and the range/precision trade-off of 32-, 16-, 8- and 4-bit formats.",
   "Softmax saturation and logit control are overflow/precision facts; bytes of weights and cache depend on the format.",
   [W("DeepSeek-V4 stores KV cache in BF16 for RoPE dimensions and FP8 elsewhere, routed expert weights in FP4, and runs its attention indexer in FP4.", "ds4", "fetched"),
    W("gpt-oss stores MoE weights in MXFP4 at about 4.25 bits per parameter.", "gptoss", "fetched")],
   "You can decode a 16-bit float's bit pattern, show exp(100) overflowing in half precision, and implement log-sum-exp so that softmax stays finite.",
   L("goldberg", "cs336"))
Fo("cs.algorithms-complexity", "Algorithms and asymptotic complexity",
   "Counting time and memory as a function of input size (big-O), and basic data structures (hash maps, heaps) and greedy algorithms.",
   "Attention's quadratic cost, the linear-time claim of state-space layers, top-k selection and BPE training are all stated this way.",
   [W("vLLM: KV-cache memory grows linearly with sequence length and prefill latency quadratically, which is the stated reason for hybrid models.", "vllm", "fetched"),
    W("DeepSeek-V4's CSA selects a top-1024 set of compressed entries per query instead of attending to all of them.", "ds4", "fetched")],
   "You can state and justify the time and memory complexity of dense attention, sliding-window attention and a recurrent state update in sequence length n, and implement top-k selection in O(n log k).",
   L("6006", "cs336"))
Fo("cs.programming.python", "Python programming",
   "Writing, running and debugging programs in Python: data structures, functions, classes, files, packages.",
   "Tokeniser implementation and everything built on PyTorch.",
   [W("CS336 Spring 2026 requires 'proficiency in Python and software engineering'; assignments give minimal scaffolding.", "cs336", "fetched")],
   "You can write a 200-line program with tests that reads a text file, counts byte-pair frequencies with a dictionary, and runs in reasonable time on 100 MB.",
   L("pytut", "cs336"))
Fo("cs.systems.memory-hierarchy", "The memory hierarchy: capacity, bandwidth and locality",
   "Computers store data in tiers (cache, RAM/accelerator memory, disk) that trade size for speed; moving bytes between memory and the processor has a finite rate.",
   "KV-cache cost and the bandwidth bound on decoding are capacity and bytes-per-second arguments.",
   [W("An H100 holds 80 GB of HBM readable at about 3.3 TB/s, so one full read takes about 24 ms.", "erdil", "fetched"),
    W("CS336 lists 'basic memory hierarchy concepts' among its prerequisites.", "cs336", "fetched")],
   "You can compute how long it takes to stream a given number of gigabytes at a given bandwidth, and explain why a program that touches memory sequentially is faster than one that touches it at random.",
   L("csapp", "6172"))
Fo("cs.systems.parallel-computing", "Parallel computing basics",
   "Splitting work across many processors; speed-up and its serial bottleneck (Amdahl); data parallelism versus pipeline stages; batching.",
   "Prefill is parallel and decode is serial; expert parallelism is a way of splitting a model across devices.",
   [W("Erdil: prefill reaches 50%+ utilisation because input tokens are processed in parallel, while decode sits near 17% for Llama 3 70B.", "erdil", "fetched")],
   "You can apply Amdahl's law to a workload with a serial fraction, and explain why batching raises throughput but not single-request latency.",
   L("6172", "cs336"))
Fo("cs.systems.networking", "Computer networking basics",
   "Links have bandwidth and latency; messages between machines cost time proportional to size plus a fixed delay; topologies limit who can talk to whom cheaply.",
   "Expert parallelism pays an all-to-all exchange per MoE layer; routing constraints exist to bound it.",
   [W("DeepSeek-V3's node-limited routing sends each token to experts on at most 4 nodes.", "ds3", "fetched")],
   "You can estimate the time to send a tensor of given size over a link of given bandwidth and latency, and say when latency rather than bandwidth dominates.",
   L("kurose", "cs336"))
Fo("math.complex.rotations-sinusoids", "Complex numbers, rotations and sinusoids",
   "Complex numbers as points in the plane; multiplication by e^{i theta} as rotation; Euler's formula; frequency and wavelength of sinusoids; 2-by-2 rotation matrices.",
   "RoPE rotates coordinate pairs at a ladder of frequencies; YaRN and base-frequency changes rescale those frequencies.",
   [W("RoPE encodes each token's position with a rotation matrix.", "rope", "fetched"),
    W("DeepSeek-V3's YaRN extension rescales rotary frequencies with scale s = 40 (alpha = 1, beta = 32).", "ds3", "fetched")],
   "You can show that multiplying two complex numbers adds their angles, write the 2-by-2 rotation matrix, and compute the wavelength in tokens of RoPE's slowest pair for a given base.",
   L("1803", "ropeexpl"))
Fo("cs.text.unicode-utf8", "Text encoding: Unicode and UTF-8",
   "Characters are numbered code points; UTF-8 writes each as one to four bytes; any text is therefore a sequence of byte values 0-255.",
   "Byte-level BPE starts from these 256 symbols, which is why it can encode any string without an unknown token.",
   [W("Qwen3's tokenizer is byte-level BPE with 151,669 entries.", "qwen3", "fetched"),
    W("DeepSeek-V3's tokenizer is byte-level BPE with a 128K vocabulary.", "ds3", "fetched")],
   "You can encode a string with accents, CJK characters and an emoji to UTF-8 bytes by hand-checking the lengths, and explain why slicing bytes at an arbitrary offset can produce invalid text.",
   L("pyunicode", "minbpe"))
Fo("math.signals.linear-recurrences-state-space", "Linear recurrences and state-space systems",
   "Systems that carry a state updated by h_t = A h_{t-1} + B x_t and read out y_t = C h_t; stability via the size of A; discretising a continuous-time system.",
   "Mamba-style and linear-attention layers are input-dependent versions of this recurrence; their fixed-size state is the alternative to a KV cache.",
   [W("vLLM's account: S4 maps inputs to outputs through a fixed-size latent state with matrices A, B, C; Mamba makes them vary per timestep; a Mamba state is about 2.57 MiB per sequence regardless of length.", "vllm", "fetched")],
   "You can simulate h_t = a h_{t-1} + b x_t, say for which a the state forgets or explodes, and unroll the recurrence into a closed-form weighted sum of past inputs.",
   L("ee263", "mamba"))

excluded = [
 {"name": "Recurrent networks (LSTM/GRU) and seq2seq with attention", "reason": "Replaced by attention; only historical. Linear recurrences are kept instead as the foundation that current state-space/linear-attention layers actually use."},
 {"name": "Encoder-decoder and encoder-only (BERT-style) transformers", "reason": "No disclosed 2024-2026 flagship uses them; decoder-only is the only form the branch's sources describe."},
 {"name": "Sinusoidal and learned absolute position embeddings; T5 relative bias; ALiBi", "reason": "Superseded by RoPE in every report read; not needed to understand RoPE or its extensions."},
 {"name": "Post-norm LayerNorm and BatchNorm", "reason": "Replaced by pre-norm RMSNorm; mentioned only as the contrast inside the RMSNorm node."},
 {"name": "ReLU/GELU feed-forward layers as a separate node", "reason": "SwiGLU is the reported default; the older activations are covered by the derivative foundation."},
 {"name": "WordPiece, SentencePiece-unigram and word-level tokenisers", "reason": "All reports read use byte-level BPE."},
 {"name": "Byte Latent Transformer / tokeniser-free models as a node", "reason": "Single-lab result up to 8B parameters, no frontier adoption found; kept as the contested note on the tokenisation node."},
 {"name": "Random-feature and LSH efficient attention (Performer, Reformer, Linformer)", "reason": "Not used by any model in the 2026 survey read; the efficient-attention ideas that did reach production are windowing, learned sparse selection, and gated linear attention."},
 {"name": "Text diffusion language models (Mercury, Gemini Diffusion, DiffusionGemma)", "reason": "Commercially real and fast, but search results place them at small-to-mid capability, not in the frontier systems the root names; sources are secondary and inconsistent (snippet only). Revisit if a frontier lab ships one."},
 {"name": "Pure (attention-free) state-space models as a separate node", "reason": "No flagship is attention-free; folded into the hybrids node."},
 {"name": "Vision/audio encoders and early-fusion multimodality", "reason": "Real and current (Gemini 2.5, Kimi K2.5, Qwen3.5 are natively multimodal) but outside the root's three target capabilities, and it would be a seventh level-2 child. Flagged for the controller as a scope call rather than judged unimportant."},
 {"name": "Switch-Transformer-style capacity factors and token dropping", "reason": "DeepSeek-V3 states no tokens are dropped in training or inference; current balancing is by bias or batch-level loss."},
 {"name": "Optimisers (AdamW, Muon), schedules and QK-Clip", "reason": "Belong to B3. Only plain SGD is kept as a foundation, and QK-Clip appears only as the optimiser-side counterpart in the logit-control node."},
 {"name": "FP8/FP4 training, quantisation methods, FlashAttention kernels, fault tolerance", "reason": "Belong to B7. From B7 this branch pulls in only what explains an architectural choice: KV cache, memory-bandwidth bound, expert parallelism."},
 {"name": "Scaling-law fits for sparsity and head count", "reason": "Belong to B5; used here only as evidence in the MoE and GQA/MLA nodes."},
 {"name": "Neural architecture search, KANs, capsule networks, convolutional language models", "reason": "No use found in any frontier report or 2026 architecture survey read."},
 {"name": "Static word embeddings (word2vec, GloVe)", "reason": "Outdated as a model component; the embedding-table node covers what is still used."},
]

# ---------- validate and compute depth
ids = [n["id"] for n in nodes]
assert len(ids) == len(set(ids)), [i for i, c in collections.Counter(ids).items() if c > 1]
idset = set(ids)
pre = collections.defaultdict(list); dep = collections.defaultdict(list)
for p, d, r in edges:
    assert p in idset, ("missing prerequisite node", p, d)
    assert d in idset
    pre[d].append(p); dep[p].append(d)
assert len({(p, d) for p, d, _ in edges}) == len(edges), "duplicate edge"
kind = {n["id"]: n["kind"] for n in nodes}
for n in nodes:
    k = len(pre[n["id"]])
    if n["kind"] == F: assert k == 0, n["id"]
    else: assert 2 <= k <= 6, (n["id"], k)
    assert n["in_the_world"] and n["learn_from"] and n["competence_check"].startswith("You can"), n["id"]
    assert 1 <= len(n["learn_from"]) <= 2, n["id"]
    if n["id"] != "B2": assert dep[n["id"]], ("orphan", n["id"])
# depth by BFS over prerequisites
depth = {"B2": 1}; q = collections.deque(["B2"])
while q:
    x = q.popleft()
    for p in pre[x]:
        if p not in depth: depth[p] = depth[x] + 1; q.append(p)
assert set(depth) == idset, idset - set(depth)
# acyclic
state = {}
def visit(x):
    if state.get(x) == 1: raise SystemExit("cycle at " + x)
    if state.get(x) == 2: return
    state[x] = 1
    for p in pre[x]: visit(p)
    state[x] = 2
for i in ids: visit(i)
for n in nodes: n["depth"] = depth[n["id"]]
nodes.sort(key=lambda n: (n["depth"], n["kind"] == F, n["id"]))
json.dump({"branch": "B2", "nodes": nodes, "edges": edges, "excluded": excluded}, open(OUT, "w"), indent=1, ensure_ascii=False)
tags = collections.Counter(w["tag"] for n in nodes for w in n["in_the_world"])
print("nodes", len(nodes), "topics", sum(k == T for k in kind.values()), "foundations", sum(k == F for k in kind.values()), "edges", len(edges))
print("depth histogram", sorted(collections.Counter(depth.values()).items()))
print("tags", dict(tags)); print("status", dict(collections.Counter(n["status"] for n in nodes)))
for d in sorted(set(depth.values())):
    print(d, [n["id"] for n in nodes if n["depth"] == d and n["kind"] == T])
