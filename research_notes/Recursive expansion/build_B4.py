import json, collections, sys

OUT = "~/llm-learning-graph/research_notes/Recursive expansion/subgraph_B4.json"

# ---- sources (title, year, url, tag) ----
S = {
 "L3": ("The Llama 3 Herd of Models (Meta)", 2024, "https://arxiv.org/html/2407.21783", "fetched"),
 "K2": ("Kimi K2: Open Agentic Intelligence (Moonshot AI)", 2025, "https://arxiv.org/html/2507.20534v2", "fetched"),
 "Q3": ("Qwen3 Technical Report (Alibaba)", 2025, "https://arxiv.org/html/2505.09388v1", "fetched"),
 "FW": ("The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale (Hugging Face)", 2024, "https://arxiv.org/html/2406.17557v2", "fetched"),
 "P4": ("Phi-4 Technical Report (Microsoft)", 2024, "https://arxiv.org/html/2412.08905", "fetched"),
 "MAI": ("MAI-Thinking-1: Building a Hill-Climbing Machine (Microsoft AI)", 2026, "https://microsoft.ai/pdf/mai-thinking-1.pdf", "fetched"),
 "DS": ("DeepSeek-V3 Technical Report", 2024, "https://arxiv.org/html/2412.19437v2", "fetched"),
 "OP5": ("Claude Opus 5 Training Data Summary (Anthropic, EU AI Act template; copy archived by AIAL)", 2026, "https://aial.ie/research/gpai-training-transparency/archive/Claude_Opus_5_2026_08_03.pdf", "fetched"),
 "DCLM": ("DataComp-LM: In search of the next generation of training sets for language models", 2024, "https://arxiv.org/abs/2406.11794", "fetched"),
 "MUEN": ("Scaling Data-Constrained Language Models (Muennighoff et al., NeurIPS 2023)", 2023, "https://arxiv.org/abs/2305.16264", "fetched"),
 "DML": ("Data Mixing Laws: Optimizing Data Mixtures by Predicting Language Modeling Performance (ICLR 2025)", 2024, "https://arxiv.org/abs/2403.16952", "fetched"),
 "SLM": ("Scaling Laws for Optimal Data Mixtures (Apple, NeurIPS 2025)", 2025, "https://arxiv.org/abs/2507.09404", "snippet"),
 "WRAP": ("Rephrasing the Web: A Recipe for Compute and Data-Efficient Language Modeling (Apple)", 2024, "https://arxiv.org/abs/2401.16380", "fetched"),
 "BW": ("BeyondWeb: Lessons from Scaling Synthetic Data for Trillion-scale Pretraining (DatologyAI)", 2025, "https://arxiv.org/abs/2508.10975", "fetched"),
 "HF26": ("How Can We Synthesize High-Quality Pretraining Data? A Systematic Study of Prompt Design, Generator Model, and Source Data (Hugging Face)", 2026, "https://arxiv.org/html/2604.13977v1", "fetched"),
 "SHUM": ("AI models collapse when trained on recursively generated data (Shumailov et al., Nature 631; read from the Edinburgh repository copy)", 2024, "https://www.pure.ed.ac.uk/ws/portalfiles/portal/460496122/ShumailovEtalNature2024AIModelsCollapseWhen.pdf", "fetched"),
 "GERST": ("Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data", 2024, "https://arxiv.org/abs/2404.01413", "fetched"),
 "BAK": ("From Collapse to Improvement: Statistical Perspectives on the Evolutionary Dynamics of Iterative Training on Contaminated Sources", 2026, "https://arxiv.org/abs/2602.10531", "fetched"),
 "SCHA": ("Position: Model Collapse Does Not Mean What You Think (Schaeffer et al.; ICML 2026 under a new title)", 2025, "https://arxiv.org/abs/2503.03150", "snippet"),
 "NASR": ("Scalable Extraction of Training Data from (Production) Language Models", 2023, "https://arxiv.org/abs/2311.17035", "fetched"),
 "KAND": ("Deduplicating Training Data Mitigates Privacy Risks in Language Models (ICML 2022)", 2022, "https://arxiv.org/abs/2202.06539", "fetched"),
 "NEMO": ("NVIDIA NeMo Curator documentation v1.4.0 (26.09): Deduplication", 2026, "https://docs.nvidia.com/nemo/curator/latest/curate-text/process-data/deduplication.md", "fetched"),
 "CIC": ("Consent in Crisis: The Rapid Decline of the AI Data Commons (Data Provenance Initiative, NeurIPS 2024)", 2024, "https://arxiv.org/abs/2407.14933", "fetched"),
 "EU": ("Commission presents template for General-Purpose AI model providers to summarise the data used to train their model", 2025, "https://digital-strategy.ec.europa.eu/en/news/commission-presents-template-general-purpose-ai-model-providers-summarise-data-used-train-their", "snippet"),
 "BARTZ": ("Judge approves record $1.5 billion AI copyright settlement involving Anthropic (Jurist)", 2026, "https://www.jurist.org/news/2026/07/judge-approves-record-1-5-billion-settlement-involving-anthropic/", "snippet"),
 "APROOF": ("Olympiad-level formal mathematical reasoning with reinforcement learning (AlphaProof, Nature)", 2025, "https://www.nature.com/articles/s41586-025-09833-y", "snippet"),
 "OLMOCR": ("olmOCR: Unlocking Trillions of Tokens in PDFs with Vision Language Models (Allen AI)", 2025, "https://arxiv.org/abs/2502.18443", "snippet"),
 "OLMO3": ("Olmo 3 (Allen AI)", 2025, "https://arxiv.org/abs/2512.13961", "snippet"),
 "CS336": ("Stanford CS336: Language Modeling from Scratch, Spring 2026 (course page)", 2026, "https://cs336.stanford.edu", "fetched"),
}

def w(key, claim, tag=None):
    t, y, u, g = S[key]
    return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag or g}

def lf(title, year, url):
    return {"title": title, "year": year, "url": url}

# ---- learning resources ----
R = {
 "cs336": lf("Stanford CS336 Language Modeling from Scratch, Spring 2026: lectures 'Data: sources and datasets' and 'Data: filtering, deduplication, mixing, synthetic data'; Assignment 4 (Data)", 2026, "https://cs336.stanford.edu"),
 "cs336a1": lf("Stanford CS336 Spring 2026, Assignment 1 (Basics): Unicode, byte-level BPE tokenizer, minimal LM", 2026, "https://cs336.stanford.edu"),
 "cs336a3": lf("Stanford CS336 Spring 2026, lectures 'Scaling laws' and Assignment 3 (fit a scaling law by querying a training API)", 2026, "https://cs336.stanford.edu"),
 "slp2": lf("Jurafsky & Martin, Speech and Language Processing, 3rd ed. draft (19 Aug 2026), ch. 2 Words and Tokens", 2026, "https://web.stanford.edu/~jurafsky/slp3/"),
 "slp4": lf("Jurafsky & Martin, Speech and Language Processing, 3rd ed. draft (19 Aug 2026), ch. 4 Logistic Regression and Text Classification", 2026, "https://web.stanford.edu/~jurafsky/slp3/"),
 "slp5": lf("Jurafsky & Martin, Speech and Language Processing, 3rd ed. draft (19 Aug 2026), ch. 5 Embeddings", 2026, "https://web.stanford.edu/~jurafsky/slp3/"),
 "slp6": lf("Jurafsky & Martin, Speech and Language Processing, 3rd ed. draft (19 Aug 2026), ch. 6 Neural Networks", 2026, "https://web.stanford.edu/~jurafsky/slp3/"),
 "slp7": lf("Jurafsky & Martin, Speech and Language Processing, 3rd ed. draft (19 Aug 2026), ch. 3 N-gram Language Models and ch. 7 Transformers and Pretraining (incl. decoding and sampling)", 2026, "https://web.stanford.edu/~jurafsky/slp3/"),
 "mmds3": lf("Leskovec, Rajaraman & Ullman, Mining of Massive Datasets, 3rd ed., ch. 3 Finding Similar Items (shingling, MinHash, LSH)", 2020, "http://www.mmds.org/"),
 "mml": lf("Deisenroth, Faisal & Ong, Mathematics for Machine Learning (linear algebra, vector calculus, probability chapters)", 2020, "https://mml-book.github.io/"),
 "stat110": lf("Blitzstein & Hwang, Introduction to Probability, 2nd ed. and Harvard Stat 110 lectures", 2019, "https://stat110.hsites.harvard.edu/"),
 "islp": lf("James, Witten, Hastie, Tibshirani & Taylor, An Introduction to Statistical Learning with Applications in Python", 2023, "https://www.statlearning.com/"),
 "mackay": lf("MacKay, Information Theory, Inference, and Learning Algorithms, ch. 1-6", 2003, "https://www.inference.org.uk/mackay/itila/book.html"),
 "d2l": lf("Zhang, Lipton, Li & Smola, Dive into Deep Learning (linear classification, MLPs, optimisation chapters)", 2023, "https://d2l.ai/"),
 "karpathy": lf("Karpathy, Neural Networks: Zero to Hero (micrograd, makemore, GPT tokenizer videos)", 2024, "https://karpathy.ai/zero-to-hero.html"),
 "minbpe": lf("Karpathy, minbpe: minimal byte-level BPE with exercise sheet", 2024, "https://github.com/karpathy/minbpe"),
 "clrs": lf("MIT 6.006 Introduction to Algorithms (OCW, Spring 2020): hashing, sorting, complexity", 2020, "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/"),
 "csapp": lf("Bryant & O'Hallaron, Computer Systems: A Programmer's Perspective, 3rd ed., ch. 6 The Memory Hierarchy", 2015, "https://csapp.cs.cmu.edu/"),
 "ddia": lf("Kleppmann & Riccomini, Designing Data-Intensive Applications, 2nd ed. (partitioning, batch processing chapters)", 2026, "https://dataintensive.net/"),
 "kurose": lf("Kurose & Ross, Computer Networking: A Top-Down Approach, 8th ed., ch. 2 Application Layer (HTTP, DNS)", 2020, "https://gaia.cs.umass.edu/kurose_ross/index.php"),
 "cs50p": lf("Harvard CS50's Introduction to Programming with Python", 2022, "https://cs50.harvard.edu/python/"),
 "swegoogle": lf("Winters, Manshreck & Wright, Software Engineering at Google, ch. 11-14 (testing)", 2020, "https://abseil.io/resources/swe-book"),
 "tpil": lf("Avigad, de Moura, Kong & Ullrich, Theorem Proving in Lean 4", 2025, "https://lean-lang.org/theorem_proving_in_lean4/"),
 "mit1806": lf("MIT 18.06 Linear Algebra (Strang, OCW)", 2010, "https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/"),
 "mit1801": lf("MIT 18.01 Single Variable Calculus (OCW)", 2010, "https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/"),
 "mit1802": lf("MIT 18.02 Multivariable Calculus (OCW)", 2010, "https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/"),
}

