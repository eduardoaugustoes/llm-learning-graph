import json, collections
OUT = "~/llm-learning-graph/research_notes/Recursive expansion/subgraph_B5.json"
S = {  # key: (title, year, url, tag)
 "survey": ("(Mis)Fitting: A Survey of Scaling Laws (Li, Kudugunta, Zettlemoyer)", 2025, "https://arxiv.org/html/2502.18969v1", "fetched"),
 "porian": ("Resolving Discrepancies in Compute-Optimal Scaling of Language Models (Porian et al.)", 2024, "https://arxiv.org/abs/2406.19146", "fetched"),
 "epoch": ("Chinchilla Scaling: A replication attempt (Besiroglu et al., Epoch AI)", 2024, "https://arxiv.org/abs/2404.10102", "fetched"),
 "schaeffer": ("Evaluating the Robustness of Chinchilla Compute-Optimal Scaling (Schaeffer et al.)", 2025, "https://arxiv.org/abs/2509.23963", "fetched"),
 "scalerl": ("The Art of Scaling Reinforcement Learning Compute for LLMs (Khatri, Madaan et al.)", 2025, "https://arxiv.org/abs/2510.13786", "fetched"),
 "llama3": ("The Llama 3 Herd of Models (Meta), section 3.2.1 Scaling Laws", 2024, "https://arxiv.org/html/2407.21783", "fetched"),
 "abnar": ("Parameters vs FLOPs: Scaling Laws for Optimal Sparsity for Mixture-of-Experts Language Models (Abnar et al.)", 2025, "https://arxiv.org/abs/2501.12370", "snippet"),
 "shukor": ("Scaling Laws for Optimal Data Mixtures (Shukor et al., NeurIPS 2025)", 2025, "https://arxiv.org/abs/2507.09404", "snippet"),
 "ye": ("Data Mixing Laws: Optimizing Data Mixtures by Predicting Language Modeling Performance (Ye et al.)", 2024, "https://arxiv.org/abs/2403.16952", "snippet"),
 "lourie": ("Scaling Laws Are Unreliable for Downstream Tasks: A Reality Check (Lourie, Hu, Cho)", 2025, "https://arxiv.org/abs/2507.00885", "snippet"),
 "krajewski": ("Revisiting the Scaling Properties of Downstream Metrics in Large Language Model Training (Krajewski et al.)", 2025, "https://arxiv.org/abs/2512.08894", "snippet"),
 "steplaw": ("Predictable Scale: Part I, Step Law - Optimal Hyperparameter Scaling Law in LLM Pre-training (Li et al.)", 2025, "https://arxiv.org/abs/2503.04715", "snippet"),
 "muennighoff": ("Scaling Data-Constrained Language Models (Muennighoff et al., NeurIPS 2023; JMLR 2025)", 2023, "https://arxiv.org/abs/2305.16264", "snippet"),
 "sardana": ("Beyond Chinchilla-Optimal: Accounting for Inference in Language Model Scaling Laws (Sardana et al.)", 2024, "https://arxiv.org/abs/2401.00448", "snippet"),
 "kimi": ("Kimi K2: Open Agentic Intelligence (Moonshot AI)", 2025, "https://arxiv.org/html/2507.20534v2", "snippet"),
 "qwen3": ("Qwen3 Technical Report", 2025, "https://arxiv.org/html/2505.09388v1", "snippet"),
 "dsv3": ("DeepSeek-V3 Technical Report", 2024, "https://arxiv.org/html/2412.19437v2", "snippet"),
 "r1": ("DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning", 2025, "https://arxiv.org/abs/2501.12948", "snippet"),
 "chinchilla": ("Training Compute-Optimal Large Language Models (Hoffmann et al.)", 2022, "https://arxiv.org/abs/2203.15556", "memory"),
 "kaplan": ("Scaling Laws for Neural Language Models (Kaplan et al.)", 2020, "https://arxiv.org/abs/2001.08361", "memory"),
 "cs336": ("Stanford CS336: Language Modeling from Scratch, Spring 2026 schedule (two 'Scaling laws' lectures; scaling assignment)", 2026, "https://cs336.stanford.edu", "snippet"),
}
NOTE = " (via the branch research note, where the page was fetched)"
def w(key, claim, tag=None):
    t, y, u, g = S[key]
    if key in ("kimi", "qwen3", "dsv3", "r1"): claim += NOTE
    return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag or g}
def L(title, year, url): return {"title": title, "year": year, "url": url}
CS336 = L("Stanford CS336: Language Modeling from Scratch (scaling-laws lectures and scaling assignment)", 2026, "https://cs336.stanford.edu")
SURV = L("(Mis)Fitting: A Survey of Scaling Laws", 2025, "https://arxiv.org/abs/2502.18969")
MML = L("Mathematics for Machine Learning (Deisenroth, Faisal, Ong)", 2020, "https://mml-book.github.io")
D2L = L("Dive into Deep Learning (Zhang et al.), current online edition", 2023, "https://d2l.ai")
ISL = L("An Introduction to Statistical Learning, with Applications in Python (James et al.)", 2023, "https://www.statlearning.com")
SB = L("Reinforcement Learning: An Introduction, 2nd ed. (Sutton and Barto)", 2018, "http://incompleteideas.net/book/the-book-2nd.html")
STAT110 = L("Introduction to Probability, 2nd ed. (Blitzstein and Hwang) / Harvard Stat 110", 2019, "https://projects.iq.harvard.edu/stat110")
nodes, edges = [], []
def N(id, name, kind, definition, why, status, note, world, check, learn, pre=()):
    nodes.append({"id": id, "name": name, "kind": kind, "depth": None, "definition": definition, "why_needed": why,
                  "status": status, "status_note": note, "in_the_world": world, "competence_check": check, "learn_from": learn})
    for p, r in pre: edges.append([p, id, r])

N("B5", "Scaling science", "topic",
  "Fitted empirical laws linking loss (and, less securely, capability) to parameters, data, compute and other design variables, used to plan training runs before the compute is spent.",
  "Level-1 branch of ROOT: explains how labs choose model size, token budget, data mix, hyperparameters, sparsity and RL budget for a frontier run.",
  "current", "Durable content: power-law form, compute-optimal allocation, small-sweep extrapolation as method. Fitted constants are contested. Whether this is a peer branch or a method across B2-B6 is an open decision in graph.json.",
  [w("llama3", "Meta fitted scaling laws on small compute-optimal runs and extrapolated to a 3.8e25 FLOP budget; the paper says the flagship is approximately compute-optimal for that budget (the branch note records the suggestion as 402B parameters on 16.55T tokens; shipped 405B on 15.6T)."),
   w("scalerl", "A study of over 400,000 GPU-hours fits sigmoidal compute-performance curves for RL on LLMs and validates the prediction on one run scaled to 100,000 GPU-hours.")],
  "You can take a table of (parameters, tokens, final loss) from small runs, fit a law, state the compute-optimal model size for a 100x larger budget with an uncertainty range, and list which training-setup choices would change that answer.",
  [CS336, SURV],
  [("scaling.compute-optimal-allocation", "The core planning result: how to split a compute budget between parameters and tokens."),
   ("scaling.validity-and-replication", "The fitted constants are disputed; reading any scaling claim needs the replication record and its limits."),
   ("scaling.hyperparameter-laws", "Labs extrapolate learning rate and batch size with fitted laws (Qwen3, Step Law, Porian)."),
   ("scaling.sparsity-moe-laws", "Frontier models are MoE; sparsity adds a variable the dense laws do not have."),
   ("scaling.data-mixture-and-constrained-laws", "Laws over domain weights and repeated data choose the mix (Llama 3) and handle finite data."),
   ("scaling.rl-compute-scaling", "Post-training RL has its own compute-performance law with a different functional form (sigmoid).")])

