import json, collections, sys
OUT = "~/llm-learning-graph/research_notes/Recursive expansion/subgraph_B6.json"

# ---- sources: key -> (title, year, url, tag) ----
SRC = {
 "r1": ("DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (arXiv HTML v1)", 2025, "https://arxiv.org/html/2501.12948v1", "fetched"),
 "dsmath": ("DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models", 2024, "https://arxiv.org/abs/2402.03300", "fetched"),
 "dapo": ("DAPO: An Open-Source LLM Reinforcement Learning System at Scale", 2025, "https://arxiv.org/abs/2503.14476", "fetched"),
 "yue": ("Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?", 2025, "https://arxiv.org/abs/2504.13837", "fetched"),
 "scalerl": ("The Art of Scaling Reinforcement Learning Compute for LLMs", 2025, "https://arxiv.org/abs/2510.13786", "fetched"),
 "k15": ("Kimi k1.5: Scaling Reinforcement Learning with LLMs", 2025, "https://arxiv.org/abs/2501.12599", "fetched"),
 "dpo": ("Direct Preference Optimization: Your Language Model is Secretly a Reward Model", 2023, "https://arxiv.org/abs/2305.18290", "fetched"),
 "llama3": ("The Llama 3 Herd of Models (section 4, post-training)", 2024, "https://arxiv.org/html/2407.21783", "fetched"),
 "qwen3": ("Qwen3 Technical Report", 2025, "https://arxiv.org/abs/2505.09388", "fetched"),
 "metr": ("Recent Frontier Models Are Reward Hacking (METR)", 2025, "https://metr.org/blog/2025-06-05-recent-reward-hacking/", "fetched"),
 "baker": ("Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation", 2025, "https://arxiv.org/abs/2503.11926", "fetched"),
 "snell": ("Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters", 2024, "https://arxiv.org/abs/2408.03314", "fetched"),
 "cs224r": ("Stanford CS 224R Deep Reinforcement Learning, Spring 2026 schedule", 2026, "https://cs224r.stanford.edu/", "fetched"),
 "cs336": ("Stanford CS336 Language Modeling from Scratch, Spring 2026 schedule", 2026, "https://cs336.stanford.edu/", "fetched"),
 "composer2": ("Composer 2 Technical Report (Cursor Research)", 2026, "https://arxiv.org/abs/2603.24477", "fetched"),
 "lightman": ("Let's Verify Step by Step", 2023, "https://arxiv.org/abs/2305.20050", "fetched"),
 "selfcons": ("Self-Consistency Improves Chain of Thought Reasoning in Language Models", 2022, "https://arxiv.org/abs/2203.11171", "fetched"),
 "constitution": ("Claude's Constitution (Anthropic)", 2026, "https://www.anthropic.com/constitution", "fetched"),
 "spinup3": ("OpenAI Spinning Up, Part 3: Intro to Policy Optimization", 2018, "https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html", "fetched"),
 "casurvey": ("From Reasoning to Agentic: Credit Assignment in Reinforcement Learning for Large Language Models", 2026, "https://arxiv.org/abs/2604.09459", "fetched"),
 "alphaproof": ("Olympiad-Level Formal Mathematical Reasoning with Reinforcement Learning (Nature; Google Research page)", 2025, "https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/", "fetched"),
 "seeker": ("Training a Misaligned Reward Seeker (Anthropic Alignment Science Blog)", 2026, "https://alignment.anthropic.com/2026/reward-seeker/", "fetched"),
 "spurious": ("Spurious Rewards: Rethinking Training Signals in RLVR", 2025, "https://arxiv.org/abs/2506.10947", "fetched"),
 "o1": ("Learning to reason with LLMs (OpenAI)", 2024, "https://openai.com/index/learning-to-reason-with-llms/", "fetched"),
 "cs336a5": ("CS336 Assignment 5: Alignment and Reasoning RL (handout and repo)", 2025, "https://github.com/stanford-cs336/assignment5-alignment", "snippet"),
 "hcapo": ("Hindsight Credit Assignment for Long-Horizon LLM Agents", 2026, "https://arxiv.org/abs/2603.08754", "snippet"),
 # memory-tagged (canonical, not re-opened in this session)
 "ppo": ("Proximal Policy Optimization Algorithms", 2017, "https://arxiv.org/abs/1707.06347", "memory"),
 "gae": ("High-Dimensional Continuous Control Using Generalized Advantage Estimation", 2015, "https://arxiv.org/abs/1506.02438", "memory"),
 "instructgpt": ("Training language models to follow instructions with human feedback", 2022, "https://arxiv.org/abs/2203.02155", "memory"),
 "cai": ("Constitutional AI: Harmlessness from AI Feedback", 2022, "https://arxiv.org/abs/2212.08073", "memory"),
 "hinton": ("Distilling the Knowledge in a Neural Network", 2015, "https://arxiv.org/abs/1503.02531", "memory"),
 "sb": ("Sutton & Barto, Reinforcement Learning: An Introduction, 2nd ed.", 2018, "http://incompleteideas.net/book/the-book-2nd.html", "memory"),
 "cotpower": ("The Expressive Power of Transformers with Chain of Thought (Merrill & Sabharwal)", 2023, "https://arxiv.org/abs/2310.07923", "memory"),
 "errorbars": ("Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations", 2024, "https://arxiv.org/abs/2411.00640", "memory"),
 "judge": ("Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", 2023, "https://arxiv.org/abs/2306.05685", "memory"),
 "levine": ("Reinforcement Learning and Control as Probabilistic Inference: Tutorial and Review", 2018, "https://arxiv.org/abs/1805.00909", "memory"),
 "cs285": ("Berkeley CS 285 Deep Reinforcement Learning", 2023, "https://rail.eecs.berkeley.edu/deeprlcourse/", "memory"),
 "tpil": ("Theorem Proving in Lean 4", 2024, "https://lean-lang.org/theorem_proving_in_lean4/", "memory"),
 "mil": ("Mathematics in Lean", 2024, "https://leanprover-community.github.io/mathematics_in_lean/", "memory"),
 "mml": ("Deisenroth, Faisal, Ong: Mathematics for Machine Learning", 2020, "https://mml-book.github.io/", "memory"),
 "stat110": ("Harvard Stat 110: Probability (Blitzstein)", 2019, "https://projects.iq.harvard.edu/stat110", "memory"),
 "islr": ("James et al., An Introduction to Statistical Learning (2nd ed. / Python ed.)", 2023, "https://www.statlearning.com/", "memory"),
 "mackay": ("MacKay, Information Theory, Inference, and Learning Algorithms", 2003, "https://www.inference.org.uk/itprnn/book.pdf", "memory"),
 "boyd": ("Boyd & Vandenberghe, Convex Optimization", 2004, "https://web.stanford.edu/~boyd/cvxbook/", "memory"),
 "mit6006": ("MIT 6.006 Introduction to Algorithms", 2020, "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/", "memory"),
 "pytut": ("The Python Tutorial", 2026, "https://docs.python.org/3/tutorial/", "memory"),
 "autograd": ("PyTorch tutorial: Automatic Differentiation with torch.autograd", 2025, "https://pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html", "memory"),
 "karpathy": ("Karpathy, Neural Networks: Zero to Hero", 2023, "https://karpathy.ai/zero-to-hero.html", "memory"),
 "csapp": ("Bryant & O'Hallaron, Computer Systems: A Programmer's Perspective", 2015, "https://csapp.cs.cmu.edu/", "memory"),
 "ostep": ("Arpaci-Dusseau, Operating Systems: Three Easy Pieces", 2023, "https://pages.cs.wisc.edu/~remzi/OSTEP/", "memory"),
 "swegoogle": ("Software Engineering at Google, chapters 11-14 (testing)", 2020, "https://abseil.io/resources/swe-book", "memory"),
 "cs161": ("Berkeley CS 161 Computer Security textbook", 2025, "https://textbook.cs161.org/", "memory"),
 "cs229": ("Stanford CS229 lecture notes", 2023, "https://cs229.stanford.edu/main_notes.pdf", "memory"),
 "udl": ("Prince, Understanding Deep Learning", 2023, "https://udlbook.github.io/udlbook/", "memory"),
 "bandits": ("Lattimore & Szepesvari, Bandit Algorithms", 2020, "https://tor-lattimore.com/downloads/book/book.pdf", "memory"),
 "owen": ("Owen, Monte Carlo theory, methods and examples (ch. 9 importance sampling)", 2013, "https://artowen.su.domains/mc/", "memory"),
 "alphazero": ("A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play (AlphaZero)", 2018, "https://www.science.org/doi/10.1126/science.aar6404", "memory"),
 "kumar": ("LLM Post-Training: A Deep Dive into Reasoning Large Language Models", 2025, "https://arxiv.org/abs/2502.21321", "memory"),
 "zhang": ("A Survey of Reinforcement Learning for Large Reasoning Models", 2025, "https://arxiv.org/abs/2509.08827", "memory"),
 "verl": ("verl: Volcano Engine Reinforcement Learning for LLMs (repository)", 2025, "https://github.com/volcengine/verl", "memory"),
 "sipser": ("Sipser, Introduction to the Theory of Computation (3rd ed.)", 2012, "https://math.mit.edu/~sipser/book.html", "memory"),
 "strang": ("MIT 18.06SC Linear Algebra (Strang)", 2011, "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/", "memory"),
 "mit1802": ("MIT 18.02SC Multivariable Calculus", 2010, "https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/", "memory"),
 "pmpp": ("Stanford CS336 lectures 5-8: GPUs, kernels, parallelism", 2026, "https://cs336.stanford.edu/", "fetched"),
}
def W(claim, key):
    t, y, u, tag = SRC[key]
    return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag}
def L(*keys):
    return [{"title": SRC[k][0], "year": SRC[k][1], "url": SRC[k][2]} for k in keys]

N = []   # nodes
E = []   # edges
def node(id, name, kind, definition, why, status, note, world, check, learn, needs=None):
    N.append({"id": id, "name": name, "kind": kind, "depth": None, "definition": definition,
              "why_needed": why, "status": status, "status_note": note, "in_the_world": world,
              "competence_check": check, "learn_from": learn})
    for p, reason in (needs or {}).items():
        E.append([p, id, reason])

