import json, collections, sys

OUT = "~/llm-learning-graph/research_notes/Recursive expansion/subgraph_B3.json"

# ---------- sources (tag = how it was read in this session) ----------
SRC = {
 "dsv4": ("DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence", 2026, "https://arxiv.org/pdf/2606.19348", "fetched"),
 "dsv3": ("DeepSeek-V3 Technical Report", 2024, "https://arxiv.org/html/2412.19437v2", "fetched"),
 "k2": ("Kimi K2: Open Agentic Intelligence", 2025, "https://arxiv.org/html/2507.20534v2", "fetched"),
 "moonlight": ("Muon is Scalable for LLM Training (abstract)", 2025, "https://arxiv.org/abs/2502.16982", "fetched"),
 "muonblog": ("Muon: An optimizer for hidden layers in neural networks (Keller Jordan)", 2024, "https://kellerjordan.github.io/posts/muon/", "fetched"),
 "trinity": ("Arcee Trinity Large Technical Report", 2026, "https://arxiv.org/html/2602.17004v1", "fetched"),
 "glm5": ("GLM-5: from Vibe Coding to Agentic Engineering", 2026, "https://arxiv.org/html/2602.15763v2", "fetched"),
 "qwen3": ("Qwen3 Technical Report", 2025, "https://arxiv.org/html/2505.09388v1", "fetched"),
 "llama3": ("The Llama 3 Herd of Models", 2024, "https://arxiv.org/html/2407.21783", "fetched"),
 "fantastic": ("Fantastic Pretraining Optimizers and Where to Find Them (abstract)", 2025, "https://arxiv.org/abs/2509.02046", "fetched"),
 "spectral": ("Spectral Scaling Laws of Muon (abstract)", 2026, "https://arxiv.org/abs/2606.04058", "fetched"),
 "ftgap": ("Pretraining Data Scale Reverses the Muon-AdamW Fine-Tuning Gap (abstract)", 2026, "https://arxiv.org/abs/2611.03633", "fetched"),
 "essential": ("Practical Efficiency of Muon for Pretraining (abstract)", 2025, "https://arxiv.org/abs/2505.02222", "fetched"),
 "warmup": ("Why Warmup the Learning Rate? Underlying Mechanisms and Improvements (abstract)", 2024, "https://arxiv.org/abs/2406.09405", "fetched"),
 "central": ("Understanding Optimization in Deep Learning with Central Flows (abstract)", 2024, "https://arxiv.org/abs/2410.24206", "fetched"),
 "wortsman": ("Small-scale proxies for large-scale Transformer training instabilities (abstract)", 2023, "https://arxiv.org/abs/2309.14322", "fetched"),
 "wsd": ("Understanding Warmup-Stable-Decay Learning Rates: A River Valley Loss Landscape Perspective (abstract)", 2024, "https://arxiv.org/abs/2410.05192", "fetched"),
 "cbs": ("How Does Critical Batch Size Scale in Pre-training? (abstract)", 2024, "https://arxiv.org/abs/2410.21676", "fetched"),
 "wd": ("Why Do We Need Weight Decay in Modern Deep Learning? (abstract)", 2023, "https://arxiv.org/abs/2310.04415", "fetched"),
 "kunstner": ("Heavy-Tailed Class Imbalance and Why Adam Outperforms Gradient Descent on Language Models (abstract)", 2024, "https://arxiv.org/abs/2402.19449", "fetched"),
 "oldnew": ("Old Optimizer, New Norm: An Anthology (abstract)", 2024, "https://arxiv.org/abs/2409.20325", "fetched"),
 "deriving": ("Deriving Muon (Jeremy Bernstein)", 2025, "https://jeremybernste.in/writing/deriving-muon", "fetched"),
 "molybog": ("A Theory on Adam Instability in Large-Scale Machine Learning (abstract)", 2023, "https://arxiv.org/abs/2304.09871", "fetched"),
 "everett": ("Scaling Exponents Across Parameterizations and Optimizers (abstract)", 2024, "https://arxiv.org/abs/2407.05872", "fetched"),
 "fp8back": ("To FP8 and Back Again: Quantifying Reduced Precision Effects on LLM Training Stability", 2024, "https://arxiv.org/html/2405.18710v2", "fetched"),
 "porian": ("Resolving Discrepancies in Compute-Optimal Scaling of Language Models (abstract)", 2024, "https://arxiv.org/abs/2406.19146", "fetched"),
 "cs336": ("Stanford CS336 Language Modeling from Scratch, Spring 2026 schedule", 2026, "https://cs336.stanford.edu/", "fetched"),
 "cs336a1s": ("Stanford CS336 Spring 2026, assignment 1 'Building a Transformer LM' (search result)", 2026, "https://github.com/stanford-cs336/assignment1-basics", "snippet"),
 "nsconv": ("Convergence of Muon with Newton-Schulz", 2026, "https://arxiv.org/html/2601.19156v1", "snippet"),
 "lionk": ("Muon Optimizes Under Spectral Norm Constraints", 2025, "https://arxiv.org/html/2506.15054v2", "snippet"),
 "semenov": ("Benchmarking Optimizers for Large Language Model Pretraining", 2025, "https://arxiv.org/html/2509.01440v1", "snippet"),
}

def w(key, claim):
    t, y, u, tag = SRC[key]
    return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag}

def L(title, year, url):
    return {"title": title, "year": year, "url": url}

# learning resources
R = {
 "cs336": L("Stanford CS336 Language Modeling from Scratch (Spring 2026): lecture 3 'Architectures, hyperparameters'; assignment 1 implements AdamW and the training loop", 2026, "https://cs336.stanford.edu/"),
 "cs336a1": L("CS336 assignment 1 (basics): tokenizer, transformer, loss, optimiser and training loop from scratch", 2026, "https://github.com/stanford-cs336/assignment1-basics"),
 "cs336par": L("Stanford CS336 (Spring 2026), lectures 7-8 'Parallelism' and assignment 2 (distributed training code)", 2026, "https://cs336.stanford.edu/"),
 "udl": L("Prince, Understanding Deep Learning (MIT Press), ch. 5 Loss functions, ch. 6 Fitting models, ch. 7 Gradients and initialization, ch. 11 Residual networks", 2023, "https://udlbook.github.io/udlbook/"),
 "d2lopt": L("Dive into Deep Learning, ch. 12 Optimization Algorithms (momentum, Adam, schedules)", 2023, "https://d2l.ai/chapter_optimization/"),
 "bcn": L("Bottou, Curtis, Nocedal, Optimization Methods for Large-Scale Machine Learning", 2018, "https://arxiv.org/abs/1606.04838"),
 "boyd": L("Boyd and Vandenberghe, Convex Optimization, ch. 3 and ch. 9 (free PDF)", 2004, "https://web.stanford.edu/~boyd/cvxbook/"),
 "mml": L("Deisenroth, Faisal, Ong, Mathematics for Machine Learning (free PDF), ch. 2-6", 2020, "https://mml-book.github.io/"),
 "strang18065": L("MIT 18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning (Strang): SVD and norms lectures", 2018, "https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/"),
 "strang1806": L("MIT 18.06SC Linear Algebra (Strang)", 2011, "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/"),
 "3b1bla": L("3Blue1Brown, Essence of Linear Algebra", 2016, "https://www.3blue1brown.com/topics/linear-algebra"),
 "3b1bcalc": L("3Blue1Brown, Essence of Calculus", 2017, "https://www.3blue1brown.com/topics/calculus"),
 "mit1801": L("MIT 18.01SC Single Variable Calculus", 2010, "https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/"),
 "mit1802": L("MIT 18.02SC Multivariable Calculus", 2010, "https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/"),
 "matcalc": L("MIT 18.S096 Matrix Calculus for Machine Learning and Beyond", 2023, "https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/"),
 "parrhoward": L("Parr and Howard, The Matrix Calculus You Need For Deep Learning", 2018, "https://explained.ai/matrix-calculus/"),
 "stat110": L("Blitzstein, Harvard Stat 110: Probability (book and lectures)", 2019, "https://projects.iq.harvard.edu/stat110"),
 "mit1805": L("MIT 18.05 Introduction to Probability and Statistics", 2022, "https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/"),
 "goldberg": L("Goldberg, What Every Computer Scientist Should Know About Floating-Point Arithmetic", 1991, "https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html"),
 "amp": L("PyTorch documentation: Automatic Mixed Precision (torch.amp)", 2026, "https://docs.pytorch.org/docs/stable/amp.html"),
 "pytut": L("The Python Tutorial (official)", 2026, "https://docs.python.org/3/tutorial/"),
 "zero2hero": L("Karpathy, Neural Networks: Zero to Hero (micrograd, makemore, 'Let's build GPT')", 2023, "https://karpathy.ai/zero-to-hero.html"),
 "autograd": L("PyTorch documentation: Autograd mechanics", 2026, "https://docs.pytorch.org/docs/stable/notes/autograd.html"),
 "mackay": L("MacKay, Information Theory, Inference, and Learning Algorithms, ch. 2 and 4-5 (free PDF)", 2003, "https://www.inference.org.uk/itila/book.html"),
 "islr": L("James, Witten, Hastie, Tibshirani, Taylor, An Introduction to Statistical Learning with Python, ch. 3", 2023, "https://www.statlearning.com/"),
 "misfit": L("(Mis)Fitting: A Survey of Scaling Laws", 2025, "https://arxiv.org/abs/2502.18969"),
 "higham": L("Higham, Functions of Matrices: Theory and Computation (SIAM), ch. 5 matrix sign and ch. 8 polar decomposition", 2008, "https://epubs.siam.org/doi/book/10.1137/1.9780898717778"),
 "playbook": L("Google Research, Deep Learning Tuning Playbook", 2023, "https://github.com/google-research/tuning_playbook"),
 "eos": L("Cohen et al., Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability", 2021, "https://arxiv.org/abs/2103.00065"),
 "tp5": L("Yang et al., Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer", 2022, "https://arxiv.org/abs/2203.03466"),
 "zero": L("Rajbhandari et al., ZeRO: Memory Optimizations Toward Training Trillion Parameter Models", 2020, "https://arxiv.org/abs/1910.02054"),
 "modded": L("KellerJordan/modded-nanogpt (reference Muon implementation and speedrun)", 2025, "https://github.com/KellerJordan/modded-nanogpt"),
 "adamw": L("Loshchilov and Hutter, Decoupled Weight Decay Regularization", 2019, "https://arxiv.org/abs/1711.05101"),
 "adam": L("Kingma and Ba, Adam: A Method for Stochastic Optimization", 2015, "https://arxiv.org/abs/1412.6980"),
 "pascanu": L("Pascanu, Mikolov, Bengio, On the difficulty of training recurrent neural networks (gradient-norm clipping)", 2013, "https://arxiv.org/abs/1211.5063"),
}
def src_as_learn(key):
    t, y, u, _ = SRC[key]
    return L(t.replace(" (abstract)", ""), y, u)