N = []
E = []

def node(id, name, kind, definition, why, status, note, world, check, learn, prereqs=()):
    N.append({"id": id, "name": name, "kind": kind, "depth": None, "definition": definition,
              "why_needed": why, "status": status, "status_note": note, "in_the_world": world,
              "competence_check": check, "learn_from": learn})
    for p, reason in prereqs:
        E.append([p, id, reason])

T, F = "topic", "foundation"

# ============ LEVEL 1 ============
node("B4", "Data", T,
 "What goes into training and how it is chosen: building a pretraining corpus from raw sources, deciding its mixture and order, extending it with model-processed text, and knowing the risks of doing so.",
 "Level-1 branch of ROOT. Feeds B5 (scaling laws are fitted to data mixtures) and B6 (post-training starts from the pretrained base and is itself a data problem).",
 "current",
 "Labs that disclose detail rank data as a first lever. The practice is model-in-the-loop: the previous model generation labels, filters, extracts and rewrites the next corpus. Whether LLM-generated text belongs in pre-training is disputed between labs (see data.synthetic-generation).",
 [w("L3", "Llama 3 lists data first among its levers; final mix about 50% general knowledge, 25% maths and reasoning, 17% code, 8% multilingual, chosen with a knowledge classifier and scaling-law experiments."),
  w("MAI", "MAI-Thinking-1 (1T total / 35B active MoE) is pre-trained on 30T tokens of human-generated data processed in-house, with 54.6% of training tokens being code, plus 3.55T tokens of mid-training."),
  w("K2", "Kimi K2 calls token efficiency 'a critical coefficient' and rephrases its knowledge corpus: SimpleQA 23.76 (raw, 10 epochs) vs 28.94 (10 rephrasings, 1 epoch).")],
 "You can read the data section of a frontier technical report (e.g. MAI-Thinking-1 or Llama 3) and reconstruct, step by step, the pipeline from raw crawl to training mixture, naming for each step the algorithm, the failure it prevents and the evidence the lab gives for it.",
 [R["cs336"], lf("MAI-Thinking-1: Building a Hill-Climbing Machine, sections 2.3-2.5 and Appendix B", 2026, "https://microsoft.ai/pdf/mai-thinking-1.pdf")],
 [("data.corpus-curation", "A corpus must be built before anything else: extraction, deduplication, filtering and decontamination decide which tokens exist to be mixed."),
  ("data.mixtures-and-curricula", "Capability claims in lab reports are tied to the proportions and the order in which sources are sampled."),
  ("data.rephrasing-augmentation", "Rewriting real text is how labs get more learning per scarce high-quality token (Kimi K2, Phi-4 'web rewrites')."),
  ("data.synthetic-generation", "Generated textbooks, Q&A and code are a named part of several frontier corpora and the point where labs disagree."),
  ("data.model-collapse", "The main stated risk of recursive synthetic data; needed to judge when generated data is safe to add."),
  ("nlp.tokenisation-bpe", "Every budget, mixture weight and scaling law in this branch is counted in tokens; the tokenizer fixes the unit and its compression rate.")])

# ============ LEVEL 2 ============
node("data.corpus-curation", "Corpus construction pipeline (extract, deduplicate, filter, decontaminate)", T,
 "The end-to-end pipeline that turns raw sources (web crawl, PDFs, books, code repositories) into clean, categorised pretraining data, with each stage ablated by training proxy models.",
 "B4 needs it because it determines the set of unique tokens available; MAI reports that scaling degrades when larger models 'exhaust the supply of new information' in redundant corpora.",
 "current",
 "The stage list is stable across open reports (Llama 3, FineWeb, MAI); thresholds and ordering are tuned empirically and differ per lab. Closed labs confirm the stages without method.",
 [w("MAI", "MAI web pipeline: about 1.2 trillion pages crawled, 794 billion after policy filters, 423 billion after MD5 exact dedup, 73.4 billion after fuzzy dedup in the proprietary crawl."),
  w("FW", "FineWeb builds 15T tokens from 96 Common Crawl snapshots with trafilatura extraction, language and quality filters, per-crawl MinHash dedup, and ablates every step by training 1.7B-parameter models."),
  w("L3", "Llama 3 applies URL-, document- and line-level dedup, heuristic filters, and model-based quality classifiers trained on Llama 2 judgements.")],
 "You can take one Common Crawl WARC file and produce a filtered, deduplicated text shard, then show with a small trained model or a held-out loss that your pipeline beats the unfiltered text.",
 [R["cs336"], lf("The FineWeb Datasets (paper with full ablations of each pipeline step)", 2024, "https://arxiv.org/html/2406.17557v2")],
 [("data.acquisition-text-extraction", "First stage: text has to be fetched and separated from HTML/PDF boilerplate before any other step can run."),
  ("data.deduplication", "Second stage: removing exact, near and semantic duplicates controls memorisation and the count of unique tokens."),
  ("data.quality-filtering", "Third stage: heuristics and classifiers select which documents are worth training on and label them for mixing."),
  ("data.distributed-processing", "Every stage runs over hundreds of billions of documents; none fits on one machine."),
  ("data.eval-decontamination", "Benchmark copies in the crawl must be removed inside the pipeline or later evaluations are invalid."),
  ("data.provenance-licensing-privacy", "Which sources may be collected and kept (robots.txt, licences, PII, opt-outs) is decided before and during curation.")])

node("data.mixtures-and-curricula", "Data mixtures, staged pre-training and annealing", T,
 "Choosing the sampling weight of each source family (code, maths, web, multilingual) and how the weights change over training: main phase, reasoning or mid-training phase, long-context phase, final anneal on high-quality data.",
 "B4 needs it because the same curated pool yields different models under different weights; labs search this space with proxy models and attribute downstream gains to it.",
 "current",
 "Active in every 2024-2026 report. What is called a curriculum is a small number of stages with re-weighted mixtures, not example-level easy-to-hard ordering.",
 [w("MAI", "MAI final mix: code 54.6%, STEM 15.8%, web text 14.9%, maths 5.4% (sampled 5.28x), PDFs 4.7%, books 3.1%, other multilingual 1.6%; repetition of any dataset capped at 8; mid-training raises STEM/maths to 35%."),
  w("Q3", "Qwen3 pre-trains in three stages: over 30T tokens general at length 4,096, about 5T higher-quality reasoning tokens, then long context at 32,768; mixture optimised at instance level from labels on over 30T tokens."),
  w("L3", "Llama 3 anneals on high-quality code and maths at the end of pre-training: +24.0% GSM8K and +6.4% MATH for the 8B model, negligible for 405B.")],
 "You can design a three-stage data schedule for a fixed token budget, justify each weight with a proxy-model ablation, and explain why a mixture that wins at small scale may lose at large scale.",
 [R["cs336"], lf("MAI-Thinking-1 report, section 2.5 Selecting a Data Mixture for Training", 2026, "https://microsoft.ai/pdf/mai-thinking-1.pdf")],
 [("data.mixture-scaling-laws", "Weights are chosen by fitting predictive functions to many small runs and extrapolating to the large run."),
  ("data.data-constrained-scaling", "Mixture weights imply epochs per source; the value of repeated tokens sets the caps (MAI caps at 8 repetitions)."),
  ("nlp.text-embeddings-classifiers", "Sources must be categorised (topic, quality tier, language) by classifiers before they can be weighted; Llama 3 uses a knowledge classifier to downsample over-represented categories."),
  ("math.opt.gradient-descent-sgd", "Order matters because SGD weights recent batches more as the learning rate decays; annealing pairs the last, low-learning-rate steps with the best data."),
  ("math.prob.distributions", "A mixture is a categorical sampling distribution over sources; weights, expected epochs and unique-token exhaustion follow from it.")])

node("data.rephrasing-augmentation", "Rephrasing real text (knowledge-preserving augmentation)", T,
 "Using an LLM to rewrite existing documents into new surface forms (styles, Q&A, tutorials, tables, learning notes) while keeping the facts, so the model sees the same knowledge several ways instead of the same string several times.",
 "B4 needs it because high-quality human text is finite; rephrasing is the disclosed remedy for over-fitting on repeated epochs of scarce knowledge data.",
 "current",
 "Adopted by Kimi K2 and Phi-4 ('web rewrites' 15% of mix) and studied at scale in 2025-2026; rejected for pre-training by MAI, which only lets an LLM keep or remove source text. Evidence above 8B-parameter models is lab self-report.",
 [w("K2", "Kimi K2 pipeline: style- and perspective-diverse prompts, chunk-wise autoregressive rewriting of long documents, fidelity verification against the source; SimpleQA 23.76 (raw x10 epochs), 27.39 (1 rephrasing x10), 28.94 (10 rephrasings x1)."),
  w("HF26", "A 2026 Hugging Face study finds the rephrasing prompt is the dominant factor: structured formats (maths problems, tables, FAQ, tutorials) beat the DCLM web baseline, generators above 1B parameters add no benefit, and synthetic-only training underperforms mixed training for every prompt."),
  w("BW", "BeyondWeb reports up to 7.7x faster training than open web data and says there is 'no silver bullet': naive approaches give modest gains at high cost.")],
 "You can rephrase a 10,000-document knowledge corpus with a small open model in three formats, check fidelity automatically, and show on a held-out QA set whether N rephrasings for one epoch beat one copy for N epochs.",
 [lf("Kimi K2: Open Agentic Intelligence, section 2 (pre-training data: rephrasing)", 2025, "https://arxiv.org/html/2507.20534v2"), lf("How Can We Synthesize High-Quality Pretraining Data? (systematic study, FinePhrase)", 2026, "https://arxiv.org/html/2604.13977v1")],
 [("llm.sampling-and-decoding", "A rephrase is a sample from a conditional LM; temperature, prompt diversity and chunking decide whether outputs are varied or collapse to one template."),
  ("data.data-constrained-scaling", "Supplies the baseline rephrasing must beat: the measured decay in value of repeated epochs."),
  ("data.llm-annotation-judging", "Fidelity verification is an LLM-judge task: compare each rewritten chunk with its source and reject drift or hallucination."),
  ("ml.supervised-learning-generalisation", "Rephrasing is data augmentation: it targets the gap between memorising a string and generalising the fact it states.")])