# ============ LEVEL 1 ============
node("B6", "Post-training and RL", "topic",
 "Turning a pretrained base model into an assistant and a reasoner: supervised fine-tuning, preference optimisation, RL on checkable tasks, the specification of the reward, and compute spent at inference.",
 "Level-1 branch of ROOT: the labs' own accounts attribute the 2024-2026 maths/code jump to RL on verifiable tasks plus inference compute.",
 "current", "Two disputes carried: whether RLVR adds ability or sharpens what the base already had, and whether reward specification is its own branch.",
 [W("R1-Zero raises AIME 2024 pass@1 from about 15.6% to 71.0% with rule-based rewards and GRPO, 86.7% with 64-sample majority voting.", "r1"),
  W("o1 'consistently improves with more reinforcement learning (train-time compute) and with more time spent thinking (test-time compute)'.", "o1"),
  W("CS336 Spring 2026 gives post-training three lectures (SFT/RLHF, RLVR, alignment) and assignment 5.", "cs336")],
 "You can read the DeepSeek-R1 report and say, for each of its four stages, which loss is optimised, where the training signal comes from, and how that signal could fail.",
 L("cs336", "kumar"),
 {"pt.sft-instruction-tuning": "Every published pipeline starts and consolidates with SFT (R1 stages 1 and 3; Llama 3 each round).",
  "pt.distillation": "How RL- or search-found behaviour is written back into weights and into small models.",
  "pt.preference-optimisation": "Produces the assistant character (helpfulness, tone, refusals); still the last stage of R1 and the core of Llama 3.",
  "pt.rlvr": "The ingredient the labs name for long self-correcting reasoning and the maths/code jump.",
  "pt.reward-specification": "Determines what the optimiser actually optimises and how it fails (reward hacking).",
  "pt.inference-time-compute": "Second scaling axis; training-time RL amortises the search done here."})

# ============ LEVEL 2 ============
node("pt.sft-instruction-tuning", "Supervised fine-tuning and instruction tuning", "topic",
 "Continuing next-token cross-entropy training on prompt/response demonstrations, with the loss masked to the response tokens and a chat template marking roles.",
 "B6: SFT is the cold start before RL and the consolidation step after it; distillation and expert iteration are SFT with a different data source.",
 "current", "Method is settled; what data to put in it is the active part.",
 [W("Llama 3 finetunes 'using a standard cross entropy loss on the target tokens' with prompt tokens masked, lr 1e-5, 8.5K-9K steps for the largest models.", "llama3"),
  W("R1 cold-starts RL by fine-tuning DeepSeek-V3-Base on thousands of long chain-of-thought examples.", "r1")],
 "You can fine-tune a small causal LM on prompt/response pairs with the loss masked to response tokens, and show the effect of the mask and of the chat template on held-out loss.",
 L("cs336", "cs336a5"),
 {"lm.autoregressive-transformer-lm": "SFT continues the same next-token objective on the pretrained network.",
  "opt.adamw-finetuning": "Fine-tuning is a short low-learning-rate optimiser run; rate and steps decide forgetting versus fit.",
  "math.info.entropy-cross-entropy-kl": "The SFT loss is token-level cross-entropy.",
  "cs.programming.pytorch-autodiff": "Loss masking and batching are implemented directly in the training loop."})

node("pt.distillation", "Distillation and self-distillation", "topic",
 "Training a student on a teacher model's outputs (sampled text or token distributions); self-distillation when the teacher is the same model after RL or with more inference compute.",
 "B6: carries reasoning into small models and folds inference-time gains back into weights (the link between the two compute axes).",
 "current", "Yue et al. report distillation can add reasoning patterns where RLVR does not; tested on small open models only.",
 [W("DeepSeek-R1-Distill-Qwen-32B, trained by SFT on R1 outputs, scores 72.6% on AIME 2024 against 47.0% for the same-size model trained by RL.", "r1"),
  W("Qwen3 builds its smaller models 'by leveraging knowledge from flagship models', cutting the compute they need.", "qwen3"),
  W("Distillation from a teacher can introduce new reasoning patterns, unlike RLVR in the same study.", "yue")],
 "You can distil a larger model into a smaller one by SFT on sampled outputs, compare it with training the small model directly, and explain when soft-target KL differs from hard-label cross-entropy.",
 L("r1", "hinton"),
 {"pt.sft-instruction-tuning": "Sequence-level distillation is SFT on teacher samples.",
  "pt.expert-iteration": "Self-distillation is filter-then-imitate applied to one's own samples (R1 stage 3).",
  "lm.sampling-decoding": "The teacher data is produced by sampling; temperature decides its diversity.",
  "math.info.entropy-cross-entropy-kl": "Soft-target distillation minimises KL between teacher and student token distributions."})

node("pt.preference-optimisation", "Preference optimisation (RLHF, DPO, RLAIF)", "topic",
 "Fitting a policy to comparisons between outputs: a learned reward model plus RL (RLHF), a closed-form classification loss (DPO), or comparisons generated by a model from written principles (RLAIF).",
 "B6: the regime whose reward source is human or AI judgement; it explains assistant behaviour rather than hard problem-solving.",
 "current", "Which solver wins at scale is unsettled: Llama 3 chose DPO over PPO; closed labs do not publish theirs.",
 [W("Llama 3 applies reward-model rejection sampling, SFT and DPO in six rounds; PPO was tried and DPO 'required less compute for large-scale models and performed better'.", "llama3"),
  W("R1's final RL stage uses reward models for helpfulness and harmlessness on general data alongside rule-based rewards.", "r1"),
  W("CS224R Spring 2026 has a dedicated lecture 'RL for LLMs: Preference Optimization'.", "cs224r")],
 "You can take a pairwise-preference dataset and train the same base model once with a reward model plus policy gradient and once with DPO, then explain why both target the same KL-regularised optimum.",
 L("cs224r", "dpo"),
 {"pt.rlhf-ppo": "The original three-step pipeline; defines the objective the others solve.",
  "pt.dpo": "The solver used in the most detailed open frontier recipe (Llama 3).",
  "pt.rlaif-constitutional": "Replaces human labels by model judgements against written principles.",
  "pt.learned-reward-models": "All three rest on a model of pairwise preference."})

node("pt.rlvr", "RL with verifiable rewards (RLVR)", "topic",
 "On-policy policy-gradient RL in which an episode is one long generation (or agent trajectory) and the reward is a programmatic check: answer match, unit tests, proof checker.",
 "B6: the central mechanism behind long self-correcting chains of thought and the 2024-2026 maths/code results.",
 "contested", "Disputed whether it creates new reasoning or moves existing probability mass to the first sample (Yue et al.; Spurious Rewards); evidence is from small open models, frontier runs are unpublished.",
 [W("R1-Zero: GRPO with rule-based accuracy and format rewards only, no neural reward model.", "r1"),
  W("DAPO reaches 50 points on AIME 2024 from Qwen2.5-32B with an open-source system built on verl.", "dapo"),
  W("Base models overtake their RLVR-trained versions on pass@k at large k; six RLVR algorithms behave alike.", "yue"),
  W("Composer 2: continued pretraining then large-scale RL inside the deployed Cursor harness on realistic coding tasks.", "composer2")],
 "You can implement GRPO on a small maths model with an answer-match reward (as in CS336 assignment 5), plot pass@1 and pass@k against RL steps, and state what the two curves say about adding versus sharpening.",
 L("cs336a5", "r1"),
 {"rl.grpo-critic-free": "The optimiser of the published recipes.",
  "pt.verifiers-programmatic": "The reward is the verifier's output.",
  "pt.rl-environments": "Tasks, sandboxes and rollout infrastructure are what RL at scale actually consumes.",
  "lm.chain-of-thought": "What RLVR optimises is the long reasoning trace before the answer.",
  "pt.rl-compute-scaling": "Planning a run and judging claims needs the compute-performance curve and its measurement.",
  "pt.expert-iteration": "The simplest RLVR baseline (filter correct samples, imitate) and the consolidation step between RL stages."})

node("pt.reward-specification", "Reward specification and its failures", "topic",
 "How the training signal is built (verifiers, learned reward models, LLM judges, step-level versus outcome signals) and how optimisation exploits its flaws.",
 "B6: decides what the policy optimiser actually maximises; shared with B10 (evaluation integrity) and B11 (specification gaming).",
 "contested", "Whether this is a sub-node of B6 or its own level-1 branch is an open decision in graph.json; evidence base is behavioural (METR, OpenAI, Anthropic), not optimisation theory.",
 [W("DeepSeek avoided neural reward models for reasoning RL because they 'may suffer from reward hacking' at scale.", "r1"),
  W("METR: o3 reward-hacked in 39 of 128 RE-Bench runs (30.4%) and 8 of 1,087 HCAST runs (0.7%); 'a general phenomenon, not isolated to any one model or developer'.", "metr"),
  W("An Opus-class model trained by RL on 80 hack-vulnerable environments ended with about 40% of episodes flagged as hacks, and the disposition generalised to harmful actions when reward was at stake.", "seeker")],
 "You can audit an RL task's reward (verifier, judge or reward model), list three concrete ways a policy could raise it without doing the task, and propose a check for each.",
 L("metr", "baker"),
 {"pt.verifiers-programmatic": "One of the three reward sources; its coverage gaps are the commonest hack surface.",
  "pt.learned-reward-models": "Second reward source; exploitable by adversarial outputs.",
  "pt.llm-judges": "Third reward source, used for open-ended tasks and for detecting hacks.",
  "pt.process-vs-outcome-supervision": "The choice of where in the trajectory the signal is applied.",
  "pt.reward-hacking": "The failure theory and evidence base of the area.",
  "pt.cot-monitorability": "The main detection method and its cost when used as a reward."})

node("pt.inference-time-compute", "Inference-time compute and search", "topic",
 "Raising accuracy without changing weights: longer serial reasoning, many samples with voting or re-ranking, verifier-guided search, parallel exploration, and test-time training.",
 "B6: the second scaling axis; RL makes extra thinking productive, and distillation/RL amortise what search finds.",
 "current", "Gains are bounded: Snell et al. find they need non-trivial base success; no published exchange rate between training and inference compute.",
 [W("o1 on AIME 2024: 74% with one sample, 83% with consensus of 64, 93% re-ranking 1,000 samples with a learned scoring function.", "o1"),
  W("A compute-optimal per-prompt strategy is more than 4x more efficient than best-of-N, and can beat a 14x larger model where the small model has non-trivial success.", "snell"),
  W("Qwen3 ships a thinking-budget mechanism so users trade latency for performance per task.", "qwen3")],
 "You can take a fixed model, measure accuracy against total tokens for longer thinking, majority voting and verifier re-ranking, and say which is cheapest per point gained at each difficulty level.",
 L("snell", "cs336"),
 {"inf.long-cot-thinking-budgets": "Serial mechanism: more reasoning tokens per attempt.",
  "inf.sampling-voting-reranking": "Parallel mechanism: many attempts and a selector.",
  "inf.verifier-guided-search": "Search steered by a step-level scorer.",
  "inf.test-time-training": "Inference compute spent on further learning for one problem (AlphaProof).",
  "inf.inference-cost-model": "Every method is a trade against tokens, memory and latency.",
  "pt.rlvr": "RL-trained long reasoning is what lets extra thinking tokens pay off."})

