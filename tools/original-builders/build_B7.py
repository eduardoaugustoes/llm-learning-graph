import json, collections
OUT = "~/llm-learning-graph/research_notes/Recursive expansion/subgraph_B7.json"

# ---- sources: key -> (title, year, url, tag)
S = {
 "llama3": ("The Llama 3 Herd of Models (Meta), sec. 3.3 and 6; read from the local copy sources/llama3_herd_of_models_2024.txt", 2024, "https://arxiv.org/abs/2407.21783", "fetched"),
 "dsv3": ("DeepSeek-V3 Technical Report, sec. 3 Infrastructures", 2024, "https://arxiv.org/html/2412.19437v2", "fetched"),
 "dsisca": ("Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures (ISCA 2025 industry track; abstract)", 2025, "https://arxiv.org/abs/2505.09343", "fetched"),
 "erdil": ("Erdil, Inference economics of language models (Epoch AI)", 2025, "https://arxiv.org/html/2506.04645v1", "fetched"),
 "fa3": ("FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision (abstract)", 2024, "https://arxiv.org/abs/2407.08608", "fetched"),
 "postmortem": ("Anthropic, A postmortem of three recent issues", 2025, "https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues", "fetched"),
 "cs336": ("Stanford CS336 Language Modeling from Scratch, Spring 2026 course page", 2026, "https://cs336.stanford.edu/", "fetched"),
 "cmu": ("CMU 11-868 Large Language Model Systems, Spring 2026 syllabus", 2026, "https://llmsystem.github.io/llmsystem2026spring/docs/Syllabus/", "fetched"),
 "fp4": ("Chmiel, Fishman, Banner, Soudry, FP4 All the Way: Fully Quantized Training of LLMs (abstract)", 2025, "https://arxiv.org/abs/2505.19115", "fetched"),
 "nvfp4": ("NVIDIA, Pretraining Large Language Models with NVFP4 (v2)", 2026, "https://arxiv.org/html/2509.25149v2", "fetched"),
 "kokolis": ("Kokolis et al. (Meta), Revisiting Reliability in Large-Scale Machine Learning Research Clusters (abstract)", 2024, "https://arxiv.org/abs/2410.21680", "fetched"),
 "sdc": ("Ma, Pei, Lausen, Karypis, Understanding Silent Data Corruption in LLM Training (abstract)", 2025, "https://arxiv.org/abs/2502.12340", "fetched"),
 "epochc": ("Epoch AI, Trends in AI compute (page updated 5 Nov 2026)", 2026, "https://epoch.ai/trends/compute", "fetched"),
 "epochp": ("Epoch AI, Power demands of frontier AI training", 2025, "https://epoch.ai/publications/power-demands-of-frontier-ai-training", "fetched"),
 "ironwood": ("Google, Ironwood: The first Google TPU for the age of inference", 2025, "https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/", "fetched"),
 "cache": ("Claude API docs, Prompt caching (pricing multipliers)", 2026, "https://platform.claude.com/docs/en/build-with-claude/prompt-caching", "fetched"),
 "megatronmoe": ("NVIDIA, Megatron Core MoE report", 2026, "https://arxiv.org/html/2603.07685v2", "snippet"),
 "megascale": ("MegaScale-MoE: Large-Scale Communication-Efficient Training of Mixture-of-Experts Models in Production (EuroSys 2026)", 2026, "https://arxiv.org/html/2505.11432v3", "snippet"),
 "paas": ("Prefill-as-a-Service: KVCache of Next-Generation Models Could Go Cross-Datacenter", 2026, "https://arxiv.org/abs/2604.15039", "snippet"),
 "pdbench": ("Benchmark of performance and energy of prefill/decode disaggregation (arXiv 2601.08833)", 2026, "https://arxiv.org/abs/2601.08833", "snippet"),
 "dynamo": ("NVIDIA Dynamo docs, Disaggregated serving", 2026, "https://docs.nvidia.com/dynamo/latest/design-docs/disaggregated-serving", "snippet"),
 "vllm": ("Kwon et al., Efficient Memory Management for LLM Serving with PagedAttention (vLLM)", 2023, "https://arxiv.org/abs/2309.06180", "memory"),
 "specdec": ("Leviathan, Kalman, Matias, Fast Inference from Transformers via Speculative Decoding", 2023, "https://arxiv.org/abs/2211.17192", "memory"),
 "mitprice": ("The Price of Progress: Algorithmic Efficiency and the Falling Cost of AI Inference (MIT FutureTech); taken from the branch research note, not re-read", 2025, "https://arxiv.org/abs/2511.23455", "snippet"),
 "aegis": ("AEGIS, OSDI 2026 (online SDC detection); taken from the branch research note, not re-read", 2026, "https://www.usenix.org/system/files/osdi26-lei.pdf", "snippet"),
}
def w(key, claim):
    t, y, u, tag = S[key]
    return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag}
def L(title, year, url): return {"title": title, "year": year, "url": url}

# reusable learning resources
R = {
 "cs336": L("Stanford CS336 Language Modeling from Scratch (Spring 2026): lectures 2, 5-8, 10 and Assignment 2 (systems)", 2026, "https://cs336.stanford.edu/"),
 "cs336a2": L("CS336 Assignment 2 (systems): profiling, Triton FlashAttention-2, distributed training", 2026, "https://github.com/stanford-cs336/assignment2-systems"),
 "cmu": L("CMU 11-868 Large Language Model Systems (Spring 2026) syllabus and slides", 2026, "https://llmsystem.github.io/llmsystem2026spring/docs/Syllabus/"),
 "erdil": L("Erdil, Inference economics of language models", 2025, "https://arxiv.org/abs/2506.04645"),
 "llama3": L("The Llama 3 Herd of Models, sec. 3.3 Infrastructure, Scaling, and Efficiency", 2024, "https://arxiv.org/abs/2407.21783"),
 "dsv3": L("DeepSeek-V3 Technical Report, sec. 3 Infrastructures", 2024, "https://arxiv.org/abs/2412.19437"),
 "scaling": L("How to Scale Your Model (Google DeepMind JAX scaling book): rooflines, TPUs/GPUs, parallelism, inference", 2025, "https://jax-ml.github.io/scaling-book/"),
 "tinyml": L("MIT 6.5940 TinyML and Efficient Deep Learning Computing (quantisation, LLM deployment lectures)", 2024, "https://hanlab.mit.edu/courses/2024-fall-65940"),
 "cs149": L("Stanford CS149 Parallel Computing (Fall 2025)", 2025, "https://gfxcourses.stanford.edu/cs149/fall25"),
 "csapp": L("CMU 15-213 Introduction to Computer Systems (Bryant and O'Hallaron, CS:APP 3e)", 2025, "https://www.cs.cmu.edu/~213/"),
 "ostep": L("Arpaci-Dusseau, Operating Systems: Three Easy Pieces", 2023, "https://pages.cs.wisc.edu/~remzi/OSTEP/"),
 "kurose": L("Kurose and Ross, Computer Networking: A Top-Down Approach, 8th ed. (author site with lectures)", 2021, "https://gaia.cs.umass.edu/kurose_ross/index.php"),
 "goldberg": L("Goldberg, What Every Computer Scientist Should Know About Floating-Point Arithmetic", 1991, "https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html"),
 "d2lhw": L("Dive into Deep Learning, ch. 13.4 Hardware", 2023, "https://d2l.ai/chapter_computational-performance/hardware.html"),
 "zero2hero": L("Karpathy, Neural Networks: Zero to Hero (micrograd, GPT from scratch)", 2023, "https://karpathy.ai/zero-to-hero.html"),
 "1806": L("MIT 18.06SC Linear Algebra (Strang)", 2011, "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/"),
 "1802": L("MIT 18.02SC Multivariable Calculus", 2010, "https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/"),
 "1801": L("MIT 18.01SC Single Variable Calculus", 2010, "https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/"),
 "stat110": L("Blitzstein and Hwang, Introduction to Probability, 2nd ed. (free online; Harvard Stat 110)", 2019, "https://probabilitybook.net/"),
 "6042": L("MIT 6.042J Mathematics for Computer Science (graph theory unit)", 2010, "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/"),
 "erickson": L("Erickson, Algorithms (free textbook)", 2019, "https://jeffe.cs.illinois.edu/teaching/algorithms/"),
 "pytut": L("The Python Tutorial (python.org)", 2026, "https://docs.python.org/3/tutorial/"),
 "autograd": L("PyTorch tutorial: A Gentle Introduction to torch.autograd", 2025, "https://pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html"),
 "fsdp": L("PyTorch tutorial: Getting Started with Fully Sharded Data Parallel (FSDP2)", 2025, "https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html"),
 "nccl": L("NVIDIA NCCL user guide: collective operations", 2025, "https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html"),
 "amp": L("NVIDIA, Train With Mixed Precision (user guide)", 2023, "https://docs.nvidia.com/deeplearning/performance/mixed-precision-training/index.html"),
 "triton": L("Triton language tutorials (vector add to fused attention)", 2025, "https://triton-lang.org/main/getting-started/tutorials/index.html"),
 "physics": L("OpenStax University Physics vol. 2 (thermodynamics; current, resistance, electric power)", 2016, "https://openstax.org/details/books/university-physics-volume-2"),
 "dcbook": L("Barroso, Hoelzle, Ranganathan, The Datacenter as a Computer, 3rd ed. (open access)", 2018, "https://link.springer.com/book/10.1007/978-3-031-01761-2"),
 "megatron": L("Narayanan et al., Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM", 2021, "https://arxiv.org/abs/2104.04473"),
 "zero": L("Rajbhandari et al., ZeRO: Memory Optimizations Toward Training Trillion Parameter Models", 2019, "https://arxiv.org/abs/1910.02054"),
 "megatronmoe": L("NVIDIA, Megatron Core MoE report (expert parallelism and all-to-all)", 2026, "https://arxiv.org/abs/2603.07685"),
 "fa1": L("Dao et al., FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness", 2022, "https://arxiv.org/abs/2205.14135"),
 "fa3": L("Shah et al., FlashAttention-3", 2024, "https://arxiv.org/abs/2407.08608"),
 "vllm": L("Kwon et al., Efficient Memory Management for LLM Serving with PagedAttention", 2023, "https://arxiv.org/abs/2309.06180"),
 "specdec": L("Leviathan et al., Fast Inference from Transformers via Speculative Decoding", 2023, "https://arxiv.org/abs/2211.17192"),
 "nvfp4": L("NVIDIA, Pretraining Large Language Models with NVFP4", 2026, "https://arxiv.org/abs/2509.25149"),
 "kokolis": L("Kokolis et al., Revisiting Reliability in Large-Scale Machine Learning Research Clusters", 2024, "https://arxiv.org/abs/2410.21680"),
 "daly": L("Daly, A higher order estimate of the optimum checkpoint interval for restart dumps (FGCS)", 2006, "https://doi.org/10.1016/j.future.2004.11.016"),
 "roofline": L("Williams, Waterman, Patterson, Roofline: an insightful visual performance model for multicore architectures (CACM)", 2009, "https://doi.org/10.1145/1498765.1498785"),
 "sdc": L("Ma et al., Understanding Silent Data Corruption in LLM Training", 2025, "https://arxiv.org/abs/2502.12340"),
 "postmortem": L("Anthropic, A postmortem of three recent issues", 2025, "https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues"),
 "epochp": L("Epoch AI, Power demands of frontier AI training", 2025, "https://epoch.ai/publications/power-demands-of-frontier-ai-training"),
 "slp": L("Jurafsky and Martin, Speech and Language Processing, 3rd ed. draft (transformer chapter)", 2025, "https://web.stanford.edu/~jurafsky/slp3/"),
 "openintro": L("OpenIntro Statistics, 4th ed. (free)", 2019, "https://www.openintro.org/book/os/"),
 "6_1800": L("MIT 6.1800 Computer Systems Engineering", 2025, "https://web.mit.edu/6.1800/www/"),
 "mlsys": L("Machine Learning Systems (Harvard CS249r open textbook)", 2025, "https://mlsysbook.ai/"),
}