node("data.synthetic-generation", "Synthetic data generation for pre-training", T,
 "Having models produce new training content (textbooks, question-answer pairs, exercises, code, reasoning problems) from seeds or prompts, as opposed to extracting or rewriting existing text.",
 "B4 needs it because several frontier corpora contain generated content by design, and its share is one of the largest disclosed differences between labs.",
 "contested",
 "Disputed: Phi-4 makes synthetic data the largest share of its mix and Qwen3 generates textbooks and Q&A with Qwen2.5 models, while MAI-Thinking-1 (2026) uses no LLM-generated data in pre-training and filters AI-generated web pages out. No lab publishes a frontier-scale ablation of synthetic share.",
 [w("P4", "Phi-4: 50 types of synthetic datasets, about 400B unweighted tokens; pre-training mix 40% synthetic, 15% web rewrites, 15% web, 20% code, 10% acquired sources; built with multi-agent prompting, self-revision and instruction reversal."),
  w("Q3", "Qwen3 uses Qwen2.5, Qwen2.5-Math and Qwen2.5-Coder to synthesise 'textbooks, question-answering, instructions, and code snippets' and Qwen2.5-VL to recognise text in PDF-like documents; corpus 36T tokens."),
  w("MAI", "MAI: 'We choose to not use any synthetic data generated by language models during pre-training'; pages are scored with an AI-content detection model and AI-heavy domains removed."),
  w("OP5", "Anthropic's EU training-content summary for Claude Opus 5 answers Yes to synthetic data (text and image), generated by speech-to-text models, LLMs and VLMs, some by Anthropic models not on the market.")],
 "You can build a seeded generation pipeline (seed passage to exercise to answer to self-revision), measure its diversity and error rate on a sample, and state which of the three practices (extraction, rephrasing, generation) each of your outputs is.",
 [lf("Phi-4 Technical Report, section on synthetic data and Appendix", 2024, "https://arxiv.org/html/2412.08905"), R["cs336"]],
 [("llm.sampling-and-decoding", "Generation at corpus scale is repeated sampling; diversity and tail coverage depend on decoding settings and seed variety."),
  ("data.llm-annotation-judging", "Generated items are kept or dropped by model judges and rubrics (Phi-4 self-revision, majority voting on seed questions)."),
  ("data.verifier-filtered-synthetic", "In code and formal maths, generated data is only trusted after an executable check; this is the form of synthetic data behind the maths and code results.")])

node("data.model-collapse", "Model collapse under recursive synthetic data", T,
 "The degradation observed when successive model generations are trained on data produced by earlier generations: tails of the distribution vanish first (early collapse), then variance shrinks toward a narrow distribution (late collapse).",
 "B4 needs it to decide how much generated data is safe and why real data must be retained; it is the reason MAI filters AI-generated web pages and Llama 3 found self-generated data unhelpful for its largest model.",
 "contested",
 "Disputed: Shumailov et al. (Nature 2024) argue collapse is inevitable when generated data replaces real data; Gerstgrasser et al. (2024) show test error stays bounded when data accumulates; a 2025 position paper (ICML 2026) counts 8 definitions across 28 papers and argues several predicted scenarios rest on unrealistic assumptions. All experiments are small-scale or theoretical; none is at frontier scale.",
 [w("SHUM", "OPT-125m fine-tuned on wikitext2 and retrained over generations on its own outputs (five-way beam search): with no original data retained, perplexity on the real test set rises from 20 to 28; errors are attributed to statistical approximation, functional expressivity and functional approximation.", "fetched"),
  w("GERST", "Replacing data each generation tends toward collapse; accumulating real and synthetic data avoids it, with a proof for linear models that test error is bounded independent of the number of iterations."),
  w("BAK", "2026 theory for next-token models: if the true distribution keeps a non-trivial share of the mixture, even a shrinking one, iterative training can avoid collapse and under conditions recover the true distribution."),
  w("L3", "Llama 3: 'training Llama 3 405B on its own generated data is not helpful (and can even degrade performance)'; execution feedback was introduced as a source of truth.")],
 "You can reproduce collapse on a toy problem (fit a Gaussian or a small LM, sample, refit for ten generations), then show how the outcome changes when you accumulate data or keep 10% real data, and explain which published claim each run supports.",
 [lf("Shumailov et al., AI models collapse when trained on recursively generated data (Nature)", 2024, "https://www.nature.com/articles/s41586-024-07566-y"), lf("Gerstgrasser et al., Is Model Collapse Inevitable?", 2024, "https://arxiv.org/abs/2404.01413")],
 [("data.synthetic-generation", "Collapse is a property of the generate-then-train loop; you need the pipeline to know where generated text enters."),
  ("math.stats.estimation-mle", "The primary error source is finite-sample estimation: each generation refits by maximum likelihood on a sample of the last fit, so estimation error compounds."),
  ("llm.sampling-and-decoding", "Truncated sampling and beam search cut low-probability events, which is how tails disappear first."),
  ("math.prob.distributions", "Early and late collapse are statements about tails and variance of a distribution across generations.")])

node("nlp.tokenisation-bpe", "Tokenisation (byte-level BPE)", T,
 "Mapping text to a sequence of integer tokens by starting from UTF-8 bytes and greedily merging the most frequent adjacent pair until the vocabulary reaches a target size (about 128K-200K in current models).",
 "B4 needs it because corpus size, mixture weights and epochs are all measured in tokens, and the tokenizer's compression rate sets how much text a token budget buys. Shared with B2.",
 "current",
 "Byte-level BPE is settled practice in every disclosed frontier model. Vocabulary size and pre-tokeniser details are still tuned. Byte-level models without a tokenizer (Byte Latent Transformer, 2024) challenge it, with no frontier adoption found.",
 [w("L3", "Llama 3: 128K vocabulary (100K from tiktoken plus 28K for non-English); compression on English improves from 3.17 to 3.94 characters per token versus Llama 2."),
  w("DS", "DeepSeek-V3: byte-level BPE with 128K tokens; merged punctuation-plus-line-break tokens are randomly split during training to reduce token boundary bias."),
  w("MAI", "MAI-Thinking-1 uses the o200k_base tokenizer (vocabulary 200,019) although in-house tokenizers gave 'some improvement', to simplify integration.")],
 "You can implement byte-level BPE training and encoding from scratch, train it on a few gigabytes of text, and report characters per token for English, code and a non-Latin language.",
 [R["cs336a1"], R["minbpe"]],
 [("cs.text.unicode-utf8", "BPE starts from the UTF-8 byte sequence; code points, bytes and invalid sequences have to be handled exactly."),
  ("cs.algorithms-complexity", "Naive BPE training is quadratic; practical trainers need pair-count indexing and incremental updates."),
  ("cs.programming.python", "Tokenizers are implemented, tested and profiled in code; this is the first programming task of every from-scratch course.")])

# ============ LEVEL 3 ============
node("data.acquisition-text-extraction", "Data acquisition and text extraction (crawl, HTML, PDF)", T,
 "Obtaining raw documents (own crawler, Common Crawl WARC files, licensed and scanned sources) and converting them to clean text: HTML boilerplate removal, encoding detection, and recognition of PDF pages with OCR or vision-language models.",
 "data.corpus-curation needs it as the first stage; extraction errors (menus, cookie banners, broken maths, mojibake) propagate to every later filter. data.provenance-licensing-privacy needs it because consent signals (robots.txt) act at crawl time.",
 "current",
 "HTML extraction with trafilatura or custom parsers is routine. PDF extraction with vision-language models is the fast-moving part (2025-2026), with hallucinated text as the known risk.",
 [w("MAI", "MAI converts HTML with Trafilatura and infers document encodings 'rather than assuming UTF-8'; where an LLM is used in extraction it 'only ever chooses to keep or remove text' and cannot add content."),
  w("L3", "Llama 3 builds a custom HTML parser optimised for boilerplate precision and content recall, keeps image alt text for maths, and removes markdown markers because markdown hurt performance."),
  w("Q3", "Qwen3 runs Qwen2.5-VL text recognition over PDF-like documents and refines the output with Qwen2.5, adding trillions of tokens."),
  w("OP5", "Anthropic lists Common Crawl, GitHub and Hugging Face datasets, its crawler ClaudeBot (collection March 2024 to July 2026) and 'acquired physical texts' as sources for Claude Opus 5.")],
 "You can extract main text from 1,000 WARC records with two extractors, compare them on a hand-labelled sample for boilerplate and lost content, and convert a scanned maths PDF to text while flagging hallucinated passages.",
 [R["cs336"], lf("olmOCR: Unlocking Trillions of Tokens in PDFs with Vision Language Models", 2025, "https://arxiv.org/abs/2502.18443")],
 [("cs.systems.networking", "Crawling is HTTP at scale: requests, status codes, redirects, robots.txt, crawl delay, WARC records."),
  ("cs.text.unicode-utf8", "Web pages arrive with missing or wrong declared encodings; decoding them correctly is part of extraction."),
  ("cs.programming.python", "Extraction pipelines (trafilatura, datatrove) are Python libraries that you configure, extend and debug.")])

node("data.deduplication", "Deduplication (exact, fuzzy, line-level, semantic)", T,
 "Removing repeated content at several granularities: identical URLs or bytes, near-duplicate documents, repeated lines and templates, and independently written documents that say the same thing.",
 "data.corpus-curation needs it because repetition drives memorisation and wastes compute; MAI reports rigorous deduplication improves both pre-training metrics and downstream reasoning benchmarks.",
 "current",
 "Methods are stable; scope is disputed. FineWeb found global MinHash dedup across 96 crawls removed up to 90% of old crawls and gave worse models than per-crawl dedup, while Llama 3 and MAI deduplicate globally. Semantic dedup with embedding models is the 2025-2026 addition.",
 [w("MAI", "MAI stages: boilerplate removal by line-occurrence statistics, exact byte- and hash-level duplicates, MinHash LSH at similarity 0.8, template 'skeleton' dedup, semantic dedup with Qwen3-Embedding-0.6B, and cross-dataset dedup with a global drop-order."),
  w("L3", "Llama 3: URL-level (keep most recent), global document-level MinHash, and line-level dedup removing lines seen more than 6 times per bucket of 30M documents; the last removed some good text but improved evaluations."),
  w("FW", "FineWeb: per-crawl dedup kept about 20T tokens and matched RefinedWeb; global dedup kept about 4T and performed well below it.")],
 "You can deduplicate a 10M-document corpus at URL, exact, near-duplicate and line level, report how many tokens each stage removes, and explain when global deduplication can lower quality.",
 [R["cs336"], lf("NVIDIA NeMo Curator documentation: exact, fuzzy and semantic deduplication", 2026, "https://docs.nvidia.com/nemo/curator/latest/curate-text/process-data/deduplication.md")],
 [("data.minhash-lsh", "Near-duplicate detection over billions of documents is done with MinHash signatures and LSH banding."),
  ("cs.data-structures.hashing", "Exact dedup is hashing: MD5/SHA of normalised text, URL keys, per-line counts."),
  ("nlp.text-embeddings-classifiers", "Semantic dedup clusters embedding vectors and keeps a few representatives per cluster."),
  ("data.memorisation-extraction", "Supplies the reason and the target: sequences repeated in training are regenerated at superlinear rates.")])