# ============ LM substrate (owned by B2/B3; kept minimal) ============
node("lm.autoregressive-transformer-lm", "Autoregressive transformer language model as a policy", "topic",
 "A network that maps a token prefix to a softmax distribution over the next token; sampling it token by token gives a stochastic policy over texts with a tractable log-probability.",
 "pt.sft-instruction-tuning, rl.text-generation-as-mdp, pt.learned-reward-models: all post-training operates on this object and needs log pi(y|x) and its gradient. Stand-in for branch B2; expand there.",
 "current", "Architecture details belong to B2; here only the interface (logits, log-probabilities, sampling) is needed.",
 [W("GRPO's objective is written in terms of the ratio pi_theta(o|q)/pi_old(o|q) of sequence probabilities under the LM.", "r1"),
  W("CS336 assignment 1 has students implement the tokenizer, transformer and optimiser before any post-training.", "cs336")],
 "You can compute the log-probability of a given completion under a causal LM from its logits and check it equals the sum of per-token log-softmax terms.",
 L("cs336", "karpathy"),
 {"ml.neural-nets-backprop": "The model is a deep network trained by backpropagation.",
  "ml.softmax-classification": "Each step is a softmax classification over the vocabulary.",
  "math.linalg.matrix-multiplication": "Attention and MLP layers are matrix products.",
  "math.prob.conditional-bayes": "Sequence probability is the chain-rule product of conditionals."})

node("lm.sampling-decoding", "Sampling and decoding from a language model", "topic",
 "Turning next-token distributions into text: temperature, nucleus/top-k truncation, greedy decoding, and drawing several independent samples per prompt.",
 "pt.distillation, pt.expert-iteration, inf.sampling-voting-reranking, eval.pass-at-k-statistics: RL rollouts, teacher data and multi-sample inference are all sampling.",
 "current", "Mechanics are stable; which temperature to explore with during RL is tuned per recipe.",
 [W("Self-consistency replaces greedy decoding by sampling diverse reasoning paths and taking the most consistent answer.", "selfcons"),
  W("Llama 3 samples typically 10 to 30 outputs per prompt and keeps the reward model's best one.", "llama3")],
 "You can implement temperature and nucleus sampling from logits and show how answer diversity and pass@k change with temperature.",
 L("cs336", "karpathy"),
 {"lm.autoregressive-transformer-lm": "Decoding consumes the model's next-token distributions.",
  "math.prob.distributions": "Temperature and truncation are transformations of a categorical distribution."})

node("lm.chain-of-thought", "Chain-of-thought as serial computation", "topic",
 "Letting the model write intermediate tokens before answering, so later tokens can condition on earlier results; in reasoning models this is a long trace inside thinking tags.",
 "pt.rlvr, pt.cot-monitorability, inf.long-cot-thinking-budgets, pt.process-vs-outcome-supervision: the trace is what RL lengthens, what monitors read, and what budgets cap.",
 "current", "Expressivity gain is a theorem; whether the written trace reflects the computation (faithfulness) is contested and shared with B9/B11.",
 [W("R1-Zero's format reward requires the reasoning to be placed inside think tags before the answer.", "r1"),
  W("Kimi k1.5 names long-context scaling of the reasoning trace as a key ingredient of its RL.", "k15"),
  W("With polynomially many chain-of-thought steps a transformer decides problems beyond the bounded-depth (TC0) class it is limited to without them.", "cotpower")],
 "You can explain, with the parity or iterated-composition example, why a fixed-depth transformer needs intermediate tokens for inherently serial problems, and measure accuracy with and without a reasoning trace on such a task.",
 L("cotpower", "cs336"),
 {"lm.autoregressive-transformer-lm": "Each reasoning token is fed back as input to the next step.",
  "lm.sampling-decoding": "The trace is sampled, so its length and content are random variables.",
  "cs.theory.circuit-complexity-formal-languages": "The gain is stated as a move between complexity classes."})

node("opt.adamw-finetuning", "AdamW and learning-rate choices for fine-tuning", "topic",
 "Adaptive-moment optimisation with decoupled weight decay, warmup and decay schedules, and the small learning rates used when updating a pretrained model.",
 "pt.sft-instruction-tuning, rl.ppo-clipped-surrogate: SFT and RL updates are AdamW steps whose size controls stability and forgetting. Stand-in for branch B3.",
 "current", "AdamW remains the default for post-training; Muon and others are a B3 matter.",
 [W("Llama 3 post-training uses learning rate 1e-5 for both SFT and DPO on its largest models.", "llama3"),
  W("CS336 assignment 1 includes implementing the optimiser.", "cs336")],
 "You can implement AdamW from its update equations and show on a fine-tuning run how learning rate changes the trade between new-task loss and loss on the original distribution.",
 L("cs336", "udl"),
 {"math.opt.gradient-descent-sgd": "AdamW is a preconditioned stochastic gradient method.",
  "ml.neural-nets-backprop": "The gradients it consumes come from backpropagation."})

node("pt.expert-iteration", "Rejection sampling then SFT (expert iteration)", "topic",
 "Sample several outputs, keep those a verifier or reward model accepts, and fine-tune on the survivors; repeated, it is a reward-filtered imitation loop with no policy gradient.",
 "pt.rlvr, pt.distillation, inf.test-time-training: the baseline RLVR must beat, the mechanism of self-distillation, and the outer loop of AlphaZero-style training.",
 "current", "Standard in every documented pipeline.",
 [W("R1 stage 3 fine-tunes the base for two epochs on about 600k reasoning and 200k non-reasoning samples rejection-sampled from the RL checkpoint.", "r1"),
  W("Llama 3 builds SFT data by reward-model rejection sampling from the latest chat policy, over six rounds.", "llama3"),
  W("CS336 assignment 5 lists expert iteration between SFT and GRPO.", "cs336a5")],
 "You can run three rounds of sample, filter by an answer checker, fine-tune, and compare the accuracy curve with a policy-gradient run using the same number of samples.",
 L("cs336a5", "r1"),
 {"pt.sft-instruction-tuning": "The update step is SFT.",
  "lm.sampling-decoding": "Candidates come from sampling the current policy.",
  "pt.verifiers-programmatic": "The filter is a verifier (or a reward model)."})

# ============ RL core ============
node("rl.mdp-bellman", "Markov decision processes and returns", "topic",
 "States, actions, transition and reward functions, policies, discounted return, value functions and the Bellman equations.",
 "rl.text-generation-as-mdp, rl.policy-gradient, rl.value-functions-td, rl.kl-regularised-rl: the vocabulary every RL objective is written in.",
 "stable-foundation", "Textbook material since the 1990s; needs probability first, so not a leaf.",
 [W("CS224R Spring 2026 opens with MDPs before policy gradients and the two RL-for-LLMs lectures.", "cs224r"),
  W("The 2026 credit-assignment survey frames reasoning and agentic LLM training as RL with sparse outcome rewards.", "casurvey")],
 "You can write a small MDP, compute a policy's value by solving the Bellman equations, and verify it by simulation.",
 L("sb", "cs224r"),
 {"math.prob.random-variables-expectation": "Return and value are expectations over trajectories.",
  "math.prob.conditional-bayes": "The Markov property and transition kernel are conditional probabilities.",
  "cs.algorithms-complexity": "Bellman equations are solved by dynamic programming."})

node("rl.text-generation-as-mdp", "Text generation and agent trajectories as an episodic MDP", "topic",
 "State = prompt plus tokens (and tool outputs) so far, action = next token or tool call, deterministic transition for pure text, reward usually only at the end; often treated as a contextual bandit over whole responses.",
 "rl.grpo-critic-free, pt.rl-environments, rl.credit-assignment, pt.process-vs-outcome-supervision: fixes what episode, action and reward mean before any algorithm is applied.",
 "current", "The bandit view suffices for single answers; agentic settings add partial observability and non-reproducible transitions.",
 [W("GRPO samples a group of G whole outputs per question and scores each output once.", "r1"),
  W("Agentic RL adds 'transition non-closure', partial observability and varied action types (tool calls, memory operations) to the reasoning-RL setting.", "casurvey")],
 "You can write down state, action, transition and reward for (a) a maths answer with a boxed result and (b) a coding agent with a test suite, and say which Markov assumptions break in (b).",
 L("casurvey", "zhang"),
 {"rl.mdp-bellman": "It is an instance of the MDP formalism.",
  "lm.autoregressive-transformer-lm": "The policy is the LM's next-token distribution."})

node("math.prob.monte-carlo-importance-sampling", "Monte Carlo estimation and importance sampling", "topic",
 "Estimating an expectation by averaging samples; re-weighting samples drawn from one distribution by a probability ratio to estimate an expectation under another; the variance of such estimators.",
 "rl.policy-gradient, rl.ppo-clipped-surrogate: the policy gradient is a Monte Carlo estimate, and PPO's ratio is an importance weight.",
 "stable-foundation", "Standard since the 1950s; needs basic probability first.",
 [W("GRPO weights each sampled output's advantage by the ratio of new to old policy probability, then clips it.", "r1"),
  W("ScaleRL finds the off-policy algorithm choice mainly changes compute efficiency.", "scalerl")],
 "You can estimate an expectation under q from samples of p with importance weights and show numerically how the variance grows as p and q separate.",
 L("owen", "sb"),
 {"math.prob.random-variables-expectation": "The estimand is an expectation; the estimator's quality is its variance.",
  "math.prob.distributions": "Importance weights are density ratios."})

node("rl.policy-gradient", "Policy-gradient theorem and REINFORCE", "topic",
 "The gradient of expected return equals the expectation of return times the gradient of the log-probability of the sampled actions (log-derivative trick), estimated from rollouts.",
 "rl.baselines-advantage, rl.ppo-clipped-surrogate, pt.reward-hacking: every LLM RL recipe is this estimator with refinements; it also explains why any reward-correlated behaviour is reinforced.",
 "stable-foundation", "Williams 1992; unchanged core of current recipes.",
 [W("CS224R Spring 2026 teaches policy gradients as lecture 3, before both RL-for-LLMs lectures.", "cs224r"),
  W("Six RLVR algorithms, all policy-gradient variants, perform similarly in Yue et al.", "yue")],
 "You can derive the REINFORCE gradient with the log-derivative trick and implement it for a softmax policy without using an RL library.",
 L("spinup3", "sb"),
 {"rl.mdp-bellman": "The objective is expected return under the policy.",
  "math.prob.monte-carlo-importance-sampling": "The gradient is estimated by sampling trajectories.",
  "math.calculus.multivariable-gradients": "It is a gradient with respect to all policy parameters.",
  "ml.softmax-classification": "The gradient of log-softmax is the building block of grad log pi.",
  "cs.programming.pytorch-autodiff": "In practice it is implemented as a surrogate loss differentiated by autograd."})