N, E = [], []
def node(id, name, kind, definition, why, status, note, world, check, learn, prereqs=()):
    N.append({"id": id, "name": name, "kind": kind, "depth": None, "definition": definition, "why_needed": why,
              "status": status, "status_note": note, "in_the_world": world, "competence_check": check,
              "learn_from": [R[k] for k in learn]})
    for p, reason in prereqs: E.append([p, id, reason])

T, F = "topic", "foundation"
SF = "stable-foundation"

# ================= level 1
node("B7", "Systems and hardware", T,
 "The physical substrate of frontier LLMs and its bounds: accelerators, memory, interconnect, number formats, kernels, failures and serving cost.",
 "ROOT needs it because visible model properties (MoE, GQA/MLA, context price, output-token price, which layers stay high precision, serving-induced behaviour changes) are explained by hardware bounds, not by learning theory.",
 "contested", "Disputed: whether this is science needed for understanding or engineering below it. The branch note found no source arguing the 'engineering only' side; CS336 (Spring 2026) keeps systems as one of five assignments. Split used here: explanatory material is in the graph, purely operational material is in `excluded`.",
 [w("llama3", "Llama 3 405B puts 'Infrastructure, Scaling, and Efficiency' inside its pre-training section: 16K H100, 4D parallelism, 38-43% BF16 MFU, 466 interruptions in 54 days."),
  w("dsisca", "DeepSeek frames V3 as hardware-aware co-design: MLA for memory, MoE for the computation/communication balance, FP8 for compute, a multi-plane network for the cluster."),
  w("cs336", "CS336 Spring 2026 Assignment 2 is 'Systems': profile the model, write FlashAttention-2 in Triton, build memory-efficient distributed training.")],
 "You can take a public model card (parameters, layers, attention variant, precision) and a chip datasheet and derive, with stated assumptions, whether it fits, its tokens/s ceiling, its KV-cache cost per context token and a plausible training parallelism plan.",
 ["cs336", "scaling"],
 [("sys.accelerators-compute-budget", "scale claims (GPUs, GPU-hours, MW) must be converted to compute"),
  ("sys.memory-capacity-bandwidth", "capacity explains MoE and sharding; bandwidth explains token speed and price"),
  ("sys.distributed-training-parallelism", "explains how a trillion-parameter run is laid out on a cluster"),
  ("sys.low-precision-numerics", "explains which layers stay high precision and the B7 -> B3 stability link"),
  ("sys.kernels-utilisation", "explains why exact attention survived and why utilisation is far below peak"),
  ("sys.fault-tolerance-at-scale", "explains run length limits and serving-induced behaviour changes"),
  ("sys.inference-mechanics-economics", "explains input/output/cache/context prices")])

# ================= level 2
node("sys.accelerators-compute-budget", "Accelerators and the compute budget", T,
 "What a GPU/TPU delivers (FLOP/s, HBM GB, TB/s, watts) and how a training or serving budget is built from it: GPU-hours = model FLOPs / (peak FLOP/s x utilisation), then power and money.",
 "B7 needs it to read any scale claim: 'trained on N GPUs', 'X GPU-hours', 'Y MW' are only comparable once converted through peak FLOP/s, utilisation and power.",
 "current", "Chip generations change yearly (H100 -> Blackwell -> Rubin; TPU Ironwood; Trainium2); the accounting method is stable. Headline cost figures are contested: DeepSeek-V3's $5.576M is final-run rental only, by its own caveat.",
 [w("dsv3", "DeepSeek-V3 reports 2,788K H800 GPU-hours ($5.576M at $2/GPU-hour), about 180K GPU-hours per trillion tokens, on 2,048 H800s."),
  w("epochc", "Epoch AI: frontier training compute grew about 5x/year since 2020 while chip price-performance grew about 49%/year since 2023; the largest known data centre is estimated at 1.5M H100-equivalents."),
  w("ironwood", "Google's Ironwood TPU: 192 GB HBM and 7.37 TB/s per chip, pods of up to 9,216 chips drawing nearly 10 MW, liquid cooled.")],
 "You can reproduce DeepSeek-V3's 180K GPU-hours per trillion tokens to within a factor of two from parameter count, active parameters, H800 peak FLOP/s and an assumed MFU, and say what the $5.576M excludes.",
 ["cs336", "scaling"],
 [("sys.gpu-architecture", "peak FLOP/s, HBM size and bandwidth come from the chip's design"),
  ("sys.power-energy-cooling", "cluster size is capped by megawatts and heat removal, not by chip count alone"),
  ("sys.resource-accounting", "the numerator of a GPU-hour estimate is the model's FLOPs per token times tokens"),
  ("sys.profiling-mfu", "the denominator is peak FLOP/s times measured utilisation (38-43% for Llama 3)")])

node("sys.memory-capacity-bandwidth", "Memory capacity and bandwidth as the binding constraint", T,
 "Two separate limits of accelerator memory: capacity (do weights, optimiser state, activations and KV cache fit?) and bandwidth (how fast can they be read per token?).",
 "B7 needs it because capacity explains MoE, sharding and quantisation, and bandwidth explains the tokens/s ceiling, the output/input price gap and the size-versus-speed trade-off.",
 "current", "HBM per chip moved 80 GB (H100) -> 192 GB (B200, Ironwood) -> 288 GB; the reasoning is unchanged. Erdil argues network latency, not bandwidth, is the tighter bound when many GPUs serve one model.",
 [w("erdil", "Erdil: per-token latency is at least precision x N_param / bandwidth; reading 80 GB at 3.3 TB/s takes about 24 ms, capping one H100 near 41 tokens/s."),
  w("llama3", "Llama 3 states 4D parallelism exists so each GPU's parameters, optimiser states, gradients and activations fit in its HBM; a memory-consumption estimator was built to choose configurations."),
  w("dsisca", "DeepSeek names memory capacity as the first of three hardware constraints and MLA as the memory answer.")],
 "You can compute, for a given model and chip, the bytes of weights, optimiser state and KV cache per sequence, decide whether it fits, and give the bandwidth-bound tokens/s for batch 1 and for the optimal batch.",
 ["erdil", "scaling"],
 [("sys.roofline-model", "bandwidth versus arithmetic is a roofline argument"),
  ("sys.kv-cache-attention-memory", "at long context the KV cache, not the weights, dominates memory reads"),
  ("sys.resource-accounting", "capacity needs a byte count of weights, activations and optimiser state"),
  ("cs.systems.memory-hierarchy", "HBM, host RAM, SSD and network storage are tiers with different size and speed")])

node("sys.distributed-training-parallelism", "Distributed training: composing parallelism dimensions", T,
 "Splitting one training step across thousands of accelerators along data, tensor, pipeline, context and expert dimensions, and ordering those dimensions to match the network.",
 "B7 needs it to explain why MoE is a systems choice (expert parallelism replaces tensor parallelism), why long-context training is a separate late stage, and why utilisation is about 40% rather than 100%.",
 "current", "The dimensions are stable since Megatron/ZeRO (2019-2021); the active work is MoE communication (DualPipe, MegaScale-MoE, Megatron Core MoE 2026).",
 [w("llama3", "Llama 3 405B: TP8/CP1/PP16/DP64 on 8,192 GPUs at 43% MFU; the 131,072-token stage switches to CP16/DP8 on 16,384 GPUs at 38%. Dimensions are ordered [TP, CP, PP, DP] by network sensitivity."),
  w("dsv3", "DeepSeek-V3: 16-way pipeline, 64-way expert parallelism over 8 nodes, ZeRO-1 data parallelism, explicitly without tensor parallelism."),
  w("megascale", "MegaScale-MoE (EuroSys 2026) reports up to 1.88x higher MFU than Megatron-LM for production MoE training.")],
 "You can propose a (TP, CP, PP, DP, EP) plan for a given model, sequence length and cluster topology, estimate per-GPU memory, and explain why Llama 3 and DeepSeek-V3 chose opposite plans.",
 ["cs336", "megatron"],
 [("sys.data-parallel-sharding", "the outermost dimension; shards optimiser state and gradients"),
  ("sys.model-parallelism", "tensor, pipeline and context parallelism make one replica fit"),
  ("sys.expert-parallelism", "MoE models shard by expert instead of by tensor"),
  ("sys.interconnect-topology", "the ordering of dimensions follows link bandwidth and latency"),
  ("sys.collective-communication", "every dimension is implemented as collectives (all-reduce, all-gather, all-to-all)")])