# ---------- level 2
N("scaling.compute-optimal-allocation", "Compute-optimal allocation between model size and training tokens", "topic",
  "For a fixed training compute C, the choice of parameter count N and token count D that minimises predicted loss; found from IsoFLOP minima or by minimising a fitted L(N,D) under C≈6ND. Includes deliberate departures: over-training small models and inference-aware allocation.",
  "B5 needs it because it is the decision scaling laws exist to make: the size and token budget of a run.",
  "current", "The proportional-scaling prescription (N and D grow roughly equally with C) has held up; the exact tokens-per-parameter ratio is a fitted, dataset-dependent quantity, and labs depart from it on purpose for inference cost.",
  [w("llama3", "Scaling laws built from IsoFLOP curves starting at 6e18 FLOPs set the flagship size for a 3.8e25 FLOP budget; the smaller models are trained 'for much longer than is compute-optimal' because they then beat compute-optimal models at the same inference budget."),
   w("sardana", "Adds expected inference demand to the objective: with around 1B requests the best model is smaller and trained longer than Chinchilla-optimal."),
   w("schaeffer", "Perturbation analysis of the Chinchilla parameters concludes the compute-optimal tokens-per-parameter prescription is robust to sizable errors.")],
  "You can derive N_opt(C) and D_opt(C) from L = E + A/N^alpha + B/D^beta under C = 6ND, show that the exponents are beta/(alpha+beta) and alpha/(alpha+beta), and explain why a lab would still train a smaller model for longer.",
  [L("Training Compute-Optimal Large Language Models (Hoffmann et al.), sections 3-4", 2022, "https://arxiv.org/abs/2203.15556"), CS336],
  [("scaling.parametric-loss-laws", "The allocation is the constrained minimum of the fitted loss surface."),
   ("scaling.compute-accounting", "The constraint is the compute budget, C≈6ND; errors in counting N or FLOPs move the optimum."),
   ("math.opt.constrained-optimisation-lagrange", "Minimising L(N,D) subject to 6ND=C is a one-constraint optimisation solved by substitution or a Lagrange multiplier."),
   ("scaling.isoflop-sweep-design", "The non-parametric route reads the optimum from the minimum of each IsoFLOP curve.")])

N("scaling.validity-and-replication", "Validity, replication and reporting of scaling laws", "topic",
  "What a fitted scaling law does and does not establish: sensitivity to functional form, parameter counting, warmup and tuning, fitting procedure; the replication record; the reporting checklist.",
  "B5 needs it because every numerical claim in the branch (exponents, 20 tokens per parameter) is conditional on these choices.",
  "contested", "Disputed: the Chinchilla parametric fit (Epoch could not reproduce it; its own refit agrees with methods 1-2); whether the prescription is nevertheless robust (Schaeffer et al. say yes); and how far any published law generalises, given 51 surveyed papers mostly under-report their setup.",
  [w("epoch", "Refitting Chinchilla's parametric method on data extracted from the plots: the published estimates conflict with the paper's other two methods, fit the data poorly, and have implausibly narrow confidence intervals."),
   w("porian", "Reproduces the Kaplan law and attributes the gap to Chinchilla to last-layer compute cost, warmup duration and scale-dependent optimiser tuning; with these corrected the results match Chinchilla, and careful learning-rate decay turns out not to be essential."),
   w("survey", "Of 51 papers, 45 quantify a law; only 19 of 42 checked released analysis code; over half do not describe the fit's optimisation; the paper proposes a four-part checklist (hypothesis, training setup, data collection, fitting algorithm).")],
  "You can read a scaling-law paper, fill in the (Mis)Fitting checklist for it, and name which missing item would most change its conclusion and in which direction.",
  [SURV, L("Chinchilla Scaling: A replication attempt (Besiroglu et al.)", 2024, "https://arxiv.org/abs/2404.10102")],
  [("scaling.law-fitting-procedure", "The disputes are about the fit: loss, initialisation, confidence intervals."),
   ("scaling.compute-accounting", "Counting or omitting embedding parameters and last-layer FLOPs accounts for part of the Kaplan-Chinchilla gap."),
   ("opt.lr-schedules-warmup", "Warmup length relative to run length biases small-budget runs and shifts the fitted exponents (Porian)."),
   ("scaling.loss-to-capability", "A law that predicts loss says nothing certain about benchmark capability; that limit is part of validity."),
   ("math.stats.hypothesis-testing-ci", "The Epoch critique turns on whether the reported confidence intervals are compatible with the number of runs.")])

N("scaling.hyperparameter-laws", "Scaling laws for hyperparameters (learning rate, batch size)", "topic",
  "Fitted power laws giving the optimal learning rate and batch size as functions of model size N and data size D, so that large runs need no grid search.",
  "B5 needs it because a loss law is only valid if each run is near its best hyperparameters, and because labs use these laws directly to configure runs.",
  "current", "Active since 2024; fitted coefficients differ between papers and depend on optimiser, schedule and architecture.",
  [w("qwen3", "Qwen3 develops scaling laws across its three pretraining stages to predict the learning-rate schedule and batch size for each model."),
   w("steplaw", "120 LLMs trained from scratch: optimal learning rate follows a power law in N and D, optimal batch size depends mainly on D; the law transfers to a 6.5B MoE model."),
   w("porian", "Derives scaling laws for optimal learning rate and batch size as a by-product, and finds tuning AdamW beta2 matters at small batch sizes.")],
  "You can sweep learning rate and batch size on three model sizes, fit lr_opt and bs_opt as power laws, predict the values for a 10x larger model, and check the prediction with one confirming run.",
  [L("Predictable Scale: Part I, Step Law", 2025, "https://arxiv.org/abs/2503.04715"), L("Resolving Discrepancies in Compute-Optimal Scaling of Language Models, section on hyperparameter scaling", 2024, "https://arxiv.org/abs/2406.19146")],
  [("opt.adamw", "The quantities being scaled are AdamW's learning rate, betas and the batch size."),
   ("opt.lr-schedules-warmup", "The 'optimal learning rate' is the peak of a warmup-plus-decay schedule; the law is conditional on that schedule."),
   ("scaling.law-fitting-procedure", "Same fitting machinery, applied to argmin hyperparameters instead of loss."),
   ("scaling.isoflop-sweep-design", "Needs a grid of runs per (N, D) cell to locate each optimum.")])

N("scaling.sparsity-moe-laws", "Scaling laws for sparsity and mixture-of-experts", "topic",
  "Laws that add sparsity (inactive experts / total experts) as a variable, separating total parameters from FLOPs per token, and give the optimal sparsity for a budget.",
  "B5 needs it because frontier open-weight models are MoE (hundreds of billions to 1T total, tens of billions active); dense N-D laws cannot size them.",
  "current", "Results are recent (2025) and mostly from single labs; no independent replication found.",
  [w("kimi", "Kimi K2 (1.04T total, about 32B active, 384 experts with 8 active) reports that in its scaling-law experiments increasing sparsity consistently lowered training and validation loss."),
   w("abnar", "Finds an optimal sparsity under parameter or compute constraints; optimal sparsity rises with model size toward 1, and parameters matter more than FLOPs per example in pretraining.")],
  "You can state total and active parameters and FLOPs per token for an MoE configuration, and explain from a fitted law why raising the expert count at fixed active parameters lowers loss at nearly constant training FLOPs.",
  [L("Parameters vs FLOPs: Scaling Laws for Optimal Sparsity for MoE Language Models", 2025, "https://arxiv.org/abs/2501.12370"), L("Kimi K2: Open Agentic Intelligence, architecture section", 2025, "https://arxiv.org/abs/2507.20534")],
  [("arch.mixture-of-experts", "Sparsity is defined by the router's top-k choice among experts."),
   ("scaling.compute-optimal-allocation", "Extends the N-D allocation with a third axis (total versus active parameters)."),
   ("scaling.compute-accounting", "The whole point is that parameters and FLOPs per token decouple; both must be counted correctly.")])