nodes = []
edges = []

def node(id, name, kind, definition, why, status, status_note, world, check, learn, prereqs):
    nodes.append({"id": id, "name": name, "kind": kind, "depth": None, "definition": definition,
                  "why_needed": why, "status": status, "status_note": status_note,
                  "in_the_world": world, "competence_check": check, "learn_from": learn})
    for p, reason in prereqs:
        edges.append([p, id, reason])

# ======================= depth 1 =======================
node("B3", "Optimisation and training dynamics", "topic",
 "How the parameters of a frontier LLM are fitted: the update rule (AdamW, Muon), the learning-rate and batch-size schedule, the numerical format, and the mechanisms that keep a trillion-parameter run from diverging.",
 "Level-1 branch of ROOT. B5 (scaling) and B6 (post-training) depend on it: scaling-law constants move with warmup and optimiser tuning, and RL post-training reuses the same optimiser family.",
 "current",
 "Between 2025 and 2026 the disclosed default for open frontier models moved from AdamW (DeepSeek-V3, Llama 3) to Muon for hidden matrices with AdamW kept for embeddings, head and norm gains (Kimi K2, GLM-5, Trinity Large, DeepSeek-V4). Closed labs disclose nothing.",
 [w("dsv4", "DeepSeek-V4-Pro (1.6T parameters, 49B active, 33T tokens) trains most modules with Muon, keeps AdamW for embeddings, head and RMSNorm weights, and reports loss spikes tied to MoE outliers that rollbacks alone did not cure."),
  w("k2", "Kimi K2 (1.04T parameters, 15.5T tokens) trained with MuonClip and reports zero loss spikes after capping attention logits at tau = 100."),
  w("fantastic", "Against a well-tuned AdamW baseline the speedup of matrix-based optimisers falls from about 1.4x at 0.1B parameters to about 1.1x at 1.2B.")],
 "You can read the optimisation section of a 2026 technical report (for example DeepSeek-V4 section 2.4 and 4.2) and explain what each hyper-parameter does, what failure each stability mechanism prevents, and which claims are single-lab results.",
 [R["cs336"], src_as_learn("dsv4")],
 [("opt.adaptive-methods-adamw", "AdamW is still the update rule for embeddings, output head and norm gains in every 2026 report read, and the baseline all alternatives are measured against."),
  ("opt.muon-orthogonalised-updates", "Muon updates the hidden weight matrices of Kimi K2, GLM-5, Trinity Large and DeepSeek-V4."),
  ("opt.lr-schedules-warmup", "Every report specifies warmup, a long constant phase and a decay; the schedule decides when the loss actually drops."),
  ("opt.training-stability", "Whether the run converges at all: loss spikes, logit explosion and MoE outliers are the failure modes the reports spend most text on."),
  ("opt.hyperparameter-scaling-transfer", "Nobody can sweep hyper-parameters at 1T parameters; values are extrapolated from small runs."),
  ("opt.low-precision-training", "The update is computed in BF16/FP8 with FP32 kept only where accumulation errors would break convergence.")])

# ======================= depth 2 =======================
node("opt.adaptive-methods-adamw", "Adam and AdamW", "topic",
 "Per-coordinate adaptive optimiser: exponential moving averages of the gradient and its square, update m/(sqrt(v)+eps), with weight decay applied to the weights directly (decoupled).",
 "B3 needs it as the baseline optimiser and as the live optimiser for non-matrix parameters. opt.muon-orthogonalised-updates needs it because Muon's update RMS is rescaled to reuse AdamW learning rates. opt.training-stability needs it because one theory of loss spikes is specific to Adam's state.",
 "current",
 "Stable as an algorithm (2014/2017). What is disputed is why it beats SGD on language (heavy-tailed token frequencies vs curvature arguments) and whether Muon really beats it once AdamW is tuned.",
 [w("dsv4", "DeepSeek-V4 uses AdamW with beta1 = 0.9, beta2 = 0.95, eps = 1e-20, weight decay 0.1 for the embedding, the prediction head and all RMSNorm weights."),
  w("dsv3", "DeepSeek-V3 trained all parameters with AdamW (beta1 0.9, beta2 0.95, weight decay 0.1) and kept the two moment buffers in BF16 instead of FP32."),
  w("kunstner", "Adam's advantage over gradient descent on language models is attributed to heavy-tailed class imbalance: with GD the loss on rare tokens falls slowly, sign-like methods are less affected.")],
 "You can implement AdamW as a torch.optim.Optimizer subclass with bias correction and decoupled decay, match torch.optim.AdamW to 1e-6 on a toy model, and explain what happens to the update size when eps is larger than sqrt(v).",
 [R["cs336a1"], R["adamw"]],
 [("opt.momentum-ema", "Adam's m and v are exponential moving averages; beta1 and beta2 are their decay rates."),
  ("opt.weight-decay-decoupled", "The W in AdamW: decay is applied outside the adaptive rescaling."),
  ("opt.steepest-descent-norms", "With the averages switched off Adam is sign descent, i.e. steepest descent under the max norm; this is the lens that connects it to Muon."),
  ("ml.neural-nets-backprop", "The gradient that Adam consumes is produced by backpropagation."),
  ("cs.programming.pytorch-autodiff", "Implementing and inspecting optimiser state needs the parameter/grad/state-dict model of PyTorch.")])

node("opt.muon-orthogonalised-updates", "Muon and orthogonalised updates (MuonClip, Muon Split)", "topic",
 "Optimiser for 2-D hidden weights: take the momentum of the gradient, replace it by its nearest semi-orthogonal matrix UV^T (computed approximately by Newton-Schulz), rescale, apply with weight decay. Variants: MuonClip (adds QK-Clip), Muon Split (orthogonalise per attention head), hybrid Newton-Schulz.",
 "B3 needs it because it is the optimiser of the hidden layers of the 2026 open frontier models; reading their reports is impossible without it.",
 "contested",
 "Adoption is not disputed (K2, GLM-5, Trinity, DeepSeek-V4). The size of the gain is: Moonshot claims about 2x compute efficiency, Wen et al. measure 1.1x at 1.2B against tuned AdamW and shrinking with scale, and a Nov 2026 paper finds AdamW ahead after fine-tuning once the pretraining token budget is large. No frontier-scale head-to-head is public.",
 [w("dsv4", "DeepSeek-V4 Algorithm 1: momentum 0.95 with the Nesterov trick, hybrid Newton-Schulz (10 iterations), update RMS rescaled to 0.18 so the AdamW learning rate can be reused, weight decay 0.1."),
  w("k2", "Kimi K2's MuonClip: O = NewtonSchulz(M) * sqrt(max(n,m)) * 0.2 ('match Adam RMS'), W <- W - eta (O + lambda W), then QK-Clip on every attention head."),
  w("glm5", "GLM-5 (744B parameters, 28.5T tokens) uses 'Muon Split': MLA up-projection matrices are orthogonalised per attention head, which brings MLA up to GQA-8 quality and keeps attention logits stable 'without any clipping strategy'."),
  w("ftgap", "Beyond a sufficiently large pretraining data budget AdamW outperforms Muon after fine-tuning, and the crossover comes earlier for larger models.")],
 "You can implement Muon for the hidden matrices of a small GPT with AdamW on embeddings and head, reproduce a speedup over tuned AdamW on a fixed token budget, and state which parameters must not be orthogonalised and why the update is rescaled by sqrt(max(n,m)) or to a target RMS.",
 [src_as_learn("muonblog"), R["modded"]],
 [("opt.momentum-ema", "The matrix that gets orthogonalised is the momentum buffer, not the raw gradient."),
  ("opt.steepest-descent-norms", "UV^T is the steepest-descent direction under the spectral norm; this is the derivation of Muon."),
  ("opt.newton-schulz-polar", "UV^T is computed by a polynomial iteration, not by an SVD; its accuracy is a tunable part of the optimiser."),
  ("opt.weight-decay-decoupled", "Moonshot identifies weight decay as one of the two changes needed to scale Muon."),
  ("opt.adaptive-methods-adamw", "Every deployment is a hybrid; Muon's update scale is matched to Adam's RMS so one learning rate serves both."),
  ("sys.data-parallel-optimizer-state", "Muon needs the whole gradient matrix on one rank, which conflicts with ZeRO-style sharding of optimiser state.")])

