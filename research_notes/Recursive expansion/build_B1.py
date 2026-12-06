import json, collections, sys
OUT = "~/llm-learning-graph/research_notes/Recursive expansion/subgraph_B1.json"
A = "https://arxiv.org/abs/"
# source key -> (title, year, url, tag)
S = {
 "deletang": ("Language Modeling Is Compression (Delétang et al., ICLR 2024)", 2024, A+"2309.10668", "fetched"),
 "llmcomp26": ("High-Throughput LLM-Based Compression and What It Takes (Adams et al.)", 2026, A+"2610.17586", "fetched"),
 "hybrid26": ("Investigating the Fundamental Limit: A Feasibility Study of Hybrid-Neural Archival (Armstrong et al.)", 2026, A+"2603.25526", "fetched"),
 "lotfi23": ("Non-Vacuous Generalization Bounds for Large Language Models (Lotfi et al., ICML 2024)", 2024, A+"2312.17173", "fetched"),
 "lotfi24": ("Unlocking Tokens as Data Points for Generalization Bounds on Larger Language Models (Lotfi et al.)", 2024, A+"2407.18158", "fetched"),
 "wilson": ("Deep Learning is Not So Mysterious or Different (Wilson, ICML 2025)", 2025, A+"2503.02113", "fetched"),
 "ms24": ("The Expressive Power of Transformers with Chain of Thought (Merrill & Sabharwal, ICLR 2024)", 2024, A+"2310.07923", "fetched"),
 "li24": ("Chain of Thought Empowers Transformers to Solve Inherently Serial Problems (Li et al., ICLR 2024)", 2024, A+"2402.12875", "fetched"),
 "strobl": ("What Formal Languages Can Transformers Express? A Survey (Strobl et al., TACL 2024)", 2024, A+"2311.00208", "fetched"),
 "logdepth": ("A Little Depth Goes a Long Way: The Expressive Power of Log-Depth Transformers (Merrill & Sabharwal)", 2025, A+"2503.03961", "fetched"),
 "cotlower": ("Lower Bounds for Chain-of-Thought Reasoning in Hard-Attention Transformers (Amiri et al.)", 2025, A+"2502.02393", "fetched"),
 "kalai23": ("Calibrated Language Models Must Hallucinate (Kalai & Vempala, STOC 2024)", 2024, A+"2311.14648", "fetched"),
 "kalai25": ("Why Language Models Hallucinate (Kalai, Nachum, Vempala, Zhang; OpenAI)", 2025, A+"2509.04664", "fetched"),
 "mirage": ("Are Emergent Abilities of Large Language Models a Mirage? (Schaeffer et al., NeurIPS 2023)", 2023, A+"2304.15004", "fetched"),
 "emsurvey": ("Emergent Abilities in Large Language Models: A Survey (Berti et al., rev. Aug 2026)", 2026, A+"2503.05788", "fetched"),
 "iclsurvey": ("The Mystery of In-Context Learning: A Comprehensive Survey on Interpretation and Analysis (Zhou et al., EMNLP 2024)", 2024, "https://arxiv.org/html/2311.00237v3", "snippet"),
 "garg": ("What Can Transformers Learn In-Context? A Case Study of Simple Function Classes (Garg et al.)", 2022, A+"2208.01066", "fetched"),
 "oswald": ("Transformers learn in-context by gradient descent (von Oswald et al., ICML 2023)", 2023, A+"2212.07677", "fetched"),
 "fu": ("Transformers Learn to Achieve Second-Order Convergence Rates for In-Context Linear Regression (Fu et al., rev. 2024)", 2024, A+"2310.17086", "fetched"),
 "xie": ("An Explanation of In-context Learning as Implicit Bayesian Inference (Xie et al., ICLR 2022)", 2022, A+"2111.02080", "fetched"),
 "raventos": ("Pretraining task diversity and the emergence of non-Bayesian in-context learning for regression (Raventós et al.)", 2023, A+"2306.15063", "fetched"),
 "pfn": ("Transformers Can Do Bayesian Inference (Müller et al., rev. 2024)", 2024, A+"2112.10510", "fetched"),
 "tabpfn": ("Accurate predictions on small data with a tabular foundation model (Hollmann et al., Nature 637)", 2025, "https://pmc.ncbi.nlm.nih.gov/articles/PMC11711098/", "snippet"),
 "olsson": ("In-context Learning and Induction Heads (Olsson et al., Anthropic)", 2022, A+"2209.11895", "fetched"),
 "todd": ("Function Vectors in Large Language Models (Todd et al., ICLR 2024)", 2024, A+"2310.15213", "fetched"),
 "hendel": ("In-Context Learning Creates Task Vectors (Hendel et al.)", 2023, A+"2310.15916", "fetched"),
 "dherin": ("Learning without training: The implicit dynamics of in-context learning (Dherin et al., Google; rev. Jun 2026)", 2026, A+"2507.16003", "fetched"),
 "manyshot": ("Many-Shot In-Context Learning (Agarwal et al., Google DeepMind)", 2024, A+"2404.11018", "fetched"),
 "nanda": ("Progress measures for grokking via mechanistic interpretability (Nanda et al., ICLR 2023)", 2023, A+"2301.05217", "fetched"),
 "grokllm": ("Grokking in LLM Pretraining? Monitor Memorization-to-Generalization without Test (Li et al., rev. Feb 2026)", 2026, A+"2506.21551", "fetched"),
 "bartlett": ("Benign Overfitting in Linear Regression (Bartlett et al., PNAS 2020)", 2020, A+"1906.11300", "fetched"),
 "nakkiran": ("Deep Double Descent: Where Bigger Models and More Data Hurt (Nakkiran et al.)", 2019, A+"1912.02292", "fetched"),
 "kubo": ("Deep Exploration of Epoch-wise Double Descent in Noisy Data (Kubo et al.)", 2026, A+"2601.08316", "snippet"),
 "zhang17": ("Understanding deep learning requires rethinking generalization (Zhang et al., ICLR 2017)", 2017, A+"1611.03530", "fetched"),
 "gan": ("Beyond the Black Box: A Survey on the Theory and Mechanism of Large Language Models (Gan et al., rev. Mar 2026)", 2026, A+"2601.02907", "fetched"),
 "utm": ("Learning Universal Predictors (Grau-Moya et al., Google DeepMind)", 2024, A+"2401.14953", "fetched"),
 "kt": ("The KoLMogorov Test: Compression by Code Generation (Yoran et al., Meta)", 2025, A+"2503.13992", "fetched"),
 "malach": ("Auto-Regressive Next-Token Predictors are Universal Learners (Malach, ICML 2024)", 2024, A+"2309.06979", "fetched"),
 "pitfalls": ("The pitfalls of next-token prediction (Bachmann & Nagarajan, ICML 2024; rev. 2025)", 2025, A+"2403.06963", "fetched"),
 "dsv3": ("DeepSeek-V3 Technical Report", 2024, "https://arxiv.org/html/2412.19437v2", "snippet"),
 "r1": ("DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (rev. Jan 2026)", 2026, A+"2501.12948", "fetched"),
 "k2": ("Kimi K2: Open Agentic Intelligence (rev. Feb 2026)", 2026, A+"2507.20534", "fetched"),
 "k2note": ("Kimi K2: Open Agentic Intelligence (as read in this project's pretraining_architecture.md)", 2026, "https://arxiv.org/html/2507.20534v2", "snippet"),
 "muon": ("Muon is Scalable for LLM Training (Liu et al., Moonshot)", 2025, A+"2502.16982", "fetched"),
 "mup": ("Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer (Yang et al.)", 2022, A+"2203.03466", "fetched"),
 "umup": ("u-μP: The Unit-Scaled Maximal Update Parametrization (Blake et al., rev. Jan 2025)", 2025, A+"2407.17465", "fetched"),
 "soudry": ("The Implicit Bias of Gradient Descent on Separable Data (Soudry et al., JMLR 2018; rev. 2024)", 2018, A+"1710.10345", "fetched"),
 "eos": ("Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability (Cohen et al.)", 2021, A+"2103.00065", "fetched"),
 "kaplan": ("Scaling Laws for Neural Language Models (Kaplan et al.)", 2020, A+"2001.08361", "fetched"),
 "epoch": ("Chinchilla Scaling: A replication attempt (Besiroglu et al., Epoch AI)", 2024, A+"2404.10102", "fetched"),
 "miller": ("Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (Miller, Anthropic)", 2024, A+"2411.00640", "fetched"),
 "cs336": ("Stanford CS336 Language Modeling from Scratch, Spring 2026 (course page)", 2026, "https://cs336.stanford.edu/", "fetched"),
 "mit": ("MIT 6.7960 Deep Learning, Fall 2026 (schedule)", 2026, "https://deeplearning6-7960.github.io", "fetched"),
 "coconut": ("Training Large Language Models to Reason in a Continuous Latent Space (Hao et al., Meta; rev. Aug 2026)", 2026, A+"2412.06769", "fetched"),
 "arora": ("A Theory for Emergence of Complex Skills in Language Models (Arora & Goyal)", 2023, A+"2307.15936", "fetched"),
 "zhao26": ("From Approximation to Emergence: A Theory of Deep Learning (Zhao, monograph)", 2026, A+"2607.01311", "fetched"),
 "cs224n": ("Stanford CS224N Winter 2026 (as read in this project's theory_curricula.md)", 2026, "https://web.stanford.edu/class/cs224n/", "snippet"),
 "gpt4": ("GPT-4 Technical Report (as read in this project's pretraining_architecture.md)", 2023, A+"2303.08774", "snippet"),
}
def w(key, claim):
    t, y, u, tag = S[key]
    return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag}
def L(title, year, url): return {"title": title, "year": year, "url": url}