node("sys.low-precision-numerics", "Low-precision numerics (BF16, FP8, FP4)", T,
 "Running training and inference in 16-, 8- and 4-bit formats while keeping selected tensors and accumulations in higher precision.",
 "B7 needs it because precision sets memory, bandwidth and FLOP/s at once, and because which layers must stay high precision (attention, gating, embeddings, normalisation, last layers) is a fact about the model.",
 "current", "BF16 and FP8 are in production reports. FP4 training is contested as production practice: demonstrated at 7-12B parameters (2025-2026), no frontier lab report claims it; NVFP4 loses about 3 points on a code average in NVIDIA's own run.",
 [w("dsv3", "DeepSeek-V3 runs the three GEMMs of every Linear (Fprop, Dgrad, Wgrad) in FP8 E4M3 with 1x128 activation tiles and 128x128 weight blocks; relative loss error versus BF16 stays below 0.25%."),
  w("nvfp4", "NVIDIA trained a 12B hybrid Mamba-Transformer on 10T tokens in NVFP4 with validation loss within about 1-1.5% of FP8; roughly 15% of linear layers stay in higher precision."),
  w("llama3", "Llama 3 trains in BF16 but accumulates gradients across micro-batches and reduce-scatters them in FP32; inference uses FP8 for feed-forward matmuls only.")],
 "You can state, for a given format, which transformer tensors may be quantised and which must not, and predict the memory, speed and loss effect, citing the Llama 3 and DeepSeek-V3 choices.",
 ["tinyml", "nvfp4"],
 [("sys.mixed-precision-training", "training keeps master weights and accumulations in higher precision"),
  ("sys.quantisation-block-scaling", "FP8/FP4 only work with per-row, per-tile or per-block scale factors"),
  ("math.numerics.rounding-error-accumulation", "the failure modes are overflow, underflow and biased accumulation")])

node("sys.kernels-utilisation", "Kernels and utilisation", T,
 "How an operation is written for the chip (tiling, fusion, asynchrony, precision) and how close it gets to peak FLOP/s.",
 "B7 needs it because attention's real cost is an IO problem solved in the kernel, and because the same model on the same chip can run 2x faster with a better kernel.",
 "current", "Kernels are rewritten per chip generation (FlashAttention-3 targets Hopper; Splash Attention targets TPUs).",
 [w("fa3", "FlashAttention-2 reaches only 35% utilisation on H100; FlashAttention-3 reaches 740 TFLOP/s in FP16 (75%) and about 1.2 PFLOP/s in FP8."),
  w("dsv3", "DeepSeek-V3 hand-writes cross-node all-to-all kernels; about 20 of the H800's 132 SMs are spent on communication."),
  w("cs336", "CS336 Spring 2026 has a lecture on kernels and Triton and an assignment implementing FlashAttention-2 in Triton.")],
 "You can profile a transformer forward/backward pass, find the operator furthest from its roofline bound, and write a fused Triton kernel that measurably closes the gap.",
 ["cs336a2", "fa3"],
 [("sys.io-aware-attention-kernels", "the canonical case: exact attention without materialising the NxN matrix"),
  ("sys.gpu-kernel-programming", "kernels are written in CUDA/Triton or generated by ML compilers"),
  ("sys.profiling-mfu", "utilisation must be measured before and after"),
  ("sys.roofline-model", "the bound a kernel is judged against")])

node("sys.fault-tolerance-at-scale", "Fault tolerance at scale", T,
 "Keeping a synchronous job on 10^4-10^5 accelerators productive when something fails every few hours, and keeping served outputs correct when infrastructure changes.",
 "B7 needs it because effective training time (not chip count) sets how much model a cluster yields, and because observed model quality can change for reasons that are not in the weights.",
 "current", "Failure automation is standard; online silent-data-corruption detection is a 2025-2026 research and production topic.",
 [w("llama3", "Llama 3 405B: 466 interruptions in 54 days, 419 unexpected, about 78% hardware; manual intervention only three times; power swings of tens of megawatts when all GPUs pause."),
  w("postmortem", "Anthropic, Aug-Sep 2025: three infrastructure bugs degraded Claude; a routing error hit 16% of Sonnet 4 requests at the worst hour."),
  w("kokolis", "Meta analysed 11 months, about 4M jobs and 150M A100 GPU-hours; large jobs are the most failure-prone and an Effective Training Time Ratio estimator is proposed.")],
 "You can estimate, from a per-GPU failure rate, the mean time between interruptions of a 16K-GPU job, choose a checkpoint interval, and compute the expected effective training time ratio.",
 ["kokolis", "llama3"],
 [("sys.failure-statistics-mttf", "job MTTF shrinks as 1/N with the number of components"),
  ("sys.checkpoint-restart", "the recovery mechanism and its cost trade-off"),
  ("sys.silent-data-corruption", "failures that do not crash the job"),
  ("sys.serving-correctness", "the inference-side counterpart: bugs that change outputs")])

node("sys.inference-mechanics-economics", "Inference mechanics and economics", T,
 "A quantitative model of serving: tokens/s and dollars per million tokens as functions of model size, precision, context length, batch size and hardware.",
 "B7 needs it to explain prices users see: output about 3x input, cached input at 0.025-0.1x, long context surcharges, and why reasoning/agent workloads dominate cost.",
 "contested", "Disputed: (1) Erdil's figures are theoretical upper bounds from a simplified model; (2) Epoch reports the price of a fixed capability falling fast, MIT FutureTech reports the cost of running frontier-level models rising; (3) 2026 benchmarks find prefill/decode disaggregation benefits are load-dependent, not guaranteed.",
 [w("erdil", "Erdil: decode utilisation is about 17% for Llama 3 70B at 16 bit versus 50%+ in prefill, so input tokens should cost about a third of output tokens; dense-model speed scales about 1/sqrt(N_param)."),
  w("cache", "Claude API prompt caching: cache reads cost 0.025x-0.1x of base input, 5-minute cache writes 1.25x, 1-hour writes 2x."),
  w("dsv3", "DeepSeek-V3 serves prefill and decode as separate systems: 32 GPUs minimum for prefill, 320 GPUs for decode with one expert per GPU."),
  w("mitprice", "MIT FutureTech: per-token prices fell, but the cost of running frontier-level models rose roughly exponentially.")],
 "You can predict within a factor of two the tokens/s and $/M tokens of a named open model on a named GPU at short and at 100K context, and explain each price ratio on a provider's price list.",
 ["erdil", "cmu"],
 [("sys.prefill-decode", "the two phases have different utilisation, hence different prices"),
  ("sys.batching-serving-scheduling", "batch size sets the cost/latency point"),
  ("sys.speculative-decoding", "amortises the per-pass cost over several tokens"),
  ("sys.kv-cache-attention-memory", "context cost and cache pricing are KV-cache bytes"),
  ("sys.roofline-model", "optimal batch is where memory-read time equals arithmetic time"),
  ("sys.interconnect-topology", "with many GPUs, collective latency times depth bounds token latency")])

# ================= level 3+
node("sys.gpu-architecture", "Accelerator architecture (GPU, TPU)", T,
 "How a GPU/TPU executes matrix products: thousands of SIMT threads grouped in streaming multiprocessors, tensor cores for GEMM at fixed precisions, on-package HBM, and fast links to neighbours.",
 "sys.accelerators-compute-budget, sys.gpu-kernel-programming and sys.profiling-mfu need it: peak FLOP/s exists only for tensor-core GEMM at a given precision, so everything else (softmax, gating, communication) lowers utilisation.",
 "current", "Design principles stable since about 2017 (tensor cores); every generation changes formats and memory.",
 [w("dsv3", "On Hopper, FP8 GEMM in tensor cores accumulates at about 14 bits, so DeepSeek promotes partial sums to CUDA cores every 128 elements; 20 of 132 SMs are reserved for communication."),
  w("nvfp4", "Blackwell tensor cores natively support NVFP4; NVIDIA lists FP4 math throughput 2x (GB200) and 3x (GB300) over FP8."),
  w("fa3", "FlashAttention-3 gains come from Hopper's asynchronous tensor cores and TMA, used via warp specialisation.")],
 "You can explain why a softmax or a top-k runs far below the chip's advertised FLOP/s while a GEMM approaches it, and read a datasheet for peak FLOP/s per precision, HBM GB and TB/s.",
 ["cs336", "cs149"],
 [("cs.systems.computer-organisation", "an SM is a processor: registers, instruction stream, SIMD lanes"),
  ("cs.systems.parallel-computing", "SIMT execution and the data-parallel model"),
  ("cs.systems.memory-hierarchy", "registers, shared memory, HBM and host memory are tiers"),
  ("math.linalg.matrix-multiplication", "tensor cores implement exactly this operation")])

node("sys.power-energy-cooling", "Power, energy and cooling of clusters", T,
 "Watts per chip times chips, plus cooling overhead, as the ceiling on cluster size; dynamic voltage/frequency scaling and synchronised load swings as coupling between the grid, the weather and throughput.",
 "sys.accelerators-compute-budget needs it: the largest runs are sized in megawatts, and power, not chip supply, is argued to be the binding limit to 2030.",
 "current", "Fast-moving: largest runs exceed 100 MW; 2030 projections of 4-16 GW are uncertain by Epoch's own statement.",
 [w("epochp", "Epoch AI: power for the largest training runs grew about 2.2x/year; largest runs exceed 100 MW; 2030 runs likely draw 4-16 GW."),
  w("llama3", "Llama 3: 700 W TDP per H100; a diurnal 1-2% throughput variation from mid-day heat affecting GPU voltage/frequency scaling; synchronous pauses swing data-centre power by tens of megawatts."),
  w("ironwood", "A 9,216-chip Ironwood pod spans nearly 10 MW and is liquid cooled.")],
 "You can convert a cluster description (chips, TDP, overhead factor) to MW and MWh for a run, and explain why 16K GPUs pausing for a checkpoint is a grid event.",
 ["epochp", "dcbook"],
 [("phys.electric-power-heat", "P = VI, energy = power x time, all electrical power becomes heat to remove"),
  ("cs.systems.computer-organisation", "dynamic power scales with voltage squared times frequency, hence DVFS")])