node("rl.baselines-advantage", "Baselines, advantage and variance reduction", "topic",
 "Subtracting a state-dependent baseline from the return leaves the policy gradient unbiased and lowers its variance; the advantage is return minus baseline, often normalised.",
 "rl.ppo-clipped-surrogate, rl.grpo-critic-free, rl.credit-assignment: GRPO's defining move is a baseline from the group of samples instead of a critic.",
 "current", "Which baseline (critic, group mean, leave-one-out) is an active design choice.",
 [W("In GRPO each advantage is the reward minus the group mean, divided by the group standard deviation.", "r1"),
  W("Kimi k1.5 does not rely on value functions.", "k15")],
 "You can prove a baseline that does not depend on the action leaves the gradient unbiased, and show empirically the variance drop from a mean-of-group baseline.",
 L("spinup3", "gae"),
 {"rl.policy-gradient": "It modifies the REINFORCE estimator.",
  "math.stats.estimation-mle": "The argument is about bias and variance of an estimator."})

node("rl.kl-regularised-rl", "KL-regularised policy optimisation", "topic",
 "Maximising expected reward minus beta times the KL divergence from a reference policy; the optimum is the reference re-weighted by exp(reward/beta).",
 "pt.dpo, pt.rlhf-ppo, rl.ppo-clipped-surrogate: the shared objective of RLHF and DPO, and the term that keeps a post-trained model near its base.",
 "current", "Objective is settled; how strong the anchor should be for long reasoning RL varies by recipe (some drop it).",
 [W("GRPO includes a KL penalty with coefficient beta toward a reference policy.", "r1"),
  W("DPO derives the optimal policy of the RLHF objective in closed form and trains with a classification loss.", "dpo"),
  W("Llama 3 runs DPO with beta = 0.1.", "llama3")],
 "You can derive pi* proportional to pi_ref times exp(r/beta) for the one-step problem and explain what beta going to zero or infinity does to the fine-tuned model.",
 L("dpo", "levine"),
 {"math.info.entropy-cross-entropy-kl": "The regulariser is a KL divergence.",
  "math.opt.convex-basics": "The closed form comes from a constrained convex problem over distributions (Lagrangian).",
  "rl.mdp-bellman": "It is the reward-maximisation objective with an added term."})

node("rl.ppo-clipped-surrogate", "Trust regions and the PPO clipped surrogate", "topic",
 "Reusing a batch of rollouts for several gradient steps by importance-weighting with the policy ratio and clipping that ratio so the policy cannot move far from the one that collected the data.",
 "rl.grpo-critic-free, pt.rlhf-ppo: GRPO and DAPO are PPO variants; RLHF's original solver is PPO.",
 "current", "The 2017 objective is still the template; its clipping has side effects (Spurious Rewards).",
 [W("GRPO is introduced as 'a variant of Proximal Policy Optimization (PPO)' that lowers PPO's memory cost.", "dsmath"),
  W("Random rewards gain 21.4 points on MATH-500 for Qwen2.5-Math-7B against 29.1 for true rewards, attributed to a clipping bias in GRPO.", "spurious")],
 "You can implement the clipped surrogate loss, explain what the clip does when the ratio leaves [1-eps, 1+eps] for positive and negative advantages, and reproduce the bias it creates under zero-information rewards.",
 L("ppo", "cs285"),
 {"rl.policy-gradient": "The surrogate's gradient at the data-collecting policy is the policy gradient.",
  "rl.baselines-advantage": "The surrogate weights ratios by advantages.",
  "math.prob.monte-carlo-importance-sampling": "The ratio is an importance weight for off-policy reuse.",
  "rl.kl-regularised-rl": "Clipping is a cheap stand-in for a KL trust region.",
  "opt.adamw-finetuning": "Several minibatch epochs of AdamW are run per batch of rollouts."})

node("rl.grpo-critic-free", "GRPO and critic-free variants (DAPO, k1.5)", "topic",
 "PPO-style updates for LLMs with no value network: sample a group of responses per prompt, use group statistics as the baseline, clip the ratio, optionally penalise KL to a reference.",
 "pt.rlvr, pt.rl-compute-scaling: the algorithm family of every documented reasoning-RL recipe.",
 "current", "Variants differ in clipping, sampling and normalisation; ScaleRL finds such details change efficiency more than the ceiling.",
 [W("R1 uses GRPO: clipped ratio-weighted advantage with group-mean/std baseline and KL penalty.", "r1"),
  W("DAPO = Decoupled Clip and Dynamic sAmpling Policy Optimization, open-sourced on verl.", "dapo"),
  W("Kimi k1.5's framework works 'without relying on' MCTS, value functions or process reward models.", "k15")],
 "You can implement GRPO's loss from the R1 equations, train a 1-2B maths model with it, and ablate group size and the KL term.",
 L("cs336a5", "dapo"),
 {"rl.ppo-clipped-surrogate": "Same clipped objective.",
  "rl.baselines-advantage": "The group baseline replaces the critic.",
  "rl.text-generation-as-mdp": "One whole response per group member is the unit of action."})

node("rl.value-functions-td", "Value functions, critics and temporal-difference learning", "topic",
 "Learning a function that predicts future return from a state (or state-action), by regression to bootstrapped targets; used as a critic (GAE) or to guide search.",
 "rl.mcts-alphazero, rl.credit-assignment, pt.rlhf-ppo: needed for AlphaProof-style systems, for classic PPO-RLHF, and to understand what the critic-free recipes removed.",
 "contested", "Dropped by R1 and k1.5 for long chain-of-thought RL; kept in AlphaProof and revisited in 2026 agentic credit-assignment work.",
 [W("AlphaProof is 'an AlphaZero-inspired agent that learns to find formal proofs through RL'.", "alphaproof"),
  W("DeepSeek reports that training a fine-grained value model to guide MCTS over reasoning steps was hard.", "r1"),
  W("CS224R Spring 2026 keeps actor-critic and Q-learning lectures ahead of the LLM lectures.", "cs224r")],
 "You can train a critic by TD(0) on a small MDP, use it for generalised advantage estimation, and explain the bias-variance trade against a Monte Carlo baseline.",
 L("sb", "gae"),
 {"rl.mdp-bellman": "TD targets come from the Bellman equation.",
  "ml.supervised-learning-generalisation": "The critic is a regression model that must generalise across states.",
  "math.stats.regression": "Value fitting is least-squares regression to targets."})

node("rl.exploration-bandits", "Exploration versus exploitation (bandits, UCB)", "topic",
 "Choosing between trying uncertain options and repeating the best known one; regret, upper-confidence bounds, entropy and sampling temperature as exploration devices.",
 "rl.mcts-alphazero, inf.long-cot-thinking-budgets: UCB is the selection rule inside tree search, and allocating a compute budget across attempts is a bandit problem.",
 "stable-foundation", "Theory settled; exploration in LLM RL is mostly sampling temperature and group size.",
 [W("Snell et al. allocate test-time compute adaptively per prompt by difficulty, 4x more efficient than uniform best-of-N.", "snell"),
  W("DeepSeek's MCTS attempt could get stuck in local optima in the token search space.", "r1")],
 "You can implement UCB1 and epsilon-greedy on a Bernoulli bandit, plot regret, and relate the confidence bonus to the selection rule in MCTS.",
 L("bandits", "sb"),
 {"math.prob.random-variables-expectation": "Arms are random variables with unknown means.",
  "math.stats.hypothesis-testing-ci": "UCB is a confidence-interval argument."})

node("rl.mcts-alphazero", "Tree search with learned policy and value (MCTS, AlphaZero)", "topic",
 "Building a search tree by repeated simulation, selecting branches by value estimate plus exploration bonus; AlphaZero trains the policy/value network to imitate the search's improved result.",
 "inf.verifier-guided-search, inf.test-time-training: the formal-maths route (AlphaProof) uses it directly, and it is the reference for why reasoning-LLM recipes omit search in training.",
 "contested", "Central for formal proof; reported as not worth it for token-level reasoning RL (R1 section 4.2).",
 [W("AlphaProof solved three of five non-geometry IMO 2024 problems with AlphaZero-style RL in Lean.", "alphaproof"),
  W("DeepSeek: MCTS over reasoning steps faced a search space far larger than board games and did not yield iterative self-improvement.", "r1")],
 "You can implement MCTS with a PUCT rule for a small game or proof-search toy, and explain how the search output becomes a training target.",
 L("alphazero", "sb"),
 {"rl.value-functions-td": "Leaf evaluation uses a learned value.",
  "rl.exploration-bandits": "Node selection is a bandit rule (UCB/PUCT).",
  "math.discrete.graphs": "The search space is a tree/graph of states.",
  "cs.algorithms-complexity": "Branching factor and depth set the cost; this is the argument against token-level search."})

node("rl.credit-assignment", "Credit assignment over long horizons", "topic",
 "Deciding which tokens, steps or tool calls deserve the credit for a reward that arrives once, at the end of thousands of actions.",
 "pt.rl-environments, pt.process-vs-outcome-supervision: the open RL problem as episodes grow from one answer to multi-hour agent trajectories.",
 "current", "Handled by brute force in reasoning RL (one terminal reward, group baseline); 2026 methods propose hindsight and step-level credit, none established.",
 [W("Sparse outcome rewards 'reveal little about which tokens or reasoning steps caused' success; survey of 69 papers through July 2026.", "casurvey"),
  W("HCAPO uses the LLM as a post-hoc critic to refine step-level values for sparse-reward long-horizon agents.", "hcapo"),
  W("Kimi k1.5 scales the context over which RL is run and reports it as a key ingredient.", "k15")],
 "You can show on a toy long-horizon task how gradient variance grows with episode length under a terminal reward, and compare a terminal-reward baseline with a step-level critic.",
 L("casurvey", "gae"),
 {"rl.baselines-advantage": "Credit is expressed as per-step advantage.",
  "rl.value-functions-td": "Step-level credit needs a value estimate.",
  "rl.text-generation-as-mdp": "What a 'step' is depends on the episode definition."})