# learn-from resources
R = {
 "slp3": L("Jurafsky & Martin, Speech and Language Processing 3rd ed. draft (ch. 3 N-gram LMs, ch. 4 Logistic Regression, ch. 7 Transformers)", 2026, "https://web.stanford.edu/~jurafsky/slp3/"),
 "cs336": L("Stanford CS336 Language Modeling from Scratch (Assignment 1: Basics)", 2026, "https://cs336.stanford.edu/"),
 "mackay": L("MacKay, Information Theory, Inference, and Learning Algorithms (ch. 1-6 on source coding and arithmetic coding; free PDF, still the standard text)", 2003, "https://www.inference.org.uk/itila/book.html"),
 "d2linfo": L("Dive into Deep Learning, mathematics part: Information Theory and Divergences", 2026, "https://d2l.ai/"),
 "deletang": L("Delétang et al., Language Modeling Is Compression", 2024, A+"2309.10668"),
 "grunwald": L("Grünwald, A tutorial introduction to the minimum description length principle", 2004, "https://arxiv.org/abs/math/0406077"),
 "wilson": L("Wilson, Deep Learning is Not So Mysterious or Different (sections on Kolmogorov complexity, countable-hypothesis and PAC-Bayes bounds)", 2025, A+"2503.02113"),
 "alquier": L("Alquier, User-friendly introduction to PAC-Bayes bounds (rev. 2025)", 2025, A+"2110.11216"),
 "uml": L("Shalev-Shwartz & Ben-David, Understanding Machine Learning: From Theory to Algorithms (free PDF; ch. 2-6, 26)", 2014, "https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/"),
 "bach": L("Bach, Learning Theory from First Principles (MIT Press 2024; free PDF)", 2024, "https://www.di.ens.fr/~fbach/ltfp_book.pdf"),
 "telgarsky": L("Telgarsky, Deep learning theory lecture notes (the notes MIT 6.7960 points to)", 2021, "https://mjt.cs.illinois.edu/dlt/"),
 "udl": L("Prince, Understanding Deep Learning (ch. 8 Measuring performance, ch. 20 Why does deep learning work?; free PDF)", 2025, "https://udlbook.github.io/udlbook/"),
 "belkin": L("Belkin, Fit without fear: remarkable mathematical phenomena of deep learning through the prism of interpolation", 2021, A+"2105.14368"),
 "hastie": L("Hastie, Montanari, Rosset, Tibshirani, Surprises in High-Dimensional Ridgeless Least Squares Interpolation", 2020, A+"1903.08560"),
 "nanda": L("Nanda et al., Progress measures for grokking via mechanistic interpretability", 2023, A+"2301.05217"),
 "arena": L("ARENA curriculum, chapter 1 Transformer Interpretability (grokking and induction-head exercises)", 2025, "https://www.arena.education/"),
 "mitdl": L("MIT 6.7960 Deep Learning, Fall 2026 (lectures: Approximation theory, Generalization Theory, Scaling Laws)", 2026, "https://deeplearning6-7960.github.io"),
 "pdlt": L("Roberts, Yaida, Hanin, The Principles of Deep Learning Theory", 2021, A+"2106.10165"),
 "mup": L("Yang et al., Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer", 2022, A+"2203.03466"),
 "iclsurvey": L("Zhou et al., The Mystery of In-Context Learning: A Comprehensive Survey on Interpretation and Analysis", 2024, "https://arxiv.org/html/2311.00237v3"),
 "cmu": L("CMU 11-711 Advanced NLP, Spring 2026 (lecture: Scaling Laws and In-Context Learning)", 2026, "https://cmu-l3.github.io/anlp-spring2026"),
 "garg": L("Garg et al., What Can Transformers Learn In-Context? (with released code)", 2022, A+"2208.01066"),
 "oswald": L("von Oswald et al., Transformers learn in-context by gradient descent", 2023, A+"2212.07677"),
 "xie": L("Xie et al., An Explanation of In-context Learning as Implicit Bayesian Inference", 2022, A+"2111.02080"),
 "pfn": L("Müller et al., Transformers Can Do Bayesian Inference", 2024, A+"2112.10510"),
 "framework": L("Elhage et al., A Mathematical Framework for Transformer Circuits (Anthropic)", 2021, "https://transformer-circuits.pub/2021/framework/index.html"),
 "strobl": L("Strobl et al., What Formal Languages Can Transformers Express? A Survey", 2024, A+"2311.00208"),
 "ms24": L("Merrill & Sabharwal, The Expressive Power of Transformers with Chain of Thought", 2024, A+"2310.07923"),
 "sipser": L("Sipser, Introduction to the Theory of Computation, 3rd ed. (ch. 1-3 automata, ch. 7-9 complexity, section 9.3 circuits); MIT 18.404J on OCW follows it", 2020, "https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/"),
 "arorabarak": L("Arora & Barak, Computational Complexity: A Modern Approach (ch. 6 Boolean circuits, ch. 14 circuit lower bounds; draft online)", 2009, "https://theory.cs.princeton.edu/complexity/"),
 "mirage": L("Schaeffer, Miranda, Koyejo, Are Emergent Abilities of Large Language Models a Mirage?", 2023, A+"2304.15004"),
 "emsurvey": L("Berti, Giorgi, Kasneci, Emergent Abilities in Large Language Models: A Survey (rev. Aug 2026)", 2026, A+"2503.05788"),
 "kalai25": L("Kalai, Nachum, Vempala, Zhang, Why Language Models Hallucinate", 2025, A+"2509.04664"),
 "kalai23": L("Kalai & Vempala, Calibrated Language Models Must Hallucinate", 2024, A+"2311.14648"),
 "guo": L("Guo et al., On Calibration of Modern Neural Networks (reliability diagrams, ECE, temperature scaling)", 2017, A+"1706.04599"),
 "karpathy": L("Karpathy, Neural Networks: Zero to Hero (micrograd, makemore, Let's build GPT)", 2023, "https://karpathy.ai/zero-to-hero.html"),
 "raschka": L("Raschka, Build a Large Language Model (From Scratch), ch. 3-5 (code repo)", 2024, "https://github.com/rasbt/LLMs-from-scratch"),
 "mml": L("Deisenroth, Faisal, Ong, Mathematics for Machine Learning (free PDF)", 2020, "https://mml-book.github.io/"),
 "1806": L("MIT 18.06 Linear Algebra (Strang), OCW", 2011, "https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/"),
 "3b1bla": L("3Blue1Brown, Essence of Linear Algebra", 2016, "https://www.3blue1brown.com/topics/linear-algebra"),
 "3b1bcalc": L("3Blue1Brown, Essence of Calculus", 2017, "https://www.3blue1brown.com/topics/calculus"),
 "1802": L("MIT 18.02 Multivariable Calculus, OCW", 2007, "https://ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/"),
 "stat110": L("Blitzstein, Harvard Stat 110 Probability (lectures and free book)", 2019, "https://stat110.hsites.harvard.edu/"),
 "cs109": L("Stanford CS109 Probability for Computer Scientists (the course CS336 names as its probability prerequisite)", 2025, "https://web.stanford.edu/class/cs109/"),
 "islp": L("James, Witten, Hastie, Tibshirani, Taylor, An Introduction to Statistical Learning with Applications in Python (free PDF)", 2023, "https://www.statlearning.com/"),
 "vershynin": L("Vershynin, High-Dimensional Probability (ch. 2 concentration of sums; free PDF)", 2018, "https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-book.html"),
 "murphy": L("Murphy, Probabilistic Machine Learning: An Introduction (ch. 4 Statistics, ch. 6 Information theory; free PDF)", 2022, "https://probml.github.io/pml-book/book1.html"),
 "boyd": L("Boyd & Vandenberghe, Convex Optimization (ch. 2-5, 9; free PDF)", 2004, "https://web.stanford.edu/~boyd/cvxbook/"),
 "d2lopt": L("Dive into Deep Learning, Optimization Algorithms chapter", 2026, "https://d2l.ai/"),
 "pytorch": L("PyTorch tutorial: A Gentle Introduction to torch.autograd", 2025, "https://pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html"),
 "pytut": L("The Python Tutorial (official documentation)", 2026, "https://docs.python.org/3/tutorial/"),
 "goldberg": L("Goldberg, What Every Computer Scientist Should Know About Floating-Point Arithmetic", 1991, "https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html"),
 "6042": L("MIT 6.042J Mathematics for Computer Science, OCW (logic, proofs, graphs)", 2010, "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/"),
 "6006": L("MIT 6.006 Introduction to Algorithms, OCW", 2020, "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/"),
 "miller": L("Miller, Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations", 2024, A+"2411.00640"),
 "gan": L("Gan et al., Beyond the Black Box: A Survey on the Theory and Mechanism of Large Language Models", 2026, A+"2601.02907"),
 "zhao26": L("Zhao, From Approximation to Emergence: A Theory of Deep Learning (proof-oriented monograph)", 2026, A+"2607.01311"),
 "bda": L("Gelman et al., Bayesian Data Analysis, 3rd ed. (ch. 1-3; free PDF)", 2013, "http://www.stat.columbia.edu/~gelman/book/"),
}

N = []  # nodes
E = []  # edges
def node(id, name, kind, definition, why, status, note, world, check, learn, prereqs=()):
    N.append({"id": id, "name": name, "kind": kind, "depth": None, "definition": definition, "why_needed": why,
              "status": status, "status_note": note, "in_the_world": world, "competence_check": check,
              "learn_from": [R[k] for k in learn]})
    for p, reason in prereqs: E.append([p, id, reason])

# ---------------- level 1
node("B1", "Learning theory and the LM objective", "topic",
 "Why maximum-likelihood next-token prediction yields general capability, and what can be proved about it: loss as code length, statistical limits of the objective, generalisation of over-parameterised models, in-context learning, expressivity with and without chain of thought, and the emergence debate.",
 "Level-1 branch of ROOT. It defines the quantity B3 minimises and B5 fits power laws to, and it is the only branch whose claims are theorems.",
 "contested", "The mathematics (coding, bounds, complexity classes) is settled; which explanation accounts for trained frontier models is not. Gan et al. 2026 describe theoretical understanding as 'disproportionately nascent'.",
 [w("gan", "A 2026 survey organises LLM theory by lifecycle stage and names three open frontier problems: limits of synthetic-data self-improvement, bounds on safety guarantees, mechanistic origins of emergent intelligence."),
  w("mit", "MIT 6.7960 (Fall 2026) schedules 'Approximation theory', 'Generalization Theory', 'Representation Learning: Information Theory' and 'Foundation Models: Scaling Laws' as separate lectures.")],
 "You can take any claim about an LLM ('it compresses', 'it cannot do X in one pass', 'it must hallucinate', 'the ability emerged') and say whether it is a theorem, a fitted empirical law or a contested hypothesis, naming the assumptions.",
 ["gan", "zhao26"],
 [("theory.info.prediction-as-compression", "Gives the loss its meaning: bits per token."),
  ("theory.lm.calibration-hallucination-limits", "What the log-loss objective provably forces (calibration) and what follows (a hallucination floor)."),
  ("theory.generalisation.overparameterised-models", "Why a model with more parameters than constraints predicts unseen text."),
  ("theory.icl.in-context-learning", "Why a frozen model learns from its prompt."),
  ("theory.expressivity.transformers-chain-of-thought", "What one forward pass can compute and what reasoning tokens add."),
  ("theory.emergence.emergent-abilities-debate", "Whether capability arrives smoothly or in jumps as loss falls.")])