N("scaling.data-mixture-and-constrained-laws", "Scaling laws for data mixtures and limited data", "topic",
  "Laws predicting loss as a function of domain weights as well as N and D, and laws for repeated data (epochs) when unique tokens run out.",
  "B5 needs it because labs rank data as the first lever and choose the mix by scaling-law experiments, and because high-quality text is finite.",
  "current", "Open issue: mixtures optimised on small models do not always transfer to large ones (2026 capacity-aware follow-up, seen as a search result only).",
  [w("llama3", "'Scaling laws for data mix': Meta runs scaling-law experiments to choose the pretraining data mix, and notes that this is too costly to repeat for every small dataset."),
   w("shukor", "Fits laws for loss as a function of N, D and domain weights, then solves for the best weights under a budget."),
   w("muennighoff", "Up to about 4 epochs of repeated data costs almost nothing in loss versus unique data; beyond that returns decay, and a data-constrained law favours smaller models trained for more epochs.")],
  "You can fit a mixing law from small runs at five mixture ratios of two domains, predict the per-domain validation losses at an unseen ratio, and choose the ratio that minimises a stated weighted target.",
  [L("Scaling Laws for Optimal Data Mixtures", 2025, "https://arxiv.org/abs/2507.09404"), L("Scaling Data-Constrained Language Models", 2023, "https://arxiv.org/abs/2305.16264")],
  [("data.pretraining-mixtures", "The new variables are the domain sampling weights."),
   ("scaling.parametric-loss-laws", "Mixing laws nest inside or extend the L(N,D) form."),
   ("scaling.law-fitting-procedure", "Same fit-and-extrapolate procedure with more parameters, hence more risk of a poor fit.")])

N("scaling.rl-compute-scaling", "Compute scaling of RL post-training", "topic",
  "Predictive compute-performance curves for RL on LLMs: pass rate versus GPU-hours follows a saturating sigmoid, with recipes differing in asymptote and in compute efficiency.",
  "B5 needs it because the 2024-2026 capability jump came from RL on checkable tasks; planning that spend needs a law, and the pretraining power law does not apply (bounded metric, non-stationary data).",
  "current", "One large study (ScaleRL, 2025; listed in the branch note as ICLR 2026 oral). Generality across domains and model sizes is not yet independently established.",
  [w("scalerl", "Fits sigmoidal compute-performance curves; recipes differ in asymptotic performance while most implementation details only change compute efficiency; stable recipes extrapolate from small runs, checked on a 100,000 GPU-hour run.")],
  "You can fit a three-parameter sigmoid (asymptote, midpoint, slope) in log-compute to the early part of an RL run's pass-rate curve and say whether a proposed recipe change moved the asymptote or only the efficiency.",
  [L("The Art of Scaling Reinforcement Learning Compute for LLMs", 2025, "https://arxiv.org/abs/2510.13786"), L("DeepSeek-R1 (the documented RL recipe whose compute is being scaled)", 2025, "https://arxiv.org/abs/2501.12948")],
  [("rl.rlvr-for-llms", "The thing being scaled: policy-gradient training on verifiable rewards."),
   ("scaling.law-fitting-procedure", "The sigmoid is fitted by the same non-linear least-squares procedure and validated by extrapolation."),
   ("scaling.compute-accounting", "The x-axis is GPU-hours covering generation plus updates, a different budget from pretraining FLOPs."),
   ("eval.benchmark-score-statistics", "The y-axis is a held-out pass rate, a bounded noisy estimate, which is why the curve saturates.")])

# ---------- level 3
N("scaling.parametric-loss-laws", "Parametric loss laws L(N, D)", "topic",
  "Closed-form models of validation loss as a function of parameters N and tokens D: Kaplan's form with an N-D interaction and Hoffmann's additive form L = E + A/N^alpha + B/D^beta, with E the irreducible loss.",
  "Compute-optimal allocation and the mixture laws are computed from this surface; without it there is nothing to minimise.",
  "current", "The power-law shape is the durable part. Which form is right (interaction versus additive) and the exponents are fitted and contested.",
  [w("survey", "Lists the forms in use: ratio laws in C, Kaplan's N-D interaction form, Hoffmann's additive form with irreducible error, and variants for MoE, sparsity and multiple modalities."),
   w("llama3", "Meta cites both Kaplan and Hoffmann as the basis of the laws it fits to size Llama 3.")],
  "You can write both functional forms, say what each term means physically (irreducible entropy, capacity-limited, data-limited), and show on a log-log plot where a pure power law bends because of E.",
  [L("Scaling Laws for Neural Language Models (Kaplan et al.)", 2020, "https://arxiv.org/abs/2001.08361"), L("Training Compute-Optimal Large Language Models, Approach 3", 2022, "https://arxiv.org/abs/2203.15556")],
  [("ml.next-token-cross-entropy-objective", "L is the held-out next-token cross-entropy; E is the entropy of text the model cannot reduce."),
   ("math.calculus.exponentials-logarithms", "Power laws are straight lines in log-log space; the exponents are slopes."),
   ("scaling.compute-accounting", "N and D must be defined (which parameters, which tokens) before the form means anything."),
   ("ml.supervised-learning-generalisation", "The law is about validation loss; the two terms are the capacity-limited and data-limited regimes.")])

N("scaling.law-fitting-procedure", "Fitting and validating a scaling law", "topic",
  "The procedure from run table to law: choose the functional form, minimise a robust loss on log-loss with a quasi-Newton optimiser from many initialisations, bootstrap the uncertainty, and validate by predicting held-out larger runs.",
  "Every extended law (hyperparameters, mixtures, sparsity, RL) and every replication dispute depends on how the fit is done.",
  "contested", "Disputed practice: log-transform plus linear regression is common and advised against by the 2025 survey; results depend on initialisation, loss and which checkpoints are used.",
  [w("survey", "BFGS and L-BFGS are the usual optimisers; Hoffmann et al. used Huber loss on log-loss and the last 15% of checkpoints; most papers do not validate the fitted law; log-linear regression changes the error distribution."),
   w("epoch", "A refit from extracted data shows the published parametric fit can be checked and found wanting by anyone who repeats the procedure.")],
  "You can fit L = E + A/N^alpha + B/D^beta to a run table with Huber loss in log space from a grid of initialisations, report bootstrap intervals for alpha and beta, and test the law on runs larger than any used in the fit.",
  [SURV, CS336],
  [("math.stats.nonlinear-regression-robust-loss", "The law is non-linear in its parameters and the run table has outliers."),
   ("math.stats.bootstrap-resampling", "Exponent uncertainty is obtained by resampling runs."),
   ("scaling.isoflop-sweep-design", "The fit can only be as good as the grid of runs that feeds it."),
   ("cs.programming.python", "The fit is a short script (NumPy/SciPy); 19 of 42 surveyed papers released such code.")])