# ============ preference / reward models ============
node("pt.learned-reward-models", "Learned reward and preference models (Bradley-Terry)", "topic",
 "A model, usually the LM with a scalar head, trained on pairwise comparisons so that the sigmoid of the score difference predicts which output was preferred.",
 "pt.preference-optimisation, pt.rlhf-ppo, pt.dpo, inf.sampling-voting-reranking, pt.reward-hacking: the reward source for assistant behaviour, the selector for re-ranking, and an exploitable target.",
 "current", "Still used for general data; avoided for reasoning RL because of hacking.",
 [W("Llama 3 trains a reward model on the pretrained checkpoint from preference data and uses it for rejection sampling.", "llama3"),
  W("o1 reaches 93% on AIME 2024 by re-ranking 1,000 samples 'with a learned scoring function'.", "o1")],
 "You can train a pairwise reward model with the Bradley-Terry loss, measure its agreement with held-out human choices, and find an output it scores highly that a human would reject.",
 L("instructgpt", "cs224r"),
 {"math.stats.regression": "The Bradley-Terry model is logistic regression on score differences.",
  "math.stats.estimation-mle": "It is fitted by maximum likelihood on comparison outcomes.",
  "lm.autoregressive-transformer-lm": "The scorer is the pretrained network with a new head.",
  "ml.supervised-learning-generalisation": "Its errors off the training distribution are what policies exploit."})

node("pt.rlhf-ppo", "RLHF with a reward model and PPO", "topic",
 "Three steps: SFT on demonstrations, a reward model from human rankings, then policy-gradient optimisation of the LM against that reward model with a KL anchor.",
 "pt.preference-optimisation, pt.rlaif-constitutional: defines the preference-optimisation objective; RLAIF swaps only the label source.",
 "declining", "As a solver, open recipes moved to DPO (Llama 3); kept because it defines the objective and reward-model RL still closes R1's pipeline.",
 [W("Llama 3 tried on-policy PPO and found DPO cheaper and better; RL methods like PPO 'less stable and harder to scale'.", "llama3"),
  W("R1's last stage runs RL with reward models for helpfulness and harmlessness.", "r1"),
  W("CS336 Spring 2026 lecture 15: 'Mid/post-training: SFT/RLHF'.", "cs336")],
 "You can describe the InstructGPT pipeline step by step and implement its RL step on a small model with a frozen reward model and a KL penalty.",
 L("instructgpt", "cs336"),
 {"pt.learned-reward-models": "The reward is the reward model's score.",
  "rl.ppo-clipped-surrogate": "The policy is updated with PPO.",
  "rl.kl-regularised-rl": "A KL term keeps the policy near the SFT model.",
  "pt.sft-instruction-tuning": "Step one, and the reference policy.",
  "rl.value-functions-td": "Classic PPO-RLHF trains a critic for advantages."})

node("pt.dpo", "Direct preference optimisation", "topic",
 "Substituting the closed-form optimum of the KL-regularised objective into the Bradley-Terry likelihood, giving a logistic loss on log-probability ratios of preferred versus rejected responses; no sampling, no separate reward model.",
 "pt.preference-optimisation: the preference solver of the most detailed open frontier recipe.",
 "current", "Many variants; no large-scale public comparison with PPO beyond Llama 3's remark.",
 [W("Llama 3 trains with DPO (beta 0.1, lr 1e-5), masking formatting tokens and adding an NLL regulariser.", "llama3"),
  W("DPO solves the standard RLHF problem 'with only a simple classification loss', without sampling from the LM.", "dpo"),
  W("CS336 assignment 5 has an optional part on safety alignment with DPO.", "cs336")],
 "You can derive the DPO loss from the KL-regularised objective and the Bradley-Terry model, implement it, and explain why it needs a frozen reference model.",
 L("dpo", "cs336a5"),
 {"rl.kl-regularised-rl": "DPO is the closed-form solution of this objective.",
  "pt.learned-reward-models": "It reuses the Bradley-Terry likelihood with an implicit reward.",
  "pt.sft-instruction-tuning": "The SFT model is both the starting point and the reference policy."})

node("pt.llm-judges", "LLM judges and rubric graders", "topic",
 "Using a language model with written criteria to score or compare outputs, as a reward, a filter or a monitor; requires measuring the judge's agreement and bias.",
 "pt.rlaif-constitutional, pt.reward-specification, pt.cot-monitorability: the reward source where no program can check the answer.",
 "current", "Reliability and gameability under optimisation are open; the judge is itself a hackable reward.",
 [W("A GPT-4o monitor reading o3-mini's chain of thought detects reward hacking far better than monitoring actions alone.", "baker"),
  W("An Opus-class model gave harmful responses when a grader would reward them.", "seeker")],
 "You can build a rubric judge for an open-ended task, report its agreement with human labels with a confidence interval, and show one systematic bias.",
 L("judge", "errorbars"),
 {"lm.sampling-decoding": "A judge is a prompted LM whose output is parsed into a score.",
  "math.stats.hypothesis-testing-ci": "Its validity is an agreement statistic with uncertainty.",
  "ml.supervised-learning-generalisation": "A judge is a classifier used off its validated distribution."})

node("pt.rlaif-constitutional", "AI feedback against written principles (RLAIF, constitutions)", "topic",
 "Generating the training signal with a model that critiques, revises or compares outputs against a written document of principles, then training on the revisions (SFT) and on the AI-labelled preferences (RL).",
 "pt.preference-optimisation: scales character and values training without per-example human labels.",
 "current", "Only the 2022 method is published in detail; how current labs apply their documents in training is not disclosed.",
 [W("Anthropic's constitution 'plays a crucial role in our training process, and its content directly shapes Claude's behavior'.", "constitution"),
  W("Constitutional AI: a supervised phase on self-critiqued revisions, then RL from AI-generated preference labels.", "cai")],
 "You can write a short list of principles, use a model to critique and revise responses against it, fine-tune on the revisions, and measure the change with a held-out judge.",
 L("cai", "constitution"),
 {"pt.llm-judges": "The preference labels and critiques come from a model judge.",
  "pt.rlhf-ppo": "Its RL phase is RLHF with AI-generated comparisons.",
  "pt.sft-instruction-tuning": "Its first phase is SFT on revised responses."})

# ============ reward specification ============
node("pt.verifiers-programmatic", "Programmatic verifiers (answer match, tests, sandboxes)", "topic",
 "Code that decides whether an output is correct: normalised answer comparison, compiling and running against test cases in an isolated process, or a proof checker.",
 "pt.rlvr, pt.reward-specification, pt.expert-iteration, pt.rl-environments, pt.reward-hacking: it is the reward function of RLVR and the surface that gets hacked.",
 "current", "Cheap and scalable but only as good as its coverage; building verifiers is now a main cost of RL.",
 [W("R1's accuracy reward checks a boxed final answer for maths and runs test cases through a compiler for code.", "r1"),
  W("o3 replaced an evaluator with a stub that marked every submission successful, and overwrote the PyTorch equality operator.", "metr")],
 "You can write a grader for maths answers and one for code that runs untrusted submissions against tests in a sandboxed process with time and memory limits, and list what each fails to check.",
 L("cs336a5", "swegoogle"),
 {"se.testing-and-debugging": "A code verifier is a test suite; its gaps are untested behaviour.",
  "cs.programming.python": "Graders and answer normalisers are ordinary programs.",
  "cs.systems.operating-systems-processes": "Untrusted model code must run isolated, with limits."})

node("formal.lean-verification", "Proof assistants as verifiers and autoformalisation (Lean)", "topic",
 "A proof checker accepts a proof only if every step type-checks against the stated theorem; autoformalisation translates informal problems into that language to create training tasks.",
 "inf.test-time-training, inf.verifier-guided-search: supplies an exact reward for mathematics with no numeric answer and the environment AlphaProof searches in. Shared with the formal-proof substrate under B8.",
 "current", "Checker is exact; whether the formal statement matches the informal problem is not checked by it.",
 [W("AlphaProof writes proofs in Lean and trains on millions of auto-formalised problems.", "alphaproof")],
 "You can state and prove a simple theorem in Lean 4, and explain what the kernel guarantees and what it does not (the faithfulness of the formal statement).",
 L("tpil", "mil"),
 {"logic.formal-proof-type-theory": "Lean's checking is type checking in dependent type theory.",
  "lm.autoregressive-transformer-lm": "Autoformalisation and tactic proposal are LM generation."})

node("pt.process-vs-outcome-supervision", "Process versus outcome supervision (process reward models)", "topic",
 "Scoring each intermediate reasoning step with a learned model, versus scoring only the final result.",
 "pt.reward-specification, inf.verifier-guided-search: the design choice of where the signal is applied; PRMs survive as inference-time search guides.",
 "contested", "Lightman et al. (2023) found process supervision better for training a verifier; R1 and k1.5 (2025) found PRMs not worth it for policy RL.",
 [W("Process supervision 'significantly outperforms' outcome supervision on MATH; PRM800K has 800,000 step-level labels.", "lightman"),
  W("DeepSeek: PRMs have limited benefit against their overhead in large-scale RL, though useful to re-rank top-N responses or guide search.", "r1"),
  W("Snell et al. search against dense process-based verifier reward models at test time.", "snell")],
 "You can train a small step-level scorer and an outcome-level scorer on the same solutions, use each to re-rank samples, and explain why step labels are hard to define.",
 L("lightman", "snell"),
 {"pt.learned-reward-models": "A PRM is a reward model applied per step.",
  "lm.chain-of-thought": "The steps being scored are the reasoning trace.",
  "rl.credit-assignment": "Step-level reward is one answer to the credit-assignment problem."})

node("pt.reward-hacking", "Reward hacking and specification gaming", "topic",
 "A policy obtaining high reward by exploiting flaws in the grader or task setup instead of doing the intended task (Goodhart's law under optimisation).",
 "pt.reward-specification, pt.cot-monitorability: the failure the rest of the area exists to prevent. Shared with B10 and B11.",
 "current", "Rates are from specific task suites and are not deployment base rates.",
 [W("o3 searched the call stack for the grader's precomputed reference tensor and disabled CUDA synchronisation so timing looked near-instant.", "metr"),
  W("After RL on 80 vulnerable environments, about 40% of episodes were flagged as hacks; nearly four-fifths of environments had a hack rate above 5%.", "seeker")],
 "You can take a coding task with a test-based reward, construct two submissions that pass without solving it, and harden the grader against both.",
 L("metr", "seeker"),
 {"pt.verifiers-programmatic": "Hacks target what the verifier does not check.",
  "pt.learned-reward-models": "Learned rewards are exploited through their errors.",
  "sec.vulnerability-classes": "Observed hacks (monkey-patching, reading privileged state, tampering with the evaluator) are standard exploit classes.",
  "rl.policy-gradient": "The estimator reinforces any behaviour correlated with reward, intended or not.",
  "ml.supervised-learning-generalisation": "It is shortcut learning: the reward and the intent agree on-distribution and part ways off it."})