node("opt.lr-schedules-warmup", "Learning-rate schedules: warmup, stable phase, decay", "topic",
 "The learning rate as a function of training progress: linear warmup from zero, a long constant phase, cosine decay to about one tenth of peak, often with batch size and sequence length ramped alongside.",
 "B3 needs it because the schedule is part of every recipe and because the loss stays high during the constant phase and drops in the decay phase, which changes how checkpoints and optimisers may be compared.",
 "current",
 "Practice has converged on warmup-stable-decay. The explanations are recent and partly conjecture (river-valley landscape; warmup as sharpness reduction). Porian et al. find careful decay is not essential for compute-optimal scaling.",
 [w("dsv4", "DeepSeek-V4-Flash: linear warmup over 2,000 steps, 2.7e-4 held for most of training, cosine decay to 2.7e-5 near the end; batch size ramped up to 75.5M tokens; sequence length 4K -> 16K -> 64K -> 1M."),
  w("k2", "Kimi K2: 500-step warmup, constant 2e-4 for 10T tokens, cosine decay to 2e-5 over 5.5T tokens, global batch 67M tokens."),
  w("wsd", "WSD lets a run continue without a fixed budget and branch off a fast decay at any time; the stable phase moves along the 'river', the decay phase removes oscillation across the 'valley'."),
  w("warmup", "Warmup's main benefit is letting the network tolerate a larger target learning rate by moving it to better-conditioned regions of the loss landscape.")],
 "You can implement warmup-stable-decay and cosine schedules, show on a small LM that removing warmup forces a lower peak learning rate, and explain why two optimisers compared at an intermediate checkpoint can swap rank after decay.",
 [src_as_learn("wsd"), src_as_learn("warmup")],
 [("opt.loss-landscape-sharpness", "Warmup is explained through sharpness: early training cannot tolerate steps larger than about 2/lambda_max."),
  ("opt.gradient-noise-batch-size", "Decay works by shrinking noise-driven oscillation; batch-size ramps do the same job from the other side."),
  ("opt.adaptive-methods-adamw", "Adam's second-moment estimate is unreliable in the first steps, one reason adaptive methods need warmup.")])

node("opt.training-stability", "Training stability: loss spikes, logit explosion, divergence", "topic",
 "Diagnosing and preventing divergence in long runs: recognising a loss spike, tracing it to a numerical cause (attention or output logits, activation outliers, MoE routing, optimiser state, precision) and choosing whether to fix it in the architecture, the optimiser or the run procedure.",
 "B3 needs it because 'whether a trillion-parameter run converges' is half of the branch's definition, and because the same problem is solved in different places by different labs.",
 "current",
 "Largely empirical. DeepSeek-V4 states that a theoretical understanding of its two fixes 'remains an open question'. Trinity Large applied six changes at once and cannot attribute stability to any one.",
 [w("dsv4", "DeepSeek-V4: loss spikes were consistently tied to outliers in MoE layers; fixes were Anticipatory Routing (routing indices computed with parameters from step t - dt, switched on automatically after a short rollback) and SwiGLU clamping to [-10, 10]."),
  w("trinity", "Trinity Large early runs showed router drift, expert collapse and a loss plateau; lowering the learning rate helped only briefly; six changes (SMEBU balancing, BF16 fallback from MXFP8, z-loss, auxiliary loss, more dense layers, intra-document masking) were applied together without ablation."),
  w("wortsman", "Attention-logit growth and output-logit divergence can be reproduced in small models at high learning rates, and predicted from how activation and gradient norms scale.")],
 "You can take a small transformer that diverges at a high learning rate, log per-layer max attention logits, activation RMS and update norms, identify which quantity grows first, and remove the divergence with one targeted change.",
 [src_as_learn("wortsman"), src_as_learn("dsv4")],
 [("opt.logit-growth-control", "Unbounded attention or output logits are the best-documented direct cause of divergence."),
  ("arch.mixture-of-experts-routing", "In 2026 reports the spikes originate in MoE layers and router/backbone co-adaptation."),
  ("opt.signal-propagation-init", "Activation and gradient scales across depth are set by initialisation, normalisation and the residual path."),
  ("opt.loss-landscape-sharpness", "Divergence is a step too large for the local curvature; sharpness is the quantity that says how large is too large."),
  ("opt.gradient-clipping", "Clipping is the standard guard against a single bad batch."),
  ("opt.adaptive-methods-adamw", "Molybog et al. attribute large-batch loss spikes to Adam's update becoming large and uncorrelated with the descent direction.")])

node("opt.hyperparameter-scaling-transfer", "Hyper-parameter scaling and transfer across model size", "topic",
 "Rules for how learning rate, batch size, initialisation scale and epsilon should change as width, depth, data and batch grow, so values tuned on small models can be extrapolated: parameterisations (standard, muP), fitted power laws for learning rate and batch size, critical batch size.",
 "B3 needs it because frontier hyper-parameters are predicted, not swept. B5 needs it because scaling-law conclusions change with warmup length and optimiser tuning.",
 "contested",
 "muP's claim to be the only parameterisation with transfer is disputed by Everett et al. (all parameterisations can transfer; a per-layer rule for the standard one beat muP). Whether optimiser comparisons at 0.1-1B parameters predict frontier scale is open.",
 [w("qwen3", "Qwen3 develops 'scaling laws for optimal hyper-parameters (e.g., learning rate scheduler, and batch size)' per pretraining stage and sets the predicted values for each dense or MoE model."),
  w("porian", "The Kaplan-Chinchilla disagreement is explained by last-layer compute, warmup duration and scale-dependent optimiser tuning; tuning AdamW beta2 is essential at small batch sizes."),
  w("cbs", "Critical batch size scales mainly with data size, not model size (85M-1.2B parameter models on C4)."),
  w("essential", "Muon combined with muP and a 'telescoping' procedure gives hyper-parameter transfer for models up to 4B parameters and stays data-efficient far past AdamW's critical batch size.")],
 "You can sweep learning rate at three widths of a small transformer under standard and muP-style parameterisation, fit the optimal learning rate as a power law of width, and predict within a factor of 2 the optimum at a fourth, larger width.",
 [src_as_learn("everett"), R["tp5"]],
 [("opt.signal-propagation-init", "A parameterisation is a rule for initialisation scale and per-layer learning rate as a function of width."),
  ("opt.gradient-noise-batch-size", "Critical batch size and learning-rate/batch-size coupling come from gradient-noise arguments."),
  ("opt.adaptive-methods-adamw", "The quantities being scaled are Adam's (learning rate, beta2, eps); eps must scale correctly or gradients underflow."),
  ("math.stats.regression", "The transfer rule is a power law fitted by regression in log space to small-run sweeps.")])

node("opt.low-precision-training", "Low-precision training numerics (BF16, FP8, FP32 accumulation)", "topic",
 "Which tensors of the training step can be held in 16- or 8-bit floats (matrix-multiply inputs, activations, moment buffers, communicated gradients) and which must stay in FP32 (master weights, gradient accumulation), with per-tile or per-block scaling to fit the dynamic range.",
 "B3 needs it because precision changes whether the same optimiser recipe converges. It is the B7 -> B3 edge of the level-1 graph ('precision choices are stability choices').",
 "current",
 "BF16 is the settled default. FP8 is used at the frontier by DeepSeek but an independent study finds current FP8 methods not robust enough to replace BF16, and Trinity Large fell back from MXFP8 to BF16 while stabilising.",
 [w("dsv3", "DeepSeek-V3 runs the three GEMMs of every Linear (Fprop, Dgrad, Wgrad) in FP8 with 1x128 tile scaling for activations and 128x128 block scaling for weights, relative loss error below 0.25% vs BF16; master weights and gradients stay FP32."),
  w("dsv4", "DeepSeek-V4 runs Muon's Newton-Schulz in BF16, quantises synchronised MoE gradients to BF16 with stochastic rounding, and replaces tree/ring reduce-scatter with an all-to-all exchange plus a local FP32 sum to avoid low-precision accumulation error."),
  w("llama3", "Llama 3 uses FP32 gradient accumulation over micro-batches and FP32 reduce-scatter across data-parallel workers 'to ensure training convergence'."),
  w("fp8back", "In nanoGPT, BF16 runs diverged in 18 of 188 cases (about 10%) against 0 of 70 for TF32.")],
 "You can train a small LM under torch.autocast in BF16 and in FP32, show where they differ (accumulations, eps, softmax), and explain why summing 1,000 BF16 gradients loses information that summing them in FP32 keeps.",
 [src_as_learn("fp8back"), R["amp"]],
 [("math.numerics.floating-point", "Everything here is mantissa bits, dynamic range, rounding and absorption in sums."),
  ("cs.programming.pytorch-autodiff", "Mixed precision is applied through autocast around the forward and backward pass."),
  ("opt.loss-landscape-sharpness", "Rounding noise diverges runs in sharp regions; Lee et al. use a sharpness metric to predict it."),
  ("opt.adaptive-methods-adamw", "Adam's eps and second-moment buffer are where underflow bites first.")])