node("sys.resource-accounting", "Resource accounting of a transformer (FLOPs, bytes, arithmetic intensity)", T,
 "Counting, from the architecture alone, parameters, FLOPs per token (about 2 x active parameters forward, about 3x that for forward+backward), bytes of weights/activations/optimiser state, and FLOPs per byte moved.",
 "sys.accelerators-compute-budget, sys.memory-capacity-bandwidth, sys.roofline-model and sys.profiling-mfu need it: every bound in this branch is a ratio whose numerator is one of these counts.",
 "current", "Taught as lecture 2 of CS336 Spring 2026 ('resource accounting: FLOPs, memory, arithmetic intensity').",
 [w("llama3", "Llama 3 reports 430 TFLOPs/GPU and 43% BF16 MFU, a figure defined by model FLOPs per token times tokens/s over peak FLOP/s."),
  w("erdil", "Erdil derives optimal batch b* = p x C / (B x 2 FLOP) from 2 FLOP per parameter per token and p bytes per parameter."),
  w("cs336", "CS336 lecture 2 (1 Apr 2026): PyTorch and resource accounting (FLOPs, memory, arithmetic intensity).")],
 "You can compute by hand parameters, forward FLOPs per token, and training memory (weights + AdamW state + activations) for a specified transformer and check them against a PyTorch profiler.",
 ["cs336", "scaling"],
 [("arch.transformer-block", "the counts are sums over attention and MLP matrices of each block"),
  ("math.linalg.matrix-multiplication", "an m x n by n x p product costs 2mnp FLOPs"),
  ("cs.algorithms-complexity", "attention is quadratic in sequence length, the MLP linear")])

node("sys.roofline-model", "Roofline model: arithmetic intensity versus memory bandwidth", T,
 "A two-line bound on throughput: min(peak FLOP/s, bandwidth x FLOPs-per-byte). Work with low arithmetic intensity is bandwidth-bound, high intensity is compute-bound.",
 "sys.memory-capacity-bandwidth, sys.kernels-utilisation, sys.inference-mechanics-economics, sys.io-aware-attention-kernels and sys.batching-serving-scheduling need it: it is why batch-1 decoding wastes the chip and why GQA matters at long context.",
 SF, "Roofline (Williams, Waterman, Patterson 2009) is standard HPC teaching and is the first chapter of the 2025 DeepMind scaling book.",
 [w("erdil", "Erdil: below the optimal batch, cost is wasted without latency gain; above it latency rises without cost gain. Attention's arithmetic intensity in decoding is at most 2g FLOP per byte-unit (g = GQA group size); without GQA long-context utilisation is below 1%."),
  w("fa3", "FlashAttention-3 raises attention from 35% to 75% of H100 peak by overlapping data movement with compute.")],
 "You can draw the roofline of a given GPU, place batch-1 decoding, optimal-batch decoding and prefill on it, and compute the optimal batch size.",
 ["scaling", "roofline"],
 [("sys.resource-accounting", "arithmetic intensity is FLOPs divided by bytes read"),
  ("cs.systems.memory-hierarchy", "the sloped line is memory bandwidth"),
  ("sys.gpu-architecture", "the flat line is the tensor-core peak at the chosen precision")])

node("sys.kv-cache-attention-memory", "KV cache and attention memory (GQA, MLA, prompt caching)", T,
 "Per-token keys and values stored for every layer so that decoding does not recompute the prefix; its size is layers x KV heads x head dim x 2 x precision per token, which GQA and MLA shrink.",
 "sys.memory-capacity-bandwidth, sys.inference-mechanics-economics and sys.prefill-decode need it: context price, prompt-cache price and the choice of GQA/MLA are all statements about KV-cache bytes.",
 "current", "GQA is the default since 2023-2024; MLA (DeepSeek) is the newer compression; KV-cache transport between prefill and decode clusters is 2026 research.",
 [w("erdil", "Mistral Large 2 stores about 360 KB of KV cache per token, so 100K context needs about 36 GB read per generated token; DeepSeek-V3's MLA stores about 60 KB per token."),
  w("llama3", "Llama 3 uses grouped-query attention with 8 key-value heads to improve inference speed and reduce KV-cache size."),
  w("cache", "Providers sell the stored KV cache: Claude cache reads are priced at 0.025x-0.1x of base input tokens with 5-minute or 1-hour lifetimes."),
  w("paas", "2026 work ships KV caches from compute-dense prefill clusters to decode clusters over Ethernet (reported +54% throughput).")],
 "You can compute KV-cache bytes per token for MHA, GQA and MLA variants of a model, find the context length at which KV reads exceed weight reads, and explain a provider's cache-read discount.",
 ["erdil", "cmu"],
 [("arch.transformer-block", "keys and values are per-layer attention projections of each past token"),
  ("sys.resource-accounting", "the size is a byte count over layers, heads and precision"),
  ("cs.systems.memory-hierarchy", "caching trades memory for recomputation; eviction and tiers follow")])

node("sys.interconnect-topology", "Interconnect and cluster topology", T,
 "The links between accelerators (NVLink/ICI inside a node or pod; InfiniBand or RoCE between nodes) and the switch graph (Clos/fat-tree, bisection bandwidth, oversubscription).",
 "sys.distributed-training-parallelism, sys.expert-parallelism and sys.inference-mechanics-economics need it: parallelism dimensions are assigned to link tiers by bandwidth and latency, and per-collective latency times depth bounds serving speed.",
 "current", "Clos theory is old; scale-up versus scale-out convergence and multi-plane fat-trees are current (DeepSeek ISCA 2025).",
 [w("llama3", "Llama 3: 24K GPUs in a three-layer Clos on 400 Gbps RoCE; pods of 3,072 GPUs have full bisection bandwidth, the aggregation layer is oversubscribed 1:7, so parallelism and scheduling are topology-aware."),
  w("dsv3", "DeepSeek-V3: NVLink 160 GB/s versus InfiniBand 50 GB/s (3.2x), so each token is routed to experts on at most 4 nodes."),
  w("erdil", "Erdil: the bigger constraint on inference at scale is intra-node and network latency, about 6.8 microseconds base per all-reduce plus per-rank terms.")],
 "You can compute the bisection bandwidth and oversubscription of a described Clos network and decide which parallelism dimension may cross each tier.",
 ["llama3", "kurose"],
 [("cs.systems.networking", "links, switching, RDMA, flows and load balancing"),
  ("math.discrete.graphs", "topology, cuts and bisection are graph properties")])

node("sys.collective-communication", "Collective communication (all-reduce, all-gather, reduce-scatter, all-to-all)", T,
 "Group operations among ranks that every parallel training scheme reduces to, with known message counts and latency/bandwidth costs.",
 "sys.data-parallel-sharding, sys.model-parallelism and sys.distributed-training-parallelism need it: FSDP is all-gather + reduce-scatter, tensor parallelism is all-reduce per layer, expert parallelism is all-to-all.",
 SF, "MPI collectives date from the 1990s; NCCL and its forks are the current implementations.",
 [w("llama3", "Meta forked NCCL into NCCLX; FSDP uses all-gather and reduce-scatter, and context parallelism all-gathers K and V tensors, whose O(S) cost is negligible against O(S^2) attention."),
  w("megatronmoe", "Megatron Core MoE: expert parallelism requires all-to-all collectives to dispatch tokens to experts and collect results.")],
 "You can write the collectives issued in one training step for a given (TP, PP, DP, EP) plan and estimate bytes sent per step for each.",
 ["nccl", "cs336"],
 [("cs.systems.parallel-computing", "ranks, message passing, synchronisation"),
  ("cs.systems.networking", "each collective's cost is latency per hop plus bytes over bandwidth")])

node("sys.data-parallel-sharding", "Data parallelism with sharded state (DDP, ZeRO, FSDP)", T,
 "Replicas process different batches and average gradients; ZeRO stages 1-3 additionally shard optimiser state, gradients and parameters across replicas to cut per-GPU memory.",
 "sys.distributed-training-parallelism needs it: it is the outermost dimension in both reference reports, and the shard level chosen is a memory-versus-communication decision.",
 "current", "ZeRO (2019) and PyTorch FSDP (2023) are the standard; both frontier reports use a variant.",
 [w("dsv3", "DeepSeek-V3 uses ZeRO-1 data parallelism (optimiser state sharded)."),
  w("llama3", "Llama 3's FSDP shards optimiser states and gradients but does not re-shard weights after the forward pass, avoiding an extra all-gather; gradients are reduce-scattered in FP32.")],
 "You can implement distributed data-parallel training with optimiser-state sharding for a small transformer and show per-GPU memory falls as predicted.",
 ["zero", "fsdp"],
 [("sys.collective-communication", "gradient averaging is all-reduce or reduce-scatter; weight fetch is all-gather"),
  ("ml.neural-nets-backprop", "what is being split: activations forward, gradients backward"),
  ("math.opt.gradient-descent-sgd", "averaging per-replica gradients is a larger mini-batch; optimiser moments are the state being sharded")])

node("sys.model-parallelism", "Model parallelism: tensor, pipeline and context", T,
 "Splitting one model replica across devices: weight matrices by column/row (tensor), layers into stages (pipeline, with schedules that limit idle 'bubbles'), and the sequence dimension (context).",
 "sys.distributed-training-parallelism and sys.expert-parallelism need it: a dense 405B model fits only with TP and PP, and 128K-token training needs context parallelism.",
 "current", "Megatron-LM (2019-2021) defined TP and PP; context parallelism and new pipeline schedules (DualPipe) are 2024.",
 [w("llama3", "Llama 3 uses TP8 and PP16, modifies the pipeline schedule to balance memory, and adds all-gather-based context parallelism for the 131,072-token stage."),
  w("dsv3", "DeepSeek-V3's DualPipe overlaps forward/backward computation with communication, at the cost of two parameter copies and P+1 peak activation memory."),
  w("dsv3", "At serving time DeepSeek-V3 runs attention with TP4 plus sequence parallelism.")],
 "You can derive the communication and memory cost of TP-k and PP-k for one transformer layer and draw a 1F1B pipeline schedule showing its bubbles.",
 ["megatron", "cmu"],
 [("sys.collective-communication", "TP needs an all-reduce per layer; PP needs point-to-point sends"),
  ("arch.transformer-block", "the split follows the block's matrices, layers and sequence axis"),
  ("math.linalg.matrix-multiplication", "block-partitioned matrix products justify the tensor split")])