N("scaling.loss-to-capability", "From loss to downstream capability", "topic",
  "The link between pretraining loss (what laws predict) and benchmark or agentic capability (what labs want), handled by a two-stage fit or by fitting the metric directly.",
  "Validity of every planning claim depends on it: a run is sized for a capability target, but the law is in nats per token.",
  "contested", "Disputed: Lourie et al. (2025) find downstream scaling fits a linear law in only 39% of cases and can reverse with the validation corpus; Krajewski et al. (2025) claim a direct power law in log accuracy works at fixed tokens-per-parameter.",
  [w("llama3", "Notes existing laws predict only next-token loss and can be noisy; uses a two-stage method that first correlates compute-optimal models' negative log-likelihood on downstream tasks with FLOPs, then maps it to benchmark accuracy using scaling-law models and older, higher-compute models."),
   w("lourie", "Meta-analysis: close fit to linear scaling laws in 39% of cases; the choice of validation corpus can reverse which pretraining setup looks better."),
   w("krajewski", "Argues the two-stage route is unnecessary and models benchmark performance directly from training budget.")],
  "You can take loss and benchmark accuracy from a model family, fit the loss-to-accuracy map, and state with evidence whether the map is stable enough to extrapolate one model size up.",
  [L("Scaling Laws Are Unreliable for Downstream Tasks: A Reality Check", 2025, "https://arxiv.org/abs/2507.00885"), L("The Llama 3 Herd of Models, section 3.2.1", 2024, "https://arxiv.org/abs/2407.21783")],
  [("scaling.parametric-loss-laws", "Stage one of the two-stage method is the loss law."),
   ("eval.benchmark-score-statistics", "Stage two regresses a noisy bounded benchmark score."),
   ("math.stats.regression", "The loss-to-accuracy map is a fitted regression (often sigmoidal or linear in a transformed scale).")])

N("scaling.compute-accounting", "Compute and parameter accounting (FLOPs, 6ND, GPU-hours)", "topic",
  "Counting a transformer's parameters and the floating-point operations of training: about 6 FLOPs per parameter per token (forward 2, backward 4), which parameters to include (embeddings, unembedding), and conversion to GPU-hours.",
  "It defines the axes N and C of every law and the budget constraint of the allocation problem; miscounting is a documented cause of conflicting laws.",
  "current", "C≈6ND is a convention with known gaps: embeddings, last-layer cost, long context, and MoE (active versus total).",
  [w("survey", "Excluding embedding parameters from N changes the fit substantially (Porian); long-context models add cost C=6ND misses, hence 'non-embedding FLOPs per token' (Bi et al., 2024)."),
   w("dsv3", "DeepSeek-V3 reports 14.8T training tokens and 2.664M H800 GPU-hours for pretraining: the budget stated in hardware units rather than FLOPs.")],
  "You can count the parameters of a given transformer configuration by hand, estimate training FLOPs for a token budget, convert to GPU-hours for a stated accelerator and utilisation, and say how much the estimate changes if embeddings are excluded.",
  [CS336, L("Training Compute-Optimal Large Language Models, appendix on FLOP computation", 2022, "https://arxiv.org/abs/2203.15556")],
  [("arch.transformer-block", "Parameter and FLOP counts are sums over attention and MLP weight matrices per layer."),
   ("math.linalg.matrix-multiplication", "The cost model is the cost of matrix multiplies: 2 FLOPs per weight per token forward."),
   ("data.tokenisation", "D is measured in tokens; the tokeniser fixes how much text a token is."),
   ("cs.algorithms-complexity", "Counting operations as a function of size is operation-count analysis.")])

N("scaling.isoflop-sweep-design", "Small-scale sweep design (IsoFLOP grids)", "topic",
  "Designing the grid of cheap training runs that feeds a law: several compute budgets, several model sizes per budget, each run tuned and trained to a comparable point, with checkpoints chosen deliberately.",
  "Allocation, hyperparameter laws and the fit itself all consume this grid; extrapolating by orders of magnitude makes its design decisive.",
  "current", "Open practice questions: how many runs, how small is too small, final versus intermediate checkpoints.",
  [w("llama3", "Scaling-law runs start at 6e18 FLOPs, with the minimum of each IsoFLOP curve taken as the compute-optimal model for that budget, then extrapolated to 3.8e25."),
   w("survey", "Only 13 of 51 papers train any model above 2B parameters; checkpoint choice (final only, last 15%, interpolated to target FLOPs) varies and affects the fit.")],
  "You can plan a sweep for a stated GPU budget (budgets, sizes, tokens, tuning per run), run it on a small corpus, and plot IsoFLOP curves with a located minimum for each budget.",
  [CS336, L("Resolving Discrepancies in Compute-Optimal Scaling of Language Models (experimental setup)", 2024, "https://arxiv.org/abs/2406.19146")],
  [("scaling.compute-accounting", "Runs are placed on constant-FLOP lines."),
   ("opt.adamw", "Each run must be near its own optimum; untuned small runs bias the law."),
   ("ml.supervised-learning-generalisation", "The measured quantity is held-out loss on a fixed validation set."),
   ("cs.programming.pytorch-autodiff", "The sweep is dozens of real training runs.")])

N("math.stats.nonlinear-regression-robust-loss", "Non-linear least squares with robust losses", "topic",
  "Fitting parameters of a model that is non-linear in them by minimising squared, absolute or Huber error with an iterative optimiser (BFGS, L-BFGS, Levenberg-Marquardt); non-convex, so sensitive to initialisation.",
  "scaling.law-fitting-procedure needs it: E, A, B, alpha, beta enter non-linearly, and a few bad runs must not dominate.",
  "stable-foundation", "Textbook numerical optimisation and robust statistics (Huber 1964); the application to scaling laws is where practice varies.",
  [w("survey", "Scaling-law fits use BFGS or L-BFGS with MAE, MSE or Huber loss; initialisation is by grid search, best grid point, random sampling or reuse of earlier coefficients, and over half of papers do not say which.")],
  "You can implement a Huber-loss fit of a five-parameter law with scipy.optimize from 500 initialisations and show how many distinct local minima the fit lands in.",
  [L("Numerical Optimization, 2nd ed. (Nocedal and Wright), chapters 6 and 10", 2006, "https://link.springer.com/book/10.1007/978-0-387-40065-5"), L("SciPy optimize documentation (least_squares, minimize)", 2025, "https://docs.scipy.org/doc/scipy/reference/optimize.html")],
  [("math.stats.regression", "Generalises linear least squares."),
   ("math.opt.gradient-descent-sgd", "The fit is an iterative gradient-based minimisation; quasi-Newton methods refine the same idea."),
   ("math.numerics.floating-point", "Fitting in log space needs a stable log-sum-exp; naive evaluation overflows or loses precision."),
   ("math.stats.estimation-mle", "Choosing squared versus Huber loss is choosing a noise model for the residuals.")])

N("math.stats.bootstrap-resampling", "Bootstrap resampling", "topic",
  "Estimating the sampling distribution of a statistic by refitting on datasets resampled with replacement from the observed one.",
  "scaling.law-fitting-procedure needs it for intervals on exponents when no closed-form standard error exists.",
  "stable-foundation", "Efron 1979; standard in undergraduate statistics.",
  [w("epoch", "The replication argues the published confidence intervals are implausibly narrow for the number of runs (the branch note records: over 600,000 experiments would be needed, against fewer than 500 likely run).")],
  "You can bootstrap the runs behind a fitted law, give a 90% interval for the predicted optimal model size at 100x the largest budget, and explain why the interval widens with extrapolation distance.",
  [L("Computer Age Statistical Inference (Efron and Hastie), chapters 10-11", 2016, "https://hastie.su.domains/CASI/"), ISL],
  [("math.stats.hypothesis-testing-ci", "The bootstrap is a way to build confidence intervals."),
   ("math.prob.random-variables-expectation", "Resampling treats the observed runs as draws from a distribution.")])