node("data.quality-filtering", "Quality filtering and categorisation (heuristics, classifiers, prompted LLMs)", T,
 "Selecting and labelling documents with a cascade of cheap-to-expensive signals: metadata and block lists, text heuristics (repetition, punctuation, token-distribution divergence), learned classifiers, and prompted LLMs for ambiguous cases.",
 "data.corpus-curation needs it to decide which deduplicated documents are worth training tokens and to attach the labels (topic, quality tier, language) that mixing later uses.",
 "current",
 "Model-based filtering is the consensus finding of open studies (DCLM: 'model-based filtering is key'). Which quality notion transfers to large models is open; filters are validated only by proxy-model ablations.",
 [w("L3", "Llama 3 heuristics: duplicated n-gram coverage, 'dirty word' counts, token-distribution KL divergence against the corpus; model-based: fastText trained to recognise Wikipedia-referenced text and DistilRoBERTa trained on Llama 2 quality judgements."),
  w("FW", "FineWeb custom filters with tuned thresholds remove about 22% of tokens; FineWeb-Edu keeps 1.3T of 15T tokens with a score threshold of 3 and lifts MMLU from 33% to 37% and ARC from 46% to 57% in 1.7B-model ablations."),
  w("MAI", "MAI combines metadata signals, source heuristics, fastText-style and embedding classifiers, prompted LLMs and manual labelling; pages are also scored by an AI-content detector."),
  w("DCLM", "DCLM: from a 240T-token Common Crawl pool, model-based filtering yields a 7B model with 64% 5-shot MMLU on 2.6T tokens, with 6.6x less compute than Llama 3 8B.")],
 "You can write five heuristic filters and one learned quality classifier, tune each threshold on a labelled sample, and demonstrate with a proxy-model ablation which filters help and which remove useful text.",
 [R["cs336"], lf("DataComp-LM (DCLM) paper and benchmark", 2024, "https://arxiv.org/abs/2406.11794")],
 [("nlp.text-embeddings-classifiers", "The bulk of the corpus is scored by fastText or encoder classifiers, the only models cheap enough for trillions of tokens."),
  ("data.llm-annotation-judging", "Classifier training labels come from an LLM's judgements, and the hardest cases are sent to a prompted LLM directly."),
  ("math.info.entropy-cross-entropy-kl", "Outlier filters compare a document's token distribution with the corpus distribution by KL divergence; compression ratio and perplexity filters are the same idea."),
  ("ml.supervised-learning-generalisation", "A filter is validated by training a proxy model on the filtered data and measuring held-out performance, not by inspecting the filter.")])

node("data.distributed-processing", "Distributed data processing for corpus pipelines", T,
 "Running extraction, hashing, classification and shuffling over petabytes with partitioned, restartable jobs on CPU clusters and GPU fleets (Spark, Ray, Dask, datatrove; sharded columnar or JSONL storage).",
 "data.corpus-curation needs it because each stage touches hundreds of billions of documents, and global operations (dedup, cross-source drop-order) need a shuffle across the whole corpus.",
 "current",
 "Engineering practice rather than open science; the current shift is GPU-accelerated curation (embedding and classifier inference dominate cost).",
 [w("FW", "FineWeb was processed with the datatrove library released with the paper; classifying all 15T tokens for FineWeb-Edu took 6,000 H100 GPU hours."),
  w("NEMO", "NeMo Curator v1.4.0 runs exact (MD5), fuzzy (MinHash + LSH) and semantic deduplication on GPUs and recommends distributed GPU clusters with Ray for TB-scale datasets."),
  w("MAI", "MAI's proprietary crawl goes from 1.2 trillion parsed pages to 73.4 billion after filters and deduplication, all processed in-house.")],
 "You can run a MinHash deduplication job over a 100 GB corpus on a multi-node or multi-process cluster, make it restartable, and identify from profiling whether CPU, memory, disk or network is the bottleneck.",
 [R["ddia"], lf("datatrove: Hugging Face library used to build FineWeb (code and examples)", 2024, "https://github.com/huggingface/datatrove")],
 [("cs.systems.parallel-computing", "Pipelines are map and shuffle stages over partitions; speed-up, stragglers and failure recovery are parallel-computing concepts."),
  ("cs.systems.memory-hierarchy", "Out-of-core processing depends on block sizes, sequential versus random I/O and what fits in RAM or GPU memory."),
  ("cs.data-structures.hashing", "Partitioning and shuffles route records by key hash so that duplicates meet on the same worker."),
  ("cs.programming.python", "The orchestration layer of these frameworks is Python.")])

node("data.eval-decontamination", "Removing evaluation data from training corpora", T,
 "Detecting and deleting copies of benchmark items in the training data using n-gram overlap, fuzzy matching and source block lists, and estimating how much any remaining overlap inflates scores.",
 "data.corpus-curation needs it as a filter stage: benchmark items are replicated across GitHub and the web, and a corpus that contains them makes the lab's own data ablations misleading.",
 "current",
 "Methods are admitted to be imperfect: Llama 3 calls contamination analysis 'an open field of research' and MAI says its filters 'are imperfect'. The measurement side (how contamination affects benchmark validity) belongs to B10.",
 [w("MAI", "MAI removes all data from huggingface.co and mirror domains and applies a universal 20-gram fuzzy deduplication at 80% similarity against evaluations to all training sources; it observed contamination producing 'counterintuitive results' in data ablations."),
  w("P4", "Phi-4 decontaminates against about 20 benchmarks with a hybrid 13-gram and 7-gram overlap algorithm, with an allow-list for common phrases."),
  w("L3", "Llama 3 scores evaluation examples by 8-gram overlap with the pre-training corpus and reports estimated performance gains per benchmark (e.g. HellaSwag 85% flagged, about 14.8 points; MATH 1%, no gain).")],
 "You can build an n-gram index of a benchmark, scan a corpus shard for overlaps, choose a threshold by inspecting false positives, and estimate the score difference between flagged and clean test items.",
 [lf("Phi-4 Technical Report, Appendix B (data decontamination)", 2024, "https://arxiv.org/html/2412.08905"), lf("The Llama 3 Herd of Models, section 5.1.4 Contamination Analysis", 2024, "https://arxiv.org/html/2407.21783")],
 [("data.memorisation-extraction", "Contamination matters because models reproduce and exploit sequences seen in training; the strength of that effect sets how strict the filter must be."),
  ("data.minhash-lsh", "Leak detection is shingling plus fuzzy matching, the same machinery as near-duplicate detection."),
  ("math.stats.hypothesis-testing-ci", "Deciding whether clean and flagged subsets differ requires a significance test; Llama 3 drops benchmarks whose estimates are not significant.")])

node("data.provenance-licensing-privacy", "Data provenance, licensing, consent and privacy", T,
 "Knowing where each training source came from and under which terms: crawler consent signals (robots.txt, opt-outs), copyright and licensing, removal of personal data, and the public documentation regulators now require.",
 "data.corpus-curation needs it because it bounds the admissible corpus: which domains are crawled, which datasets are dropped, what must be filtered (PII, piracy domains) and what must be disclosed.",
 "contested",
 "Legally unsettled and jurisdiction-dependent. In the US, a June 2025 ruling found training on lawfully acquired books fair use but not the downloading of pirated copies, and the case ended in a $1.5B settlement approved in July 2026 (no binding precedent). The EU requires a public training-content summary since August 2025. This is law and policy, not science; it is kept because it changes what data exists to train on.",
 [w("OP5", "Anthropic's EU summary for Claude Opus 5: text 'more than 10 trillions tokens'; ClaudeBot respects robots.txt crawl-delay and disallow directives and paywalls; commercially licensed datasets used; user data used where users opt in; signatory of the GPAI Code of Practice."),
  w("CIC", "Audit of 14,000 web domains: from 2023 to 2024 over 5% of all C4 tokens, and 28% or more of its most actively maintained sources, became fully restricted by robots.txt; 45% of C4 is restricted counting terms of service."),
  w("MAI", "MAI applies policy filters and the UT1 block list to remove adult and piracy-related domains, and uses no open-source training datasets."),
  w("BARTZ", "Bartz v. Anthropic: $1.5B settlement (about $3,000 per work) with destruction of the pirated datasets, final approval July 2026.")],
 "You can fill in the EU training-content summary template for a corpus you built, show for each source the licence or consent signal you relied on, and explain what the June 2025 fair-use ruling did and did not decide.",
 [lf("European Commission: explanatory notice and template for the public summary of training content (Article 53(1)(d) AI Act)", 2025, "https://digital-strategy.ec.europa.eu/en/library/explanatory-notice-and-template-public-summary-training-content-general-purpose-ai-models"), lf("Longpre et al., Consent in Crisis: The Rapid Decline of the AI Data Commons", 2024, "https://arxiv.org/abs/2407.14933")],
 [("data.acquisition-text-extraction", "Consent and licence are attached at acquisition: the crawler reads robots.txt, and each dataset arrives with terms."),
  ("data.memorisation-extraction", "The legal and privacy exposure comes from models reproducing training text verbatim; without memorisation the PII and regurgitation concerns would be weaker.")])

node("data.mixture-scaling-laws", "Data-mixing laws and proxy-model mixture search", T,
 "Predicting the loss of a large model on a candidate mixture by fitting a function of mixture proportions (and model size, tokens) to many small training runs, then optimising the proportions.",
 "data.mixtures-and-curricula needs it because a full-scale run per candidate mixture is unaffordable; this is the method labs actually use to pick weights. It is the junction with B5.",
 "contested",
 "Disputed premise: these methods assume the ranking of mixtures is preserved as scale grows. MAI (2026) reports a counter-example, where a STEM-heavy mix won at small scale and a code-heavy mix won at 23B active parameters, traced to low-diversity sources, and now validates mixtures across a scale ladder.",
 [w("MAI", "MAI trained several thousand small models (760M to 4B active parameters) on sampled mixtures, scored each with an NLL evaluation suite, then alternated local and global searches over about 10 categories and validated at about 2.8x more compute."),
  w("L3", "Llama 3 trains several small models per mix and uses scaling laws to predict large-model performance, repeated across mixes; annealing a 50%-trained 8B model with 30% weight on a new dataset is used as a cheaper test of small datasets."),
  w("DML", "Data Mixing Laws (ICLR 2025) fit functional forms over mixture proportions on small runs and combine them with step and model-size scaling laws to predict large-model performance on unseen mixtures."),
  w("SLM", "Apple (NeurIPS 2025) fit laws from runs below 1B parameters to predict optimal domain weights at 8B.")],
 "You can train 20 small models on different two-domain mixtures, fit a mixing law to their validation losses, predict the best mixture for a larger model, and test whether the ranking holds when you scale up.",
 [lf("Ye et al., Data Mixing Laws: Optimizing Data Mixtures by Predicting Language Modeling Performance", 2024, "https://arxiv.org/abs/2403.16952"), R["cs336a3"]],
 [("math.stats.regression", "A mixing law is a regression of loss on mixture proportions and scale, fitted on small runs and extrapolated."),
  ("ml.autoregressive-language-modelling", "The fitted target is per-domain held-out negative log-likelihood of a language model."),
  ("ml.supervised-learning-generalisation", "Extrapolating from small to large models is an out-of-distribution prediction; held-out validation at a larger scale is what exposed rank non-invariance.")])