# ---------------- level 2
node("theory.info.prediction-as-compression", "Prediction as compression: cross-entropy is code length", "topic",
 "A model that assigns probability p to the next symbol can encode it in about -log2 p bits with an arithmetic coder, so the training loss in bits per token is the compressed size per token, and any compressor defines a predictor. Counting the model's own size gives a two-part (MDL) code.",
 "B1 needs it as the settled core: it is why 'lower loss' is a model-independent measure of knowledge, why B5's scaling laws track loss, and why dataset size bounds useful model size.",
 "stable-foundation", "Shannon 1948 mathematics; the LLM-scale measurements are 2023-2026 and active.",
 [w("deletang", "Chinchilla 70B, trained mainly on text, compresses ImageNet patches to 43.4% and LibriSpeech to 16.4% of raw size, beating PNG (58.5%) and FLAC (30.3%)."),
  w("llmcomp26", "An Oct 2026 systems study runs LLM + arithmetic coding on vLLM and TensorRT-LLM, reaching 181 kB/s at compression ratio 7.17 on one A100, stating that 'next-token probabilities can be converted into code lengths'.")],
 "You can turn a small language model into a lossless compressor with an arithmetic coder, check that the file size matches the summed -log2 p of the text to within a few bits, and explain why adding the weights' size changes which model wins.",
 ["deletang", "mackay"],
 [("ml.lm.autoregressive-mle-objective", "The per-token conditional probabilities are exactly what the coder consumes."),
  ("theory.info.source-coding-arithmetic-coding", "The construction that turns probabilities into a code within 2 bits of -log2 p(sequence)."),
  ("math.info.entropy-cross-entropy-kl", "Expected code length = cross-entropy; the excess over entropy is the KL divergence."),
  ("theory.info.kolmogorov-mdl", "Two-part codes: model description length must be added, which is what limits model size for a fixed dataset.")])

node("theory.lm.calibration-hallucination-limits", "Statistical limits of next-token prediction: calibration and the hallucination floor", "topic",
 "Results that follow from the objective alone, independent of architecture: minimising log loss pushes a model toward calibration; a calibrated generator must emit false 'arbitrary facts' at a rate near the fraction of facts seen once in training (a Good-Turing estimate); generation errors reduce to errors in a binary 'is this valid?' classification; teacher forcing can fail to learn planning tasks.",
 "B1 needs it for the 'what can be proved' half of its definition: these are the few theorems about what pretraining must get wrong, and they explain why post-training (B6) and evaluation scoring (B10) are where hallucination is addressed.",
 "current", "Theorems are accepted; disputed is how much of deployed-model hallucination they explain versus evaluation incentives and retrieval.",
 [w("kalai25", "OpenAI researchers argue hallucinations 'originate simply as errors in binary classification' and persist because benchmarks reward guessing over abstaining; they propose changing how leaderboards score uncertain answers."),
  w("kalai23", "For facts that appear once in training, a calibrated LM hallucinates at a rate close to the Good-Turing estimate, 'having nothing to do with the transformer LM architecture or data quality'."),
  w("pitfalls", "Teacher-forced next-token training fails on a minimal planning task for both Transformer and Mamba; a multi-token 'teacherless' objective fixes it.")],
 "You can compute the Good-Turing singleton rate of a toy fact corpus, train a small LM on it, and show its rate of invented facts tracks that number while it stays calibrated.",
 ["kalai25", "kalai23"],
 [("ml.lm.autoregressive-mle-objective", "The theorems are statements about any minimiser of this loss."),
  ("math.stats.proper-scoring-rules-calibration", "The argument starts from log loss being a proper scoring rule, hence calibration."),
  ("ml.supervised-learning-generalisation", "The 2025 result is a reduction from generation to binary classification error.")])

node("theory.generalisation.overparameterised-models", "Generalisation in over-parameterised models", "topic",
 "Why networks that can fit random labels still predict held-out data: the phenomena (interpolation, double descent, benign overfitting, grokking), the bounds that are non-vacuous for LLMs (compression/PAC-Bayes), and the rival explanations (implicit bias of the optimiser versus soft inductive bias of the hypothesis space).",
 "B1 needs it to answer 'why does minimising training loss on trillions of tokens give a model that works on new text'; it is also what licenses B5's habit of reading train loss as test loss in one-epoch training.",
 "contested", "Phenomena established; explanation disputed. Zhang et al. 2017 say classical theory fails; Wilson 2025 says PAC-Bayes and countable-hypothesis bounds already explain it and the phenomena are not specific to neural networks.",
 [w("lotfi24", "Using martingale bounds over tokens rather than documents, non-vacuous generalisation bounds are obtained for deployed-quality models up to LLaMA2-70B."),
  w("wilson", "Benign overfitting, double descent and over-parameterisation 'can be rigorously characterized using long-standing generalization frameworks such as PAC-Bayes and countable hypothesis bounds'."),
  w("mit", "MIT 6.7960 Fall 2026 'Generalization Theory' lecture lists Zhang et al. 2017, Wilson 2025 and the double-descent paper as its readings.")],
 "You can reproduce random-label fitting and a double-descent curve on a small model, then state which of uniform convergence, PAC-Bayes and implicit-bias arguments does and does not explain each observation.",
 ["wilson", "udl"],
 [("theory.generalisation.uniform-convergence-bounds", "The classical account whose failure on random labels defines the puzzle."),
  ("theory.generalisation.pac-bayes-compression-bounds", "The only bounds shown non-vacuous for LLMs."),
  ("theory.generalisation.double-descent-benign-overfitting", "The exactly solvable case where interpolation provably generalises."),
  ("theory.dynamics.implicit-bias-feature-learning", "The rival explanation: the optimiser, not the hypothesis class, selects simple solutions."),
  ("theory.generalisation.grokking", "The dynamic version of the puzzle: generalisation long after fitting.")])

node("theory.icl.in-context-learning", "Theory of in-context learning", "topic",
 "Accounts of how a frozen transformer improves on a task from examples in its prompt. Four families: mechanistic circuits (induction heads, function/task vectors), regression-function learning, gradient descent in the forward pass, and implicit Bayesian inference; plus the split between recognising a pretrained skill and learning a new one.",
 "B1 needs it because prompt-time learning is the capability that makes one pretrained model general; B8's context engineering and B6's few-shot behaviour rest on it.",
 "contested", "Four rival accounts; evidence mostly from small transformers on synthetic tasks. Whether ICL in real LLMs is gradient descent is disputed (Fu et al.: Newton-like, not GD); a 2026 monograph treats the accounts as complementary.",
 [w("manyshot", "With hundreds to thousands of in-context examples, frontier LLMs override pretraining biases, learn high-dimensional numeric functions and match fine-tuning; next-token loss is a poor indicator of downstream ICL performance."),
  w("dherin", "Google researchers show a forward pass with context equals a pass without context but with the MLP weights changed by a low-rank update that encodes the context."),
  w("iclsurvey", "The EMNLP 2024 survey groups explanations into mechanistic, regression-function, gradient-descent and Bayesian families and warns most evidence is from simplified settings.")],
 "You can train a small transformer on in-context linear regression, compare its predictions to least squares, ridge and k steps of gradient descent, and argue which account the result supports and why it may not transfer to an LLM.",
 ["iclsurvey", "cmu"],
 [("ml.lm.autoregressive-mle-objective", "ICL is defined as loss falling at later token positions under this objective."),
  ("ml.transformer.self-attention-block", "Every account is a claim about what attention layers compute over the context."),
  ("theory.icl.regression-and-gradient-descent-account", "Two of the four accounts."),
  ("theory.icl.bayesian-inference-account", "The third account."),
  ("interp.circuits.induction-heads-task-vectors", "The fourth account, and the only one tested inside large models.")])

node("theory.expressivity.transformers-chain-of-thought", "Expressivity of transformers and the power of chain of thought", "topic",
 "Upper and lower bounds on what a transformer can compute, stated as complexity classes. A fixed-depth transformer answering in one pass is inside TC0 (AC0 with constant-bit precision), so it cannot solve inherently serial problems; generating T intermediate tokens lets it simulate circuits of size T, and polynomially many steps give exactly P. Results depend on attention type, precision, uniformity and number of decoding steps.",
 "B1 needs it to explain why reasoning tokens add capability at all, the premise behind B6's inference-time compute.",
 "current", "Theorems are rigorous but about idealised models and about what is representable, not what training finds. Empirically transformers need scratchpads even for some TC0 problems (parity, multiplication). The log-step bound is stated differently in two Merrill-Sabharwal papers.",
 [w("ms24", "Log-many decoding steps add little; linear steps (with projected pre-norm) allow all regular languages; polynomial steps with generalised pre-norm recognise exactly P."),
  w("li24", "Constant-depth, constant-bit-precision transformers are limited to AC0 without CoT; with T CoT steps and O(log n) embedding size they solve anything Boolean circuits of size T solve."),
  w("r1", "DeepSeek-R1 uses pure RL to develop reasoning patterns (self-reflection, verification) expressed as generated reasoning, with gains on mathematics and coding; this is the deployed practice the theorems describe."),
  w("logdepth", "Depth growing as log n suffices for regular languages and graph connectivity, and the predicted depth matches what trained transformers need.")],
 "You can state the TC0 upper bound with its assumptions, name a problem it rules out for one-pass answers (for example permutation composition or graph connectivity on long inputs), and show by experiment that a scratchpad lets a small transformer solve it.",
 ["strobl", "ms24"],
 [("cs.theory.circuit-complexity-formal-languages", "The bounds are stated in AC0, TC0, L, P and the Chomsky hierarchy."),
  ("ml.transformer.self-attention-block", "The object being bounded; proofs go layer by layer through attention and MLP."),
  ("ml.lm.autoregressive-mle-objective", "Chain of thought is the autoregressive loop: each generated token is fed back as input."),
  ("math.numerics.floating-point", "The class changes with precision: constant-bit gives AC0, log-precision gives TC0, unbounded gives Turing-completeness.")])