N("eval.benchmark-score-statistics", "Benchmark scores as statistical estimates", "topic",
  "Treating accuracy or pass rate as a sample mean over items with a standard error, bounded in [0,1], with variance from item sampling and from run-to-run randomness.",
  "scaling.loss-to-capability and scaling.rl-compute-scaling regress or fit curves to these scores; ignoring their noise and ceiling gives false laws.",
  "current", "Owned by B10 (evaluation); kept here only as the interface.",
  [w("scalerl", "The fitted quantity is a pass rate on held-out problems, modelled with a ceiling (asymptote) rather than an unbounded power law."),
   w("r1", "DeepSeek-R1 reports AIME 2024 pass@1 rising from 15.6% to 71.0% during RL, a curve of exactly this kind.")],
  "You can attach a standard error to a pass rate on n items, decide whether two points on a scaling curve differ beyond noise, and explain why accuracy near 0 or 1 cannot follow a power law.",
  [L("Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (Miller, Anthropic)", 2024, "https://arxiv.org/abs/2411.00640")],
  [("math.stats.hypothesis-testing-ci", "Score differences need intervals."),
   ("math.prob.random-variables-expectation", "A pass rate is the mean of Bernoulli outcomes.")])

# ---------- interfaces to other branches (kept shallow; owners B1-B4, B6)
N("ml.next-token-cross-entropy-objective", "Next-token cross-entropy objective", "topic",
  "Training loss of an autoregressive LM: average negative log-probability of each next token, in nats or bits per token.",
  "scaling.parametric-loss-laws needs it: it is the L in L(N,D), and its floor is the entropy of the text.",
  "current", "Owned by B1; the objective itself is settled.",
  [w("llama3", "The paper states existing scaling laws 'typically predict only next-token prediction loss' and works in negative log-likelihood.")],
  "You can compute the cross-entropy of a model on a token sequence by hand, convert it to perplexity and bits per byte, and explain why it cannot go below the source entropy.",
  [L("Speech and Language Processing, 3rd ed. draft (Jurafsky and Martin), chapters on n-gram and neural language models", 2025, "https://web.stanford.edu/~jurafsky/slp3/"), CS336],
  [("math.info.entropy-cross-entropy-kl", "The loss is a cross-entropy; the gap to the floor is a KL divergence."),
   ("ml.softmax-classification", "Each position is a softmax classification over the vocabulary."),
   ("math.stats.estimation-mle", "Minimising it is maximum likelihood.")])

N("arch.transformer-block", "Transformer block (decoder-only)", "topic",
  "Residual stack of self-attention and MLP sublayers with normalisation; the unit whose width, depth and head count determine N and FLOPs per token.",
  "scaling.compute-accounting needs the layout to count parameters and operations.",
  "current", "Owned by B2; only the counting view is needed here.",
  [w("kimi", "Kimi K2: 61 layers, hidden dimension 7168, 384 experts; these numbers are what parameter and FLOP counts are built from.")],
  "You can write the parameter count of a decoder-only transformer as a function of depth, width, MLP ratio and vocabulary size.",
  [L("Neural Networks: Zero to Hero (Karpathy), 'Let's build GPT'", 2023, "https://karpathy.ai/zero-to-hero.html"), CS336],
  [("ml.neural-nets-backprop", "A block is a differentiable composition trained by backprop; the backward pass is the 4 of the 6 FLOPs."),
   ("math.linalg.matrix-multiplication", "Attention and MLP are matrix products."),
   ("ml.softmax-classification", "Attention weights and the output layer are softmaxes.")])

N("arch.mixture-of-experts", "Mixture-of-experts layers", "topic",
  "MLP sublayer replaced by many expert MLPs with a router that activates the top-k per token, so total parameters far exceed active parameters.",
  "scaling.sparsity-moe-laws needs it: sparsity is the ratio the router creates.",
  "current", "Owned by B2.",
  [w("kimi", "1.04T total parameters with about 32B active: 384 experts, 8 active, 1 shared.")],
  "You can compute total parameters, active parameters and sparsity for a given expert count and top-k, and say which of the three drives memory, training FLOPs and loss.",
  [L("DeepSeek-V3 Technical Report, architecture section", 2024, "https://arxiv.org/abs/2412.19437"), L("Parameters vs FLOPs (background section)", 2025, "https://arxiv.org/abs/2501.12370")],
  [("arch.transformer-block", "MoE replaces the block's MLP."),
   ("ml.softmax-classification", "The router is a softmax/top-k gate over experts.")])

N("opt.adamw", "Adam and AdamW", "topic",
  "Adaptive optimiser using running first and second gradient moments (beta1, beta2) with decoupled weight decay.",
  "scaling.hyperparameter-laws and scaling.isoflop-sweep-design need it: its learning rate, betas and batch size are what must be tuned per run and what the laws predict.",
  "current", "Owned by B3. Still the default; Muon is the 2025 challenger (Kimi K2), and hyperparameter laws fitted for AdamW need not carry over.",
  [w("porian", "Tuning AdamW's beta2 matters at small batch sizes, and scale-dependent optimiser tuning is one of three causes of the Kaplan-Chinchilla gap.")],
  "You can implement AdamW from the update equations and show on a small model how the best learning rate moves when batch size or model width changes.",
  [L("Decoupled Weight Decay Regularization (Loshchilov and Hutter)", 2019, "https://arxiv.org/abs/1711.05101"), D2L],
  [("math.opt.gradient-descent-sgd", "AdamW is minibatch SGD with per-coordinate step scaling."),
   ("ml.neural-nets-backprop", "It consumes the gradients backprop produces.")])

N("opt.lr-schedules-warmup", "Learning-rate schedules and warmup", "topic",
  "Time-varying learning rate: linear warmup from near zero, then cosine or linear decay to the end of the run.",
  "scaling.validity-and-replication and scaling.hyperparameter-laws need it: a fixed warmup length is a large fraction of a short run, which biases small-budget points.",
  "current", "Owned by B3.",
  [w("porian", "Warmup duration is one of three factors behind the Kaplan-Chinchilla discrepancy; careful learning-rate decay is found not to be essential for the Chinchilla result.")],
  "You can show with two sweeps that a warmup fixed in steps, rather than as a fraction of the run, shifts the measured compute-optimal model size at small budgets.",
  [L("Resolving Discrepancies in Compute-Optimal Scaling of Language Models", 2024, "https://arxiv.org/abs/2406.19146"), D2L],
  [("opt.adamw", "The schedule multiplies AdamW's step size."),
   ("math.opt.gradient-descent-sgd", "Step size against noise and curvature is the underlying trade-off.")])

N("data.tokenisation", "Tokenisation (subword units)", "topic",
  "Mapping text to integer tokens (BPE and relatives); defines the unit in which D and the per-token loss are measured.",
  "scaling.compute-accounting and data.pretraining-mixtures need it: 15T tokens means nothing until the tokeniser is fixed, and losses under different tokenisers are not comparable per token.",
  "current", "Shared by B2 and B4. Byte-level alternatives claim better scaling (Byte Latent Transformer, 2024); not independently replicated per the branch note.",
  [w("dsv3", "Frontier budgets are stated in tokens: 14.8T (DeepSeek-V3), 15.5T (Kimi K2), 15.6T (Llama 3 405B).")],
  "You can train a BPE tokeniser on a small corpus, report bytes per token, and convert a per-token loss to bits per byte so two tokenisers can be compared.",
  [CS336, L("Neural Networks: Zero to Hero (Karpathy), 'Let's build the GPT Tokenizer'", 2024, "https://karpathy.ai/zero-to-hero.html")],
  [("cs.programming.python", "BPE training is a short program over byte pairs."),
   ("cs.algorithms-complexity", "Efficient merging and encoding are algorithmic questions.")])