node("data.data-constrained-scaling", "Data-constrained scaling: unique tokens, epochs and repetition", T,
 "How loss depends on the number of unique tokens versus repeated passes: the measured decay in value of each extra epoch and the resulting rules for when to repeat, add lower-quality data, or rewrite.",
 "data.mixtures-and-curricula needs it to set epoch caps per source; data.rephrasing-augmentation needs it as the baseline that rewriting is meant to beat.",
 "current",
 "The 2023 result (about 4 epochs nearly free, then rapidly diminishing) comes from models up to 9B parameters; frontier labs now report their own caps and source-level epoch counts, and observe that larger models exhaust unique content sooner.",
 [w("MAI", "MAI Table 5: maths sampled 5.28x, code 2.22x, web text 0.55x, other multilingual 0.06x; repetitions capped at 8; 'larger models show degraded scaling when trained on corpora with reduced novelty'."),
  w("MUEN", "Across 400 runs up to 9B parameters and 900B tokens, 'up to 4 epochs of repeated data yields negligible changes to loss compared to having unique data'; beyond that the value of added compute decays toward zero."),
  w("K2", "Kimi K2: ten epochs over raw knowledge text scored 23.76 on SimpleQA, below one epoch over ten rephrasings (28.94).")],
 "You can train the same small model on a fixed token budget with 1, 4 and 16 epochs over proportionally smaller subsets, plot validation loss, and state the point where repetition stops paying.",
 [lf("Muennighoff et al., Scaling Data-Constrained Language Models", 2023, "https://arxiv.org/abs/2305.16264"), R["cs336a3"]],
 [("ml.autoregressive-language-modelling", "The quantity measured is LM validation loss as a function of tokens seen."),
  ("math.stats.regression", "The data-constrained law is a fitted extension of the compute-optimal scaling law with decay terms for repeated tokens."),
  ("ml.supervised-learning-generalisation", "Repeated epochs are the classic route from fitting to over-fitting; the train-validation gap is the diagnostic.")])

node("data.llm-annotation-judging", "LLMs as annotators and judges, distilled into cheap classifiers", T,
 "Prompting a strong model to score or label a sample of documents (quality, educational value, topic, fidelity), validating those labels, and training a small classifier on them to label the full corpus.",
 "data.quality-filtering needs it as the source of classifier labels; data.rephrasing-augmentation and data.synthetic-generation need it for fidelity checks and rubric-based rejection.",
 "current",
 "Standard since 2024. Open issue: label quality is bounded by the judging model and its prompt, and agreement with human judgement is rarely reported.",
 [w("FW", "FineWeb-Edu: Llama-3-70B-Instruct scored 460,000 pages on a 0-5 educational scale; a linear head on frozen Snowflake-arctic-embed-m embeddings was trained on 410,000 of them (validation F1 82% at threshold 3) and applied to 15T tokens."),
  w("L3", "Llama 3 instructs Llama 2's chat model to judge whether documents meet stated quality requirements, then trains DistilRoBERTa on those judgements for efficiency."),
  w("Q3", "Qwen3's annotation system labelled over 30 trillion tokens for educational value, field, domain and safety."),
  w("P4", "Phi-4 filters web dumps with small non-LLM classifiers trained on about 10^6 LLM-generated annotations.")],
 "You can write a scoring rubric, have an LLM label 5,000 documents, measure agreement against 200 labels of your own, and train a classifier on the LLM labels that reaches a stated precision at your chosen threshold.",
 [lf("The FineWeb Datasets, section on FineWeb-Edu (annotation prompt, classifier, threshold)", 2024, "https://arxiv.org/html/2406.17557v2"), R["cs336"]],
 [("llm.sampling-and-decoding", "A judgement is a constrained generation; prompt, output format and temperature decide whether scores are stable."),
  ("math.stats.hypothesis-testing-ci", "Validating a labeller means estimating agreement, precision and recall on a sample with uncertainty."),
  ("ml.supervised-learning-generalisation", "The distilled classifier inherits label noise and is judged on a held-out split (FineWeb-Edu holds out 50,000).")])

node("data.verifier-filtered-synthetic", "Verifier-filtered synthetic data (execution feedback, formal checking)", T,
 "Generating candidate problems and solutions with a model and keeping only those that pass an external check: unit tests and linters for code, a proof checker for formal mathematics, round-trip consistency for instruction reversal.",
 "data.synthetic-generation needs it because it is the one form of generated data whose correctness does not rest on the generator; it is the data mechanism behind the code and olympiad-maths results in ROOT.",
 "current",
 "Active and expanding into RL environments (handed to B6/B8). Limits: tests check behaviour only partially, and verification exists only for domains with a checker.",
 [w("L3", "Llama 3 builds about one million synthetic coding dialogues: generated solutions pass a parser and linter, then model-written unit tests in a containerised environment; without such feedback, self-generated data did not help the 405B model."),
  w("P4", "Phi-4: 'The synthetic code data is validated through execution loops and tests'; in instruction reversal only data with high fidelity between original and regenerated code is retained."),
  w("APROOF", "AlphaProof trains by reinforcement learning on millions of auto-formalised problems in Lean, where every proof is checked by the kernel (a press summary gives 80 million statements)."),
  w("MAI", "MAI's reasoning data is deduplicated in three stages (SHA-256, MinHash LSH, embedding similarity) and its agentic environments include synthetic problems generated with SWE-Smith-style pipelines.")],
 "You can generate 1,000 programming problems with solutions and tests using an LLM, run them in a sandbox, keep only passing triples, and estimate by manual audit how many kept items are still wrong.",
 [lf("The Llama 3 Herd of Models, section 4.3.1 (synthetic data generation: execution feedback)", 2024, "https://arxiv.org/html/2407.21783"), lf("Olympiad-level formal mathematical reasoning with reinforcement learning (AlphaProof)", 2025, "https://www.nature.com/articles/s41586-025-09833-y")],
 [("se.testing-and-debugging", "The verifier for code is a test suite run in isolation; its coverage bounds the quality of the kept data."),
  ("logic.formal-proof-type-theory", "The verifier for mathematics is a proof checker; statements must be formalised before they can be checked."),
  ("llm.sampling-and-decoding", "Candidates are sampled many times per problem; pass rate per sample sets the cost of each kept example.")])

node("data.memorisation-extraction", "Memorisation and training-data extraction", T,
 "The tendency of language models to store and reproduce training sequences verbatim, how it depends on repetition and model capacity, and how it is measured (extraction attacks, membership tests).",
 "data.deduplication needs it as its rationale and target; data.eval-decontamination and data.provenance-licensing-privacy need it because leaked benchmarks, personal data and copyrighted text matter in proportion to how much is reproduced.",
 "current",
 "The duplication effect is well replicated; how memorisation scales in trillion-parameter sparse models is reported only qualitatively by labs.",
 [w("KAND", "The rate at which a model regenerates a training sequence is 'superlinearly related' to its duplicate count; deduplicated training makes extraction attacks considerably less effective."),
  w("NASR", "Gigabytes of training data were extracted from open, semi-open and closed models; a divergence attack made ChatGPT emit training data about 150 times more often than normal use."),
  w("MAI", "MAI: models at its scale and sparsity have 'exceptional capacity to acquire and recall detailed knowledge', which increases 'the risk of memorization and overfitting'; repetition is named the primary driver.")],
 "You can insert canary strings at 1, 10 and 100 repetitions into a fine-tuning set, measure how often each is regenerated from its prefix, and show the effect of deduplication on that rate.",
 [lf("Kandpal, Wallace & Raffel, Deduplicating Training Data Mitigates Privacy Risks in Language Models", 2022, "https://arxiv.org/abs/2202.06539"), lf("Nasr et al., Scalable Extraction of Training Data from (Production) Language Models", 2023, "https://arxiv.org/abs/2311.17035")],
 [("ml.autoregressive-language-modelling", "Memorisation is defined on the LM's conditional probabilities: a sequence is memorised when its continuation is assigned near-certain probability."),
  ("llm.sampling-and-decoding", "Extraction is done by prompting with a prefix and decoding; attack success depends on the decoding procedure."),
  ("ml.supervised-learning-generalisation", "It is the over-fitting end of the generalisation spectrum, visible as a gap between seen and unseen sequences.")])

# ============ LEVEL 4 ============
node("data.minhash-lsh", "Shingling, MinHash and locality-sensitive hashing", T,
 "Representing a document as a set of n-gram shingles, compressing the set into a short signature whose agreement rate estimates Jaccard similarity, and banding signatures so that only likely-similar pairs are compared.",
 "data.deduplication needs it for near-duplicate removal at web scale; data.eval-decontamination reuses it for fuzzy matching against benchmarks.",
 "stable-foundation",
 "Broder's MinHash dates from 1997 and is the cited method in Llama 3 and MAI. Parameters (shingle size, bands, rows) are still chosen per corpus.",
 [w("FW", "FineWeb: word 5-grams, 112 hash functions in 14 buckets of 8, targeting documents at least about 75% similar; one document kept per cluster."),
  w("MAI", "MAI: MinHash LSH fuzzy deduplication at similarity threshold 0.8 on all sources, and a 20-gram fuzzy match at 80% against evaluation sets."),
  w("NEMO", "NeMo Curator fuzzy dedup example: character 24-grams, 20 bands of 13 min-hashes, GPU-accelerated.")],
 "You can implement MinHash with banding from scratch, derive the S-curve probability that a pair at Jaccard similarity s becomes a candidate for b bands of r rows, and pick b and r for a 0.8 threshold.",
 [R["mmds3"], R["cs336"]],
 [("cs.data-structures.hashing", "Signatures and bands are hash values; candidate pairs are found by bucket collisions."),
  ("math.prob.random-variables-expectation", "The estimator works because the probability that two sets share a min-hash equals their Jaccard similarity; its variance sets the number of hashes."),
  ("cs.algorithms-complexity", "The point of LSH is to replace the quadratic all-pairs comparison with near-linear work.")])

node("nlp.text-embeddings-classifiers", "Text embeddings and lightweight text classifiers", T,
 "Mapping a document to a dense vector (bag-of-n-gram embeddings as in fastText, or a frozen encoder) and classifying or clustering in that space with a linear head, cosine similarity or k-means.",
 "data.quality-filtering needs it to score trillions of tokens cheaply; data.deduplication needs it for semantic duplicates; data.mixtures-and-curricula needs it to assign topic and quality buckets.",
 "current",
 "fastText (2016) and small encoder classifiers remain the workhorses because of cost; the encoders themselves are updated yearly (Qwen3-Embedding, EmbeddingGemma in 2025-2026 pipelines).",
 [w("L3", "Llama 3 uses a fastText language-identification model over 176 languages, fastText and DistilRoBERTa quality classifiers, and clusters RoBERTa embeddings with a cosine-similarity threshold for semantic dedup of post-training data."),
  w("MAI", "MAI uses Qwen3-Embedding-0.6B to find semantically similar documents and fastText-style and embedding-based classifiers for language, topic, educational value and quality."),
  w("FW", "FineWeb filters English with a fastText score of at least 0.65 and scores educational value with a linear regression on frozen embeddings.")],
 "You can train a fastText-style classifier and a linear head on frozen sentence embeddings for the same labelling task, compare accuracy and throughput, and use the embeddings to cluster near-paraphrases.",
 [R["slp4"], R["slp5"]],
 [("math.linalg.vectors-dot-product", "Documents become vectors; similarity is a dot product or cosine, and a linear classifier is a dot product with a weight vector."),
  ("ml.softmax-classification", "The classifier head is logistic or softmax regression trained with cross-entropy."),
  ("ml.neural-nets-backprop", "The embedding tables and encoders are neural networks trained by backpropagation.")])