# ======================= depth 3+ : optimisation topics =======================
node("opt.momentum-ema", "Momentum and exponential moving averages", "topic",
 "Replacing the gradient by a running average m_t = mu m_{t-1} + g_t (heavy-ball, Nesterov look-ahead), and the same averaging applied to squared gradients; bias correction for the first steps.",
 "opt.adaptive-methods-adamw needs it (m and v are EMAs with rates beta1, beta2). opt.muon-orthogonalised-updates needs it (the orthogonalised matrix is the Nesterov momentum).",
 "stable-foundation",
 "Polyak 1964, Nesterov 1983; unchanged in use.",
 [w("dsv4", "DeepSeek-V4 Muon orthogonalises mu*M_t + G_t (the 'Nesterov trick') with momentum 0.95; its AdamW uses beta1 = 0.9, beta2 = 0.95."),
  w("porian", "Tuning AdamW's beta2 (the averaging horizon of squared gradients) is essential at smaller batch sizes.")],
 "You can derive the effective averaging window 1/(1-beta) of an EMA, explain Adam's bias correction, and show on an ill-conditioned quadratic that momentum speeds convergence along the flat direction.",
 [R["d2lopt"], L("Goh, Why Momentum Really Works (Distill)", 2017, "https://distill.pub/2017/momentum/")],
 [("math.opt.gradient-descent-sgd", "Momentum is a modification of the SGD step."),
  ("math.prob.random-variables-expectation", "An EMA is an estimator of a mean; bias correction and noise averaging are statements about expectations.")])

node("opt.weight-decay-decoupled", "Decoupled weight decay", "topic",
 "Shrinking weights by a factor (1 - eta*lambda) each step, applied outside the gradient-based update. In single-pass LLM training its role is to control the weight norm and the effective learning rate, not to regularise against overfitting.",
 "opt.adaptive-methods-adamw and opt.muon-orthogonalised-updates both include it (0.1 in every report read). Moonshot names it as one of two changes that make Muon scale.",
 "current",
 "The mechanism is debated: bias-variance trade-off of the stochastic optimiser (D'Angelo et al.) versus an implicit constraint on singular values under Muon (Lion-K analysis).",
 [w("dsv4", "DeepSeek-V4 applies W_t = W_{t-1}(1 - eta*lambda) - eta*O_t with lambda = 0.1 to Muon parameters and weight decay 0.1 to AdamW parameters."),
  w("moonlight", "Adding weight decay and adjusting the per-parameter update scale are the two techniques identified as crucial for scaling Muon."),
  w("wd", "For LLMs trained in nearly one epoch, weight decay 'balances the bias-variance tradeoff in stochastic optimization', lowering training loss and improving stability; it changes dynamics instead of acting as a regulariser.")],
 "You can show numerically that L2 regularisation and decoupled decay give different updates under Adam, and compute the equilibrium weight norm that decay and a fixed-RMS update settle into.",
 [R["adamw"], src_as_learn("wd")],
 [("math.opt.gradient-descent-sgd", "Decay is an extra term in the update step."),
  ("math.linalg.norms-projections", "Its effect is stated in terms of the weight norm and the ratio of update norm to weight norm.")])

node("opt.steepest-descent-norms", "Steepest descent under a norm and preconditioning", "topic",
 "Choosing the update that most decreases the linearised loss for a given step size measured in a chosen norm: Euclidean norm gives gradient descent, max norm gives sign descent (Adam without averaging), spectral norm gives UV^T (Muon, and Shampoo without accumulation). Includes Kronecker-factored preconditioners (Shampoo, SOAP).",
 "opt.muon-orthogonalised-updates needs it as its derivation. opt.adaptive-methods-adamw needs it to see Adam and Muon as members of one family, which is how 2025-2026 papers compare them.",
 "current",
 "Active theory: convergence of Muon is proved in nuclear-norm terms and only recently with inexact Newton-Schulz; whether the norm view or the second-order view explains the speedup is open.",
 [w("oldnew", "With exponential moving averages switched off, Adam, Shampoo and Prodigy are each equivalent to steepest descent under a particular norm."),
  w("deriving", "Muon's update W <- W - eta*sqrt(fan_out/fan_in)*NewtonSchulz(grad) is derived as steepest descent under the RMS-to-RMS operator norm (a rescaled spectral norm), which also gives learning-rate transfer across width."),
  w("fantastic", "The fastest pretraining optimisers (Muon, SOAP) use matrix preconditioners instead of entry-wise scalars."),
  w("nsconv", "First non-convex convergence guarantees for Muon with a finite number of Newton-Schulz steps, stated in the nuclear norm of the gradient.")],
 "You can solve argmin <G, dW> subject to ||dW|| <= 1 for the Frobenius, max-entry and spectral norms and show the answers are G/||G||, sign(G) and UV^T.",
 [src_as_learn("deriving"), src_as_learn("oldnew")],
 [("math.linalg.matrix-norms-duality", "The steepest-descent direction is the dual of the gradient under the chosen norm."),
  ("math.opt.gradient-descent-sgd", "It generalises the gradient step."),
  ("math.opt.convex-basics", "Preconditioning is motivated by the condition number of a quadratic model.")])

node("opt.newton-schulz-polar", "Newton-Schulz iteration for the polar factor", "topic",
 "Approximating UV^T from M = U S V^T without an SVD: normalise M by its Frobenius norm, then repeat M <- aM + b(MM^T)M + c(MM^T)^2 M, an odd polynomial that pushes every singular value toward 1. Coefficients trade speed for accuracy.",
 "opt.muon-orthogonalised-updates needs it: it is the only expensive step of Muon, runs in BF16 on GPU, and its accuracy at scale is a 2026 research question.",
 "current",
 "The iteration is classical numerical linear algebra (Higham); the tuned coefficients and how many steps frontier-scale layers need are new and unsettled.",
 [w("dsv4", "DeepSeek-V4 uses 10 iterations in two stages: 8 with (a,b,c) = (3.4445, -4.7750, 2.0315) for fast convergence, then 2 with (2, -1.5, 0.5) to settle singular values at 1."),
  w("muonblog", "The original Muon runs 5 steps in bfloat16 with (3.4445, -4.7750, 2.0315); overhead is at most T*m/B, under 1% for typical LM training."),
  w("spectral", "Singular-value quantiles of Muon's momentum follow power laws in model size; some late layers scale as steeply as M^-0.96 and may enter the Newton-Schulz failure regime at frontier scale unless more iterations or better coefficients are used.")],
 "You can implement the quintic iteration, plot the singular values of the result after 1 to 10 steps for both coefficient sets, and say for which input singular values 5 steps are not enough.",
 [src_as_learn("muonblog"), R["higham"]],
 [("math.linalg.eigen-svd", "The iteration is defined by what it does to singular values while leaving U and V fixed."),
  ("math.linalg.matrix-multiplication", "Each step is three matrix products; cost and batching follow from that."),
  ("math.numerics.floating-point", "It is run in BF16; normalisation by the Frobenius norm keeps the iteration inside its convergence region.")])

node("sys.data-parallel-optimizer-state", "Data-parallel training and sharded optimiser state (ZeRO)", "topic",
 "Splitting a global batch across workers, combining their gradients with reduce-scatter/all-reduce, and sharding parameters, gradients and optimiser state across ranks so no worker holds all of them.",
 "opt.muon-orthogonalised-updates needs it: Muon must see a whole gradient matrix on one rank, so ZeRO sharding designed for element-wise AdamW has to be redesigned. Shared with B7.",
 "current",
 "Standard practice; the Muon-specific layouts are 2025-2026 engineering.",
 [w("dsv4", "DeepSeek-V4 assigns whole parameter matrices to ZeRO ranks with a knapsack algorithm (under 10% padding overhead), merges same-shape matrices to batch Newton-Schulz, and optimises each MoE expert independently."),
  w("moonlight", "Moonshot open-sourced a memory-efficient, communication-efficient distributed Muon implementation with Moonlight.")],
 "You can write a two-process data-parallel training loop that all-reduces gradients, then explain why an element-wise optimiser can update a shard of a matrix and Muon cannot.",
 [R["zero"], R["cs336par"]],
 [("cs.systems.parallel-computing", "It is message passing and collective operations across workers."),
  ("cs.programming.pytorch-autodiff", "Gradients and optimiser state are PyTorch tensors that have to be partitioned and synchronised.")])