N("data.pretraining-mixtures", "Pretraining data mixtures", "topic",
  "The proportions in which domains (web, code, maths, multilingual, synthetic) are sampled during pretraining.",
  "scaling.data-mixture-and-constrained-laws needs it: the domain weights are the law's inputs.",
  "current", "Owned by B4.",
  [w("llama3", "Meta selects the pretraining data mix with scaling-law experiments, using the same method as for model size.")],
  "You can build a sampler that mixes three corpora at given weights by tokens and measure per-domain validation loss as the weights change.",
  [L("The Llama 3 Herd of Models, pretraining data section", 2024, "https://arxiv.org/abs/2407.21783"), L("Data Mixing Laws", 2024, "https://arxiv.org/abs/2403.16952")],
  [("data.tokenisation", "Mixture weights are defined over tokens."),
   ("math.prob.distributions", "A mixture is a categorical sampling distribution over sources."),
   ("ml.supervised-learning-generalisation", "The effect of a mix is read from held-out loss per domain.")])

N("rl.rlvr-for-llms", "RL with verifiable rewards for LLMs", "topic",
  "Policy-gradient fine-tuning in which the model generates solutions, an automatic checker assigns reward, and the policy is updated (GRPO and relatives).",
  "scaling.rl-compute-scaling needs it: it is the process whose compute is being scaled, and its cost structure (generation plus updates) sets the x-axis.",
  "current", "Owned by B6. Contested there: whether it adds reasoning ability or sharpens what the base model has.",
  [w("r1", "GRPO with a group-of-samples baseline, no critic, rule-based rewards; R1-Zero's AIME 2024 pass@1 rose from 15.6% to 71.0%.")],
  "You can implement a minimal group-baseline policy-gradient loop on a small model with an exact-match checker and plot pass rate against GPU-hours.",
  [L("DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning", 2025, "https://arxiv.org/abs/2501.12948"), L("The Art of Scaling Reinforcement Learning Compute for LLMs", 2025, "https://arxiv.org/abs/2510.13786")],
  [("rl.policy-gradient", "GRPO is a policy-gradient estimator with a group baseline."),
   ("ml.next-token-cross-entropy-objective", "The policy is the LM; its log-probabilities are the terms the gradient weights.")])

N("rl.policy-gradient", "Policy-gradient methods", "topic",
  "Estimating the gradient of expected return as an expectation of reward-weighted log-probability gradients (REINFORCE), with baselines to reduce variance.",
  "rl.rlvr-for-llms needs it as its update rule.",
  "stable-foundation", "Williams 1992; Sutton and Barto chapter 13.",
  [w("r1", "DeepSeek-R1's GRPO is a policy-gradient method that replaces the learned critic with the mean reward of a group of samples.")],
  "You can derive the REINFORCE estimator from the definition of expected return and show numerically that subtracting a baseline lowers variance without bias.",
  [SB, L("OpenAI Spinning Up: Intro to Policy Optimization", 2018, "https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html")],
  [("rl.mdp-bellman", "Return, policy and trajectory are defined in the MDP framework."),
   ("math.prob.random-variables-expectation", "The estimator is an expectation over sampled trajectories."),
   ("math.calculus.multivariable-gradients", "It is a gradient with respect to policy parameters.")])

N("rl.mdp-bellman", "Markov decision processes and returns", "topic",
  "States, actions, transition probabilities, rewards and discounted return; value functions satisfy the Bellman equations.",
  "rl.policy-gradient needs it for the definition of the objective being differentiated.",
  "stable-foundation", "Bellman 1957; standard in undergraduate AI courses.",
  [w("scalerl", "RL training of LLMs is framed as policy optimisation over generated trajectories with task rewards.", "memory")],
  "You can formalise 'generate a solution, get 1 if the checker passes' as an episodic MDP and compute the expected return of a given policy on a toy case.",
  [SB],
  [("math.prob.random-variables-expectation", "Return is an expectation."),
   ("math.prob.conditional-bayes", "Transitions and policies are conditional distributions.")])

N("ml.supervised-learning-generalisation", "Supervised learning and generalisation", "topic",
  "Fitting on a training set and measuring on held-out data; under- and over-fitting; error as a function of model capacity and sample size.",
  "scaling.parametric-loss-laws and scaling.isoflop-sweep-design need it: the laws describe held-out loss, and their two terms are the capacity-limited and data-limited regimes.",
  "stable-foundation", "The practice is settled; the theory of why over-parameterised models generalise is contested (B1).",
  [w("kimi", "Kimi K2 reports that higher sparsity lowered both training and validation loss, the held-out check that the gain is not memorisation.")],
  "You can plot training and validation loss against model size and data size on a small task and identify which regime each point is in.",
  [ISL, D2L],
  [("math.stats.regression", "Regression is the first complete example of fit, residual and held-out error."),
   ("math.prob.random-variables-expectation", "Generalisation error is an expected loss over the data distribution.")])

N("ml.neural-nets-backprop", "Neural networks and backpropagation", "topic",
  "Layered differentiable functions trained by computing gradients with reverse-mode differentiation.",
  "arch.transformer-block and opt.adamw need it; for accounting, the backward pass costs about twice the forward pass, giving the 6 in 6ND.",
  "stable-foundation", "Rumelhart, Hinton and Williams 1986; unchanged in principle.",
  [w("survey", "The standard compute estimate C≈6ND used across the surveyed papers assumes one forward and one backward pass per token.")],
  "You can implement backprop for a two-layer MLP without autograd and count forward and backward FLOPs per example.",
  [L("Neural Networks: Zero to Hero (Karpathy), micrograd and makemore", 2022, "https://karpathy.ai/zero-to-hero.html"), D2L],
  [("math.calculus.chain-rule", "Backprop is the chain rule applied layer by layer."),
   ("math.linalg.matrix-multiplication", "Layers are matrix products."),
   ("math.opt.gradient-descent-sgd", "Gradients exist to be used in a descent step.")])

N("ml.softmax-classification", "Softmax classification", "topic",
  "Turning a vector of scores into a probability distribution with the exponential-normalise map, trained with cross-entropy.",
  "ml.next-token-cross-entropy-objective, arch.transformer-block and arch.mixture-of-experts need it (output layer, attention weights, router).",
  "stable-foundation", "Multinomial logistic regression; decades old.",
  [w("porian", "The cost of the last (unembedding/softmax) layer is one of three factors behind the Kaplan-Chinchilla gap, since it is a large share of compute in small models.")],
  "You can derive the gradient of softmax cross-entropy and implement it without autograd.",
  [D2L, L("Speech and Language Processing, 3rd ed. draft, logistic regression chapter", 2025, "https://web.stanford.edu/~jurafsky/slp3/")],
  [("math.prob.distributions", "The output is a categorical distribution."),
   ("math.calculus.exponentials-logarithms", "Softmax and log-likelihood are exp and log."),
   ("math.linalg.vectors-dot-product", "Scores are dot products of features and class vectors.")])

N("cs.programming.pytorch-autodiff", "PyTorch and automatic differentiation", "topic",
  "Writing models as tensor programs whose gradients are computed automatically, and running training loops on accelerators.",
  "scaling.isoflop-sweep-design needs it: a sweep is dozens of real training runs.",
  "current", "PyTorch is the de facto research framework; JAX is the main alternative.",
  [w("cs336", "CS336 has students build and train a transformer LM in PyTorch and then fit a scaling law from training runs obtained through a training API.")],
  "You can write a training loop for a small transformer LM in PyTorch that logs validation loss against tokens seen, and launch it over a grid of sizes.",
  [L("PyTorch tutorials: Learn the Basics", 2025, "https://pytorch.org/tutorials/beginner/basics/intro.html"), CS336],
  [("cs.programming.python", "PyTorch is a Python library."),
   ("math.calculus.chain-rule", "Autodiff mechanises the chain rule.")])