node("theory.emergence.emergent-abilities-debate", "Emergence: abrupt abilities or metric artefact", "topic",
 "The dispute over whether abilities appear discontinuously with scale. Definition (absent in small, present in large models), the metric critique (exact-match over L tokens turns a smooth per-token gain into a cliff), progress measures that reveal continuous change under an apparent jump, and skill-composition theories that derive emergence from scaling laws.",
 "B1 needs it because 'general capability from next-token prediction' is a claim about how abilities arrive as loss falls; it decides whether B5 can forecast capabilities and whether B10's metrics can be trusted to show them.",
 "contested", "Disputed: real phase transitions versus artefacts of nonlinear metrics, problem type or training dynamics. The 2026 revision of the Berti survey calls it 'an intense scientific debate' and the term inconsistently used.",
 [w("emsurvey", "The survey (revised Aug 2026) reviews whether emergent abilities are truly emergent or depend on training dynamics, problem type or metric, and says they 'remain poorly understood'."),
  w("mirage", "For a fixed task and model family, nonlinear or discontinuous metrics produce apparent emergence where linear or continuous metrics show smooth, predictable change."),
  w("arora", "Arora & Goyal derive from the empirical scaling laws that competence on k-tuples of skills emerges at about the same rate as on single skills ('slingshot generalization')."),
  w("mit", "MIT 6.7960 Fall 2026 lists Wei et al. 'Emergent Abilities of Large Language Models' as reading for its scaling-laws lecture.")],
 "You can take per-token accuracy that rises smoothly across model sizes, show that exact-match on a 10-token answer looks like a sudden jump, and say what extra evidence would separate a real phase transition from this artefact.",
 ["emsurvey", "mirage"],
 [("ml.lm.autoregressive-mle-objective", "The artefact argument is arithmetic on per-token probability: p per token becomes p^L for the whole answer."),
  ("theory.generalisation.grokking", "The best-documented genuine phase transition, with a continuous progress measure underneath."),
  ("math.stats.regression", "Claims of unpredictability are claims that a fitted trend across scales fails to extrapolate."),
  ("math.stats.hypothesis-testing-ci", "Small test sets cannot resolve low accuracies, so 'absent' may mean 'below measurement resolution'.")])

# ---------------- level 3
node("ml.lm.autoregressive-mle-objective", "Autoregressive factorisation and the next-token maximum-likelihood objective", "topic",
 "Write the probability of a token sequence as a product of next-token conditionals, fit them by minimising average cross-entropy (maximum likelihood, teacher forcing), report perplexity = exp(loss), and generate by sampling one token at a time and feeding it back.",
 "Conceptual root of B1: compression consumes its conditionals, the hallucination theorems are about its minimisers, ICL is measured as its loss by position, chain of thought is its sampling loop, and the emergence artefact is arithmetic on its per-token probabilities.",
 "stable-foundation", "The objective itself is unchanged since n-gram models; active variants are multi-token prediction auxiliaries and distillation.",
 [w("dsv3", "DeepSeek-V3 trains on next-token cross-entropy plus a depth-1 multi-token-prediction auxiliary loss (weight 0.3 for the first 10T tokens, 0.1 for the remaining 4.8T)."),
  w("gpt4", "Every lab report read for this project states next-token prediction as the pretraining objective; GPT-4's report says so explicitly."),
  w("kaplan", "Scaling laws are stated in this loss: cross-entropy falls as a power law in parameters, data and compute over seven orders of magnitude.")],
 "You can write the chain-rule factorisation, compute the loss and perplexity of a tiny model on a held-out string by hand, and implement teacher-forced training and temperature sampling for a character-level model.",
 ["slp3", "karpathy"],
 [("math.prob.conditional-bayes", "The factorisation is the chain rule of probability."),
  ("math.stats.estimation-mle", "Training is maximum likelihood over the corpus."),
  ("ml.softmax-classification", "Each step is a softmax classification over the vocabulary."),
  ("math.info.entropy-cross-entropy-kl", "The loss is a cross-entropy; perplexity is its exponential.")])

node("theory.info.source-coding-arithmetic-coding", "Source coding and arithmetic coding", "topic",
 "Shannon's source coding theorem (no lossless code beats entropy on average), prefix codes and the Kraft inequality (code lengths correspond to probabilities), and arithmetic coding, which encodes a whole sequence into an interval of width p(sequence) using any sequential predictor.",
 "prediction-as-compression needs the actual construction: without arithmetic coding the equality of loss and file size is only an analogy.",
 "stable-foundation", "1948-1987 results, taught unchanged; in production inside every modern codec and now in LLM-based compressors.",
 [w("deletang", "The paper's compressors are LLMs driving an arithmetic coder; it notes any compressor can conversely be used as a conditional generative model."),
  w("hybrid26", "A 2026 archival study finds LLM + entropy coding reaches 0.39 bits/char on memorised literature and 0.75 on unseen news, and that GPU non-determinism breaks decoding unless logits are quantised.")],
 "You can prove the Kraft inequality, implement an integer arithmetic coder driven by an arbitrary next-symbol model, and show its output length is within 2 bits of -log2 p(sequence).",
 ["mackay", "deletang"],
 [("math.info.entropy-cross-entropy-kl", "The theorem's bound is the entropy; the coder's cost is the cross-entropy."),
  ("math.prob.conditional-bayes", "The coder narrows its interval by successive conditional probabilities."),
  ("cs.algorithms-complexity", "Prefix codes are binary trees; the coder is a streaming algorithm with integer state."),
  ("math.numerics.floating-point", "Encoder and decoder must compute bit-identical probabilities, so finite precision is part of the design.")])

node("theory.info.kolmogorov-mdl", "Kolmogorov complexity, Solomonoff induction and minimum description length", "topic",
 "The length of the shortest program that prints a string as an (uncomputable) measure of its information; the universal prior that weights hypotheses by 2^-length; and MDL, the computable practice of choosing the model that minimises model bits plus data-given-model bits.",
 "prediction-as-compression needs the two-part code to count model size; PAC-Bayes/compression bounds need a prior over hypotheses by description length, which is how LLM bounds become non-vacuous.",
 "current", "Old mathematics (1960s) with a 2024-2026 revival as the formal statement of 'simplicity bias'; uncomputability means every use is an approximation.",
 [w("utm", "DeepMind trains transformers on data generated by universal Turing machines to amortise Solomonoff induction and reports they learn universal prediction strategies."),
  w("kt", "Meta's KoLMogorov Test asks code LLMs for the shortest program producing a sequence; GPT-4o and Llama-3.1-405B do poorly on natural and synthetic data."),
  w("lotfi23", "LLM generalisation bounds are compression bounds: the model is squeezed into few bits (SubLoRA) and its compressed size plays the role of complexity.")],
 "You can explain why Kolmogorov complexity is uncomputable yet upper-bounded by any compressor, and compute a two-part MDL score to choose between two models of the same data.",
 ["grunwald", "wilson"],
 [("theory.info.source-coding-arithmetic-coding", "Prefix-free programs obey the Kraft inequality, which makes 2^-length a valid prior."),
  ("cs.algorithms-complexity", "Defined through universal Turing machines; uncomputability is a halting-problem argument."),
  ("math.stats.bayesian-inference", "Solomonoff induction is Bayesian prediction under the universal prior.")])

node("math.stats.proper-scoring-rules-calibration", "Proper scoring rules and calibration", "topic",
 "A scoring rule is proper if reporting the true probabilities minimises expected loss; log loss is strictly proper. A predictor is calibrated when events it gives probability p happen a fraction p of the time; measured with reliability diagrams and expected calibration error.",
 "calibration-hallucination-limits needs it: the hallucination lower bound assumes calibration, and calibration is what minimising a proper scoring rule delivers.",
 "stable-foundation", "Statistics from the 1950s-2000s; applied to LLM confidence and abstention since 2023.",
 [w("kalai23", "The hallucination bound holds for LMs that 'satisfy a statistical calibration condition appropriate for generative language models', i.e. good predictors."),
  w("kalai25", "The proposed fix is a scoring change: stop penalising 'I don't know' relative to wrong guesses in the benchmarks that dominate leaderboards.")],
 "You can prove log loss is strictly proper and accuracy-style 0/1 grading is not, and draw a reliability diagram with ECE for a model's next-token or multiple-choice probabilities.",
 ["guo", "murphy"],
 [("math.prob.random-variables-expectation", "Properness is a statement about expected score."),
  ("math.info.entropy-cross-entropy-kl", "Expected log loss = entropy + KL, which is the proof that truth minimises it.")])

node("theory.generalisation.uniform-convergence-bounds", "Classical generalisation bounds: uniform convergence, VC dimension, Rademacher complexity", "topic",
 "Bounds of the form test error <= train error + sqrt(complexity / n) that hold simultaneously for every hypothesis in a class, with complexity measured by cardinality, VC dimension or Rademacher complexity; the PAC framework and the bias-variance picture they support.",
 "overparameterised-models needs it as the baseline whose failure is the puzzle (a class that fits random labels has vacuous bounds); PAC-Bayes needs its union-bound machinery.",
 "stable-foundation", "Mathematics settled since the 1990s and taught in every ML-theory course; its sufficiency for deep networks is the contested part.",
 [w("zhang17", "Networks that fit random labels show that properties of the model family alone cannot explain small generalisation gaps."),
  w("wilson", "Wilson argues the countable-hypothesis version of these bounds, with a simplicity prior, already describes deep networks.")],
 "You can derive the finite-class bound from Hoeffding plus a union bound, compute the VC dimension of linear classifiers, and explain why a bound that depends only on the class is vacuous for a network that fits random labels.",
 ["uml", "bach"],
 [("ml.supervised-learning-generalisation", "Supplies the objects: hypothesis class, empirical risk, population risk."),
  ("math.prob.concentration-inequalities", "Every bound is a concentration inequality plus a union bound or symmetrisation.")])

node("theory.generalisation.pac-bayes-compression-bounds", "PAC-Bayes and compression bounds for LLMs", "topic",
 "Bounds where the complexity term is KL(posterior || prior) or, for a single compressed model, its description length in bits: test loss <= train loss + sqrt((bits + log 1/delta) / n). Made to work for LLMs by smoothing the unbounded log loss, compressing weights (SubLoRA, quantisation, Monarch/Kronecker factorisations) and counting tokens with martingale concentration.",
 "overparameterised-models needs it: it is the only family of bounds shown to be non-vacuous for language models, and the formal content of the 'soft inductive bias' explanation.",
 "current", "Active 2023-2026. Disputed: whether a bound on a heavily compressed surrogate explains the uncompressed deployed model.",
 [w("lotfi23", "First non-vacuous bounds for pretrained LLMs via a compression bound with prediction smoothing and SubLoRA; larger models have better bounds and are more compressible."),
  w("lotfi24", "Token-level martingale bounds are non-vacuous for LLaMA2-70B, 'the first non-vacuous bounds for models that are deployed in practice'.")],
 "You can derive the Occam bound for a prefix-coded hypothesis, plug in a quantised small LM's size and training loss to get a numeric bound on bits per token, and say why smoothing is needed for log loss.",
 ["alquier", "wilson"],
 [("theory.generalisation.uniform-convergence-bounds", "Same proof skeleton, with the union bound weighted by a prior."),
  ("math.prob.concentration-inequalities", "Hoeffding/Azuma (martingale) inequalities supply the sqrt(1/n) term; tokens are not i.i.d."),
  ("math.info.entropy-cross-entropy-kl", "The complexity term is a KL divergence."),
  ("theory.info.kolmogorov-mdl", "Compressed size as complexity is the description-length prior 2^-bits."),
  ("math.stats.bayesian-inference", "The bound is stated for a prior and a posterior over hypotheses.")])