node("opt.gradient-noise-batch-size", "Minibatch gradient noise, batch size and critical batch size", "topic",
 "The minibatch gradient is an unbiased, noisy estimate of the full gradient with variance falling as 1/B. Larger batches allow fewer, more parallel steps until the critical batch size, past which extra data per step buys little.",
 "opt.lr-schedules-warmup needs it (decay and batch ramps both act on noise). opt.hyperparameter-scaling-transfer needs it (critical batch size, learning-rate/batch coupling).",
 "current",
 "The 1/B statistics are settled; how critical batch size scales, and whether Muon's is larger than AdamW's, are 2024-2026 results from sub-5B models.",
 [w("dsv4", "DeepSeek-V4 ramps batch size from small to 75.5M tokens (Flash) and 94.4M tokens (Pro) and holds it for most of training."),
  w("trinity", "Trinity chose Muon because it 'enables a larger critical batch size and has higher sample efficiency'; its Random Sequential Document Buffer cut step-to-step variance by 2.4x."),
  w("cbs", "Critical batch size is the point where more data parallelism gives diminishing returns, and it grows mainly with data size.")],
 "You can measure the variance of the minibatch gradient at batch sizes 8 to 512 on a small LM, confirm the 1/B law, and find the batch size beyond which steps-to-target-loss stops halving.",
 [src_as_learn("cbs"), R["bcn"]],
 [("math.opt.gradient-descent-sgd", "It is the analysis of the stochastic term of SGD."),
  ("math.prob.random-variables-expectation", "Unbiasedness and the 1/B variance of a sample mean.")])

node("opt.loss-landscape-sharpness", "Curvature, sharpness and the edge of stability", "topic",
 "Sharpness is the largest Hessian eigenvalue of the loss. Gradient descent on a quadratic is stable only if the step is below 2/sharpness; real networks drift until sharpness sits near that threshold and then oscillate (edge of stability). Adaptive optimisers have a preconditioned version.",
 "opt.lr-schedules-warmup needs it (why warmup, what decay does). opt.training-stability needs it (when a step is too large). opt.low-precision-training needs it (rounding noise diverges runs in sharp regions).",
 "current",
 "Shown at small and medium scale in full-batch or controlled settings; how much of it carries to stochastic, trillion-parameter training is not established.",
 [w("central", "Optimisers in deep learning run in an oscillatory edge-of-stability regime; a 'central flow' differential equation predicts the time-averaged trajectory, and adaptive optimisers implicitly steer toward regions where they can take larger steps."),
  w("warmup", "Warmup behaves differently depending on whether training starts in a progressive-sharpening or sharpness-reduction phase, which depends on initialisation and parameterisation."),
  w("fp8back", "Lee et al. propose a loss-landscape sharpness metric for autoregressive models (largest loss increase under bounded logit perturbation) to predict divergence under reduced precision.")],
 "You can estimate the top Hessian eigenvalue of a small network by power iteration on Hessian-vector products, track it during training, and show the loss becomes non-monotone once it reaches 2/eta.",
 [R["eos"], src_as_learn("central")],
 [("math.opt.convex-basics", "The 2/lambda_max threshold is the stability condition of gradient descent on a quadratic."),
  ("math.linalg.eigen-svd", "Sharpness is an eigenvalue of the Hessian."),
  ("math.opt.gradient-descent-sgd", "It describes the trajectory of the gradient step.")])

node("opt.signal-propagation-init", "Initialisation and signal propagation", "topic",
 "Choosing initial weight scales, normalisation placement and residual-branch gains so activation and gradient magnitudes stay of order one through depth at step zero and after the first updates.",
 "opt.training-stability needs it (forward and backward scales are the first thing to check in a diverging run). opt.hyperparameter-scaling-transfer needs it (a parameterisation is an init rule plus a learning-rate rule).",
 "current",
 "Variance-preserving init is textbook (Glorot 2010, He 2015). Depth-scaled gains and constrained residual maps for 60-80 layer MoE stacks are current design work with little ablation published.",
 [w("trinity", "Trinity Large initialises weights from a truncated normal with sigma = 0.5/sqrt(d), scales embeddings by sqrt(d), and sets the gain of the second RMSNorm of each sublayer to 1/sqrt(L) (depth-scaled sandwich norm)."),
  w("dsv4", "DeepSeek-V4's mHC constrains the residual mixing matrix to be doubly stochastic so its spectral norm is at most 1, making the residual map non-expansive in forward and backward passes."),
  w("dsv3", "DeepSeek-V3 initialises all learnable parameters with standard deviation 0.006.")],
 "You can compute the activation variance after one linear layer as a function of the init std, pick the std that preserves it, and verify with forward hooks that per-layer activation RMS stays within a factor of 2 through a 24-layer pre-norm transformer.",
 [R["udl"], R["tp5"]],
 [("ml.neural-nets-backprop", "Signal propagation is about the forward activations and backward gradients of a deep network."),
  ("math.calculus.jacobians", "Gradient scale through depth is a product of layer Jacobians."),
  ("math.prob.distributions", "Initial weights are draws from a (truncated) normal; scales are variances of sums."),
  ("arch.transformer-block", "The object being initialised: residual stream, normalisation and sublayers.")])

node("opt.logit-growth-control", "Logit growth control (QK-Norm, QK-Clip, z-loss, clamping)", "topic",
 "Keeping the inputs of softmax and gating functions bounded: normalise queries and keys before the dot product (QK-Norm), rescale query/key weights after the update when the max logit exceeds a threshold (QK-Clip), penalise the output log-partition (z-loss), or clamp activations.",
 "opt.training-stability needs it: attention-logit explosion is the failure Kimi K2 hit when scaling Muon, and where the fix lives (architecture or optimiser) depends on the attention variant.",
 "current",
 "Four 2025-2026 reports solve the same problem four ways (QK-Norm in Qwen3, QK-Clip in K2, per-head Muon Split in GLM-5, RMSNorm on queries and KV entries in DeepSeek-V4); no comparison between them is published.",
 [w("k2", "With vanilla Muon in a 9B-active/53B MoE run, max attention logits 'quickly exceed 1000'; QK-Clip rescales query/key weights by gamma_h = min(1, tau/S_max^h) per head with tau = 100."),
  w("qwen3", "Qwen3 adds QK-Norm to attention 'to ensure stable training'."),
  w("dsv4", "DeepSeek-V4 applies RMSNorm to attention queries and KV entries, 'which effectively prevents attention logits from exploding', and therefore does not use QK-Clip."),
  w("trinity", "Trinity Large added z-loss mid-run at weight 1e-6 because larger values destabilised training.")],
 "You can add max-logit logging to an attention layer, show softmax becomes one-hot and its gradient vanishes as logits grow, and implement both QK-Norm and QK-Clip and compare their effect on the logit histogram.",
 [src_as_learn("k2"), src_as_learn("wortsman")],
 [("arch.transformer-block", "The logits in question are the query-key products and the output-head scores of the block."),
  ("ml.softmax-classification", "The harm comes from softmax saturation: one-hot outputs and vanishing gradients."),
  ("math.linalg.matrix-norms-duality", "Logit size is bounded by the norms of the query and key projections; QK-Clip rescales exactly those.")])

node("opt.gradient-clipping", "Gradient-norm clipping", "topic",
 "If the global gradient norm exceeds a threshold c, scale the whole gradient by c/norm before the optimiser step.",
 "opt.training-stability needs it as the standard guard against a single outlier batch producing a destructive step.",
 "stable-foundation",
 "Pascanu et al. 2013; still in AdamW recipes. Muon's update has a fixed norm by construction, so its role there is smaller; the Muon reports read do not mention it.",
 [w("dsv3", "DeepSeek-V3: 'The gradient clipping norm is set to 1.0.'"),
  w("moonlight", "Contrast: Muon's two scaling fixes are weight decay and update-scale adjustment, not clipping; the update norm is fixed by orthogonalisation.")],
 "You can implement global-norm clipping without torch.nn.utils, log the fraction of steps where it triggers, and explain why clipping per parameter instead of globally changes the update direction.",
 [R["cs336a1"], R["pascanu"]],
 [("math.linalg.norms-projections", "The clip is a rescaling to a ball of radius c in the Euclidean norm."),
  ("math.opt.gradient-descent-sgd", "It modifies the gradient before the step.")])

# ---------------- architecture nodes shared with B2 ----------------
node("arch.transformer-block", "Transformer block: attention, MLP, residual stream, normalisation", "topic",
 "One layer of a decoder-only LM: pre-norm RMSNorm, attention whose weights are softmax(q.k/sqrt(d)), a SwiGLU feed-forward (or MoE) sublayer, each added back to the residual stream.",
 "opt.logit-growth-control needs the definition of attention logits; opt.signal-propagation-init needs the residual and norm layout; arch.mixture-of-experts-routing extends its feed-forward sublayer. Owned by B2; kept here only at the depth B3 uses.",
 "current",
 "Core design settled since about 2020; the residual connection itself is being modified in 2026 (mHC in DeepSeek-V4).",
 [w("qwen3", "Qwen3 dense models use pre-normalisation RMSNorm, GQA, SwiGLU, RoPE, and remove the QKV bias."),
  w("dsv4", "DeepSeek-V4 replaces the plain residual connection by Manifold-Constrained Hyper-Connections with an expansion factor of 4.")],
 "You can write a pre-norm transformer block in PyTorch from memory and say, for each tensor, its shape and which sublayer writes to the residual stream.",
 [R["cs336"], R["zero2hero"]],
 [("ml.neural-nets-backprop", "It is a differentiable layer trained by backpropagation."),
  ("ml.softmax-classification", "Attention weights and next-token probabilities are both softmax outputs."),
  ("math.linalg.vectors-dot-product", "An attention logit is a scaled dot product of a query and a key."),
  ("math.linalg.norms-projections", "RMSNorm divides each vector by its root-mean-square norm.")])