node("ml.autoregressive-language-modelling", "Autoregressive language modelling (next-token prediction, perplexity)", T,
 "Modelling text as a product of conditional next-token distributions, trained by minimising cross-entropy; evaluated by negative log-likelihood or perplexity on held-out text. Treated here as a black box, without the architecture (B2).",
 "data.mixture-scaling-laws and data.data-constrained-scaling need it because held-out NLL is the quantity they fit; data.memorisation-extraction is defined on its conditional probabilities; llm.sampling-and-decoding draws from it.",
 "stable-foundation",
 "The objective is unchanged in every report read. Owned by B1 (theory) and B2 (architecture); only the black-box view is needed in this branch.",
 [w("MAI", "MAI scores every candidate dataset and mixture with a suite of negative log-likelihood evaluations, noting that identical tokenizers make NLL values directly comparable."),
  w("SHUM", "The collapse experiments measure degradation as perplexity of each model generation on the real wikitext2 test set.", "fetched")],
 "You can compute the perplexity of a small language model on a held-out text by hand from its logits, and explain why perplexities under different tokenizers are not comparable.",
 [R["slp7"], R["karpathy"]],
 [("nlp.tokenisation-bpe", "The model's outcomes are tokens; the vocabulary defines the sample space of every conditional distribution."),
  ("ml.softmax-classification", "Each step is a softmax classification over the vocabulary trained with cross-entropy."),
  ("math.prob.conditional-bayes", "The chain rule of probability factorises a sequence into next-token conditionals."),
  ("math.info.entropy-cross-entropy-kl", "The loss is cross-entropy in nats or bits per token; perplexity is its exponential."),
  ("ml.neural-nets-backprop", "The conditional distribution is computed by a neural network fitted by backpropagation.")])

node("llm.sampling-and-decoding", "Sampling and decoding from a language model", T,
 "Turning next-token distributions into text: temperature, top-k and nucleus truncation, beam search, and the practical controls for batch generation (prompts, stop conditions, chunked long outputs).",
 "data.rephrasing-augmentation, data.synthetic-generation and data.llm-annotation-judging need it because every model-processed token is a decoded sample; data.model-collapse needs it because truncation removes tails; data.memorisation-extraction needs it for extraction attacks.",
 "current",
 "The algorithms are settled; their use for building corpora (diversity versus fidelity) is the open, empirical part.",
 [w("K2", "Kimi K2 rephrases long documents by chunk-wise autoregressive generation, splitting texts into segments, rephrasing each and stitching them back."),
  w("HF26", "A 2026 study observes 'template collapse': one generator followed the prompt perfectly but 115 outputs began with identical text, and a less consistent generator gave better downstream results through diversity."),
  w("SHUM", "Shumailov et al. generate each next-generation dataset with five-way beam search.", "fetched")],
 "You can implement temperature, top-k and nucleus sampling on raw logits, and measure on 1,000 generations how each setting changes distinct-n-gram diversity and the rate of repeated openings.",
 [R["slp7"], lf("Hugging Face Transformers documentation: text generation strategies", 2026, "https://huggingface.co/docs/transformers/generation_strategies")],
 [("ml.autoregressive-language-modelling", "Decoding consumes the model's next-token distributions one step at a time."),
  ("math.prob.distributions", "Temperature and truncation are transformations of a categorical distribution; their effect on entropy and tails is what matters for data.")])

# ============ CLASSICAL ML (topics over the maths layer) ============
node("ml.supervised-learning-generalisation", "Supervised learning and generalisation (train/validation/test, over-fitting)", T,
 "Fitting a function to labelled examples by minimising average loss, and judging it by performance on held-out data drawn from the same distribution; over-fitting, distribution shift, and data augmentation.",
 "data.quality-filtering, data.mixture-scaling-laws, data.data-constrained-scaling, data.rephrasing-augmentation, data.llm-annotation-judging and data.memorisation-extraction all rest on held-out evaluation and on the difference between memorising and generalising.",
 "stable-foundation",
 "Taught for decades; classical bounds do not explain over-parameterised models (that dispute is B1's), but the held-out methodology is unchanged.",
 [w("FW", "FineWeb validates each curation choice by training 1.7B-parameter models on 350B tokens and comparing held-out benchmark scores; its Edu classifier is validated on 50,000 held-out annotations."),
  w("MAI", "MAI evaluates data with held-out NLL sets that are 'carefully deduplicated' from training, and found a mixture ranking that reversed between small and 23B-parameter models.")],
 "You can split a dataset correctly, show over-fitting with learning curves, and explain why a validation set that overlaps the training data gives a useless estimate.",
 [R["islp"], lf("Stanford CS229 Machine Learning: lecture notes", 2023, "https://cs229.stanford.edu/")],
 [("math.prob.random-variables-expectation", "Risk is an expected loss; the validation score is a sample mean estimating it."),
  ("math.stats.estimation-mle", "Training by minimising log loss is maximum-likelihood estimation."),
  ("math.stats.regression", "Linear regression is the first worked example of fitting, residuals and over-fitting.")])

node("ml.softmax-classification", "Logistic and softmax classification with cross-entropy", T,
 "A linear model whose scores are passed through a sigmoid or softmax to give class probabilities, fitted by minimising cross-entropy with gradient descent.",
 "nlp.text-embeddings-classifiers needs it as the classifier head; ml.autoregressive-language-modelling needs it because next-token prediction is softmax classification over the vocabulary; ml.neural-nets-backprop extends it.",
 "stable-foundation",
 "Unchanged textbook material; the output layer of every current LLM.",
 [w("L3", "Llama 3's fastText quality and language-identification classifiers are linear softmax models over n-gram embeddings."),
  w("FW", "FineWeb's English filter keeps documents with fastText language score of at least 0.65, a thresholded classifier probability.")],
 "You can derive the gradient of softmax cross-entropy with respect to the logits and implement a text classifier with it without autograd.",
 [R["slp4"], R["d2l"]],
 [("ml.supervised-learning-generalisation", "It is the basic supervised classifier; training and held-out evaluation follow that template."),
  ("math.info.entropy-cross-entropy-kl", "The loss is the cross-entropy between the label distribution and the model's."),
  ("math.stats.estimation-mle", "Minimising cross-entropy is maximum likelihood for a categorical model."),
  ("math.calculus.multivariable-gradients", "Fitting needs the gradient of the loss with respect to the weight matrix.")])

node("ml.neural-nets-backprop", "Neural networks and backpropagation", T,
 "Compositions of linear maps and non-linearities whose parameters are fitted by computing loss gradients layer by layer with the chain rule.",
 "nlp.text-embeddings-classifiers needs it because embedding models and encoder classifiers are trained networks; ml.autoregressive-language-modelling needs it because the language model is one. Shared with B2 and B3.",
 "stable-foundation",
 "Settled since the 1980s and the basis of all current models; depth beyond this (architecture, optimisers) belongs to B2 and B3.",
 [w("L3", "Llama 3 trains DistilRoBERTa classifiers on web data annotated by Llama 2 for quality, code and reasoning content."),
  w("FW", "FineWeb-Edu's classifier head is trained for 20 epochs at learning rate 3e-4 on frozen embeddings.")],
 "You can implement a two-layer network with manual backpropagation, verify the gradients numerically, and train it on a small text classification task.",
 [R["karpathy"], R["slp6"]],
 [("math.calculus.chain-rule", "Backpropagation is the chain rule applied to a computation graph."),
  ("math.linalg.matrix-multiplication", "Each layer is a matrix product; gradients are products with transposes."),
  ("math.opt.gradient-descent-sgd", "The computed gradients are used by stochastic gradient descent to update parameters."),
  ("ml.softmax-classification", "The output layer and loss are softmax cross-entropy.")])

# ============ MATHS TOPICS (one step above foundations) ============
node("math.stats.estimation-mle", "Estimation and maximum likelihood", T,
 "Choosing model parameters that maximise the probability of observed data; bias, variance and sampling error of estimators.",
 "data.model-collapse needs it because collapse is compounding estimation error across refits; ml.supervised-learning-generalisation and ml.softmax-classification need it because training is maximum likelihood.",
 "stable-foundation",
 "Standard statistics for a century. Placed one step above the foundations because it requires probability distributions and derivatives.",
 [w("SHUM", "The Nature collapse paper names statistical approximation error from finite samples as the primary error source and derives the Gaussian case from repeated estimates of mean and variance.", "fetched"),
  w("BAK", "The 2026 analysis of iterative training on mixed real and synthetic data is a study of the long-run behaviour of repeated estimators as mixture weights and sample sizes vary.")],
 "You can derive the maximum-likelihood estimates for a Gaussian and a categorical distribution, and show by simulation that the variance estimate shrinks under repeated sample-and-refit.",
 [R["stat110"], R["islp"]],
 [("math.prob.distributions", "A likelihood is a distribution's density or mass evaluated at the data."),
  ("math.calculus.derivatives", "Estimates are found by setting the derivative of the log-likelihood to zero.")])

node("math.stats.hypothesis-testing-ci", "Hypothesis tests and confidence intervals", T,
 "Quantifying whether an observed difference between two samples could be chance, and reporting estimates with intervals.",
 "data.eval-decontamination needs it to decide whether clean and contaminated subsets differ; data.llm-annotation-judging needs it to state labeller agreement and classifier precision with uncertainty.",
 "stable-foundation",
 "Standard statistics; used unevenly in ML papers, which is part of what B10 studies.",
 [w("L3", "Llama 3 reports 95% confidence intervals on benchmark scores and excludes contamination estimates for benchmarks where results 'are not significant'."),
  w("FW", "FineWeb-Edu reports its classifier's F1 (82%) on a 50,000-example validation split to justify the threshold.")],
 "You can compute a bootstrap confidence interval for the accuracy difference between two subsets of a benchmark and say whether the difference is distinguishable from zero.",
 [R["islp"], R["stat110"]],
 [("math.stats.estimation-mle", "A test statistic is an estimator; its sampling distribution gives the interval."),
  ("math.prob.random-variables-expectation", "Standard errors come from the variance of a sample mean.")])