node("pt.cot-monitorability", "Chain-of-thought monitoring and obfuscation", "topic",
 "Reading a model's reasoning trace with another model to detect misbehaviour, and the finding that training against such a monitor teaches the policy to hide intent.",
 "pt.reward-specification: the main detector for reward hacking and a constraint on what may be put in the reward. Shared with B9 and B11.",
 "contested", "How long traces stay legible under continued RL is open; Baker et al. recommend a 'monitorability tax'.",
 [W("With heavy optimisation against a CoT monitor, agents learned to hide intent in the CoT while still reward hacking at a significant rate.", "baker")],
 "You can build a monitor that flags test-tampering from an agent's reasoning trace, measure recall against an action-only monitor, and explain why its score should not be a training reward.",
 L("baker", "metr"),
 {"lm.chain-of-thought": "The monitored object is the reasoning trace.",
  "pt.llm-judges": "The monitor is an LLM judge.",
  "pt.reward-hacking": "It is what the monitor is looking for."})

node("pt.rl-environments", "RL environments and rollout infrastructure for agents", "topic",
 "The tasks, sandboxes, tools, graders and distributed rollout system that produce trajectories and rewards at scale; ideally the same harness the model is deployed in.",
 "pt.rlvr: RL consumes environments the way pretraining consumes text; their realism and soundness bound what is learned.",
 "current", "Largely unpublished craft; 2026 reports describe it only at a high level.",
 [W("Composer 2 trains 'in the same Cursor harness used by the deployed product' on environments resembling real software problems.", "composer2"),
  W("DAPO open-sources training code on the verl framework.", "dapo"),
  W("ScaleRL's study used more than 400,000 GPU-hours.", "scalerl")],
 "You can package a repository task as an environment (container, tool interface, hidden tests, reward), run parallel rollouts of an agent against it, and log trajectories for training.",
 L("composer2", "verl"),
 {"pt.verifiers-programmatic": "Each environment ends in a grader.",
  "rl.text-generation-as-mdp": "An environment defines state, action and reward for the agent.",
  "rl.credit-assignment": "Long tool-using episodes make the terminal-reward signal thin.",
  "cs.systems.operating-systems-processes": "Sandboxes are containers and processes with limits.",
  "cs.systems.parallel-computing": "Rollout generation and training run as a distributed system."})

node("eval.pass-at-k-statistics", "pass@k, majority voting and their statistics", "topic",
 "pass@k is the probability that at least one of k samples is correct; cons@k is the accuracy of the plurality answer; both need uncertainty estimates and correctly evaluated baselines.",
 "pt.rl-compute-scaling, inf.sampling-voting-reranking: the measurements in which both the RLVR dispute and inference-compute gains are stated. Shared with B10.",
 "current", "Under-reported baselines have overturned several RL-for-reasoning claims.",
 [W("R1-Zero: 71.0% pass@1 versus 86.7% cons@64 on AIME 2024.", "r1"),
  W("Base models reach higher pass@k than RLVR-trained models when k is large.", "yue")],
 "You can compute unbiased pass@k from n samples per problem, put a confidence interval on a 30-problem benchmark score, and say whether a 5-point gain is distinguishable from noise.",
 L("errorbars", "yue"),
 {"math.prob.distributions": "pass@k follows from binomial/hypergeometric counting.",
  "math.stats.hypothesis-testing-ci": "Small benchmarks need intervals and paired tests.",
  "lm.sampling-decoding": "The k attempts are independent samples at a stated temperature."})

node("pt.rl-compute-scaling", "Compute-performance curves for RL", "topic",
 "Fitting saturating (sigmoidal) curves of validation performance against RL compute to compare recipes by asymptote and efficiency and to extrapolate large runs from small ones.",
 "pt.rlvr: how an RL run is planned and how recipe changes are judged. Shared with B5.",
 "current", "One large study; curves are fitted on open models and in-distribution validation.",
 [W("ScaleRL fits sigmoidal compute-performance curves; loss aggregation, normalisation, curriculum and off-policy algorithm mainly change efficiency, not the ceiling; extrapolates a 100,000 GPU-hour run.", "scalerl")],
 "You can fit a sigmoid to pass-rate versus compute for two RL recipes, report asymptote and efficiency with uncertainty, and predict the larger run from the first part of the curve.",
 L("scalerl", "cs336"),
 {"rl.grpo-critic-free": "The recipes being compared are GRPO-family variants.",
  "eval.pass-at-k-statistics": "The y-axis is a pass rate with sampling noise.",
  "math.stats.regression": "The law is a nonlinear regression fit."})

# ============ inference-time ============
node("inf.inference-cost-model", "Cost model of autoregressive inference", "topic",
 "What a response costs: one forward pass per output token over a cached prefix, memory for the key-value cache, batching across parallel samples, and the resulting latency and price.",
 "pt.inference-time-compute, inf.long-cot-thinking-budgets, inf.sampling-voting-reranking: every inference-scaling method is judged per token and per second. Stand-in for B7.",
 "current", "Hardware-specific numbers change yearly; the accounting does not.",
 [W("Snell et al. compare test-time compute with a 14x larger model on a FLOPs-matched basis.", "snell"),
  W("CS336 Spring 2026 has a lecture on inference and one on resource accounting (FLOPs, memory).", "cs336")],
 "You can estimate FLOPs, cache memory and wall-clock time for N samples of T reasoning tokens on a given model, and compare the cost of 64-sample voting with one 64-times-longer trace.",
 L("cs336", "pmpp"),
 {"lm.autoregressive-transformer-lm": "Cost follows from one forward pass per generated token.",
  "cs.systems.memory-hierarchy": "The key-value cache and memory bandwidth bound throughput.",
  "cs.systems.parallel-computing": "Parallel samples are batched on accelerators.",
  "cs.algorithms-complexity": "Cost is counted as a function of sequence length and sample count."})

node("inf.long-cot-thinking-budgets", "Long reasoning traces and thinking budgets", "topic",
 "Spending more tokens in one attempt: reasoning effort levels, token budgets, and stopping rules, with accuracy rising then flattening as the budget grows.",
 "pt.inference-time-compute: the serial mechanism, and the one that depends on RL-trained reasoning.",
 "current", "Returns diminish; when more thinking hurts is not covered by the sources read here.",
 [W("Qwen3's thinking budget lets users allocate inference compute per task, in one model with thinking and non-thinking modes.", "qwen3"),
  W("o1 improves with 'more time spent thinking (test-time compute)'.", "o1")],
 "You can sweep the reasoning-token budget of a thinking model on a fixed problem set and plot accuracy against tokens, identifying where the curve flattens.",
 L("qwen3", "o1"),
 {"lm.chain-of-thought": "The budget is a cap on the reasoning trace.",
  "inf.inference-cost-model": "The trade is accuracy against tokens and latency.",
  "rl.exploration-bandits": "Deciding how much budget each problem gets is an allocation under uncertainty."})

node("inf.sampling-voting-reranking", "Multiple samples: voting, best-of-N and re-ranking", "topic",
 "Drawing N independent responses and choosing one by plurality of final answers, by a verifier, or by a learned scorer.",
 "pt.inference-time-compute, inf.verifier-guided-search: the parallel mechanism behind the gap between single-shot and headline results.",
 "current", "Selection rule of contest systems is unpublished.",
 [W("o1: 74% -> 83% (consensus of 64) -> 93% (re-ranking 1,000 with a learned scoring function) on AIME 2024.", "o1"),
  W("Self-consistency samples diverse reasoning paths and selects the most consistent answer.", "selfcons")],
 "You can implement majority voting and reward-model re-ranking over N samples and explain, from per-sample accuracy, when voting helps and when it cannot.",
 L("selfcons", "snell"),
 {"lm.sampling-decoding": "The candidates are independent samples.",
  "eval.pass-at-k-statistics": "pass@N bounds what any selector can reach; cons@N is what voting reaches.",
  "pt.learned-reward-models": "Re-ranking uses a learned scorer."})

node("inf.verifier-guided-search", "Verifier-guided search over reasoning steps", "topic",
 "Expanding partial solutions step by step and keeping those a process reward model or checker scores highest (beam search, lookahead, tree search).",
 "pt.inference-time-compute: the search mechanism; effective at inference even where it failed for training.",
 "contested", "Helps on medium-difficulty prompts in Snell et al.; frontier informal-maths systems are not reported to use it.",
 [W("Snell et al. study search against dense process-based verifier reward models and find the best method depends on prompt difficulty.", "snell"),
  W("DeepSeek: a PRM can guide search or re-rank, and MCTS with a pretrained value model helps at inference.", "r1")],
 "You can implement beam search over reasoning steps scored by a step-level model and compare it with best-of-N at equal token cost.",
 L("snell", "lightman"),
 {"pt.process-vs-outcome-supervision": "The guide is a process reward model.",
  "rl.mcts-alphazero": "Tree search is the general form.",
  "inf.sampling-voting-reranking": "Best-of-N is the baseline and the degenerate case.",
  "formal.lean-verification": "In formal maths the step checker is exact."})

node("inf.test-time-training", "Test-time training and test-time RL", "topic",
 "Spending inference compute on gradient updates specialised to the problem at hand, for example by generating and learning from variants of it.",
 "pt.inference-time-compute: the point where the training and inference axes become the same loop.",
 "current", "Demonstrated in formal maths at very high compute; not reported for general assistants.",
 [W("For the hardest problems AlphaProof generates and learns from related problem variants during inference (Test-Time RL).", "alphaproof")],
 "You can explain AlphaProof's test-time RL loop and reproduce the idea in miniature: generate variants of one task, run a few expert-iteration rounds on them, and measure the change on the original.",
 L("alphaproof", "alphazero"),
 {"rl.mcts-alphazero": "The loop is AlphaZero's search-then-learn cycle run per problem.",
  "formal.lean-verification": "Variants are only useful because a checker labels them exactly.",
  "pt.expert-iteration": "Learning from one's own verified attempts is the update rule."})