N("math.opt.gradient-descent-sgd", "Gradient descent and SGD", "topic",
  "Iteratively stepping against the gradient, with minibatch estimates; step size and batch size trade off noise and progress.",
  "opt.adamw, opt.lr-schedules-warmup and the non-linear fit need it as the base algorithm.",
  "stable-foundation", "Robbins and Monro 1951; core of every training run.",
  [w("steplaw", "The optimal learning rate and batch size, the two knobs of minibatch gradient descent, follow power laws in N and D.")],
  "You can implement minibatch SGD on linear regression and show how the largest stable learning rate changes with batch size.",
  [MML, L("Convex Optimization (Boyd and Vandenberghe), chapter 9", 2004, "https://web.stanford.edu/~boyd/cvxbook/")],
  [("math.calculus.multivariable-gradients", "The step direction is the gradient."),
   ("math.prob.random-variables-expectation", "A minibatch gradient is an unbiased estimate of the full gradient.")])

N("math.info.entropy-cross-entropy-kl", "Entropy, cross-entropy and KL divergence", "topic",
  "Entropy as the minimum expected code length of a source; cross-entropy as the code length under a model; KL as the excess.",
  "ml.next-token-cross-entropy-objective needs it: the irreducible term E in the law is an entropy and the reducible part is a KL divergence.",
  "stable-foundation", "Shannon 1948.",
  [w("survey", "Hoffmann's additive form has an explicit irreducible-error term E, the loss floor that remains with unlimited parameters and data.")],
  "You can compute entropy, cross-entropy and KL for two small distributions and prove cross-entropy = entropy + KL.",
  [L("Information Theory, Inference, and Learning Algorithms (MacKay), chapters 2 and 4", 2003, "https://www.inference.org.uk/mackay/itila/"), MML],
  [("math.prob.random-variables-expectation", "All three are expectations of log-probabilities."),
   ("math.calculus.exponentials-logarithms", "Defined with logarithms; nats versus bits is a change of base.")])

N("math.stats.estimation-mle", "Estimation and maximum likelihood", "topic",
  "Choosing parameters that maximise the probability of the observed data; estimators have bias and variance.",
  "Needed by the LM objective (training is MLE) and by the non-linear fit (a squared or Huber loss is a likelihood choice).",
  "stable-foundation", "Fisher, 1920s.",
  [w("llama3", "Llama 3's scaling analysis is carried out in negative log-likelihood, the quantity maximum likelihood minimises.")],
  "You can derive the MLE for a Gaussian mean and variance and show that least squares is MLE under Gaussian noise.",
  [STAT110, ISL],
  [("math.prob.distributions", "A likelihood is a distribution viewed as a function of its parameters."),
   ("math.calculus.derivatives", "The maximum is found by setting a derivative to zero.")])

N("math.stats.regression", "Linear regression and least squares", "topic",
  "Fitting a linear model by minimising squared residuals; slopes, intercepts, residual analysis.",
  "Needed by the fit (log-log regression gives the first estimate of an exponent), by loss-to-capability maps, and by generalisation.",
  "stable-foundation", "Gauss and Legendre; its naive use on log-transformed loss is what the 2025 survey advises against.",
  [w("survey", "Many scaling-law papers take logs and run linear regression; the survey advises against it because the transform changes the error distribution.")],
  "You can fit a line to log-loss versus log-parameters, read the exponent off the slope, and show with residuals where the pure power law fails.",
  [ISL, MML],
  [("math.linalg.vectors-dot-product", "The model is a dot product; the solution is a projection."),
   ("math.calculus.derivatives", "Normal equations come from setting the derivative of squared error to zero."),
   ("math.prob.random-variables-expectation", "Residuals are modelled as random noise.")])

N("math.stats.hypothesis-testing-ci", "Confidence intervals and hypothesis tests", "topic",
  "Quantifying how far an estimate could be from the truth given sampling noise; standard errors, intervals, tests.",
  "Needed to judge whether two fitted exponents or two benchmark points really differ; central to the Chinchilla replication dispute.",
  "stable-foundation", "Neyman and Pearson, 1930s.",
  [w("epoch", "A core finding is that the published confidence intervals on the Chinchilla parameters are implausibly narrow.")],
  "You can compute a 95% interval for a mean and for a pass rate, and state what the interval does and does not claim.",
  [ISL, STAT110],
  [("math.prob.distributions", "Intervals come from the sampling distribution of the estimator."),
   ("math.prob.random-variables-expectation", "Standard error is the standard deviation of an estimator.")])

# ---------- foundations
def F(id, name, definition, why, world, check, learn):
    N(id, name, "foundation", definition, why, "stable-foundation", "Standard undergraduate topic, settled for well over 10 years.", world, check, learn)
MIT1801 = L("MIT OCW 18.01SC Single Variable Calculus", 2010, "https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/")
MIT1802 = L("MIT OCW 18.02SC Multivariable Calculus", 2010, "https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/")
MIT1806 = L("MIT OCW 18.06SC Linear Algebra (Strang)", 2011, "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/")
F("math.calculus.exponentials-logarithms", "Exponentials, logarithms and power laws",
  "Properties of exp, log and x^a; a power law y = a·x^b is a straight line of slope b on log-log axes.",
  "Parametric loss laws are power laws; softmax and entropy are built from exp and log.",
  [w("survey", "Most of the 45 papers that quantify a scaling law report a power-law form.")],
  "You can turn y = a·x^b into a line by taking logs, read a and b from two points, and say what a slope of -0.3 means for a 10x increase in x.", [MIT1801])
F("math.calculus.derivatives", "Derivatives",
  "Rate of change of a function; rules for sums, products, powers; stationary points.",
  "MLE, least squares and the allocation optimum are all found by setting derivatives to zero.",
  [w("chinchilla", "The compute-optimal N and D are the stationary point of the fitted loss along the compute constraint.")],
  "You can differentiate A/N^alpha + B·(6N/C)^beta with respect to N and solve for the minimum.", [MIT1801])
F("math.calculus.chain-rule", "Chain rule",
  "Derivative of a composition is the product of derivatives.",
  "Backpropagation and automatic differentiation are the chain rule applied systematically.",
  [w("cs336", "Every run in a scaling sweep is trained by reverse-mode differentiation in PyTorch.")],
  "You can differentiate a three-function composition by hand and match a numerical finite-difference check.", [MIT1801])
F("math.calculus.multivariable-gradients", "Partial derivatives and gradients",
  "Derivatives of functions of several variables; the gradient points in the direction of steepest increase.",
  "Gradient descent, policy gradients and the two-variable loss surface L(N,D) need it.",
  [w("r1", "RL post-training updates billions of parameters along an estimated gradient of expected reward.")],
  "You can compute the gradient of L(N,D) = E + A/N^alpha + B/D^beta and sketch its contour lines.", [MIT1802, MML])
F("math.opt.constrained-optimisation-lagrange", "Constrained optimisation (substitution and Lagrange multipliers)",
  "Minimising a function subject to an equality constraint, by eliminating a variable or by a Lagrange multiplier.",
  "Compute-optimal allocation is 'minimise L(N,D) subject to 6ND = C'.",
  [w("llama3", "Meta picks the model size that is approximately compute-optimal for a fixed budget of 3.8e25 FLOPs: a constrained minimum.")],
  "You can solve min A/N^alpha + B/D^beta subject to 6ND = C with a Lagrange multiplier and obtain N_opt proportional to C^(beta/(alpha+beta)).", [MIT1802])