node("sys.expert-parallelism", "Expert parallelism for mixture-of-experts", T,
 "Placing different experts of an MoE layer on different devices and routing each token's activations to its selected experts and back with all-to-all exchanges.",
 "sys.distributed-training-parallelism needs it: it is why a 671B-parameter model with 37B active parameters trains without tensor parallelism, and its roughly 1:1 computation-to-communication ratio is MoE's hardware price.",
 "current", "Active: DualPipe (2024), MegaScale-MoE (EuroSys 2026), Megatron Core MoE (2026). The MoE-versus-dense choice itself was contested in 2024 (Llama 3 chose dense for stability); see B2.",
 [w("dsv3", "DeepSeek-V3 uses 64-way expert parallelism over 8 nodes; cross-node routing gives about 1:1 computation to communication; decode serving uses EP320 with one expert per GPU plus 64 GPUs of redundant and shared experts."),
  w("megascale", "MegaScale-MoE: sparse computation needs two extra all-to-all exchanges in each of the forward and backward passes."),
  w("dsisca", "DeepSeek presents MoE as the way to balance computation against communication under limited interconnect bandwidth.")],
 "You can compute the all-to-all traffic per step of an MoE layer given tokens, hidden size, top-k and expert placement, and show how capping nodes-per-token changes it.",
 ["megatronmoe", "dsv3"],
 [("sys.model-parallelism", "EP replaces TP for the MLP half and composes with PP"),
  ("sys.interconnect-topology", "routing is restricted by the NVLink/InfiniBand bandwidth ratio"),
  ("arch.transformer-block", "an MoE layer is the block's MLP replaced by gated experts")])

node("math.numerics.rounding-error-accumulation", "Rounding, accumulation error and stochastic rounding", T,
 "How rounding error behaves under long sums and products: absorption of small addends, overflow/underflow, error growth with length, and unbiased (stochastic) rounding.",
 "sys.low-precision-numerics, sys.mixed-precision-training and sys.quantisation-block-scaling need it: gradient accumulation and GEMM inner products are long sums, which is exactly where BF16/FP8 fail first.",
 SF, "Classical numerical analysis (Wilkinson, Higham); stochastic rounding for training is current practice.",
 [w("llama3", "Llama 3 found numerical issues by comparing loss across parallelism setups and fixed them with FP32 gradient accumulation over micro-batches."),
  w("dsv3", "Hopper FP8 GEMM keeps about 14 bits in accumulation, so DeepSeek-V3 promotes partial sums to FP32 every 128 elements."),
  w("fp4", "FP4 All the Way uses stochastic rounding in the backward and update passes and finds training degrades once the gradient norm falls below about sqrt(3) times the quantisation noise.")],
 "You can show numerically that summing 10^6 small gradients in BF16 loses mass that FP32 keeps, and prove stochastic rounding is unbiased.",
 ["goldberg", "amp"],
 [("math.numerics.floating-point", "error per operation is set by the mantissa width"),
  ("math.prob.random-variables-expectation", "stochastic rounding is defined by E[round(x)] = x")])

node("sys.mixed-precision-training", "Mixed-precision training", T,
 "Computing forward and backward passes in a low-precision format while master weights, optimiser moments and accumulations stay higher precision.",
 "sys.low-precision-numerics needs it: it is the training half, and the list of exemptions is where numerics meets optimisation stability (edge B7 -> B3).",
 "current", "BF16 is the default; FP8 GEMMs are in a production report (2024); FP16 with loss scaling is declining.",
 [w("dsv3", "DeepSeek-V3 keeps embedding, output head, MoE gating, normalisation and attention above FP8; master weights and gradients stay higher, optimiser moments in BF16, cached activations in FP8."),
  w("nvfp4", "NVIDIA's NVFP4 recipe keeps attention, embeddings, normalisation, optimiser state and about 15% of linear layers (mostly the last) in higher precision, and switching to BF16 in the decay phase narrows the loss gap."),
  w("llama3", "Llama 3 reduce-scatters gradients across data-parallel workers in FP32.")],
 "You can convert a BF16 training loop so Linear GEMMs run in FP8 with high-precision master weights, and reproduce a loss gap under 1% on a small model.",
 ["amp", "nvfp4"],
 [("math.numerics.floating-point", "the formats being mixed"),
  ("math.numerics.rounding-error-accumulation", "why accumulations must stay wide"),
  ("cs.programming.pytorch-autodiff", "casts and custom GEMMs must be placed in the autodiff graph"),
  ("math.opt.gradient-descent-sgd", "tiny updates vanish when added to low-precision weights")])

node("sys.quantisation-block-scaling", "Quantisation with fine-grained scaling (FP8, MXFP4/NVFP4, post-training)", T,
 "Mapping tensors to few-bit values using scale factors per tensor, row, tile or block, plus transforms (e.g. Hadamard) that spread outliers; applied in training or after it.",
 "sys.low-precision-numerics and sys.serving-correctness need it: scale granularity decides whether outliers destroy a block, and unbounded scale factors are what corrupted Llama 3's FP8 outputs.",
 "current", "Block-scaled float formats (NVFP4: 16 E2M1 values + E4M3 scale) are the 2025-2026 direction; integer post-training methods (GPTQ, AWQ) remain for open-weight deployment.",
 [w("llama3", "Llama 3 FP8 inference uses row-wise scaling and caps dynamic scale factors at 1200; uncapped, the model occasionally produced corrupted responses that benchmarks did not reveal."),
  w("nvfp4", "NVFP4: blocks of 16 E2M1 elements with an E4M3 scale and a per-tensor FP32 scale; MXFP4 (blocks of 32, power-of-two scales) needed about 36% more tokens to match its loss."),
  w("erdil", "Erdil's model: halving weight precision raises maximum tokens/s by about 26%; Llama 3 70B modelled at 83, 99 and 122 tokens/s for 16, 8 and 4 bits.")],
 "You can implement tensor-wise, row-wise and block-wise quantisation of a weight matrix, measure the error of each on a matrix with outliers, and explain the Llama 3 scale-cap bug.",
 ["tinyml", "nvfp4"],
 [("math.numerics.floating-point", "E4M3 and E2M1 are tiny floating-point formats"),
  ("math.numerics.rounding-error-accumulation", "quantisation noise and its accumulation through GEMM"),
  ("math.linalg.norms-projections", "error is measured in norms; Hadamard transforms are orthogonal rotations")])

node("sys.gpu-kernel-programming", "GPU kernel programming and ML compilers (CUDA, Triton, XLA)", T,
 "Writing or generating the code that runs on the accelerator: tiling to fit fast memory, fusing operators to avoid round trips to HBM, and compiler passes that rewrite precision and operators.",
 "sys.kernels-utilisation, sys.io-aware-attention-kernels and sys.serving-correctness need it: kernels set utilisation, and compiler rewrites can silently change numerical results.",
 "current", "Triton is the teaching and research vehicle (CS336, CMU 11-868); CUDA remains for peak performance; XLA/Pallas on TPUs.",
 [w("postmortem", "A latent XLA:TPU compiler bug made approximate top-k occasionally drop the most probable token when operations ran at mixed bf16/fp32 precision."),
  w("cmu", "CMU 11-868 Spring 2026 teaches GPU programming, accelerating transformers on GPU, Pallas/Splash Attention and Triton for kernel optimisation."),
  w("llama3", "Meta released its FP8 GEMM kernels in FBGEMM; NVLink transfers are load/store operations issued by CUDA kernels.")],
 "You can write a Triton kernel for a fused operation (e.g. scaled-dot-product attention block), verify it against the PyTorch reference and benchmark it.",
 ["triton", "cs336a2"],
 [("sys.gpu-architecture", "tiles are sized to SM shared memory and tensor-core shapes"),
  ("cs.systems.memory-hierarchy", "fusion and tiling exist to avoid HBM round trips"),
  ("cs.programming.python", "Triton and the profiling harness are Python")])

node("sys.io-aware-attention-kernels", "IO-aware exact attention (FlashAttention)", T,
 "Computing exact attention block by block with an online softmax so the N x N score matrix never reaches HBM, and recomputing it in the backward pass instead of storing it.",
 "sys.kernels-utilisation needs it: it is why exact attention stayed the default as context grew and approximate attention was dropped.",
 "current", "FlashAttention-1/2 (2022-2023) are standard; FlashAttention-3 (2024) is Hopper-specific; TPU analogues exist.",
 [w("fa3", "FlashAttention-3: 1.5-2.0x over FlashAttention-2 on H100; FP8 version has 2.6x lower numerical error than a baseline FP8 attention."),
  w("cs336", "CS336 Spring 2026 Assignment 2 asks students to write FlashAttention-2 in Triton.")],
 "You can derive the online-softmax recurrence, implement tiled attention forward and backward, and show memory is O(N) rather than O(N^2).",
 ["fa1", "cs336a2"],
 [("sys.gpu-kernel-programming", "it is a fused, tiled kernel"),
  ("arch.transformer-block", "the operation being computed is softmax(QK^T)V"),
  ("sys.roofline-model", "the gain is from raising arithmetic intensity per byte of HBM traffic")])

node("sys.profiling-mfu", "Profiling, benchmarking and model FLOPs utilisation", T,
 "Measuring where time and memory go (per-operator timing with correct GPU synchronisation, memory peaks, communication time) and summarising as MFU = achieved model FLOP/s over peak FLOP/s.",
 "sys.accelerators-compute-budget and sys.kernels-utilisation need it: MFU converts chip counts into training throughput and locates the operator to fix.",
 "current", "MFU was defined in the PaLM paper (2022) and is the reporting standard in 2024-2026 systems papers.",
 [w("llama3", "Llama 3: 38-43% BF16 MFU; Meta built a performance-projection tool and uses PyTorch's NCCL flight recorder to find stragglers."),
  w("megascale", "MoE training papers of 2026 compete on MFU (MegaScale-MoE up to 1.88x Megatron-LM)."),
  w("cs336", "CS336 Assignment 2 begins with profiling and benchmarking the student's own model.")],
 "You can benchmark a training step correctly (warm-up, synchronisation), attribute time to operators, and compute MFU against the chip's peak for the precision used.",
 ["cs336a2", "scaling"],
 [("sys.resource-accounting", "MFU's numerator is model FLOPs per token times tokens/s"),
  ("sys.gpu-architecture", "the denominator is the peak for the precision used; asynchronous execution affects timing"),
  ("se.testing-and-debugging", "benchmarking is controlled measurement; regressions are caught by tests")])