node("math.stats.regression", "Regression and curve fitting (least squares, log-linear fits)", T,
 "Fitting a parametric function to observations by minimising squared error, including power laws fitted as lines in log-log space, and judging extrapolation.",
 "data.mixture-scaling-laws and data.data-constrained-scaling need it because both are fitted functional forms extrapolated beyond the data; ml.supervised-learning-generalisation uses it as the first example of fitting.",
 "stable-foundation",
 "Standard; the contested part is extrapolating fitted laws to larger scale (see data.mixture-scaling-laws and B5).",
 [w("L3", "Llama 3 predicts a large model's performance on each candidate mix from several small models using scaling-law fits."),
  w("FW", "FineWeb-Edu scores educational value with a linear regression on text embeddings, rounding to an integer score.")],
 "You can fit a power law to (tokens, loss) points by least squares in log space, report residuals, and show how the extrapolated value changes when you drop the smallest runs.",
 [R["islp"], R["cs336a3"]],
 [("math.stats.estimation-mle", "Least squares is maximum likelihood under Gaussian noise."),
  ("math.linalg.matrix-multiplication", "The normal equations and the design matrix are matrix products.")])

node("math.info.entropy-cross-entropy-kl", "Entropy, cross-entropy and KL divergence", T,
 "Measures of the information in a distribution, the cost of coding one distribution with another, and the excess of the latter over the former.",
 "data.quality-filtering needs it for divergence-based outlier filters; ml.softmax-classification and ml.autoregressive-language-modelling need it because their loss is cross-entropy.",
 "stable-foundation",
 "Shannon 1948; unchanged. Placed one step above the foundations because it requires probability distributions and expectation.",
 [w("L3", "Llama 3 filters documents with 'a token-distribution Kullback-Leibler divergence' against the training corpus distribution to remove those with excessive outlier tokens."),
  w("P4", "Phi-4 flags corrupted text and binary files as outliers using n-gram statistics and compression ratios.")],
 "You can compute entropy, cross-entropy and KL divergence for two token-frequency tables by hand, and use KL against a reference corpus to rank documents by how unusual their token distribution is.",
 [R["mackay"], R["slp7"]],
 [("math.prob.distributions", "All three quantities are functionals of probability distributions."),
  ("math.prob.random-variables-expectation", "Each is an expectation of a log-probability.")])

node("math.opt.gradient-descent-sgd", "Gradient descent and stochastic gradient descent", T,
 "Minimising a loss by repeatedly stepping against its gradient, estimated on random mini-batches, with a learning rate that is scheduled over training.",
 "data.mixtures-and-curricula needs it because the effect of data order and of final annealing comes from how SGD with a decaying learning rate weights batches; ml.neural-nets-backprop needs it to use the gradients it computes.",
 "stable-foundation",
 "Standard; modern optimisers (AdamW, Muon) are B3's subject.",
 [w("L3", "Llama 3 linearly anneals the learning rate to 0 over the final 40M tokens while upsampling high-quality sources, and tests new datasets by annealing a half-trained 8B model on 40B tokens."),
  w("Q3", "Qwen3's reasoning stage uses higher-quality data and accelerates the learning-rate decay.")],
 "You can implement mini-batch SGD with a linear-decay schedule and show, on a toy problem with two data sources, that the source seen last has more influence on the final parameters.",
 [R["d2l"], R["karpathy"]],
 [("math.calculus.multivariable-gradients", "The update direction is the gradient of the loss with respect to all parameters."),
  ("math.prob.random-variables-expectation", "A mini-batch gradient is an unbiased random estimate of the full gradient.")])

# ============ FOUNDATIONS ============
def fnd(id, name, definition, why, world, check, learn, note="Standard undergraduate material, unchanged for decades."):
    node(id, name, F, definition, why, "stable-foundation", note, world, check, learn)

fnd("math.linalg.vectors-dot-product", "Vectors and the dot product",
 "Vectors as lists of numbers, with addition, scaling, length, dot product and cosine of the angle between two vectors.",
 "nlp.text-embeddings-classifiers needs it: documents are compared by cosine similarity and classified by a dot product with a weight vector.",
 [w("L3", "Llama 3's semantic deduplication keeps an example only if its maximum cosine similarity to those already kept in its cluster is below a threshold."),
  w("NEMO", "NeMo Curator semantic dedup clusters embeddings and computes pairwise similarities with a similarity threshold parameter.")],
 "You can compute the cosine similarity of two vectors by hand and explain why it ignores document length.",
 [R["mit1806"], R["mml"]])

fnd("math.linalg.matrix-multiplication", "Matrices and matrix multiplication",
 "Matrices as linear maps; matrix-vector and matrix-matrix products, transpose, shapes.",
 "ml.neural-nets-backprop needs it because every layer is a matrix product; math.stats.regression needs it for the design matrix and normal equations.",
 [w("FW", "Scoring all 15T FineWeb tokens with an encoder plus linear head took 6,000 H100 GPU hours; that workload is batched matrix multiplication.")],
 "You can multiply matrices by hand, predict output shapes, and express a batch of linear classifier scores as one matrix product.",
 [R["mit1806"], R["mml"]])

fnd("math.calculus.derivatives", "Derivatives of single-variable functions",
 "Rates of change, differentiation rules, and finding minima by setting the derivative to zero.",
 "math.stats.estimation-mle needs it: maximum-likelihood estimates are found by differentiating the log-likelihood.",
 [w("SHUM", "The Gaussian analysis of model collapse rests on closed-form estimates of mean and variance, which are the zero-derivative points of the log-likelihood.", "fetched")],
 "You can differentiate log, exponential and polynomial expressions and find the maximiser of a one-parameter log-likelihood.",
 [R["mit1801"]])

fnd("math.calculus.chain-rule", "The chain rule",
 "The derivative of a composition is the product of the derivatives of its parts.",
 "ml.neural-nets-backprop needs it: backpropagation is the chain rule applied through the layers.",
 [w("L3", "The DistilRoBERTa and RoBERTa classifiers Llama 3 trains for quality and code detection are fitted by backpropagation.")],
 "You can differentiate a three-level nested function and write the same computation as a backward pass over a small graph.",
 [R["mit1801"], R["karpathy"]])

fnd("math.calculus.multivariable-gradients", "Partial derivatives and gradients",
 "Derivatives of a function of many variables, collected into a gradient vector that points in the direction of steepest increase.",
 "math.opt.gradient-descent-sgd and ml.softmax-classification need it: the parameter update is the gradient of the loss.",
 [w("FW", "FineWeb-Edu's regression head is trained by gradient updates at learning rate 3e-4 for 20 epochs.")],
 "You can compute the gradient of a quadratic and of a softmax cross-entropy loss with respect to a weight vector.",
 [R["mit1802"], R["mml"]])

fnd("math.prob.random-variables-expectation", "Random variables, expectation and variance",
 "Quantities whose value depends on chance, their averages and spread, and the behaviour of sample means.",
 "data.minhash-lsh needs it (the min-hash agreement rate is an unbiased estimate of Jaccard similarity); math.opt.gradient-descent-sgd, math.info.entropy-cross-entropy-kl, math.stats.hypothesis-testing-ci and ml.supervised-learning-generalisation all use expectations and sampling variance.",
 [w("FW", "FineWeb uses 112 hash functions per document: the number of hashes sets the variance of the similarity estimate around its 75% target."),
  w("L3", "Llama 3 reports benchmark scores with 95% confidence intervals derived from sampling variance.")],
 "You can compute the expectation and variance of a Bernoulli sample mean and say how many samples are needed to halve its standard error.",
 [R["stat110"]])

fnd("math.prob.conditional-bayes", "Conditional probability and Bayes' rule",
 "The probability of one event given another, the product (chain) rule for joint probabilities, and Bayes' rule.",
 "ml.autoregressive-language-modelling needs it: the probability of a text is the product of next-token conditional probabilities.",
 [w("MAI", "MAI's data decisions are driven by negative log-likelihood of held-out text, the sum of log conditional next-token probabilities.")],
 "You can factorise the probability of a four-token sequence with the chain rule and compute it from a table of conditionals.",
 [R["stat110"]])

fnd("math.prob.distributions", "Probability distributions (categorical, Gaussian, tails)",
 "Discrete and continuous distributions, their parameters, sampling from them, and what their tails are.",
 "data.mixtures-and-curricula needs it (a mixture is a categorical distribution over sources); data.model-collapse needs it (collapse is loss of tails and variance); llm.sampling-and-decoding, math.stats.estimation-mle and math.info.entropy-cross-entropy-kl are defined on distributions.",
 [w("MAI", "MAI's final mixture assigns each source family a sampling percentage (code 54.6%, STEM 15.8%, web text 14.9%, and so on), which with unique-token counts gives average epochs per family."),
  w("SHUM", "Early model collapse is defined as the model 'losing information about the tails of the distribution'.", "fetched")],
 "You can sample from a categorical distribution given weights, compute expected epochs per source for a token budget, and show what happens to a Gaussian's tails when you resample from a truncated fit.",
 [R["stat110"], R["mml"]])

fnd("cs.algorithms-complexity", "Algorithms and complexity (sorting, counting, asymptotic cost)",
 "Analysing the time and memory an algorithm needs as input grows; basic techniques such as sorting, priority queues and indexing.",
 "data.minhash-lsh needs it (LSH exists to avoid quadratic all-pairs comparison); nlp.tokenisation-bpe needs it (BPE training must avoid recounting all pairs after each merge).",
 [w("MAI", "MAI deduplicates 794 billion web documents; any method that compares all pairs is impossible at that count, which is why hashing and LSH are used."),
  w("CS336", "CS336 Spring 2026 Assignment 1 has students implement a tokenizer, Transformer components and an optimizer and train a minimal language model.")],
 "You can state the cost of all-pairs comparison for n documents, and reduce a naive BPE trainer's running time by maintaining pair counts incrementally.",
 [R["clrs"]])

fnd("cs.programming.python", "Programming in Python",
 "Writing, running and debugging programs with files, data structures, functions, libraries and the command line.",
 "nlp.tokenisation-bpe, data.acquisition-text-extraction and data.distributed-processing need it: tokenizers, extractors and pipeline frameworks are written and operated in Python.",
 [w("FW", "FineWeb's pipeline is published as the Python library datatrove, with trafilatura (Python) for HTML extraction."),
  w("CS336", "CS336 lists Python proficiency as its first prerequisite and expects an order of magnitude more code than other AI classes.")],
 "You can write a script that streams a compressed JSONL file, applies a filter function to each record, and writes the survivors with counts of what was dropped.",
 [R["cs50p"]],
 "Basic programming; the language of every open data pipeline cited here.")