node("arch.mixture-of-experts-routing", "Mixture-of-experts routing and load balancing", "topic",
 "Replacing the feed-forward sublayer by many experts of which a router picks a few per token (top-k of sigmoid or softmax scores), with a loss or bias term that keeps expert usage balanced.",
 "opt.training-stability needs it: in the 2026 reports the loss spikes and plateaus start in the MoE layers and the router, and the fixes act on routing. Owned by B2.",
 "current",
 "Balancing method differs per lab (bias update, global-batch loss, SMEBU) with no agreed best; DeepSeek-V4 says the routing mechanism 'appears to exacerbate' outliers and offers no theory.",
 [w("dsv4", "DeepSeek-V4-Pro: 1 shared and 384 routed experts per MoE layer, 6 active per token; auxiliary-loss-free balancing with bias update speed 0.001 plus a balance loss of weight 0.0001."),
  w("trinity", "Trinity Large replaces the sign-based bias update by SMEBU (tanh soft-clamp plus momentum, lambda = 5e-4, beta = 0.5, kappa = 2) after router drift and expert collapse."),
  w("qwen3", "Qwen3 MoE uses a global-batch load-balancing loss to encourage expert specialisation.")],
 "You can implement top-k routing over 16 experts with a balancing term, plot per-expert load during training, and provoke and then fix expert collapse.",
 [src_as_learn("dsv3"), L("Stanford CS336 (Spring 2026), lecture 4 'Attention alternatives and mixture of experts'", 2026, "https://cs336.stanford.edu/")],
 [("arch.transformer-block", "MoE replaces the block's feed-forward sublayer."),
  ("ml.softmax-classification", "The router is a small classifier over experts; gating scores are sigmoid/softmax outputs.")])

# ---------------- classical ML / programming layer ----------------
node("ml.neural-nets-backprop", "Neural networks and backpropagation", "topic",
 "A network as a composition of differentiable layers; reverse-mode differentiation computes the gradient of a scalar loss with respect to every parameter in one backward pass.",
 "opt.adaptive-methods-adamw needs the gradient it produces; opt.signal-propagation-init studies its forward and backward scales; arch.transformer-block is trained with it. The level-2 candidate 'Backprop (shared with B2)'.",
 "stable-foundation",
 "Rumelhart, Hinton, Williams 1986; the only training algorithm in use at the frontier.",
 [w("llama3", "Llama 3 accumulates backward gradients over micro-batches in FP32 and reduce-scatters them in FP32 across data-parallel workers."),
  w("dsv3", "DeepSeek-V3 names the three matrix products of a Linear layer's training step as Fprop, Dgrad and Wgrad, i.e. forward, gradient w.r.t. input and gradient w.r.t. weights.")],
 "You can derive by hand the gradients of a two-layer MLP with softmax cross-entropy and implement the backward pass in NumPy so it matches autograd to 1e-6.",
 [R["zero2hero"], R["udl"]],
 [("math.calculus.chain-rule", "Backprop is the chain rule applied from the loss backwards."),
  ("math.calculus.jacobians", "Each layer's backward step is a vector-Jacobian product."),
  ("math.linalg.matrix-multiplication", "Forward and backward passes of linear layers are matrix products.")])

node("ml.softmax-classification", "Softmax and cross-entropy classification", "topic",
 "Turning a vector of logits into a probability distribution with softmax and scoring it against the target with cross-entropy; the gradient with respect to logits is (probabilities - one-hot).",
 "opt.logit-growth-control needs softmax saturation; arch.transformer-block and arch.mixture-of-experts-routing use softmax for attention, next-token prediction and gating.",
 "stable-foundation",
 "Multinomial logistic regression; unchanged as the output layer and loss of every LLM.",
 [w("k2", "Kimi K2 monitors S_max, the largest pre-softmax attention logit per head, because logits above 1000 destabilised training."),
  w("cs336a1s", "CS336 assignment 1 (2026) lists the cross-entropy loss and the AdamW optimizer among the items to implement.")],
 "You can derive the gradient of softmax cross-entropy with respect to the logits and implement a numerically stable log-softmax (log-sum-exp) without library calls.",
 [R["udl"], R["cs336a1"]],
 [("math.info.entropy-cross-entropy-kl", "The loss is the cross-entropy between the target and predicted distributions."),
  ("math.calculus.multivariable-gradients", "Softmax is a vector function whose gradient drives every update.")])

node("cs.programming.pytorch-autodiff", "PyTorch and automatic differentiation", "topic",
 "Tensors, modules, the autograd graph, optimiser objects with per-parameter state, hooks, and autocast.",
 "opt.adaptive-methods-adamw (implementing an optimiser), opt.low-precision-training (autocast) and sys.data-parallel-optimizer-state (gradient tensors across ranks) are all exercised through it.",
 "stable-foundation",
 "PyTorch is the framework of the reference implementations cited here (modded-nanogpt, CS336).",
 [w("cs336", "CS336 (2026) lecture 2 covers PyTorch and resource accounting; assignment 1 implements the model and the optimiser in it."),
  w("muonblog", "The reference Muon implementation is PyTorch code from the NanoGPT speedrun.")],
 "You can write a custom torch.optim.Optimizer, register forward hooks that log activation RMS per layer, and explain when a tensor's .grad is populated and when it is freed.",
 [R["zero2hero"], R["autograd"]],
 [("cs.programming.python", "PyTorch is a Python library."),
  ("ml.neural-nets-backprop", "Autograd automates backpropagation; using it well needs the manual version first.")])

node("math.opt.gradient-descent-sgd", "Gradient descent and stochastic gradient descent", "topic",
 "Iterating w <- w - eta * g, where g is the gradient of the loss or an unbiased minibatch estimate of it; step-size conditions for decrease.",
 "Base step that opt.momentum-ema, opt.weight-decay-decoupled, opt.steepest-descent-norms, opt.gradient-clipping, opt.gradient-noise-batch-size and opt.loss-landscape-sharpness modify or analyse.",
 "stable-foundation",
 "Robbins-Monro 1951. Plain SGD is not used to train LLMs, but every optimiser in use is a modification of it.",
 [w("k2", "Kimi K2's update W_t = W_{t-1} - eta (O_t + lambda W_{t-1}) is a gradient step with the gradient replaced by its orthogonalised momentum."),
  w("kunstner", "Plain gradient descent is measurably slower than Adam on language data because the loss on infrequent tokens decreases slowly.")],
 "You can implement minibatch SGD for linear regression, find the largest stable step size empirically and compare it with 2/lambda_max of the Hessian.",
 [R["bcn"], R["udl"]],
 [("math.calculus.multivariable-gradients", "The update direction is the gradient."),
  ("math.prob.random-variables-expectation", "The stochastic gradient is an unbiased random estimate."),
  ("math.opt.convex-basics", "Step-size and convergence conditions are stated for smooth convex or quadratic objectives first.")])

node("math.opt.convex-basics", "Convex and quadratic optimisation basics", "topic",
 "Convex functions, quadratic models, the Hessian, smoothness and strong-convexity constants, condition number, and Newton/preconditioned steps.",
 "math.opt.gradient-descent-sgd needs it for step-size conditions; opt.loss-landscape-sharpness needs the quadratic stability threshold; opt.steepest-descent-norms needs condition number and preconditioning.",
 "stable-foundation",
 "Textbook (Boyd and Vandenberghe 2004). LLM losses are not convex; the quadratic model is used locally.",
 [w("central", "Optimisers in deep learning run in an oscillatory 'edge of stability' regime that traditional optimisation theory cannot describe; the stability threshold itself is the quadratic-model result taught here."),
  w("warmup", "Warmup is explained as moving the network to 'more well-conditioned areas of the loss landscape'.")],
 "You can prove gradient descent on f(w) = 0.5 w^T H w converges iff eta < 2/lambda_max(H), and compute the convergence rate from the condition number.",
 [R["boyd"], R["bcn"]],
 [("math.calculus.multivariable-gradients", "Gradients and Hessians of multivariable functions."),
  ("math.linalg.eigen-svd", "Curvature and conditioning are eigenvalues of the Hessian.")])

node("math.info.entropy-cross-entropy-kl", "Entropy, cross-entropy and KL divergence", "topic",
 "Expected code length of a distribution, of one distribution under another, and their difference.",
 "ml.softmax-classification needs it: the training loss whose curve every stability and optimiser claim is read from is a cross-entropy in nats or bits per token. Shared with B1.",
 "stable-foundation",
 "Shannon 1948; Kullback-Leibler 1951.",
 [w("dsv3", "DeepSeek-V3 validates FP8 training by the relative error of the (cross-entropy) training loss against BF16, below 0.25%."),
  w("muonblog", "The NanoGPT speedrun target is 3.28 validation loss (cross-entropy per token) on FineWeb.")],
 "You can compute the cross-entropy of a model's predictions on a short text by hand, convert it to perplexity, and show cross-entropy = entropy + KL.",
 [R["mackay"], R["udl"]],
 [("math.prob.random-variables-expectation", "All three are expectations of log-probabilities."),
  ("math.prob.distributions", "They are defined on categorical distributions over tokens.")])