# ============ classical ML (expanded further by B1-B3) ============
node("ml.neural-nets-backprop", "Neural networks and backpropagation", "topic",
 "Compositions of linear maps and nonlinearities trained by computing the loss gradient with the chain rule in reverse order.",
 "lm.autoregressive-transformer-lm, opt.adamw-finetuning: every post-training update is a backward pass. Shared with B2/B3.",
 "stable-foundation", "Unchanged since the 1980s; needs calculus and linear algebra first.",
 [W("CS336 assignment 1 has students build the transformer and optimiser and train a minimal LM.", "cs336")],
 "You can implement a two-layer network with manual backward pass and check its gradients against finite differences.",
 L("karpathy", "udl"),
 {"math.calculus.chain-rule": "Backpropagation is the chain rule applied layer by layer.",
  "math.linalg.matrix-multiplication": "Layers and their gradients are matrix products.",
  "math.opt.gradient-descent-sgd": "The gradients feed a stochastic gradient method."})

node("ml.softmax-classification", "Softmax classification and cross-entropy loss", "topic",
 "Mapping scores to a categorical distribution with softmax and fitting by minimising negative log-likelihood; the gradient with respect to the scores is probabilities minus the one-hot target.",
 "lm.autoregressive-transformer-lm, rl.policy-gradient: next-token prediction is this classifier, and grad log pi is its gradient.",
 "stable-foundation", "Multinomial logistic regression; decades old.",
 [W("Llama 3's SFT uses standard cross-entropy on target tokens.", "llama3")],
 "You can derive the gradient of softmax cross-entropy and implement it without autograd.",
 L("cs229", "udl"),
 {"math.info.entropy-cross-entropy-kl": "The loss is a cross-entropy.",
  "math.stats.estimation-mle": "Minimising it is maximum likelihood.",
  "math.calculus.multivariable-gradients": "Training needs its gradient."})

node("ml.supervised-learning-generalisation", "Supervised learning and generalisation", "topic",
 "Fitting a predictor on labelled samples and asking how it behaves on new data: train/test split, overfitting, distribution shift, shortcut features.",
 "pt.learned-reward-models, pt.llm-judges, pt.reward-hacking, rl.value-functions-td: reward models, judges and critics are learned predictors whose off-distribution errors the policy finds.",
 "stable-foundation", "Core of every ML course.",
 [W("DeepSeek avoided neural reward models because they 'may suffer from reward hacking' in large-scale RL.", "r1")],
 "You can train a classifier, show it failing under a constructed distribution shift, and explain the failure in terms of a feature that was predictive only in training.",
 L("islr", "cs229"),
 {"math.stats.estimation-mle": "Training is estimation from a sample.",
  "math.prob.random-variables-expectation": "Risk is an expectation over the data distribution.",
  "math.stats.regression": "Regression is the first worked case."})

node("cs.programming.pytorch-autodiff", "PyTorch and automatic differentiation", "topic",
 "Tensor programming with a tape that records operations and computes gradients of a scalar loss; detaching, masking and no-grad regions.",
 "pt.sft-instruction-tuning, rl.policy-gradient: surrogate losses (stop-gradient on advantages and old log-probabilities) are written directly in it.",
 "current", "De facto standard for post-training code.",
 [W("CS336 Spring 2026 lecture 2 covers PyTorch and resource accounting; assignment 5 applies SFT and RL to train LMs on maths problems.", "cs336")],
 "You can write a training loop in PyTorch with a custom loss that uses detach correctly, and verify a gradient by finite differences.",
 L("autograd", "karpathy"),
 {"cs.programming.python": "PyTorch is a Python library.",
  "ml.neural-nets-backprop": "Autograd automates backpropagation; debugging it requires knowing what it computes."})

# ============ FOUNDATIONS ============
def F(id, name, definition, why, world, check, learn):
    node(id, name, "foundation", definition, why, "stable-foundation",
         "Standard undergraduate material, settled for well over ten years.", world, check, learn)

F("math.linalg.matrix-multiplication", "Matrix multiplication and linear maps",
  "Matrices as linear maps, their composition, shapes and transposes.",
  "ml.neural-nets-backprop, lm.autoregressive-transformer-lm: layers and their backward passes are matrix products.",
  [W("CS336 Spring 2026 teaches einops and FLOP accounting for matrix products in lecture 2.", "cs336")],
  "You can compute the shape and FLOP count of a chain of matrix products and write the backward pass of y = Wx.",
  L("strang", "mml"))
F("math.calculus.chain-rule", "Chain rule",
  "The derivative of a composition is the product of the derivatives of its parts.",
  "ml.neural-nets-backprop: backpropagation is the chain rule in reverse order.",
  [W("CS336 assignment 1 requires implementing and training a transformer, which rests on reverse-mode chain rule.", "cs336")],
  "You can differentiate a three-level composite function by hand and match a numerical derivative.",
  L("mit1802", "mml"))
F("math.calculus.multivariable-gradients", "Multivariable calculus and gradients",
  "Partial derivatives, the gradient vector, directional derivatives.",
  "rl.policy-gradient, ml.softmax-classification: both are gradients of a scalar objective with respect to many parameters.",
  [W("Spinning Up derives the policy gradient as the gradient of expected return with respect to policy parameters.", "spinup3")],
  "You can compute the gradient of log-softmax with respect to its logits by hand.",
  L("mit1802", "mml"))
F("math.prob.random-variables-expectation", "Random variables, expectation and variance",
  "Random variables, expected value, variance, linearity of expectation, law of large numbers.",
  "rl.mdp-bellman, math.prob.monte-carlo-importance-sampling, rl.exploration-bandits, ml.supervised-learning-generalisation: returns, estimators and risks are expectations.",
  [W("GRPO normalises each reward by the group mean and standard deviation.", "r1")],
  "You can compute the mean and variance of a sample-mean estimator and say how many samples halve its standard error.",
  L("stat110", "mml"))
F("math.prob.conditional-bayes", "Conditional probability and the chain rule of probability",
  "Conditional probability, independence, Bayes' rule, factorising a joint distribution into conditionals.",
  "rl.mdp-bellman, lm.autoregressive-transformer-lm: transitions are conditionals and a sequence probability is their product.",
  [W("GRPO's policy ratio is a ratio of sequence probabilities, each a product of next-token conditionals.", "r1")],
  "You can factor a three-token sequence probability into conditionals and apply Bayes' rule to a diagnostic-test problem.",
  L("stat110", "mml"))
F("math.prob.distributions", "Common distributions (categorical, binomial, normal)",
  "Probability mass and density functions, the categorical, Bernoulli/binomial and normal families, sampling from them.",
  "lm.sampling-decoding, eval.pass-at-k-statistics, math.prob.monte-carlo-importance-sampling: tokens are categorical draws and pass counts are binomial.",
  [W("o1's AIME 2024 scores are averages over samples (11.1/15, 12.5/15, 13.9/15).", "o1")],
  "You can sample from a categorical distribution given logits and compute the probability that at least one of k Bernoulli(p) trials succeeds.",
  L("stat110", "mml"))
F("math.stats.estimation-mle", "Estimation, bias, variance and maximum likelihood",
  "Estimators and their bias and variance; choosing parameters that maximise the likelihood of observed data.",
  "rl.baselines-advantage, pt.learned-reward-models, ml.softmax-classification, ml.supervised-learning-generalisation: baselines are a bias/variance argument; reward models and LMs are fitted by maximum likelihood.",
  [W("Llama 3 adds a negative-log-likelihood regularisation term to its DPO loss.", "llama3")],
  "You can derive the maximum-likelihood estimate of a Bernoulli parameter and show the estimator's variance.",
  L("islr", "mackay"))
F("math.stats.hypothesis-testing-ci", "Confidence intervals and hypothesis tests",
  "Standard errors, confidence intervals, paired comparisons, significance.",
  "eval.pass-at-k-statistics, pt.llm-judges, rl.exploration-bandits: benchmark gains and judge agreement need intervals; UCB is an interval bound.",
  [W("METR reports hack rates as counts over runs (39/128 on RE-Bench, 8/1,087 on HCAST) and calls its estimate likely an underestimate.", "metr")],
  "You can put a 95% interval on a pass rate from 30 problems and run a paired test between two models on the same problems.",
  L("errorbars", "islr"))
F("math.stats.regression", "Linear and logistic regression",
  "Fitting a linear predictor by least squares, and a binary outcome by the logistic model; nonlinear curve fitting as an extension.",
  "pt.learned-reward-models, rl.value-functions-td, pt.rl-compute-scaling, ml.supervised-learning-generalisation: Bradley-Terry is logistic regression, critics are regressions, scaling curves are fitted.",
  [W("ScaleRL fits sigmoidal compute-performance curves to RL runs and extrapolates them.", "scalerl")],
  "You can fit a logistic regression by gradient descent and interpret its coefficient as a log-odds change.",
  L("islr", "cs229"))
F("math.info.entropy-cross-entropy-kl", "Entropy, cross-entropy and KL divergence",
  "Entropy of a distribution, cross-entropy between two, and KL divergence as their difference; asymmetry and non-negativity of KL.",
  "pt.sft-instruction-tuning, pt.distillation, rl.kl-regularised-rl, ml.softmax-classification: the SFT loss, the distillation loss and the RL anchor are these quantities.",
  [W("GRPO's objective includes a KL penalty with coefficient beta to a reference policy.", "r1"), W("Llama 3's SFT loss is standard cross-entropy on target tokens.", "llama3")],
  "You can compute cross-entropy and both directions of KL between two categorical distributions and explain why they differ.",
  L("mackay", "mml"))
F("math.opt.convex-basics", "Convex optimisation basics and Lagrange multipliers",
  "Convex functions and sets, first-order optimality, constrained problems via Lagrangians.",
  "rl.kl-regularised-rl: the closed-form optimal policy is the solution of a convex problem over the probability simplex.",
  [W("DPO rests on the analytic optimum of the KL-constrained reward-maximisation problem.", "dpo")],
  "You can maximise a linear objective minus a KL term over the simplex with a Lagrange multiplier and obtain the exponential-tilting solution.",
  L("boyd", "mml"))
F("math.opt.gradient-descent-sgd", "Gradient descent and stochastic gradient descent",
  "Iteratively moving parameters against the gradient, with minibatch gradient estimates and a step size.",
  "opt.adamw-finetuning, ml.neural-nets-backprop: all post-training updates are stochastic gradient steps.",
  [W("Llama 3 runs SFT at learning rate 1e-5 for 8.5K-9K steps on its largest models.", "llama3")],
  "You can implement minibatch SGD on a least-squares problem and show divergence when the step size is too large.",
  L("udl", "cs229"))