node("theory.generalisation.double-descent-benign-overfitting", "Double descent and benign overfitting", "topic",
 "Test error that falls, peaks at the interpolation threshold and falls again as model size, data or epochs grow; and the exact theory for linear regression, where the minimum-norm interpolator of noisy data predicts near-optimally when the covariance has many low-variance directions (effective rank conditions).",
 "overparameterised-models needs the one setting where 'fits noise yet generalises' is a proved theorem, to separate what is understood from what is extrapolated to deep networks.",
 "current", "Linear and random-feature theory settled (2019-2020); extension beyond least squares open. Wilson 2025 disputes that it is specific to deep learning.",
 [w("bartlett", "Benign overfitting in linear regression is characterised by two effective ranks of the data covariance; over-parameterisation is essential."),
  w("nakkiran", "Double descent occurs in model size and in training epochs across modern deep-learning tasks; in some regimes more data hurts."),
  w("kubo", "A Jan 2026 paper links epoch-wise double descent and grokking to differences in feature-learning speed.")],
 "You can reproduce double descent with random-feature regression, compute the minimum-norm interpolator through the pseudo-inverse, and explain from the covariance spectrum why the peak sits at parameters = samples.",
 ["hastie", "belkin"],
 [("math.stats.regression", "The theory is about least squares and ridge with the penalty sent to zero."),
  ("math.linalg.eigen-svd", "Pseudo-inverse, covariance eigenvalues and effective rank are the whole analysis."),
  ("math.linalg.norms-projections", "The interpolator studied is the one of minimum Euclidean norm."),
  ("ml.supervised-learning-generalisation", "It revises the bias-variance U-curve taught there.")])

node("theory.dynamics.implicit-bias-feature-learning", "Implicit bias of gradient methods; lazy (NTK) versus feature-learning regimes", "topic",
 "What gradient descent selects among the many zero-loss solutions (minimum norm in linear regression, maximum margin on separable data), the infinite-width limits that make training analysable (neural tangent kernel: a fixed kernel, no feature learning; maximal-update parametrisation: features move), and edge-of-stability behaviour of the sharpness.",
 "overparameterised-models needs it as the optimiser-side explanation of generalisation; grokking needs it because the leading account is a late shift from a lazy/memorising to a feature-learning solution driven by weight decay.",
 "contested", "Disputed how much the optimiser, versus the hypothesis space, causes generalisation, and whether NTK-regime results say anything about feature-learning LLMs. This area was not covered by the earlier research note.",
 [w("mup", "Maximal-update parametrisation keeps optimal hyperparameters stable across width; tuned on a 40M-parameter proxy they beat published numbers for the 6.7B GPT-3 at 7% of the tuning cost."),
  w("umup", "u-μP (2024-2025) combines μP with unit scaling so default hyperparameters are near-optimal and models train out of the box in FP8."),
  w("eos", "Full-batch gradient descent runs with the largest Hessian eigenvalue hovering just above 2/step-size, contradicting standard optimisation assumptions.")],
 "You can show numerically that gradient descent from zero on under-determined least squares converges to the minimum-norm solution, and explain why a network in the NTK parametrisation cannot learn features while one in μP can.",
 ["telgarsky", "mup"],
 [("math.opt.gradient-descent-sgd", "The object of study is the trajectory of this algorithm."),
  ("ml.neural-nets-backprop", "Parametrisation, width and initialisation of a network are what the limits vary."),
  ("math.opt.convex-basics", "Minimum-norm and maximum-margin solutions are defined as convex programmes."),
  ("math.linalg.eigen-svd", "Kernel spectrum governs NTK learning speed; top Hessian eigenvalue is the sharpness.")])

node("theory.generalisation.grokking", "Grokking and delayed generalisation", "topic",
 "Test accuracy that jumps from chance to perfect long after training accuracy saturates, first seen on modular arithmetic. Reverse-engineering shows a memorising solution gradually replaced by a general algorithm (Fourier features for modular addition), tracked by continuous progress measures.",
 "overparameterised-models needs it as the dynamic form of the puzzle; the emergence debate needs it as the clearest case where a sharp behavioural jump has a smooth hidden cause.",
 "current", "Phenomenon robust; cause disputed (weight-decay-driven simplicity, lazy-to-rich transition, feature-learning speed). Relevance to one-epoch LLM pretraining only began to be tested in 2025.",
 [w("grokllm", "First study of grokking in practical one-epoch LLM pretraining: in a MoE LLM, groups of data pass from memorisation to generalisation asynchronously after loss has converged, visible in expert-routing pathways."),
  w("nanda", "The modular-addition network is fully reverse-engineered (discrete Fourier transform, trig identities) and progress measures show continuous change under the sudden jump.")],
 "You can train a one-layer transformer on addition mod 113 until it groks, plot train and test loss with a Fourier-based progress measure, and show how weight decay changes the delay.",
 ["nanda", "arena"],
 [("theory.dynamics.implicit-bias-feature-learning", "The explanations are about which solution the optimiser prefers over time."),
  ("ml.neural-nets-backprop", "You must train and inspect a small network to see it."),
  ("ml.supervised-learning-generalisation", "Defined by the gap between train and held-out curves.")])

node("theory.icl.regression-and-gradient-descent-account", "ICL as function learning and as gradient descent in the forward pass", "topic",
 "Transformers trained on prompts of (x, f(x)) pairs learn to predict f on a new x about as well as least squares. One account says the layers implement steps of (preconditioned) gradient descent on the in-context examples, via explicit weight constructions for linear attention; a rival says they implement Newton-like second-order steps; a third says they select among algorithms.",
 "in-context-learning needs it: two of the four accounts, and the test-bed (in-context linear regression) on which all accounts are compared.",
 "contested", "GD-in-the-forward-pass is shown by construction and in small trained models; Fu et al. find trained transformers match iterative Newton, exponentially faster than GD; transfer to real LLMs unproven.",
 [w("oswald", "A single linear self-attention layer can be given weights that make it exactly one gradient-descent step on a regression loss, and trained attention-only transformers find similar weights."),
  w("fu", "Successive layers match iterations of Newton's method (about three per middle layer), not gradient descent, and cope with ill-conditioned data where GD struggles."),
  w("garg", "Transformers trained from scratch in-context-learn linear functions with performance comparable to the optimal least-squares estimator.")],
 "You can write the weights of a linear self-attention layer that performs one gradient-descent step on in-context least squares and verify it numerically against the explicit update.",
 ["oswald", "garg"],
 [("math.stats.regression", "Least squares and ridge are the task and the optimal baselines."),
  ("math.opt.gradient-descent-sgd", "The claim is an identity between a layer's output and a GD (or Newton) update."),
  ("ml.transformer.self-attention-block", "The construction sets query, key and value matrices by hand."),
  ("math.linalg.matrix-multiplication", "The proof is matrix algebra on token matrices that stack x and y.")])

node("theory.icl.bayesian-inference-account", "ICL as implicit Bayesian inference", "topic",
 "A sequence model trained by log loss on data drawn from a mixture of tasks approximates the posterior predictive: the prompt is evidence about a latent task and the output averages over tasks consistent with it. Explains skill recognition; departures (ridge-like behaviour beyond a task-diversity threshold) mark where the model generalises past its pretraining prior.",
 "in-context-learning needs it: the account that ties ICL back to the objective (the minimiser of expected log loss is the Bayes predictor) and the only one with a deployed system built directly on it.",
 "contested", "Holds exactly for the idealised minimiser; trained transformers deviate from the Bayes predictor of their pretraining distribution once task diversity is high (Raventós et al.).",
 [w("tabpfn", "TabPFN (Nature, Jan 2025) is pretrained on over 100 million synthetic tasks sampled from a prior and predicts new tabular datasets in one forward pass by in-context learning, outperforming prior methods up to 10,000 samples."),
  w("pfn", "Prior-data fitted networks restate posterior approximation as supervised learning on tasks sampled from a prior and 'near-perfectly mimic Gaussian processes'."),
  w("xie", "When pretraining documents share a latent concept (mixture of HMMs), ICL is proved to arise as inference of the prompt's shared concept despite prompt/pretraining mismatch."),
  w("raventos", "Below a task-diversity threshold a transformer behaves as the Bayes estimator with the pretraining tasks as prior; above it, it behaves like ridge regression and solves unseen tasks.")],
 "You can show that the minimiser of expected log loss over a task mixture is the posterior predictive, then train a small sequence model on a two-task mixture and check its predictions against the exact posterior.",
 ["xie", "pfn"],
 [("math.stats.bayesian-inference", "Prior over tasks, posterior from the prompt, posterior predictive output."),
  ("ml.lm.autoregressive-mle-objective", "The link is that log-loss minimisation yields the Bayes predictor."),
  ("math.prob.distributions", "Task mixtures, latent variables and Gaussian priors define the settings.")])

node("interp.circuits.induction-heads-task-vectors", "ICL circuits: induction heads and function/task vectors", "topic",
 "Mechanistic findings inside trained transformers: an induction head attends from the current token to what followed its previous occurrence and copies it ([A][B]...[A] -> [B]); a function or task vector is a direction in the residual stream, written by a few attention heads, that carries the demonstrated task and triggers it when patched into other contexts.",
 "in-context-learning needs it: the one account tested by intervention inside real language models, and the empirical check on the three mathematical accounts.",
 "current", "Causal evidence strong in small attention-only models, correlational in large ones; shared with B9 (mechanistic interpretability), where it belongs when branches are merged.",
 [w("todd", "A small number of attention heads transport a compact task representation; the extracted function vector triggers the task in zero-shot and natural-text contexts, with strong causal effects in middle layers."),
  w("olsson", "Induction heads form at the same point as a sharp rise in in-context learning, visible as a bump in training loss; causal evidence in small models, correlational in large."),
  w("hendel", "ICL compresses the demonstration set into a single task vector that modulates the transformer on the query.")],
 "You can locate induction heads in a small open model by attention-pattern scores on repeated random tokens, ablate them, and measure the loss of in-context accuracy.",
 ["framework", "arena"],
 [("ml.transformer.self-attention-block", "Heads, QK and OV circuits and the residual stream are the vocabulary."),
  ("math.linalg.norms-projections", "Task vectors are directions; analysis is projection and addition in activation space."),
  ("cs.programming.pytorch-autodiff", "Experiments need forward hooks, activation caching and patching.")])