node("math.stats.regression", "Linear regression and least-squares fitting", "topic",
 "Fitting a line or plane by minimising squared error; power laws fitted as lines in log-log space; residuals and extrapolation error.",
 "opt.hyperparameter-scaling-transfer needs it: optimal learning rate and batch size are fitted as power laws of model and data size from small sweeps and extrapolated.",
 "stable-foundation",
 "Gauss/Legendre; the fitting procedure for scaling laws is itself criticised in a 2025 survey (log-transform regression 'generally not advised').",
 [w("porian", "Porian et al. derive scaling laws for optimal learning rate and batch size by fitting sweeps over model sizes."),
  w("spectral", "Singular-value quantiles of Muon's momentum are fitted as power laws in model size with layer-dependent exponents (77M to 2.8B parameters).")],
 "You can fit y = a x^b by least squares in log space to ten noisy points, report a confidence interval on b, and state how the extrapolation error grows one decade beyond the data.",
 [R["islr"], R["misfit"]],
 [("math.prob.random-variables-expectation", "Noise model and the mean/variance of the estimates."),
  ("math.linalg.matrix-multiplication", "The least-squares solution is a matrix equation.")])

# ---------------- mathematics with prerequisites ----------------
node("math.calculus.multivariable-gradients", "Multivariable calculus: partial derivatives and gradients", "topic",
 "Partial derivatives, the gradient vector, directional derivatives, first-order Taylor expansion of a function of many variables, and the Hessian.",
 "math.opt.gradient-descent-sgd and math.opt.convex-basics are defined through gradients and Hessians; ml.softmax-classification needs the gradient of a vector function.",
 "stable-foundation", "Second-semester undergraduate calculus.",
 [w("deriving", "Muon is derived by minimising the linearised (first-order Taylor) change in loss subject to a norm bound on the weight update.")],
 "You can compute the gradient and Hessian of f(x, y) = x^2 y + exp(xy) and check them by finite differences.",
 [R["mit1802"], R["mml"]],
 [("math.calculus.derivatives", "Partial derivatives are ordinary derivatives in one variable at a time."),
  ("math.linalg.vectors-dot-product", "The gradient is a vector and the first-order change is a dot product.")])

node("math.calculus.jacobians", "Jacobians and matrix calculus", "topic",
 "The matrix of all partial derivatives of a vector function; vector-Jacobian products; derivatives with respect to matrices.",
 "ml.neural-nets-backprop needs vector-Jacobian products; opt.signal-propagation-init reasons about products of layer Jacobians.",
 "stable-foundation", "Standard; MIT now teaches it as a dedicated matrix-calculus course (18.S096, 2023).",
 [w("dsv4", "DeepSeek-V4 bounds the spectral norm of the residual mapping (the Jacobian of the residual path) by 1 to keep forward and backward passes stable.")],
 "You can write the Jacobian of y = softmax(Wx) with respect to x and the gradient of a scalar loss with respect to W as a matrix expression.",
 [R["matcalc"], R["parrhoward"]],
 [("math.calculus.multivariable-gradients", "A Jacobian stacks gradients."),
  ("math.linalg.matrix-multiplication", "Composition of functions multiplies Jacobians."),
  ("math.calculus.chain-rule", "The multivariable chain rule is the statement that Jacobians multiply.")])

node("math.linalg.eigen-svd", "Eigenvalues and the singular value decomposition", "topic",
 "Eigen-decomposition of symmetric matrices; M = U S V^T for any matrix; singular values as stretch factors; the polar factor UV^T.",
 "opt.newton-schulz-polar acts on singular values; opt.loss-landscape-sharpness is the top Hessian eigenvalue; math.linalg.matrix-norms-duality and math.opt.convex-basics are built on it.",
 "stable-foundation", "Core undergraduate linear algebra.",
 [w("dsv4", "DeepSeek-V4 defines its optimiser step through the SVD M = U Sigma V^T and the target UV^T."),
  w("spectral", "Whether 5 Newton-Schulz steps suffice at scale is decided by the singular-value spectrum of the momentum buffer.")],
 "You can compute the SVD of a 3x2 matrix by hand via the eigenvalues of M^T M, and show UV^T is the closest semi-orthogonal matrix to M in Frobenius norm.",
 [R["strang18065"], R["mml"]],
 [("math.linalg.matrix-multiplication", "Decompositions are matrix factorisations."),
  ("math.linalg.norms-projections", "Orthogonality and lengths define singular vectors and values.")])

node("math.linalg.matrix-norms-duality", "Matrix norms and dual norms (Frobenius, spectral, nuclear)", "topic",
 "Frobenius norm (root sum of squares), spectral norm (largest singular value, the operator norm), nuclear norm (sum of singular values), and the dual norm that pairs with each under the trace inner product.",
 "opt.steepest-descent-norms needs it (the update is the dual of the gradient; spectral and nuclear norms are duals). opt.logit-growth-control needs it (logit size is bounded by operator norms of the Q and K projections).",
 "stable-foundation", "Standard in numerical linear algebra; newly central because Muon is defined through it.",
 [w("deriving", "Muon measures weight updates with the RMS-to-RMS operator norm, a rescaled spectral norm."),
  w("lionk", "Muon with decoupled weight decay implicitly enforces a constraint on the singular values (spectral norm) of weight matrices; convergence is stated with the nuclear norm.")],
 "You can compute the Frobenius, spectral and nuclear norms of a matrix from its singular values and prove that the nuclear norm is the dual of the spectral norm.",
 [R["strang18065"], src_as_learn("deriving")],
 [("math.linalg.eigen-svd", "All three norms are functions of the singular values."),
  ("math.linalg.norms-projections", "They extend vector norms to matrices.")])

# ======================= foundations =======================
def foundation(id, name, definition, why, world, check, learn):
    node(id, name, "foundation", definition, why, "stable-foundation",
         "Standard undergraduate material; prerequisites are school algebra or basic programming.", world, check, learn, [])

foundation("math.linalg.vectors-dot-product", "Vectors and the dot product",
 "Vectors as lists of numbers, addition, scaling, and the dot product as a measure of alignment.",
 "arch.transformer-block (attention logits are dot products) and math.calculus.multivariable-gradients (first-order change is a dot product).",
 [w("k2", "QK-Clip's S_max is the maximum over a batch of the scaled dot products Q_i . K_j per attention head.")],
 "You can compute dot products and angles by hand and explain why a dot product grows with both vectors' lengths.",
 [R["3b1bla"], R["mml"]])

foundation("math.linalg.matrix-multiplication", "Matrices and matrix multiplication",
 "Matrices as linear maps, matrix-vector and matrix-matrix products, transpose, shapes and cost.",
 "ml.neural-nets-backprop, opt.newton-schulz-polar, math.calculus.jacobians, math.linalg.eigen-svd and math.stats.regression all compute with matrix products.",
 [w("dsv3", "DeepSeek-V3 quantises the three GEMMs (general matrix multiplies) of each Linear operator to FP8."),
  w("dsv4", "Each Newton-Schulz step is M_k = a M + b (M M^T) M + c (M M^T)^2 M.")],
 "You can multiply a 2x3 by a 3x2 matrix by hand, state the shape rule, and count the multiplications in an n x m by m x p product.",
 [R["strang1806"], R["3b1bla"]])

foundation("math.linalg.norms-projections", "Vector norms, orthogonality and projections",
 "Length of a vector (Euclidean, max, RMS), unit vectors, orthogonality, projection onto a direction.",
 "opt.gradient-clipping and opt.weight-decay-decoupled act on norms; arch.transformer-block uses RMS normalisation; math.linalg.eigen-svd and math.linalg.matrix-norms-duality build on orthogonality.",
 [w("dsv3", "DeepSeek-V3 clips the gradient to norm 1.0."),
  w("dsv4", "Newton-Schulz first normalises M by its Frobenius norm; Muon's update is rescaled to RMS 0.18.")],
 "You can compute the Euclidean, max and RMS norms of a vector, normalise it, and project one vector onto another.",
 [R["strang1806"], R["mml"]])

foundation("math.calculus.derivatives", "Derivatives of one-variable functions",
 "Rate of change, differentiation rules, linear approximation, maxima and minima.",
 "math.calculus.multivariable-gradients extends it to many variables.",
 [w("muonblog", "Newton-Schulz applies phi(x) = ax + bx^3 + cx^5 to each singular value; the coefficients (3.4445, -4.7750, 2.0315) are tuned for speed of convergence.")],
 "You can differentiate polynomials, exp, log and compositions of them, and use the derivative to linearise a function near a point.",
 [R["3b1bcalc"], R["mit1801"]])

foundation("math.calculus.chain-rule", "The chain rule",
 "Derivative of a composition is the product of the derivatives of its parts.",
 "ml.neural-nets-backprop is the chain rule applied layer by layer; math.calculus.jacobians states its multivariable form.",
 [w("llama3", "Llama 3's 'backward computation' over micro-batches is the chain rule evaluated from the loss back to each weight, accumulated in FP32.")],
 "You can differentiate f(g(h(x))) for explicit f, g, h and draw the computation graph with the local derivative on each edge.",
 [R["3b1bcalc"], R["mit1801"]])