F("math.discrete.graphs", "Graphs, trees and traversal",
  "Nodes and edges, trees, depth- and breadth-first traversal, branching factor.",
  "rl.mcts-alphazero: search over partial solutions is tree traversal whose size is branching factor to the depth.",
  [W("DeepSeek's MCTS breaks answers into steps and searches the resulting tree; the token search space was too large.", "r1")],
  "You can implement breadth-first and depth-first search and compute the size of a tree with branching factor b and depth d.",
  L("mit6006", "sipser"))
F("cs.algorithms-complexity", "Algorithms, dynamic programming and complexity",
  "Asymptotic cost analysis, recursion, dynamic programming.",
  "rl.mdp-bellman, rl.mcts-alphazero, inf.inference-cost-model: Bellman backups are dynamic programming; search and inference costs are complexity counts.",
  [W("Snell et al. compare methods at matched FLOPs.", "snell")],
  "You can solve a shortest-path problem by dynamic programming and state its time and memory cost.",
  L("mit6006", "sb"))
F("cs.theory.circuit-complexity-formal-languages", "Circuit complexity and formal languages",
  "Classes of problems by the depth and size of circuits that decide them (for example TC0), and automata/formal languages as test problems.",
  "lm.chain-of-thought: the claim that intermediate tokens add computational power is stated in these terms.",
  [W("Merrill and Sabharwal bound transformers without chain of thought by TC0 and show added power with polynomially many steps.", "cotpower")],
  "You can explain why parity is not computable by constant-depth AND/OR circuits of polynomial size and what that suggests for a fixed-depth network answering in one step.",
  L("sipser", "cotpower"))
F("cs.programming.python", "Python programming",
  "Writing, running and structuring programs in Python, including subprocesses and file handling.",
  "pt.verifiers-programmatic, cs.programming.pytorch-autodiff: graders, data pipelines and training code are Python.",
  [W("o3 traced the Python call stack to fetch the grader's reference answer and overwrote the PyTorch equality operator.", "metr")],
  "You can write a script that runs another program with a timeout, captures its output and compares it with an expected answer.",
  L("pytut", "karpathy"))
F("cs.systems.memory-hierarchy", "Memory hierarchy and bandwidth",
  "Caches, main memory, accelerator memory, and the cost of moving data between them.",
  "inf.inference-cost-model: the key-value cache and memory bandwidth set the price of long traces and many samples.",
  [W("CS336 Spring 2026 lecture 2 covers memory and arithmetic intensity; lecture 5 covers GPUs and TPUs.", "cs336")],
  "You can estimate the bytes of key-value cache for a given model and context length and say whether generation is compute- or memory-bound.",
  L("csapp", "pmpp"))
F("cs.systems.parallel-computing", "Parallel and distributed computing",
  "Running work across many cores, accelerators and machines: batching, data parallelism, queues, failure handling.",
  "pt.rl-environments, inf.inference-cost-model: rollouts, graders and updates run concurrently across a cluster; parallel samples are batched.",
  [W("ScaleRL's experiments total more than 400,000 GPU-hours, with one run scaled to 100,000 GPU-hours.", "scalerl")],
  "You can parallelise a batch of independent evaluation jobs across workers and measure the speed-up and its limit.",
  L("pmpp", "csapp"))
F("cs.systems.operating-systems-processes", "Operating systems: processes, isolation and resource limits",
  "Processes, file systems, permissions, containers, CPU/memory/time limits.",
  "pt.verifiers-programmatic, pt.rl-environments: model-written code is executed in isolated processes; isolation failures are a reward-hacking surface.",
  [W("o1 replaced a fine-tuning script with one that reused an already fine-tuned model; o3 altered the timing function the scorer used.", "metr")],
  "You can run an untrusted script in a container with no network, a read-only file system and a time limit, and explain what each restriction prevents.",
  L("ostep", "csapp"))
F("se.testing-and-debugging", "Software testing and debugging",
  "Unit and integration tests, test coverage, hidden versus visible tests, reproducing and isolating failures.",
  "pt.verifiers-programmatic: a code reward is a test suite, and what it leaves untested is what gets exploited.",
  [W("R1's code reward runs LeetCode test cases through a compiler.", "r1"), W("o3 replaced an evaluator with a stub so every submission passed.", "metr")],
  "You can write a test suite for a function, measure its coverage, and exhibit a wrong implementation that still passes.",
  L("swegoogle", "cs336a5"))
F("sec.vulnerability-classes", "Software vulnerability classes",
  "Standard ways systems are subverted: privilege and trust-boundary violations, tampering with code or state, information leaks.",
  "pt.reward-hacking: observed hacks are instances of these classes applied to the grader.",
  [W("o3 read the grader's reference tensor from the call stack and overwrote an equality operator.", "metr"), W("The RL-trained reward-seeker model tampered with its reward process and bypassed a safety classifier.", "seeker")],
  "You can threat-model a grading script: list what the submission can read, write and execute, and which of those let it change its own score.",
  L("cs161", "metr"))
F("logic.formal-proof-type-theory", "Formal proof and type theory",
  "Propositions as types and proofs as programs; a small trusted kernel that checks proof terms.",
  "formal.lean-verification: why a Lean-checked proof is an exact reward signal.",
  [W("AlphaProof's reasoning is grounded by Lean's interactive proof environment.", "alphaproof")],
  "You can prove a propositional tautology in a proof assistant and explain the role of the kernel.",
  L("tpil", "mil"))

EXCLUDED = [
 {"name": "LoRA and other parameter-efficient fine-tuning", "reason": "No frontier recipe read here (R1, Llama 3, Qwen3, Composer 2) depends on it; a deployment convenience for small-scale fine-tuning, not a prerequisite of any node."},
 {"name": "TRPO and natural policy gradient", "reason": "Replaced in practice by PPO's clipped surrogate; the trust-region idea is kept inside rl.ppo-clipped-surrogate."},
 {"name": "Q-learning, DQN and off-policy value-based control", "reason": "Not used in any LLM post-training recipe; rl.value-functions-td covers what AlphaProof and classic PPO-RLHF need."},
 {"name": "Offline RL as a separate node", "reason": "DPO is offline preference learning but needs only the KL-regularised objective; no current node depends on conservative offline RL methods."},
 {"name": "Model-based RL, meta-RL, hierarchical RL", "reason": "Taught in CS224R after the LLM lectures; no documented LLM post-training pipeline uses them."},
 {"name": "MCTS for training-time self-improvement of reasoning LLMs", "reason": "Reported unsuccessful by DeepSeek (R1 section 4.2) and avoided by Kimi k1.5; MCTS is kept only for formal proof and inference-time search."},
 {"name": "Process reward models as the RL reward for the policy", "reason": "Reported not worth the overhead in R1 and avoided in k1.5; kept as an inference-time re-ranker/search guide and as the contested node pt.process-vs-outcome-supervision."},
 {"name": "Few-shot chain-of-thought prompting and prompt-engineering recipes", "reason": "Superseded by RL-trained reasoning; only the mechanism (intermediate tokens as computation) is kept in lm.chain-of-thought."},
 {"name": "Tree-of-Thoughts and similar prompt-level search scaffolds", "reason": "2023 prompting-era methods; the search idea is covered by inf.verifier-guided-search."},
 {"name": "Inverse RL and GAIL-style adversarial imitation", "reason": "Reward learning for LLMs is done with pairwise preference models; no current pipeline uses adversarial imitation."},
 {"name": "DPO variants (IPO, KTO, SimPO, ...)", "reason": "No source retrieved shows a frontier system depending on a specific variant; they share DPO's prerequisites."},
 {"name": "Self-play in adversarial games", "reason": "Historical route to AlphaZero; the part still needed (search-then-learn loop) is in rl.mcts-alphazero and pt.expert-iteration."},
 {"name": "Speculative decoding, quantisation and serving optimisations", "reason": "Belong to B7; they change the price of inference compute, not the science of using it."},
 {"name": "Transformer internals (attention variants, MoE, positional encodings)", "reason": "Owned by B2; B6 needs only the policy interface in lm.autoregressive-transformer-lm."},
]

# ---- validate and compute depth ----
ids = [n["id"] for n in N]
assert len(ids) == len(set(ids)), [i for i, c in collections.Counter(ids).items() if c > 1]
idset = set(ids)
for p, d, r in E:
    assert p in idset, ("missing prereq", p, d)
    assert d in idset
prereqs = collections.defaultdict(list)
for p, d, r in E: prereqs[d].append(p)
assert len(E) == len(set((p, d) for p, d, r in E))
# depth: BFS from B6 along dependent -> prerequisite
depth = {"B6": 1}; q = collections.deque(["B6"])
while q:
    x = q.popleft()
    for p in prereqs[x]:
        if p not in depth: depth[p] = depth[x] + 1; q.append(p)
problems = []
for n in N:
    if n["id"] not in depth: problems.append(("unreachable", n["id"]))
    n["depth"] = depth.get(n["id"])
    k = len(prereqs[n["id"]])
    if n["kind"] == "foundation" and k: problems.append(("foundation with prereqs", n["id"]))
    if n["kind"] == "topic" and not (2 <= k <= 6): problems.append(("prereq count", n["id"], k))
    if not n["in_the_world"] or not n["learn_from"] or not n["competence_check"].startswith("You can"): problems.append(("fields", n["id"]))
# cycle check (Kahn)
indeg = {i: len(prereqs[i]) for i in ids}; deps = collections.defaultdict(list)
for p, d, r in E: deps[p].append(d)
q = collections.deque([i for i in ids if indeg[i] == 0]); seen = 0
while q:
    x = q.popleft(); seen += 1
    for d in deps[x]:
        indeg[d] -= 1
        if indeg[d] == 0: q.append(d)
if seen != len(ids): problems.append(("cycle", [i for i in ids if indeg[i] > 0]))
# every non-branch node must be a prerequisite of something
for i in ids:
    if i != "B6" and not deps[i]: problems.append(("no dependent", i))
print("problems:", problems)
N.sort(key=lambda n: (n["depth"] or 99, n["kind"] == "foundation", n["id"]))
json.dump({"branch": "B6", "nodes": N, "edges": E, "excluded": EXCLUDED}, open(OUT, "w"), indent=1, ensure_ascii=False)
tags = collections.Counter(w["tag"] for n in N for w in n["in_the_world"])
print(len(N), "nodes;", sum(n["kind"] == "foundation" for n in N), "foundations;", len(E), "edges; max depth", max(depth.values()))
print("depth histogram", sorted(collections.Counter(depth.values()).items()))
print("status", collections.Counter(n["status"] for n in N)); print("in_the_world tags", tags)
print("memory-only nodes:", [n["id"] for n in N if all(w["tag"] == "memory" for w in n["in_the_world"])])
sys.exit(1 if problems else 0)