node("ml.transformer.self-attention-block", "The transformer block: self-attention, MLP, residual stream", "topic",
 "One decoder layer: each position forms queries, keys and values by linear maps, attention weights are a softmax over query-key dot products under a causal mask, values are mixed accordingly, then an MLP acts per position; both write additively to a residual stream with normalisation.",
 "ICL theory and expressivity theory are both statements about what stacks of this block compute; you cannot follow a weight construction or a circuit-simulation proof without it. Owned by B2; included here only as the interface.",
 "stable-foundation", "Unchanged in outline since 2017; current variants (RMSNorm, RoPE, GQA/MLA, MoE) belong to B2.",
 [w("k2", "Kimi K2 (1T total, 32B activated parameters) needed the QK-clip technique against training instability to pretrain on 15.5T tokens with zero loss spike."),
  w("k2note", "QK-Clip rescales the query and key projection weights whenever a head's maximum attention logit exceeds 100."),
  w("cs336", "CS336 Spring 2026 Assignment 1 requires implementing the tokenizer, model architecture and optimizer of a standard Transformer LM from scratch.")],
 "You can implement a causal multi-head attention block and MLP in PyTorch without nn.MultiheadAttention or nn.Transformer and match a reference implementation's outputs.",
 ["karpathy", "raschka"],
 [("ml.neural-nets-backprop", "The block is a differentiable network trained end to end."),
  ("ml.softmax-classification", "Attention weights are a softmax; the output head is a softmax classifier."),
  ("math.linalg.matrix-multiplication", "Q, K, V projections and the MLP are matrix products."),
  ("math.linalg.vectors-dot-product", "Attention scores are query-key dot products.")])

node("cs.theory.circuit-complexity-formal-languages", "Circuit complexity and formal languages", "topic",
 "Formal languages and their machines (regular/finite automata, context-free, context-sensitive), Turing machines and the classes L, P, NP; Boolean circuit families by depth and gate type (AC0, TC0 with threshold gates, NC1), uniformity, and the known and conjectured separations between them.",
 "The expressivity node states every result in these classes: 'TC0', 'regular languages', 'circuits of size T', 'exactly P'. No surveyed LLM course teaches it, so it must be learned separately.",
 "stable-foundation", "Definitions and containments settled for decades; whether TC0 differs from NC1 is open, so several transformer limits hold only 'under standard complexity conjectures'.",
 [w("strobl", "The TACL 2024 survey treats problems as formal languages and shows apparently contradictory transformer results follow from differing assumptions."),
  w("cotlower", "2025 lower bounds on the number of chain-of-thought steps for algorithmic problems, noting transformers empirically need scratchpads even for TC0 problems such as parity and multiplication.")],
 "You can define AC0, TC0 and NC1, place parity, majority and graph connectivity in them with a reason, and explain what 'uniform' adds and why a TC0 upper bound limits a fixed-depth model only as inputs grow.",
 ["sipser", "arorabarak"],
 [("cs.algorithms-complexity", "Turing machines, time/space classes and reductions come first."),
  ("math.discrete.logic-boolean-functions", "Circuits compute Boolean functions from AND/OR/NOT/threshold gates."),
  ("math.discrete.graphs", "A circuit is a directed acyclic graph; graph connectivity is a standard test problem.")])

# ---------------- level 4 (shared classical-ML and applied-maths nodes)
node("ml.softmax-classification", "Softmax classification with cross-entropy loss", "topic",
 "Map a vector of logits to a categorical distribution with softmax, score it with the negative log-probability of the correct class; multinomial logistic regression. Gradient with respect to logits is (probabilities - one-hot).",
 "The autoregressive objective is this classifier applied at every position; the transformer block uses the same softmax for attention weights.",
 "stable-foundation", "Standard since the 1990s; every LLM's output layer.",
 [w("dsv3", "Frontier models emit a softmax over byte-level BPE vocabularies of roughly 100K-200K tokens at every position."),
  w("cs224n", "CS224N Winter 2026 Assignment 2 has students compute tensor derivatives for neural-network foundations by hand.")],
 "You can derive the gradient of softmax cross-entropy with respect to the logits and implement it stably (log-sum-exp) without autograd.",
 ["slp3", "karpathy"],
 [("math.prob.distributions", "The output is a categorical distribution."),
  ("math.stats.estimation-mle", "Cross-entropy loss is the categorical negative log-likelihood."),
  ("math.calculus.multivariable-gradients", "Training needs the gradient with respect to a vector of logits."),
  ("math.linalg.matrix-multiplication", "Logits are a matrix-vector product of weights and features.")])

node("math.info.entropy-cross-entropy-kl", "Entropy, cross-entropy and KL divergence", "topic",
 "Entropy H(p) = -sum p log p as average surprise; cross-entropy H(p, q) as the average cost of coding p with q's code; KL(p || q) = H(p, q) - H(p) >= 0; bits versus nats; perplexity.",
 "The LM loss is a cross-entropy; the source-coding bound is an entropy; PAC-Bayes complexity is a KL; properness of log loss is the non-negativity of KL.",
 "stable-foundation", "Shannon 1948; unchanged.",
 [w("kaplan", "Scaling laws for language models are fitted to cross-entropy loss."),
  w("mit", "MIT 6.7960 Fall 2026 has a lecture 'Representation Learning: Information Theory'.")],
 "You can compute H, cross-entropy and KL for two small distributions in bits, prove KL >= 0 with Jensen's inequality, and convert a loss in nats per token to bits per byte and perplexity.",
 ["mackay", "d2linfo"],
 [("math.prob.random-variables-expectation", "All three are expectations of log-probabilities."),
  ("math.prob.distributions", "Defined on discrete (and continuous) distributions.")])

node("math.stats.estimation-mle", "Estimation and maximum likelihood", "topic",
 "Choose parameters that maximise the probability of the observed data; equivalently minimise negative log-likelihood, which is minimising KL from the empirical distribution. Bias, variance and consistency of estimators; Good-Turing style estimates of unseen mass.",
 "The LM objective is maximum likelihood; softmax cross-entropy is a categorical likelihood; regression under Gaussian noise is least squares by the same principle.",
 "stable-foundation", "Fisher 1920s; unchanged.",
 [w("gpt4", "Frontier pretraining is maximum likelihood on next tokens in every report read for this project."),
  w("kalai23", "The hallucination bound uses the Good-Turing estimate of the fraction of facts seen exactly once.")],
 "You can derive the maximum-likelihood estimate of a categorical distribution (it is the counts) and of a Gaussian mean, and show that MLE minimises cross-entropy to the empirical distribution.",
 ["murphy", "cs109"],
 [("math.prob.distributions", "A likelihood is a parametric distribution evaluated at the data."),
  ("math.prob.random-variables-expectation", "Bias, variance and consistency are expectations and limits."),
  ("math.calculus.derivatives", "The estimate is found by setting the derivative of the log-likelihood to zero.")])

node("math.stats.bayesian-inference", "Bayesian inference: prior, posterior, posterior predictive", "topic",
 "Treat the unknown (a parameter, a task, a hypothesis) as random with a prior, update to a posterior with Bayes' rule on the data, and predict by averaging over the posterior; conjugate examples (Beta-Bernoulli, Gaussian-Gaussian giving ridge regression).",
 "The Bayesian account of ICL is a posterior predictive; PAC-Bayes bounds are stated for a prior and posterior; Solomonoff induction is Bayes under a universal prior.",
 "stable-foundation", "Classical; exact computation is intractable in general, which is why amortising it in a network is current research.",
 [w("pfn", "Prior-data fitted networks learn to output posterior predictive distributions in one forward pass, with over 200-fold speed-ups over standard Bayesian methods."),
  w("utm", "Solomonoff induction, Bayesian prediction under a universal prior, is amortised into transformers.")],
 "You can derive the posterior and posterior predictive for Beta-Bernoulli and for Bayesian linear regression with a Gaussian prior, and show the latter's mean is ridge regression.",
 ["bda", "murphy"],
 [("math.prob.conditional-bayes", "It is Bayes' rule applied to hypotheses."),
  ("math.prob.distributions", "Priors and likelihoods are named distributions; conjugacy is a property of pairs.")])

node("math.prob.concentration-inequalities", "Concentration inequalities and the union bound", "topic",
 "How far an average of n random terms can stray from its mean: Markov, Chebyshev, Hoeffding and Bernstein for independent bounded terms, Azuma-Hoeffding for martingales, and the union bound for controlling many events at once.",
 "Every generalisation bound is one of these inequalities plus a union bound; LLM bounds need the martingale version because tokens in a document are dependent.",
 "stable-foundation", "1950s-1960s results; standard in ML-theory courses.",
 [w("lotfi24", "The LLaMA2-70B bounds 'use properties of martingales' so that the sample size is the number of tokens rather than documents."),
  w("epoch", "Epoch AI shows the Chinchilla paper's confidence intervals are implausibly narrow: they would need over 600,000 runs where fewer than 500 were likely made.")],
 "You can prove Hoeffding's inequality from the moment-generating function, use it with a union bound over a finite class, and say what changes when samples form a martingale difference sequence.",
 ["vershynin", "uml"],
 [("math.prob.random-variables-expectation", "Statements about deviations of averages from expectations."),
  ("math.prob.distributions", "Proofs bound moment-generating functions of bounded and sub-Gaussian variables.")])

node("ml.supervised-learning-generalisation", "Supervised learning and generalisation basics", "topic",
 "Learning a predictor from labelled examples by empirical risk minimisation; train/validation/test splits; overfitting and underfitting; bias-variance trade-off; regularisation (weight decay) and model selection.",
 "Classical bounds, double descent and grokking are all defined against this picture; the 2025 hallucination result is a reduction to binary classification error.",
 "stable-foundation", "Core of every ML course; the U-shaped bias-variance curve is now taught with the double-descent amendment.",
 [w("cs336", "CS336 Spring 2026 lists 'Machine Learning (e.g. CS221, CS229, CS230, CS124, CS224N)' as a prerequisite and spends no lecture on it."),
  w("kalai25", "Hallucinations are analysed as 'errors in binary classification'.")],
 "You can train a classifier with a held-out split, diagnose over- versus under-fitting from the two curves, and decompose squared error into bias and variance on a simulated problem.",
 ["islp", "udl"],
 [("math.stats.regression", "The first supervised learner and the setting of the bias-variance derivation."),
  ("math.prob.random-variables-expectation", "Risk is an expectation over the data distribution."),
  ("math.opt.gradient-descent-sgd", "Empirical risk is minimised iteratively.")])