F("math.linalg.vectors-dot-product", "Vectors and dot products",
  "Vectors, linear combinations, dot product and length.",
  "Scores in softmax classification and predictions in regression are dot products.",
  [w("kimi", "Kimi K2's hidden state is a 7168-dimensional vector; every layer acts on it with dot products.")],
  "You can compute a dot product, a norm and the angle between two vectors by hand.", [MIT1806, MML])
F("math.linalg.matrix-multiplication", "Matrix multiplication",
  "Composition of linear maps; an m×n by n×p product costs about 2·m·n·p floating-point operations.",
  "Parameter and FLOP counting reduce to the sizes and costs of matrix products.",
  [w("survey", "The C≈6ND convention counts roughly 2 FLOPs per parameter per token forward and 4 backward, the cost of matrix products.")],
  "You can multiply two matrices by hand and state the operation count for multiplying a d×d weight matrix into a batch of b vectors.", [MIT1806])
F("math.prob.random-variables-expectation", "Random variables and expectation",
  "Random variables, expectation, variance, independence, law of large numbers.",
  "Losses, minibatch gradients, returns and benchmark scores are all expectations estimated from samples.",
  [w("scalerl", "Reported RL performance is a mean pass rate over held-out problems, an estimated expectation.")],
  "You can compute the mean and variance of a Bernoulli pass rate over n items and say how the standard error shrinks with n.", [STAT110])
F("math.prob.distributions", "Probability distributions",
  "Bernoulli, categorical, Gaussian and their parameters; sampling from a distribution.",
  "A language model outputs a categorical distribution; a data mixture is one; noise models for fits are distributions.",
  [w("shukor", "Domain weights in a data mixture form a categorical distribution that the fitted law takes as input.")],
  "You can sample from a categorical distribution and write the likelihood of observed counts.", [STAT110])
F("math.prob.conditional-bayes", "Conditional probability and Bayes' rule",
  "Probability of an event given another; chain rule of probability; Bayes' rule.",
  "MDP transitions and policies are conditional distributions; an autoregressive LM factorises text by the chain rule.",
  [w("r1", "The policy trained by RL is the model's conditional distribution over the next token given the context.")],
  "You can factor a joint probability of a three-token sequence into conditionals and apply Bayes' rule to a two-hypothesis example.", [STAT110])
F("math.numerics.floating-point", "Floating-point arithmetic",
  "IEEE 754 representation, rounding, overflow, cancellation; stable formulations such as log-sum-exp.",
  "Fitting laws in log space and evaluating exp of large exponents needs stable arithmetic.",
  [w("chinchilla", "The parametric fit minimises a Huber loss between a log-sum-exp of the three terms and the log of the observed loss; optimiser precision in this fit was part of the later replication discussion.")],
  "You can show a case where naive log(exp(a)+exp(b)) overflows and fix it with the log-sum-exp trick.",
  [L("What Every Computer Scientist Should Know About Floating-Point Arithmetic (Goldberg)", 1991, "https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html")])
F("cs.algorithms-complexity", "Algorithms and operation counting",
  "Counting the operations and memory an algorithm needs as a function of input size.",
  "FLOP accounting is operation counting; tokeniser training is an algorithmic problem.",
  [w("survey", "Long-context models add cost the 6ND approximation does not capture, because attention cost grows with sequence length.")],
  "You can give the operation count of self-attention and of an MLP layer as functions of sequence length and width.",
  [L("MIT OCW 6.006 Introduction to Algorithms", 2020, "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/")])
F("cs.programming.python", "Python programming",
  "Writing, running and debugging programs in Python with NumPy-style arrays.",
  "Fits, sweeps and tokenisers are Python programs.",
  [w("survey", "19 of 42 surveyed scaling-law papers released analysis code; the survey's own experiments and checklist assume the fit is a reproducible script.")],
  "You can load a CSV of runs, make a log-log plot and fit a line with NumPy.",
  [L("The Python Tutorial (official)", 2025, "https://docs.python.org/3/tutorial/")])

excluded = [
 {"name": "Kaplan's specific exponents and the '20 tokens per parameter' rule as facts", "reason": "Fitted, dataset-dependent and contested; taught inside scaling.validity-and-replication as examples, not as nodes."},
 {"name": "Inference-time compute scaling (voting, search, long thinking)", "reason": "A different resource axis with its own laws; owned by B6 (inference-time compute and search). Only training-side RL compute scaling is kept here."},
 {"name": "Inference-aware allocation as a separate node", "reason": "Merged into scaling.compute-optimal-allocation (Sardana et al.; Llama 3 over-trained small models)."},
 {"name": "Statistical-mechanics and kernel theories of why power laws arise", "reason": "No frontier report read relies on them; belongs to B1 if anywhere."},
 {"name": "Emergent abilities / phase transitions with scale", "reason": "Listed under B1 as contested (real versus metric artefact); not needed to fit or use a law."},
 {"name": "Scaling laws for LSTMs and CNNs; vision-only scaling studies", "reason": "Historical or off-goal; no current LLM node depends on them."},
 {"name": "Double descent", "reason": "Generalisation phenomenon owned by B1; frontier LM runs are single-pass and in the under-fitting regime, so the laws do not use it."},
 {"name": "Muon optimiser scaling", "reason": "Owned by B3; mentioned only as a caveat on AdamW-fitted hyperparameter laws."},
 {"name": "Quantisation- and precision-aware scaling laws", "reason": "Not researched in the branch note and not found in use in a frontier report; gap, see notes."},
 {"name": "Byte-level models 'scale better than tokens' claim", "reason": "Single-source claim without replication per the branch note; architecture question for B2."},
 {"name": "AI-forecasting uses of scaling laws (compute trends, time horizons)", "reason": "Measurement and forecasting, owned by B10."},
]

# ---------- checks, depth, write
ids = [n["id"] for n in nodes]; assert len(ids) == len(set(ids)), [i for i, c in collections.Counter(ids).items() if c > 1]
for p, d, r in edges: assert p in ids and d in ids, (p, d)
pre = collections.defaultdict(list)
for p, d, r in edges: pre[d].append(p)
depth = {"B5": 1}; q = ["B5"]
while q:
    x = q.pop(0)
    for p in pre[x]:
        if p not in depth: depth[p] = depth[x] + 1; q.append(p)
state = {}
def visit(x):
    assert state.get(x) != 1, "cycle at " + x
    if state.get(x) == 2: return
    state[x] = 1
    for p in pre[x]: visit(p)
    state[x] = 2
for i in ids: visit(i)
for n in nodes:
    assert n["id"] in depth, "unreachable " + n["id"]
    n["depth"] = depth[n["id"]]
    k = len(pre[n["id"]])
    if n["kind"] == "foundation": assert k == 0, n["id"]
    else: assert 2 <= k <= 6, (n["id"], k)
    assert n["in_the_world"] and n["learn_from"] and n["competence_check"].startswith("You can")
nodes.sort(key=lambda n: (n["depth"], n["kind"] == "foundation", n["id"]))
json.dump({"branch": "B5", "nodes": nodes, "edges": edges, "excluded": excluded}, open(OUT, "w"), indent=1, ensure_ascii=False)
tags = collections.Counter(wi["tag"] for n in nodes for wi in n["in_the_world"])
print(len(nodes), "nodes", len(edges), "edges", "foundations", sum(n["kind"] == "foundation" for n in nodes), "max depth", max(depth.values()), dict(tags))
print(collections.Counter(n["depth"] for n in nodes), collections.Counter(n["status"] for n in nodes))