node("sys.failure-statistics-mttf", "Failure statistics: MTTF and its scaling", T,
 "Modelling component failures as random events (exponential/Weibull lifetimes, Poisson counts); a job using N components fails at about N times the per-component rate.",
 "sys.fault-tolerance-at-scale, sys.checkpoint-restart and sys.silent-data-corruption need it: it turns 'one GPU fails every few years' into 'a 16K-GPU job is interrupted every few hours'.",
 SF, "Reliability theory is classical; ML-cluster measurements are 2024-2025.",
 [w("llama3", "419 unexpected interruptions in 54 days on up to 16K GPUs is about one every 3 hours; Table 5 counts 148 faulty-GPU, 72 GPU-HBM3-memory and 35 switch/cable interruptions."),
  w("kokolis", "Meta fits a failure model to project MTTF across GPU scales and estimate the Effective Training Time Ratio from job parameters.")],
 "You can fit a failure rate with a confidence interval from an interruption log and project the MTTF of a job 4x larger.",
 ["kokolis", "stat110"],
 [("math.prob.distributions", "exponential lifetimes, Poisson counts, minimum of N exponentials"),
  ("math.stats.estimation-mle", "the rate is estimated from observed failures")])

node("sys.checkpoint-restart", "Checkpoint/restart and the optimal interval", T,
 "Periodically saving model and optimiser state so a failed job resumes; the interval balances checkpoint cost against expected lost work (Young/Daly: about sqrt(2 x checkpoint time x MTTF)).",
 "sys.fault-tolerance-at-scale needs it: with synchronous training one GPU failure can restart the whole job, so checkpoint and startup time decide effective training time.",
 SF, "Young (1974) and Daly (2006) are standard HPC results; in use unchanged.",
 [w("llama3", "Llama 3 checkpoints 1 MB-4 GB per GPU to a 240 PB storage fabric (2 TB/s sustained, 7 TB/s peak); bursty checkpoint writes saturate it, and Meta shortens pauses to checkpoint more often; effective training time stayed above 90% per the paper."),
  w("kokolis", "Meta's ETTR estimator is used to gauge software mitigations at scale.")],
 "You can derive the Young/Daly interval by minimising expected wasted time and apply it to Llama 3's failure rate.",
 ["daly", "kokolis"],
 [("sys.failure-statistics-mttf", "the interval depends on job MTTF"),
  ("cs.systems.operating-systems-processes", "process state, file IO and restart"),
  ("math.calculus.derivatives", "the optimum is found by setting a derivative to zero")])

node("sys.silent-data-corruption", "Silent data corruption", T,
 "Hardware faults that return wrong numbers without an error; in training they perturb gradients and weights, in serving they perturb outputs.",
 "sys.fault-tolerance-at-scale needs it: it is the failure class that checkpoint/restart cannot see, so it needs detection by redundancy or invariants.",
 "current", "Open research: 2025 characterisation, 2026 online detection systems.",
 [w("sdc", "Ma et al. used production nodes removed for SDC: per-step perturbations are mostly small, but SDCs can drive convergence to different optima and cause loss spikes."),
  w("llama3", "Llama 3 logged 6 silent-data-corruption interruptions (1.4%) in 54 days."),
  w("aegis", "AEGIS (OSDI 2026) is reported as an online SDC detector deployed over about 3.5x10^7 GPU-hours.")],
 "You can design a check (recompute on a second device, checksum a GEMM, compare loss across replicas) that detects an injected bit flip in a training step and estimate its overhead.",
 ["sdc", "kokolis"],
 [("math.numerics.floating-point", "a flipped exponent bit and a flipped mantissa bit differ by orders of magnitude"),
  ("sys.failure-statistics-mttf", "rates per GPU-hour scale to fleet size"),
  ("se.testing-and-debugging", "detection is differential testing under deterministic execution")])

node("sys.serving-correctness", "Serving correctness and deployment variance", T,
 "Why 'the same model' can behave differently across deployments: precision conversions, compiler rewrites, approximate operators, routing to differently configured servers; and how to detect it statistically.",
 "sys.fault-tolerance-at-scale needs it: these faults change observed model behaviour while standard benchmarks stay flat, which also matters to evaluation (B10).",
 "current", "First detailed public account is Anthropic's 2025 postmortem; continuous production evals are the stated remedy.",
 [w("postmortem", "Approximate top-k on TPUs dropped the top token under mixed bf16/fp32; a misconfiguration gave high probability to rare tokens (Thai/Chinese characters in English replies); evals missed all three bugs."),
  w("llama3", "Llama 3: benchmarks said FP8 matched BF16, yet uncapped scale factors corrupted some responses; Meta compared reward-model score distributions over 100,000 responses instead.")],
 "You can design a production check that distinguishes a broken sampler or quantiser from a working one with a stated false-alarm rate, where a benchmark average would not.",
 ["postmortem", "llama3"],
 [("sys.quantisation-block-scaling", "quantisation errors are one source of variance"),
  ("sys.gpu-kernel-programming", "compilers and approximate kernels are another"),
  ("math.stats.hypothesis-testing-ci", "detection is a two-sample comparison of output distributions"),
  ("se.testing-and-debugging", "regression tests and canaries for deployments")])

node("sys.prefill-decode", "Autoregressive serving: prefill and decode", T,
 "Prefill processes the whole prompt in one parallel pass and writes the KV cache; decode then emits one token per pass, each pass reading all weights and the KV cache.",
 "sys.inference-mechanics-economics, sys.batching-serving-scheduling and sys.speculative-decoding need it: the two phases have different utilisation, so they are priced and even deployed separately.",
 "current", "Disaggregated prefill/decode is standard in 2026 stacks (Dynamo, vLLM, SGLang); its benefit is load-dependent.",
 [w("dsv3", "DeepSeek-V3 deploys prefill (4 nodes) and decode (40 nodes) as separate units."),
  w("erdil", "Erdil: prefill utilisation 50%+, decode about 17% for Llama 3 70B, hence input at about one third of output price."),
  w("pdbench", "A 2026 benchmark finds disaggregation's benefit depends on request load and KV transfer medium.")],
 "You can implement greedy and sampled decoding with a KV cache, measure prefill and decode tokens/s separately, and explain the gap.",
 ["cmu", "erdil"],
 [("arch.transformer-block", "causal attention lets the prefix be computed once"),
  ("sys.kv-cache-attention-memory", "the state handed from prefill to decode"),
  ("math.prob.distributions", "each decode step samples from the predicted token distribution (temperature, top-k)")])

node("sys.batching-serving-scheduling", "Batching and serving scheduling (continuous batching, paged KV memory)", T,
 "Sharing one weight read among many requests: continuous batching admits and retires sequences every step; KV memory is allocated in pages; prefill and decode may run on separate pools.",
 "sys.inference-mechanics-economics needs it: batch size is the main lever between latency and cost per token.",
 "current", "vLLM/PagedAttention (2023) is standard; 2026 work is on scheduling and KV transfer across pools.",
 [w("erdil", "Erdil: there is a cost-versus-speed Pareto frontier; beyond the optimal batch, extra demand is better served by more instances."),
  w("llama3", "Llama 3 uses micro-batching with pipeline parallelism at inference to raise throughput in both prefill and decode."),
  w("vllm", "vLLM's PagedAttention stores KV cache in non-contiguous pages, like OS virtual memory."),
  w("dynamo", "NVIDIA Dynamo moves KV cache GPU-to-GPU between prefill and decode workers and warns the transfer becomes the bottleneck without RDMA.")],
 "You can implement continuous batching over a KV-cached decoder and plot throughput and latency versus batch size, locating the knee predicted by the roofline.",
 ["vllm", "cmu"],
 [("sys.prefill-decode", "what is being batched"),
  ("cs.systems.operating-systems-processes", "paging, scheduling and admission control are OS ideas reused"),
  ("sys.roofline-model", "the optimal batch equalises memory-read and arithmetic time")])

node("sys.speculative-decoding", "Speculative decoding", T,
 "A cheap draft model proposes several tokens; the target model checks them in one parallel pass and accepts a prefix by a rejection rule that leaves the output distribution unchanged.",
 "sys.inference-mechanics-economics needs it: it is the clearest case of amortising the fixed per-pass cost (weight read, network round trip) over several tokens.",
 "current", "Introduced 2022-2023; in provider stacks and taught in CMU 11-868 (2026). Gains depend on the acceptance rate, which is workload-dependent.",
 [w("erdil", "Erdil: at 0.8 acceptance, +66% throughput for Llama 3 70B and about 2x for Llama 3.1 405B at fixed cost; expected tokens per pass (1 - a^gamma)/(1 - a); observed acceptance 0.7-0.9 in the Llama family."),
  w("specdec", "Leviathan et al. report 2-3x on T5-XXL with identical output distribution.")],
 "You can implement speculative sampling, verify empirically that outputs match the target distribution, and derive expected accepted tokens per pass.",
 ["specdec", "erdil"],
 [("sys.prefill-decode", "verification is a prefill-like parallel pass inside decoding"),
  ("math.prob.distributions", "the accept/resample rule is rejection sampling on token distributions"),
  ("math.prob.random-variables-expectation", "speed-up is an expectation over a truncated geometric count")])

# ================= bridging topics owned by other branches
node("arch.transformer-block", "Transformer block (attention + MLP, as a computation)", T,
 "The repeated unit: self-attention softmax(QK^T/sqrt(d))V over the sequence, then a per-token MLP, with residuals and normalisation. Here only its shapes and costs are needed.",
 "sys.resource-accounting, sys.kv-cache-attention-memory, sys.model-parallelism, sys.expert-parallelism, sys.io-aware-attention-kernels and sys.prefill-decode all count, split or cache pieces of this block. Owned by B2; this is the 'transformer basics' node the report says feeds systems (the id is this branch's guess and may need renaming at merge).",
 "current", "Decoder-only block with RMSNorm, SwiGLU, RoPE, GQA is the 2024-2026 default.",
 [w("llama3", "Llama 3 uses a standard dense decoder-only transformer with GQA (8 KV heads)."),
  w("dsv3", "DeepSeek-V3 exempts attention, normalisation and gating from FP8 and recomputes RMSNorm in backprop to save memory.")],
 "You can implement a decoder block in PyTorch and state the shape, parameter count and FLOPs of each matrix product in it.",
 ["zero2hero", "slp"],
 [("ml.neural-nets-backprop", "the block is a differentiable layer trained by backprop"),
  ("math.linalg.matrix-multiplication", "every sub-operation is a matrix product"),
  ("math.linalg.vectors-dot-product", "attention scores are dot products of queries and keys")])