node("ml.neural-nets-backprop", "Neural networks and backpropagation", "topic",
 "Compositions of affine maps and nonlinearities trained by gradient descent, with gradients computed by reverse-mode automatic differentiation (the chain rule applied over the computation graph); initialisation and normalisation as conditions for trainability.",
 "The transformer block is such a network; implicit-bias and grokking results are about its training trajectory. Shared with B2 and B3.",
 "stable-foundation", "Backpropagation settled since 1986; taught first in every from-scratch LLM resource.",
 [w("cs336", "CS336 Spring 2026 Assignment 1 has students implement the model and the optimizer and train a minimal LM."),
  w("k2", "Kimi K2's 1T-parameter model is trained end to end by backpropagated gradients with the MuonClip optimizer.")],
 "You can build a scalar autograd engine, train a two-layer MLP with it, and check its gradients against finite differences.",
 ["karpathy", "udl"],
 [("math.calculus.chain-rule", "Backpropagation is the chain rule in reverse order."),
  ("math.linalg.matrix-multiplication", "Layers are matrix products; so are their Jacobian-vector products."),
  ("math.opt.gradient-descent-sgd", "Gradients are used by this update rule."),
  ("cs.programming.pytorch-autodiff", "The practical tool that implements it.")])

node("math.opt.gradient-descent-sgd", "Gradient descent and stochastic gradient descent", "topic",
 "Iteratively step against the gradient; step-size conditions for convergence on smooth and convex functions; stochastic gradients from mini-batches as unbiased noisy estimates; momentum.",
 "Implicit-bias theory studies its trajectory; the GD account of ICL claims a layer computes its update; all training in this branch uses it.",
 "stable-foundation", "Cauchy 1847, Robbins-Monro 1951; adaptive and spectral variants belong to B3.",
 [w("muon", "Moonshot reports Muon about 2x as compute-efficient as AdamW and trains the 3B/16B MoE model Moonlight on 5.7T tokens with it."),
  w("eos", "On neural networks, full-batch gradient descent operates at the edge of stability, sharpness near 2/step-size.")],
 "You can implement GD and mini-batch SGD for least squares, find the largest stable step size from the Hessian's top eigenvalue, and confirm it by experiment.",
 ["d2lopt", "boyd"],
 [("math.calculus.multivariable-gradients", "The update direction is the gradient."),
  ("math.prob.random-variables-expectation", "A mini-batch gradient is an unbiased estimate of the full gradient.")])

node("math.opt.convex-basics", "Convex optimisation basics", "topic",
 "Convex sets and functions, why local minima are global, least squares and norm minimisation as convex programmes, Lagrange duality and the maximum-margin problem.",
 "Implicit-bias results name their limits as solutions of convex programmes: minimum-norm interpolation and the hard-margin SVM.",
 "stable-foundation", "Settled; standard text is Boyd & Vandenberghe 2004.",
 [w("bartlett", "The benign-overfitting theorem is about the minimum-norm interpolating solution, a convex programme's solution."),
  w("soudry", "Gradient descent on separable data with logistic loss converges in direction to the max-margin (hard-margin SVM) solution, a convex programme's solution.")],
 "You can show least squares is convex, solve minimum-norm interpolation with Lagrange multipliers, and state the hard-margin SVM as a convex programme.",
 ["boyd", "mml"],
 [("math.calculus.multivariable-gradients", "Convexity and optimality are stated with gradients and Hessians."),
  ("math.linalg.norms-projections", "Objectives and constraints are norms and affine sets.")])

node("math.stats.regression", "Linear regression: least squares and ridge", "topic",
 "Fit a linear predictor by minimising squared error; normal equations and the projection view; ridge regularisation; fitting power laws by regression in log-log space; residuals and extrapolation risk.",
 "It is the task in ICL theory, the model in benign-overfitting theory, the first supervised learner, and the tool with which scaling trends in the emergence debate are fitted.",
 "stable-foundation", "Gauss/Legendre; the default baseline everywhere.",
 [w("cs336", "CS336 Spring 2026 Assignment 3 has students query a training API to fit a scaling law that projects model scaling."),
  w("garg", "In-context learning of linear functions is benchmarked against the optimal least-squares estimator.")],
 "You can derive the normal equations, implement ridge regression in closed form, and fit a power law with an irreducible-loss term to (compute, loss) points, reporting how the fit extrapolates.",
 ["islp", "mml"],
 [("math.linalg.norms-projections", "Least squares is orthogonal projection onto the column space."),
  ("math.stats.estimation-mle", "Least squares is maximum likelihood under Gaussian noise."),
  ("math.prob.distributions", "The noise model is Gaussian.")])

node("math.stats.hypothesis-testing-ci", "Hypothesis testing and confidence intervals", "topic",
 "Standard error of a mean or proportion, confidence intervals by the central limit theorem or bootstrap, paired comparisons, statistical power and the sample size needed to resolve a difference.",
 "The emergence debate turns on measurement resolution: with few test items, an accuracy of 0 cannot be told from 2%, so 'the ability was absent' needs an interval. Shared with B10.",
 "stable-foundation", "Classical statistics; applied to LLM evals systematically only since 2024.",
 [w("miller", "Anthropic's guide treats eval questions as draws from a super-population and gives formulas for standard errors, paired model differences and experiment planning."),
  w("epoch", "A replication finds Chinchilla's reported intervals implausibly narrow.")],
 "You can put a 95% interval on an accuracy from n items, run a paired test between two models on the same items, and compute how many items are needed to detect a 2-point difference.",
 ["miller", "cs109"],
 [("math.prob.distributions", "Intervals come from the binomial and normal distributions."),
  ("math.stats.estimation-mle", "An interval is a statement about an estimator's sampling variability.")])

node("cs.programming.pytorch-autodiff", "PyTorch and automatic differentiation", "topic",
 "Tensors, broadcasting, modules, the autograd tape and optimisers; forward hooks for reading and editing activations.",
 "Every competence check in this branch that says 'train a small transformer' or 'patch an activation' needs it. Shared with B2, B3, B9.",
 "current", "The working language of open LLM research; details change yearly.",
 [w("cs336", "CS336 Spring 2026 lecture 2 is 'PyTorch (einops), resource accounting'.")],
 "You can write a training loop for a small model with a custom nn.Module, inspect .grad, and register a forward hook that caches and overwrites an activation.",
 ["pytorch", "karpathy"],
 [("cs.programming.python", "PyTorch is a Python library."),
  ("math.calculus.chain-rule", "Autograd is the chain rule over a recorded graph; you need it to read what .backward() does.")])

# ---------------- foundations
def F(id, name, definition, why, world, check, learn):
    node(id, name, "foundation", definition, why, "stable-foundation", "Standard undergraduate topic; prerequisites are school mathematics or basic programming.", world, check, learn)

F("math.linalg.vectors-dot-product", "Vectors and the dot product",
 "Vectors as lists of numbers and as arrows; addition, scaling, dot product as a measure of alignment.",
 "Attention scores in the transformer block are query-key dot products.",
 [w("k2note", "Kimi K2's QK-Clip acts on query-key dot products (attention logits), which exceeded 1000 in a mid-scale Muon run, capping them at 100.")],
 "You can compute dot products and cosine similarity by hand and explain what a large positive, zero and negative value mean geometrically.",
 ["3b1bla", "mml"])
F("math.linalg.matrix-multiplication", "Matrices and matrix multiplication",
 "Matrices as linear maps; matrix-vector and matrix-matrix products; shapes, transpose, identity, inverse.",
 "Every layer of the block, the logits of the softmax classifier and the ICL weight constructions are matrix products.",
 [w("dsv3", "DeepSeek-V3 runs most of its matrix multiplications in FP8 with fine-grained quantisation.")],
 "You can multiply matrices by hand, predict output shapes of a chain of products, and express a batch of dot products as one matrix product.",
 ["1806", "3b1bla"])
F("math.linalg.norms-projections", "Norms and orthogonal projection",
 "Length of a vector (Euclidean and other norms), distance, orthogonality, projection onto a line or subspace.",
 "Least squares is a projection; the benign-overfitting interpolator is the minimum-norm one; task vectors are analysed by projection.",
 [w("bartlett", "Benign-overfitting theory characterises the minimum-norm interpolating prediction rule."),
  w("todd", "Function vectors are directions in activation space, added to and read from the residual stream.")],
 "You can project a vector onto a subspace, and find the minimum-norm solution of an under-determined linear system.",
 ["mml", "1806"])
F("math.linalg.eigen-svd", "Eigenvalues and the singular value decomposition",
 "Eigenvectors and eigenvalues of a square matrix; SVD of any matrix; rank, pseudo-inverse, spectrum of a covariance or Hessian.",
 "Benign overfitting is stated through covariance eigenvalues; sharpness is a top Hessian eigenvalue; NTK learning speed follows the kernel spectrum.",
 [w("muon", "The Muon optimiser is 'based on matrix orthogonalization' of the update, i.e. replacing its singular values by ones."),
  w("eos", "Edge of stability is defined by the maximum eigenvalue of the training-loss Hessian.")],
 "You can compute an SVD numerically, build the pseudo-inverse from it, and read the rank and conditioning of a matrix from its singular values.",
 ["1806", "mml"])
F("math.calculus.derivatives", "Derivatives of single-variable functions",
 "Rate of change, derivative rules, derivatives of exp and log, finding maxima and minima.",
 "Maximum-likelihood estimates are found by setting a derivative to zero.",
 [w("cs336", "CS336 Spring 2026 lists 'College Calculus, Linear Algebra (e.g. MATH 51, CME 100)' as a prerequisite and teaches none of it.")],
 "You can differentiate log, exp and polynomial expressions and find the maximiser of a one-parameter log-likelihood.",
 ["3b1bcalc", "mml"])
F("math.calculus.chain-rule", "The chain rule",
 "Derivative of a composition is the product of derivatives along the composition.",
 "Backpropagation and autograd are the chain rule applied over a computation graph.",
 [w("cs224n", "CS224N Winter 2026 teaches 'Backpropagation and Neural Network Basics' in lecture 3 and sets tensor-derivative calculations in Assignment 2.")],
 "You can differentiate a three-deep composition by hand and draw the computation graph with local derivatives on its edges.",
 ["3b1bcalc", "karpathy"])