foundation("math.prob.random-variables-expectation", "Random variables, expectation and variance",
 "Random variables, mean, variance, independence, and the variance of a sample mean (sigma^2/n).",
 "opt.gradient-noise-batch-size (1/B noise), opt.momentum-ema (moving averages as estimators), math.opt.gradient-descent-sgd (unbiased gradient), math.info.entropy-cross-entropy-kl and math.stats.regression.",
 [w("trinity", "Trinity reports its data buffer reduced step-to-step loss variance by 2.4x and batch heterogeneity by 4.23x."),
  w("dsv4", "AdamW's beta1 = 0.9 and beta2 = 0.95 are averaging rates for running estimates of the gradient's first and second moments.")],
 "You can compute the mean and variance of a sample mean of n independent draws and explain why quadrupling the batch halves the noise.",
 [R["stat110"], R["mit1805"]])

foundation("math.prob.distributions", "Common probability distributions",
 "Categorical, Bernoulli and normal distributions; density, mean and standard deviation; sampling.",
 "opt.signal-propagation-init draws weights from a (truncated) normal; math.info.entropy-cross-entropy-kl is defined on categorical distributions.",
 [w("trinity", "Trinity initialises weights from a zero-mean truncated normal with sigma = 0.5/sqrt(d), truncated at 3 sigma."),
  w("dsv3", "DeepSeek-V3 initialises all learnable parameters with standard deviation 0.006.")],
 "You can sample from a normal and a categorical distribution, and compute the variance of a sum of n independent N(0, sigma^2) terms.",
 [R["stat110"], R["mit1805"]])

foundation("math.numerics.floating-point", "Floating-point arithmetic",
 "Sign, exponent and mantissa; machine epsilon, dynamic range, rounding, overflow/underflow, and loss of small addends in sums.",
 "opt.low-precision-training is this applied to BF16/FP8; opt.newton-schulz-polar runs in BF16.",
 [w("dsv4", "DeepSeek-V4 sets AdamW eps = 1e-20, runs Newton-Schulz in BF16, and sums synchronised gradients locally in FP32 'to avoid accumulation errors introduced by low-precision adders'."),
  w("llama3", "Llama 3 fixed numerical issues by accumulating gradients in FP32.")],
 "You can state the mantissa and exponent bits of FP32, BF16 and FP16, and show in code that 1.0 + 1e-3 equals 1.0 in BF16 but not in FP32.",
 [R["goldberg"], R["amp"]])

foundation("cs.programming.python", "Python programming",
 "Functions, classes, loops, lists and dictionaries, reading stack traces, using NumPy arrays.",
 "cs.programming.pytorch-autodiff is a Python library; every competence check in this branch is a Python program.",
 [w("cs336", "CS336 (2026) requires 'proficiency in Python' and has students write the tokenizer, model and optimiser with minimal scaffolding.")],
 "You can write a class with state and methods, vectorise a loop with NumPy, and debug a shape error from its traceback.",
 [R["pytut"], R["cs336a1"]])

foundation("cs.systems.parallel-computing", "Parallel computing basics",
 "Splitting work across processors, communication cost, collective operations (broadcast, reduce, all-reduce), speedup and its limits.",
 "sys.data-parallel-optimizer-state is data parallelism with reduce-scatter/all-to-all collectives.",
 [w("dsv4", "DeepSeek-V4 replaces tree- or ring-based reduce-scatter with an all-to-all exchange followed by a local sum."),
  w("llama3", "Llama 3 405B combines tensor, context, pipeline and data parallelism (TP, CP, PP, DP).")],
 "You can explain all-reduce, estimate speedup with Amdahl's law, and say why a sum computed in different orders on different workers can differ in floating point.",
 [R["cs336par"], L("Pacheco and Malensek, An Introduction to Parallel Programming, 2nd ed., ch. 1-3", 2021, "https://www.elsevier.com/books/an-introduction-to-parallel-programming/pacheco/978-0-12-804605-0")])

excluded = [
 {"name": "RMSProp, Adagrad, Adadelta as separate nodes", "reason": "Historical steps toward Adam; no 2024-2026 frontier report uses them. Their idea (divide by a running RMS) is taught inside the Adam node."},
 {"name": "Adafactor", "reason": "Memory-saving Adam variant used for T5/PaLM-era models; none of the 2024-2026 reports read uses it. Declining."},
 {"name": "LARS / LAMB layer-wise adaptive large-batch optimisers", "reason": "BERT-era large-batch methods; replaced by AdamW with warmup and batch-size ramps."},
 {"name": "Full second-order methods (Newton, L-BFGS, K-FAC, Hessian-free)", "reason": "Not used to pretrain LLMs. The useful residue (preconditioning, condition number) is in opt.steepest-descent-norms and math.opt.convex-basics."},
 {"name": "Shampoo and SOAP as a separate node", "reason": "Current and competitive in 0.1-1.2B benchmarks, but no frontier report discloses using them and no node depends on them; covered as Kronecker-factored preconditioners inside opt.steepest-descent-norms. Promote if a frontier run adopts one."},
 {"name": "Schedule-free AdamW, Lion, Sophia, AdEMAMix, Prodigy, Lookahead, RAdam", "reason": "Research optimisers benchmarked in 2025 studies; none appears in a frontier technical report. Not prerequisites of anything here."},
 {"name": "Sharpness-aware minimisation (SAM)", "reason": "Doubles the cost per step and targets generalisation in multi-epoch training; not used in single-pass LLM pretraining."},
 {"name": "Step decay, cyclical learning rates, SGDR warm restarts, inverse-square-root (Noam) schedule", "reason": "Superseded by warmup-stable-decay/cosine in every report read; the Noam schedule is only of historical interest from the 2017 transformer."},
 {"name": "FP16 mixed precision with loss scaling (GradScaler)", "reason": "Replaced by BF16, which keeps FP32's dynamic range and needs no loss scaling."},
 {"name": "Batch normalisation", "reason": "Not used in transformers; RMSNorm/LayerNorm took its place."},
 {"name": "Post-LN placement and LayerNorm specifics", "reason": "Pre-norm RMSNorm is the standard; the comparison belongs to B2."},
 {"name": "Dropout and label smoothing in pretraining", "reason": "Single-pass pretraining on trillions of tokens does not overfit in the classical sense; the reports read do not use them."},
 {"name": "Vanishing/exploding gradients in RNNs, LSTM gating, sigmoid/tanh saturation", "reason": "Architecture replaced by attention with residual connections; only gradient clipping survives from that literature and is kept."},
 {"name": "Asynchronous SGD / Hogwild / parameter servers", "reason": "Frontier training is synchronous data-parallel."},
 {"name": "Checkpoint (Polyak) averaging and weight EMA", "reason": "Llama 3 averages checkpoints during annealing, but it is one line in one report and no node here depends on it; noted as a gap, not a prerequisite."},
 {"name": "Generalisation theory, double descent, grokking, NTK/lazy regime", "reason": "Belongs to B1 (learning theory). B3 uses training loss as its objective; nothing here depends on those results."},
 {"name": "Fine-tuning optimisation (LoRA, learning-rate choice for SFT/RL)", "reason": "Belongs to B6; only the Muon-vs-AdamW fine-tuning gap is cited, as a caveat on Muon."},
 {"name": "math.stats.estimation-mle, math.stats.hypothesis-testing-ci, math.discrete.graphs and other canonical IDs", "reason": "Not excluded as outdated; simply not on any path from B3. MLE enters through B1."},
]

# ---------- validate and compute depth ----------
ids = [n["id"] for n in nodes]
assert len(ids) == len(set(ids)), "duplicate ids"
idset = set(ids)
pre = collections.defaultdict(list)
for p, d, r in edges:
    assert p in idset, "unknown prereq " + p
    assert d in idset
    pre[d].append(p)
depth = {"B3": 1}
q = collections.deque(["B3"])
while q:
    d = q.popleft()
    for p in pre[d]:
        if p not in depth:
            depth[p] = depth[d] + 1
            q.append(p)
missing = idset - set(depth)
assert not missing, "unreachable: %s" % missing
# acyclic
state = {}
def visit(n):
    if state.get(n) == 1: raise SystemExit("cycle at " + n)
    if state.get(n) == 2: return
    state[n] = 1
    for p in pre[n]: visit(p)
    state[n] = 2
for n in ids: visit(n)
for n in nodes:
    n["depth"] = depth[n["id"]]
    k = len(pre[n["id"]])
    if n["kind"] == "foundation":
        assert k == 0
    else:
        assert 2 <= k <= 6, (n["id"], k)
    assert n["in_the_world"] and n["learn_from"] and n["competence_check"].startswith("You can")
    assert len(n["learn_from"]) <= 2, n["id"]
    assert n["status"] in ("current", "stable-foundation", "contested", "declining")
nodes.sort(key=lambda n: (n["depth"], n["kind"] == "foundation", n["id"]))
json.dump({"branch": "B3", "nodes": nodes, "edges": edges, "excluded": excluded},
          open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(nodes), "nodes", len(edges), "edges", "max depth", max(depth.values()))
print(collections.Counter(n["depth"] for n in nodes))
print(collections.Counter(n["kind"] for n in nodes), collections.Counter(n["status"] for n in nodes))
tags = collections.Counter(wd["tag"] for n in nodes for wd in n["in_the_world"])
print(tags)
used = collections.Counter(p for p, d, r in edges)
print("leaf foundations:", [n["id"] for n in nodes if n["kind"] == "foundation"])
print("out-degree 0 (other than B3):", [i for i in ids if used[i] == 0 and i != "B3"])