node("ml.neural-nets-backprop", "Neural networks and backpropagation", T,
 "Layered differentiable functions trained by propagating gradients backward; the backward pass needs forward activations stored or recomputed.",
 "sys.data-parallel-sharding and arch.transformer-block need it: training memory is dominated by stored activations and gradients, which is what sharding, recomputation and pipeline schedules manage.",
 SF, "Settled since the 1980s; shared with B2/B3.",
 [w("dsv3", "DeepSeek-V3 recomputes RMSNorm and MLA up-projections during backprop instead of caching their outputs, to save memory."),
  w("llama3", "Llama 3 accumulates backward gradients in FP32 for tensors used several times in the forward pass.")],
 "You can implement backprop for a two-layer network without autograd and say which activations must be kept for the backward pass.",
 ["zero2hero", "autograd"],
 [("math.calculus.chain-rule", "backprop is the chain rule applied layer by layer"),
  ("math.linalg.matrix-multiplication", "layers are matrix products"),
  ("math.opt.gradient-descent-sgd", "gradients are consumed by an SGD-family update")])

node("cs.programming.pytorch-autodiff", "PyTorch and automatic differentiation", T,
 "Tensor programming with a recorded computation graph and reverse-mode differentiation; dtype and device control.",
 "sys.mixed-precision-training needs it: precision casts, custom FP8 GEMMs and recomputation are edits to the autodiff graph.",
 "current", "PyTorch is the framework of both reference reports; JAX/XLA on TPUs.",
 [w("llama3", "Llama 3's NCCLX is co-designed with PyTorch, which reads the communication library's internal state to detect stalls."),
  w("cs336", "CS336 lists PyTorch experience as a prerequisite and has students write the model, optimiser and distributed training in it.")],
 "You can write a custom autograd Function with a hand-derived backward, control dtypes per tensor, and check it with gradcheck.",
 ["autograd", "zero2hero"],
 [("cs.programming.python", "PyTorch is a Python library"),
  ("math.calculus.chain-rule", "reverse-mode autodiff mechanises the chain rule")])

# ================= foundations
def fnd(id, name, definition, why, world, check, learn):
    node(id, name, F, definition, why, SF, "Standard undergraduate material, settled for 10+ years.", world, check, learn)

fnd("math.linalg.matrix-multiplication", "Matrix multiplication",
 "Products of matrices, shapes, block partitioning, and operation counts.",
 "sys.gpu-architecture, sys.resource-accounting, sys.model-parallelism, arch.transformer-block and ml.neural-nets-backprop need it: GEMM is the operation hardware is built for and the unit in which cost is counted.",
 [w("dsv3", "DeepSeek-V3's FP8 scheme is defined on the three GEMMs of each Linear operator (forward, activation gradient, weight gradient).")],
 "You can multiply block-partitioned matrices by hand and state the FLOP count of an m x n by n x p product.", ["1806"])
fnd("math.linalg.vectors-dot-product", "Vectors and the dot product",
 "Vectors, inner products, and their geometric meaning.",
 "arch.transformer-block needs it: attention scores are query-key dot products, and a GEMM is many dot products accumulated.",
 [w("dsv3", "DeepSeek-V3's accumulation-precision problem is about summing FP8 products inside a dot product (promoted every 128 elements).")],
 "You can compute a dot product, relate it to angle and length, and write a matrix product as dot products of rows and columns.", ["1806"])
fnd("math.linalg.norms-projections", "Norms, orthogonality and projections",
 "Vector and matrix norms, orthogonal matrices, projection.",
 "sys.quantisation-block-scaling needs it: quantisation error is a norm, the usable threshold compares gradient norm to noise norm, and Hadamard transforms are orthogonal.",
 [w("fp4", "FP4 All the Way: quantised training degrades once the gradient norm falls below about sqrt(3) times the quantisation noise."),
  w("nvfp4", "NVIDIA's NVFP4 recipe applies 16x16 random Hadamard transforms to the inputs of weight-gradient GEMMs.")],
 "You can compute the relative Frobenius error of a quantised matrix and show an orthogonal transform preserves the product while spreading outliers.", ["1806"])
fnd("math.calculus.derivatives", "Derivatives and one-variable optimisation",
 "Rates of change; finding a minimum by setting the derivative to zero.",
 "sys.checkpoint-restart needs it: the optimal checkpoint interval and the optimal batch size are one-variable minimisations.",
 [w("llama3", "Meta trades checkpoint pause time against lost work after recovery, raising checkpoint frequency as pauses shrink."),
  w("erdil", "Erdil's optimal batch size and minimum-latency GPU count are found by balancing terms of a cost function.")],
 "You can minimise f(t) = c/t + t/(2M) and interpret the result as a checkpoint interval.", ["1801"])
fnd("math.calculus.chain-rule", "Chain rule",
 "Derivative of a composition as a product of derivatives.",
 "ml.neural-nets-backprop and cs.programming.pytorch-autodiff need it: the backward pass is the chain rule, which fixes what must be stored or recomputed.",
 [w("dsv3", "DeepSeek-V3 recomputes RMSNorm outputs in the backward pass rather than storing them, a memory/compute trade inside the chain rule.")],
 "You can differentiate a three-function composition and list which intermediate values the backward pass needs.", ["1802"])
fnd("math.opt.gradient-descent-sgd", "Gradient descent and SGD",
 "Iterative minimisation by stepping against a (mini-batch) gradient; momentum-style state per parameter.",
 "sys.data-parallel-sharding, sys.mixed-precision-training and ml.neural-nets-backprop need it: averaged replica gradients form the mini-batch, optimiser moments are the state ZeRO shards, and small updates set the precision floor.",
 [w("llama3", "Llama 3 accumulates gradients over multiple micro-batches and data-parallel workers before each update, in FP32."),
  w("dsv3", "DeepSeek-V3 stores optimiser moments in BF16 and shards optimiser state with ZeRO-1.")],
 "You can implement mini-batch SGD with momentum and show that averaging gradients from k workers equals one k-times-larger batch.", ["zero2hero"])
fnd("math.prob.random-variables-expectation", "Random variables and expectation",
 "Random variables, expectation, variance, linearity of expectation.",
 "math.numerics.rounding-error-accumulation and sys.speculative-decoding need it: stochastic rounding is defined by an expectation, and speculative speed-up is an expected count.",
 [w("nvfp4", "NVFP4 training applies stochastic rounding to gradients so rounding error is zero in expectation."),
  w("erdil", "Erdil's speculative-decoding gain uses the expected number of accepted tokens per pass.")],
 "You can compute the mean and variance of a stochastically rounded value and of a truncated geometric count.", ["stat110"])
fnd("math.prob.distributions", "Probability distributions and sampling",
 "Discrete and continuous distributions (categorical, geometric, exponential, Poisson) and sampling from them.",
 "sys.failure-statistics-mttf, sys.prefill-decode and sys.speculative-decoding need it: failures are exponential/Poisson, each decoded token is a sample from a categorical distribution, and speculative decoding is rejection sampling.",
 [w("postmortem", "Anthropic's top-k bug is a sampling fault: the most probable token sometimes dropped out of the candidate set."),
  w("llama3", "419 unexpected interruptions in 54 days is the kind of count a Poisson model describes.")],
 "You can sample from a categorical distribution with temperature and top-k, and show the minimum of N exponential lifetimes has rate N times larger.", ["stat110"])
fnd("math.stats.estimation-mle", "Estimation and maximum likelihood",
 "Estimating parameters from data, with uncertainty.",
 "sys.failure-statistics-mttf needs it: failure rates are estimated from interruption logs before being projected to larger jobs.",
 [w("kokolis", "Meta fits a failure model to 11 months of cluster data to project MTTF at larger GPU scales.")],
 "You can derive the maximum-likelihood estimate of an exponential failure rate from observed uptimes and give its confidence interval.", ["stat110", "openintro"])
fnd("math.stats.hypothesis-testing-ci", "Hypothesis testing and confidence intervals",
 "Deciding whether two samples differ beyond noise; interval estimates.",
 "sys.serving-correctness needs it: detecting a broken deployment is a two-sample comparison with a chosen false-alarm rate.",
 [w("llama3", "Meta compared reward-model score distributions over 100,000 FP8 and BF16 responses because benchmark averages hid FP8 corruption."),
  w("postmortem", "Anthropic says it relied too heavily on noisy evaluations and is building more sensitive ones that separate working from broken implementations.")],
 "You can test whether two sets of response scores come from the same distribution and state the sample size needed to detect a given shift.", ["openintro"])
fnd("math.numerics.floating-point", "Floating-point arithmetic",
 "Sign/exponent/mantissa formats (FP32, FP16, BF16, FP8 E4M3/E5M2, FP4 E2M1), range, precision, rounding modes.",
 "math.numerics.rounding-error-accumulation, sys.mixed-precision-training, sys.quantisation-block-scaling and sys.silent-data-corruption need it: every precision decision is a statement about exponent and mantissa bits.",
 [w("dsv3", "DeepSeek-V3 uses E4M3 (4 exponent, 3 mantissa bits) for all FP8 tensors, made workable by fine-grained scaling."),
  w("postmortem", "Claude computes next-token probabilities in bf16 while the TPU is fp32-native; mixing the two exposed the top-k bug.")],
 "You can decode a BF16 and an E4M3 bit pattern by hand and give each format's largest value, smallest normal and relative precision.", ["goldberg"])
fnd("math.discrete.graphs", "Graphs",
 "Nodes, edges, paths, cuts, trees and DAGs.",
 "sys.interconnect-topology needs it: Clos/fat-tree networks, bisection and oversubscription are graph properties.",
 [w("llama3", "Llama 3's cluster is a three-layer Clos graph: 16 GPUs per rack, 192 racks per pod, 8 pods, with a 1:7 oversubscribed top layer.")],
 "You can compute the bisection width of a small fat-tree and the number of equal-cost paths between two leaves.", ["6042"])