F("math.calculus.multivariable-gradients", "Partial derivatives and gradients",
 "Functions of several variables, partial derivatives, the gradient as direction of steepest ascent, the Hessian as second-order information.",
 "Gradient descent steps along the negative gradient; softmax training needs the gradient with respect to a vector of logits; convexity is a Hessian condition.",
 [w("k2", "Pretraining a 1T-parameter model is following the gradient of one scalar loss with respect to a trillion parameters for 15.5T tokens.")],
 "You can compute the gradient and Hessian of a quadratic form and of log-sum-exp, and verify them with finite differences.",
 ["1802", "mml"])
F("math.prob.random-variables-expectation", "Random variables, expectation and variance",
 "Random variables, expected value, variance, linearity of expectation, independence, the law of large numbers.",
 "Loss, risk, entropy and the unbiasedness of a mini-batch gradient are all expectations; concentration inequalities bound deviations from them.",
 [w("miller", "Eval scores are treated as sample means with standard errors from a super-population of questions."),
  w("cs336", "CS336 lists 'Basic Probability and Statistics (e.g. CS 109)' as a prerequisite.")],
 "You can compute the mean and variance of a sum of independent variables and explain why averaging n samples shrinks the standard deviation by sqrt(n).",
 ["stat110", "cs109"])
F("math.prob.conditional-bayes", "Conditional probability, the chain rule of probability and Bayes' rule",
 "Probability of one event given another; joint = product of conditionals; inverting a conditional with Bayes' rule.",
 "The autoregressive factorisation is the chain rule of probability; arithmetic coding consumes conditionals; Bayesian inference is Bayes' rule on hypotheses.",
 [w("xie", "ICL is modelled as inferring a latent concept from the prompt, a posterior computed by conditioning."),
  w("deletang", "LLM compression codes each symbol with its conditional probability given the preceding context.")],
 "You can factor a joint distribution over four variables left to right and solve a base-rate problem with Bayes' rule.",
 ["stat110", "cs109"])
F("math.prob.distributions", "Common probability distributions",
 "Bernoulli, binomial, categorical, Gaussian; probability mass and density; mixtures.",
 "The model's output is a categorical distribution; noise models and priors are Gaussian; ICL theory uses task mixtures; intervals use the binomial and normal.",
 [w("dsv3", "Each forward pass outputs a categorical distribution over a vocabulary of roughly 100K-200K tokens, from which the next token is sampled."),
  w("pfn", "Prior-data fitted networks are trained on tasks sampled from a specified prior distribution and mimic Gaussian processes.")],
 "You can write the pmf or pdf, mean and variance of each, sample from a categorical with temperature, and say when a binomial is well approximated by a normal.",
 ["stat110", "murphy"])
F("math.numerics.floating-point", "Floating-point arithmetic and numerical precision",
 "Binary representation of reals with finite mantissa and exponent, rounding error, overflow/underflow, non-associativity, stable formulations such as log-sum-exp.",
 "Expressivity theorems change class with the precision assumed; an arithmetic decoder must reproduce the encoder's probabilities bit for bit.",
 [w("li24", "With constant-bit precision a constant-depth transformer is limited to AC0, tighter than the TC0 bound for log-precision."),
  w("hybrid26", "Hardware non-determinism in floating-point logits (a 'GPU butterfly effect') prevents decoding of LLM-compressed data until logits are quantised."),
  w("dsv3", "DeepSeek-V3 trains in FP8 with relative loss error against BF16 below 0.25%.")],
 "You can explain why 0.1 + 0.2 != 0.3, show a softmax overflow and fix it with log-sum-exp, and say how many bits a position index needs for context length n.",
 ["goldberg", "cs336"])
F("math.discrete.graphs", "Graphs",
 "Nodes and edges, directed and undirected graphs, paths, connectivity, directed acyclic graphs and topological order.",
 "Circuits are DAGs; graph connectivity is the standard problem used to separate one-pass transformers from those with depth or reasoning steps.",
 [w("ms24", "Checking whether two nodes are connected is 'provably unsolvable by standard transformers that answer immediately'."),
  w("logdepth", "Graph connectivity 'underlies multi-step reasoning' and becomes expressible at depth log n.")],
 "You can decide connectivity with breadth-first search, and topologically sort a DAG.",
 ["6042", "6006"])
F("math.discrete.logic-boolean-functions", "Propositional logic, Boolean functions and proof techniques",
 "AND/OR/NOT, truth tables, Boolean functions such as parity and majority, proof by induction and by contradiction.",
 "Circuit classes are defined by which gates compute which Boolean functions; the theorems are read and checked as proofs.",
 [w("li24", "The chain-of-thought result is stated for 'any problem solvable by boolean circuits of size T'."),
  w("cotlower", "Parity and multiplication are the Boolean test problems on which transformers empirically need scratchpads.")],
 "You can write parity and majority of n bits as circuits, count their gates and depth, and prove a simple statement by induction.",
 ["6042", "sipser"])
F("cs.algorithms-complexity", "Algorithms and computational complexity",
 "Asymptotic running time, Turing machines as the model of computation, decidability, the classes P and NP, reductions.",
 "Circuit complexity refines these classes; Kolmogorov complexity is defined on universal machines; arithmetic coding is a streaming algorithm.",
 [w("ms24", "With polynomially many reasoning steps, transformer decoders recognise 'exactly the class of polynomial-time solvable problems'."),
  w("malach", "Even linear next-token predictors trained on chain-of-thought data can approximate any function efficiently computed by a Turing machine.")],
 "You can give the running time of a simple algorithm in big-O, define P and NP, and explain why the halting problem is undecidable.",
 ["6006", "sipser"])
F("cs.programming.python", "Python programming",
 "Variables, control flow, functions, classes, lists and dictionaries, NumPy arrays, reading error traces.",
 "PyTorch is a Python library; every experiment-based competence check is written in it.",
 [w("cs336", "CS336 Spring 2026 lists 'Proficiency in Python' as its first prerequisite.")],
 "You can write and debug a 200-line program with functions and classes and vectorise a loop with NumPy.",
 ["pytut", "karpathy"])

excluded = [
 {"name": "Scaling laws (Kaplan, Chinchilla) as a B1 child", "reason": "Fitted empirical regularities, not theorems; they have their own branch B5. The report warns that mixing fitted laws with theorems is the main failure of theory surveys. Used here only as evidence inside the emergence and objective nodes."},
 {"name": "Universal approximation theorems", "reason": "Say a wide enough network can represent any function, with no statement about depth, input length or learnability, so they do not explain any LLM-specific limit; the circuit-complexity results replace them for this branch. MIT 6.7960 still teaches 'Approximation theory', so it belongs under B2 if anywhere."},
 {"name": "Turing-completeness of transformers (Pérez et al. 2019)", "reason": "Needs unbounded precision and unbounded steps; superseded by precision- and step-aware results (Merrill & Sabharwal 2024, Li et al. 2024). Mentioned only as the unbounded-precision end of the floating-point edge."},
 {"name": "RASP / programming-language abstractions of transformers", "reason": "A tool for writing lower-bound constructions; not needed to state or check the results in this branch. Would enter under B9 or a deeper expressivity expansion."},
 {"name": "N-gram language models as a separate node", "reason": "Replaced by neural LMs; the idea a learner needs (count-based maximum likelihood over conditionals, perplexity) is inside the objective and MLE nodes. SLP3 ch. 3 stays as a learn-from resource."},
 {"name": "RNN/LSTM language models", "reason": "Replaced by attention; no current node here depends on them."},
 {"name": "Information bottleneck theory of deep learning", "reason": "Its central empirical claim (a compression phase in training) did not hold up across activations and architectures; no 2024-2026 frontier source read here relies on it. [memory, not re-checked]"},
 {"name": "Tokenisation (BPE)", "reason": "The objective is defined over tokens and Delétang et al. discuss tokenisation as pre-compression, but the node belongs to B2/B4 (listed as shared level 2 there). Omitted to avoid a duplicate; add an edge to the objective node at merge."},
 {"name": "Superposition, linear representation hypothesis, sparse autoencoders", "reason": "Theory of representations rather than of the objective; owned by B9. Only induction heads and task vectors are kept, because they are one of the four ICL accounts."},
 {"name": "Measure-theoretic probability", "reason": "The research note says only the theory branch could demand it; none of the results kept here needs more than discrete probability plus martingale concentration, which is covered in the concentration node."},
 {"name": "Statistical mechanics / replica methods for learning curves", "reason": "A real route into double descent, but the linear-regression results kept here are provable with random-matrix-free linear algebra at the level required; would add a physics foundation for one node."},
 {"name": "Multi-token prediction and distillation as separate nodes", "reason": "The only active variants of the objective (DeepSeek-V3 MTP; teacherless training). Too small to stand alone; recorded in the objective node's status note and in_the_world."},
 {"name": "Mode connectivity and loss-landscape geometry", "reason": "Wilson 2025 names it as genuinely distinctive of deep learning, but no source was read on it this session and no node here depends on it. Gap, flagged in the notes."},
]

# ---------------- validate and write
ids = [n["id"] for n in N]
assert len(ids) == len(set(ids)), [i for i, c in collections.Counter(ids).items() if c > 1]
idset = set(ids)
for p, d, r in E:
    assert p in idset, ("missing prereq", p, d)
    assert d in idset
assert len({(p, d) for p, d, _ in E}) == len(E), "duplicate edge"
pre = collections.defaultdict(list); dep = collections.defaultdict(list)
for p, d, _ in E: pre[d].append(p); dep[p].append(d)
# depth by BFS from B1 along prerequisites
depth = {"B1": 1}; q = collections.deque(["B1"])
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
for n in N:
    n["depth"] = depth[n["id"]]
    k = len(pre[n["id"]])
    if n["kind"] == "foundation": assert k == 0, n["id"]
    else: assert 2 <= k <= 6, (n["id"], k)
    assert n["in_the_world"] and n["learn_from"] and n["competence_check"].startswith("You can"), n["id"]
    assert n["status"] in ("current", "stable-foundation", "contested", "declining")
    if n["id"] != "B1": assert dep[n["id"]], ("unused", n["id"])
N.sort(key=lambda n: (n["depth"], n["kind"] == "foundation", n["id"]))
json.dump({"branch": "B1", "nodes": N, "edges": E, "excluded": excluded}, open(OUT, "w"), ensure_ascii=False, indent=1)
tags = collections.Counter(x["tag"] for n in N for x in n["in_the_world"])
print(len(N), "nodes", len(E), "edges", "foundations", sum(n["kind"] == "foundation" for n in N), "depths", sorted(collections.Counter(depth.values()).items()), dict(tags))
print("status", dict(collections.Counter(n["status"] for n in N)))
for n in N: print(n["depth"], n["kind"][:1], n["id"], len(pre[n["id"]]), "->", len(dep[n["id"]]))