fnd("cs.data-structures.hashing", "Hash functions and hash tables",
 "Mapping arbitrary data to fixed-size values so that equal inputs collide; hash tables, sets, fingerprints and collision probability.",
 "data.deduplication needs it for exact duplicates; data.minhash-lsh builds signatures and buckets from hashes; data.distributed-processing partitions records by key hash.",
 [w("MAI", "MAI removes exact duplicates with MD5 hashes of normalised text (794 billion to 423 billion documents) and SHA-256 hashes of questions in its reasoning data."),
  w("NEMO", "NeMo Curator's exact deduplication hashes each document's text with MD5 and groups identical hashes.")],
 "You can deduplicate a list of strings with a hash set, estimate the collision probability for a 64-bit fingerprint over a billion items, and explain why normalising text before hashing matters.",
 [R["clrs"], R["mmds3"]],
 "New ID (not in the shared list): no canonical ID covers hashing as a data-structure topic; cs.algorithms-complexity is the nearest and is kept separate because three nodes here depend on hashing specifically.")

fnd("cs.text.unicode-utf8", "Text encoding: Unicode and UTF-8",
 "Characters as code points, their encoding as byte sequences, normalisation forms, and what happens when bytes are decoded with the wrong encoding.",
 "nlp.tokenisation-bpe needs it (byte-level BPE operates on UTF-8 bytes); data.acquisition-text-extraction needs it (web documents arrive with missing or wrong encodings).",
 [w("MAI", "MAI: 'we infer document encodings rather than assuming UTF-8', for robustness on multilingual pages with legacy or incorrectly declared encodings."),
  w("Q3", "Qwen3 and DeepSeek-V3 both use byte-level BPE, which guarantees any Unicode string can be tokenised from its bytes.")],
 "You can convert a string to code points and UTF-8 bytes by hand, recognise mojibake from a wrong decode, and explain why a byte-level tokenizer never needs an unknown token.",
 [R["cs336a1"], lf("The Unicode Standard, ch. 2-3 (general structure, conformance, UTF-8)", 2025, "https://www.unicode.org/versions/latest/")],
 "New ID (not in the shared list): no canonical ID covers character encoding. Standard introductory computer-science material.")

fnd("cs.systems.networking", "Computer networking basics (HTTP, DNS, crawling etiquette)",
 "How clients fetch resources over HTTP: requests, responses, status codes, headers, DNS, rate limits, and the robots.txt convention.",
 "data.acquisition-text-extraction needs it: a crawl is billions of HTTP requests that must respect servers and consent signals.",
 [w("OP5", "Anthropic states ClaudeBot respects crawl-delay and disallow directives in robots.txt and anti-circumvention measures such as paywalls and CAPTCHAs."),
  w("MAI", "MAI's proprietary crawl fetched and parsed about 1.2 trillion pages.")],
 "You can fetch a page with a raw HTTP request, read its status and headers, parse a robots.txt file, and write a polite fetch loop with per-host rate limiting.",
 [R["kurose"]])

fnd("cs.systems.memory-hierarchy", "Memory hierarchy and storage I/O",
 "Caches, RAM, disk and network storage, their relative speeds and capacities, and why sequential access beats random access.",
 "data.distributed-processing needs it: corpus jobs are out-of-core, so block size, partition size and what fits in RAM or GPU memory decide throughput.",
 [w("NEMO", "NeMo Curator exposes an input block size (1 GiB in the example) and notes that GPU memory needs scale with dataset size, batch size and embedding dimension."),
  w("CS336", "CS336 lists basic memory-hierarchy concepts among its prerequisites.")],
 "You can estimate whether a dataset's signatures fit in RAM, and explain why sorting a 1 TB file needs an external merge rather than an in-memory sort.",
 [R["csapp"]])

fnd("cs.systems.parallel-computing", "Parallel and distributed computing basics",
 "Splitting work across cores and machines: data parallelism, map and shuffle, speed-up limits, and recovery from worker failure.",
 "data.distributed-processing needs it: every curation stage is a partitioned job across many workers.",
 [w("NEMO", "NeMo Curator recommends distributed GPU clusters with Ray for TB-scale deduplication."),
  w("FW", "FineWeb-Edu classification consumed 6,000 H100 GPU hours, run as a parallel job over the 15T-token corpus.")],
 "You can parallelise a per-document filter across processes, measure speed-up against core count, and explain which pipeline step cannot be done independently per shard.",
 [R["ddia"], lf("MIT 6.5840 Distributed Systems: MapReduce lecture and lab", 2025, "https://pdos.csail.mit.edu/6.824/")])

fnd("se.testing-and-debugging", "Software testing and debugging",
 "Writing unit tests, running code in isolation, reading failures, and using linters and static analysis.",
 "data.verifier-filtered-synthetic needs it: generated code is admitted to the training set only if it passes tests run in a sandbox.",
 [w("L3", "Llama 3 runs generated solutions through a parser and linter, then executes model-generated unit tests in a containerised environment to filter synthetic coding data."),
  w("P4", "Phi-4 validates synthetic code data 'through execution loops and tests'.")],
 "You can write unit tests for a function you did not write, run them in an isolated environment, and explain what a passing test suite does not prove.",
 [R["swegoogle"]])

fnd("logic.formal-proof-type-theory", "Formal proof and proof checking",
 "Stating mathematical claims in a formal language and having a small trusted kernel check every proof step (Lean and similar systems).",
 "data.verifier-filtered-synthetic needs it: in mathematics the verifier that makes generated data trustworthy is a proof checker.",
 [w("APROOF", "AlphaProof learns by reinforcement learning on millions of auto-formalised problems whose proofs are verified in Lean; it solved three of the five non-geometry IMO 2024 problems.")],
 "You can state and prove a simple theorem about natural numbers in Lean 4 and explain why a checked proof needs no human grading.",
 [R["tpil"]],
 "Boundary node: propositional and predicate logic are standard undergraduate material, dependent type theory is not. It is treated as a foundation here because this branch needs only the idea of a mechanical checker; the branch that owns formal mathematics should expand it.")

# ---- excluded ----
X = [
 {"name": "Post-training data (SFT sets, preference data, RL environments and rubrics)", "reason": "Belongs to B6 and B8. This branch stops at pre-training and mid-training corpora; verifier-filtered data is the hand-off point."},
 {"name": "Benchmark contamination as a measurement problem (validity, saturation)", "reason": "Belongs to B10. Only the training-side step (removing benchmark items from the corpus) is kept."},
 {"name": "Transformer architecture", "reason": "Belongs to B2. Every model used as a data tool here (annotator, rephraser, embedder) is treated as a black box that scores or samples text."},
 {"name": "Multimodal data (image-caption, audio, video corpora)", "reason": "Out of scope for a text-first branch and not researched; Anthropic's Opus 5 summary lists more than 1 billion images, so a later pass should add it."},
 {"name": "Influence functions, data attribution and data valuation", "reason": "Research tools with no disclosed use in a frontier data pipeline; closer to B9."},
 {"name": "Coreset selection, active learning, dataset distillation", "reason": "Not used at pre-training scale in any report read; selection is done by classifiers and mixture search instead."},
 {"name": "Example-level curriculum learning (easy-to-hard ordering)", "reason": "What labs call a curriculum is a few stages with re-weighted mixtures and a final anneal; example-level difficulty ordering is not reported."},
 {"name": "Classical text augmentation (synonym swap, back-translation, EDA)", "reason": "Replaced by LLM rephrasing; only historical."},
 {"name": "Stemming, lemmatisation, stop-word removal, TF-IDF and bag-of-words pipelines", "reason": "Pre-neural preprocessing; current pipelines keep raw text and tokenise with BPE."},
 {"name": "WordPiece and unigram SentencePiece tokenisers", "reason": "Legacy of BERT/T5-era models; every disclosed frontier tokenizer is byte-level BPE."},
 {"name": "N-gram language models with smoothing (Kneser-Ney, KenLM perplexity filters)", "reason": "Declining: only n-gram counting and overlap survive (dedup, decontamination, repetition filters), and those are covered without smoothing theory."},
 {"name": "Byte Latent Transformer and other tokenizer-free models", "reason": "A challenge to tokenisation owned by B2; no frontier adoption or independent replication found."},
 {"name": "Hadoop MapReduce as a specific system", "reason": "Declining as a tool; the map-and-shuffle idea is kept inside distributed processing (Spark, Ray, datatrove)."},
 {"name": "SQL and relational databases; web-scraping how-to", "reason": "Dropped in iteration 2 with the book; corpus pipelines use file shards and public crawls, and the needed crawling concepts sit in networking and acquisition."},
 {"name": "Differentially private training", "reason": "No disclosed use in frontier pre-training (from memory, not verified); privacy is handled by filtering and deduplication."},
 {"name": "Data poisoning and backdoored training data", "reason": "A security topic for B11; not researched here. Listed as a gap in the notes."},
 {"name": "Knowledge distillation from teacher logits", "reason": "A training-objective technique (Gemini Flash-size models) owned by B6; synthetic text from a stronger model is covered under generation."},
 {"name": "AI-generated-text detection as a separate node", "reason": "Used by MAI to drop AI-heavy domains, but disclosed only as a proprietary score; folded into quality filtering."},
 {"name": "Human crowdsourced annotation at scale", "reason": "For pre-training corpora it has been replaced by LLM annotation distilled into classifiers; human labelling survives as small validation samples and in post-training (B6)."},
]

# ---- validation ----
ids = [n["id"] for n in N]
assert len(ids) == len(set(ids)), "dup ids"
idset = set(ids)
for p, d, r in E:
    assert p in idset, p
    assert d in idset, d
pre = collections.defaultdict(list)
dep = collections.defaultdict(list)
for p, d, r in E:
    pre[d].append(p); dep[p].append(d)
kind = {n["id"]: n["kind"] for n in N}
for n in N:
    k = len(pre[n["id"]])
    if n["kind"] == F:
        assert k == 0, n["id"]
    else:
        assert 2 <= k <= 6, (n["id"], k)
    assert n["in_the_world"] and n["competence_check"].startswith("You can") and 1 <= len(n["learn_from"]) <= 2, n["id"]
    assert len(set(pre[n["id"]])) == k, n["id"]
    if n["id"] != "B4":
        assert dep[n["id"]], ("orphan", n["id"])
# depth by BFS from B4 along prerequisite edges
depth = {"B4": 1}
q = collections.deque(["B4"])
while q:
    x = q.popleft()
    for p in pre[x]:
        if p not in depth:
            depth[p] = depth[x] + 1; q.append(p)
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
for n in N: n["depth"] = depth[n["id"]]
N.sort(key=lambda n: (n["depth"], n["kind"] == F, n["id"]))
json.dump({"branch": "B4", "nodes": N, "edges": E, "excluded": X}, open(OUT, "w"), indent=1, ensure_ascii=False)

tags = collections.Counter(wd["tag"] for n in N for wd in n["in_the_world"])
print("nodes", len(N), "topics", sum(k == T for k in kind.values()), "foundations", sum(k == F for k in kind.values()), "edges", len(E))
print("depth histogram", sorted(collections.Counter(depth.values()).items()))
print("tags", dict(tags))
print("status", dict(collections.Counter(n["status"] for n in N)))
for d in sorted(set(depth.values())):
    print(d, [i for i in ids if depth[i] == d])