fnd("cs.algorithms-complexity", "Algorithms and complexity",
 "Asymptotic cost of algorithms in time and space.",
 "sys.resource-accounting needs it: attention's O(S^2) compute against O(S) communication and memory terms decides which cost dominates as context grows.",
 [w("llama3", "Llama 3 justifies all-gather context parallelism because communication is O(S) while attention computation is O(S^2) in sequence length.")],
 "You can give time and memory complexity of attention with and without a KV cache as functions of sequence length.", ["erickson"])
fnd("cs.programming.python", "Python programming",
 "General programming in Python, including numerical arrays.",
 "sys.gpu-kernel-programming and cs.programming.pytorch-autodiff need it: Triton kernels, profilers and training loops are written in it.",
 [w("cs336", "CS336 requires Python proficiency and has students write tokenizer, model, kernels and distributed training with minimal scaffolding.")],
 "You can write and time a vectorised numerical routine and a small test for it.", ["pytut"])
fnd("cs.systems.memory-hierarchy", "Memory hierarchy and caching",
 "Tiers of storage with different size, latency and bandwidth; locality; caching.",
 "sys.memory-capacity-bandwidth, sys.gpu-architecture, sys.roofline-model, sys.kv-cache-attention-memory and sys.gpu-kernel-programming need it: HBM capacity/bandwidth, tiling and the KV cache are all hierarchy arguments.",
 [w("cs336", "CS336 names 'basic concepts like the memory hierarchy' among its prerequisites."),
  w("dsv3", "DeepSeek-V3 keeps the parameter EMA in CPU memory rather than GPU memory.")],
 "You can explain why a blocked matrix multiply is faster than the naive loop and estimate time to read N GB at a given bandwidth.", ["csapp", "d2lhw"])
fnd("cs.systems.parallel-computing", "Parallel computing",
 "Data and task parallelism, SIMD/SIMT, message passing, synchronisation, speed-up limits.",
 "sys.gpu-architecture and sys.collective-communication need it: GPUs are data-parallel machines and training is a synchronous message-passing program.",
 [w("llama3", "Meta: the synchronous nature of training means a single GPU failure may restart the whole job and one straggler slows thousands of GPUs.")],
 "You can apply Amdahl's law to a step with a serial communication fraction and write a parallel reduction.", ["cs149"])
fnd("cs.systems.networking", "Computer networking",
 "Links, switching, routing, flows, latency versus bandwidth, RDMA basics.",
 "sys.interconnect-topology and sys.collective-communication need it: collective cost is hops times latency plus bytes over bandwidth, and load balancing depends on flows.",
 [w("llama3", "LLM training produces fat flows that defeat ECMP; Meta opens 16 flows per GPU pair over 400 Gbps RoCE.")],
 "You can compute transfer time for a message over a multi-hop path and explain why few large flows balance badly under ECMP hashing.", ["kurose"])
fnd("cs.systems.operating-systems-processes", "Operating systems: processes, virtual memory, scheduling, files",
 "Process state, paging, scheduling policies, file IO.",
 "sys.checkpoint-restart and sys.batching-serving-scheduling need it: checkpointing saves process state to storage, and KV-cache paging and request scheduling reuse OS designs.",
 [w("vllm", "vLLM's PagedAttention manages KV cache in pages borrowed from OS virtual memory."),
  w("llama3", "Llama 3 training jobs are placed by a scheduler (MAST) and checkpoint to a distributed file system (Tectonic).")],
 "You can explain paging and fragmentation and implement a simple block allocator with a free list.", ["ostep"])
fnd("se.testing-and-debugging", "Testing and debugging",
 "Reproducing failures, differential and regression testing, controlled measurement.",
 "sys.profiling-mfu, sys.silent-data-corruption and sys.serving-correctness need it: numerical and deployment bugs are found by comparing against a reference under controlled conditions.",
 [w("llama3", "Meta found numerical bugs by comparing training loss between different parallelism setups."),
  w("postmortem", "Anthropic added deployment tests for unexpected character outputs after the corruption bug.")],
 "You can write a differential test that compares an optimised kernel with a reference within a tolerance, and bisect a regression.", ["csapp", "6_1800"])
fnd("cs.systems.computer-organisation", "Computer organisation (digital logic to instruction execution)",
 "How a processor executes instructions: registers, arithmetic units, SIMD, clock frequency, and the power cost of switching.",
 "sys.gpu-architecture and sys.power-energy-cooling need it: an accelerator is many simple processors plus fixed-function GEMM units, and its power follows voltage and frequency. New id: none of the shared ids covers it.",
 [w("llama3", "Higher mid-day temperatures change GPU dynamic voltage and frequency scaling, giving a 1-2% diurnal throughput variation."),
  w("dsv3", "DeepSeek asks chip designers for higher accumulation precision in tensor cores and a communication co-processor.")],
 "You can describe how an adder and a multiply-accumulate unit are built and why dynamic power scales with V^2 f.", ["csapp", "d2lhw"])
fnd("phys.electric-power-heat", "Electric power, energy and heat",
 "Power = voltage x current; energy = power x time; electrical power dissipated becomes heat that must be carried away.",
 "sys.power-energy-cooling needs it: converting chips to megawatts, megawatt-hours and cooling load. New id: none of the shared ids covers physics.",
 [w("epochp", "Largest training runs exceed 100 MW and are projected at 4-16 GW by 2030."),
  w("ironwood", "Ironwood pods (about 10 MW) are liquid cooled to sustain up to twice the performance of air cooling.")],
 "You can compute the energy in MWh and the heat to remove for a 16K-GPU, 54-day run from per-chip TDP and an overhead factor.", ["physics"])

excluded = [
 {"name": "Parameter servers and asynchronous SGD (DistBelief, Hogwild)", "reason": "Replaced by synchronous collectives on GPU clusters; neither reference report uses them. Historical only."},
 {"name": "Approximate / linear attention (Performer, Linformer, Reformer)", "reason": "Exact attention with IO-aware kernels stayed the default; no 2024-2026 frontier report uses them."},
 {"name": "FP16 training with loss scaling", "reason": "Declining: BF16's wider exponent removed the need; mentioned inside mixed-precision training only."},
 {"name": "INT8 quantisation-aware training for CNNs, binary/ternary networks", "reason": "Pre-LLM line; frontier training uses block-scaled float formats. Integer post-training methods (GPTQ, AWQ) are folded into the quantisation node, not expanded."},
 {"name": "Operational network and library tuning (ECMP hashing details, NCCLX internals, congestion control)", "reason": "Operational ('how do I run it'), not explanatory; cited as in-the-world evidence only, per the branch note's split."},
 {"name": "Cluster schedulers and storage fabrics (MAST, Tectonic) as separate nodes", "reason": "Operational; folded into checkpoint/restart and operating-systems foundation."},
 {"name": "Sandbox fleets for agent RL (edge B7 -> B8)", "reason": "Belongs to B8's training-environment node; its prerequisite here is only cs.systems.operating-systems-processes. Not expanded to avoid duplication."},
 {"name": "Semiconductor device physics, lithography, HBM packaging", "reason": "Below the explanatory level of this goal: chip specifications are taken as given inputs. No current node depends on it."},
 {"name": "Neuromorphic, analogue, optical and quantum accelerators", "reason": "No current frontier system relies on them."},
 {"name": "Hardware Lottery and Bitter Lesson essays as nodes", "reason": "Framing arguments, not skills with a competence check; kept in the notes."},
 {"name": "Inference price-trend series as a node", "reason": "Contested measurement (Epoch versus MIT FutureTech), recorded under inference economics rather than as a prerequisite."},
 {"name": "Queueing theory as a separate foundation", "reason": "Serving sources reason with roofline and batch-size bounds; probability distributions suffice for this depth."},
 {"name": "Pruning, LoRA/PEFT, distillation", "reason": "Pruning is absent from frontier serving reports; PEFT and distillation belong to B6."},
 {"name": "MapReduce / Spark", "reason": "Data-processing substrate (B4), not part of training or serving a model; already excluded in iteration 1."},
 {"name": "State-space / diffusion LM hardware fit", "reason": "Not researched; alternatives are B2's node. Only NVFP4's 12B hybrid Mamba-Transformer run touches it."},
]

# ---- depth (shortest distance from B7 following prerequisite edges backwards), validation
ids = [n["id"] for n in N]
assert len(ids) == len(set(ids)), [i for i, c in collections.Counter(ids).items() if c > 1]
for p, d, r in E:
    assert p in ids, p
    assert d in ids, d
prereqs = collections.defaultdict(list)
for p, d, r in E: prereqs[d].append(p)
depth = {"B7": 1}; q = collections.deque(["B7"])
while q:
    x = q.popleft()
    for p in prereqs[x]:
        if p not in depth: depth[p] = depth[x] + 1; q.append(p)
for n in N:
    assert n["id"] in depth, ("unreachable", n["id"])
    n["depth"] = depth[n["id"]]
    k = len(prereqs[n["id"]])
    if n["kind"] == "foundation": assert k == 0, n["id"]
    else: assert k >= 2, (n["id"], k)
    assert n["in_the_world"] and n["learn_from"] and n["competence_check"].startswith("You can")
# acyclic
state = {}
def visit(x):
    if state.get(x) == 1: raise SystemExit("cycle at " + x)
    if state.get(x) == 2: return
    state[x] = 1
    for p in prereqs[x]: visit(p)
    state[x] = 2
for i in ids: visit(i)
assert len(E) == len({(p, d) for p, d, r in E})
N.sort(key=lambda n: (n["depth"], n["kind"] == "foundation", n["id"]))
json.dump({"branch": "B7", "nodes": N, "edges": E, "excluded": excluded}, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(N), "nodes", len(E), "edges", collections.Counter(n["depth"] for n in N), collections.Counter(n["kind"] for n in N))
print({k: v for k, v in collections.Counter(len(prereqs[i]) for i in ids).items()})
print(collections.Counter(w_["tag"] for n in N for w_ in n["in_the_world"]))
for u in sorted({l["url"] for n in N for l in n["learn_from"]}): print(u)
