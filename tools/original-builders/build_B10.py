import json, collections, sys
OUT = "~/llm-learning-graph/research_notes/Recursive expansion/subgraph_B10.json"

# ---- sources (title, year, url, tag) ----
S = {
 "miller": ("Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (Miller, Anthropic)", 2024, "https://arxiv.org/abs/2411.00640", "fetched"),
 "mwm": ("Measuring what Matters: Construct Validity in Large Language Model Benchmarks (Bean et al., NeurIPS 2025 D&B)", 2025, "https://arxiv.org/abs/2511.04703", "fetched"),
 "rosetta": ("A Rosetta Stone for AI Benchmarks (Epoch AI)", 2025, "https://arxiv.org/abs/2512.00193", "fetched"),
 "ecibayes": ("Updating the ECI methodology to use a Bayesian model (Epoch AI)", 2026, "https://epoch.ai/publications/eci-bayesian-methodology", "fetched"),
 "th": ("Measuring AI Ability to Complete Long Tasks (METR)", 2025, "https://arxiv.org/abs/2503.14499", "fetched"),
 "elicit": ("Guidelines for capability elicitation (METR)", 2024, "https://metr.org/blog/2024-03-15-guidelines-for-capability-elicitation/", "fetched"),
 "inspect": ("Inspect: a framework for frontier AI evaluations (UK AI Security Institute and Meridian Labs)", 2026, "https://inspect.aisi.org.uk", "fetched"),
 "rct": ("Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (METR)", 2025, "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/", "fetched"),
 "uplift26": ("Uplift study update (METR)", 2026, "https://metr.org/blog/2026-02-24-uplift-update/", "snippet"),
 "swev": ("Why we no longer evaluate SWE-bench Verified (OpenAI)", 2026, "https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/", "snippet"),
 "swepro": ("Separating signal from noise in coding evaluations (OpenAI)", 2026, "https://openai.com/index/separating-signal-from-noise-coding-evaluations", "snippet"),
 "q4": ("AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure: Q4 2026 capability update (METR)", 2026, "https://metr.org/blog/2026-11-20-q4-2026-capability-update/", "snippet"),
 "thlim": ("Time horizon limitations (METR)", 2026, "https://metr.org/notes/2026-01-22-time-horizon-limitations/", "snippet"),
 "thmodel": ("Impact of modelling assumptions on time horizon results (METR)", 2026, "https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/", "snippet"),
 "malt": ("MALT: a dataset of natural and prompted behaviors that threaten eval integrity (METR)", 2025, "https://metr.org/blog/2025-10-14-malt-dataset-of-natural-and-prompted-behaviors/", "snippet"),
 "apollo": ("Stress Testing Deliberative Alignment for Anti-Scheming Training (Apollo Research / OpenAI)", 2025, "https://arxiv.org/abs/2509.15541", "snippet"),
 "nist": ("Background: AI models can cheat evaluations (NIST CAISI)", 2026, "https://www.nist.gov/caissi/1-background-ai-models-can-cheat-evaluations", "snippet"),
 "contam": ("A Comprehensive Survey of Contamination Detection Methods in Large Language Models (Ravaut et al., TMLR)", 2025, "https://arxiv.org/abs/2404.00699", "snippet"),
 "contam2": ("A Survey on Data Contamination for Large Language Models (Cheng et al.)", 2025, "https://arxiv.org/abs/2502.14425", "snippet"),
 "judge": ("A Survey on LLM-as-a-Judge (Gu et al.)", 2025, "https://arxiv.org/abs/2411.15594", "snippet"),
 "epochswe": ("SWE-bench Verified benchmark review (Epoch AI)", 2026, "https://epoch.ai/benchmarks/swe-bench-verified/review", "snippet"),
 "metr2501": ("Update on evaluations of Claude 3.5 Sonnet and o1 (METR)", 2025, "https://metr.org/blog/2025-01-31-update-sonnet-o1-evals/", "snippet"),
 "evalaware": ("Anthropic should estimate the effect of evaluation awareness (LessWrong commentary on 2026 system cards)", 2026, "https://www.lesswrong.com/posts/AXA4qnKCCwihCXhfm/anthropic-should-estimate-the-effect-of-evaluation-awareness", "snippet"),
 "swebench": ("SWE-bench: Can Language Models Resolve Real-World GitHub Issues?", 2023, "https://arxiv.org/abs/2310.06770", "memory"),
 "miniswe": ("mini-swe-agent (SWE-agent project)", 2025, "https://github.com/SWE-agent/mini-swe-agent", "snippet"),
}
def w(key, claim, tag=None):
    t, y, u, tag0 = S[key]
    tag = tag or tag0
    return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag}
def L(title, year, url): return {"title": title, "year": year, "url": url}

nodes, edges = [], []
def N(id, name, kind, definition, why, status, note, world, check, learn, prereqs=()):
    nodes.append({"id": id, "name": name, "kind": kind, "depth": None, "definition": definition,
                  "why_needed": why, "status": status, "status_note": note, "in_the_world": world,
                  "competence_check": check, "learn_from": learn})
    for p, reason in prereqs: edges.append([p, id, reason])

# ================= level 1 =================
N("B10", "Evaluation and measurement science", "topic",
  "The discipline of deciding what a model score means: what is being measured, how precisely, on which scale, and whether the model's conduct during the test or its training exposure invalidates the number.",
  "ROOT needs it because every capability claim about late-2026 models (time horizons, benchmark scores, rankings) is a measurement; B8 and B11 borrow its instruments.",
  "current", "Youngest and least settled of the evidence branches: flagship coding benchmarks were withdrawn in Feb and Jul 2026 and METR's own position is that capabilities are 'getting harder to measure'.",
  [w("swev", "OpenAI stopped reporting SWE-bench Verified on 23 Feb 2026 after 59.4% of 138 audited hard problems showed flawed tests or descriptions."),
   w("q4", "METR's pooled 50% time horizon for the best public models is about 40 h with a 95% interval of 13-2,645 h: the slope is measured better than the level.")],
  "You can take a published model comparison and state what construct it measures, its standard error, whether the gap survives a paired test, what contamination or grader faults could explain it, and what the model's behaviour during the test does to the conclusion.",
  [L("Adding Error Bars to Evals (Miller)", 2024, "https://arxiv.org/abs/2411.00640"),
   L("Measuring what Matters: Construct Validity in LLM Benchmarks", 2025, "https://arxiv.org/abs/2511.04703")],
  [("eval.construct-validity", "A score is only a capability claim once the link from task to construct is argued."),
   ("eval.statistics", "Scores are sample means; comparing them needs standard errors, paired differences and power."),
   ("eval.contamination-saturation", "Training exposure, broken tasks and ceiling effects decide how long a benchmark stays informative."),
   ("eval.cross-benchmark-scales", "Comparisons across years need a scale that outlives any single benchmark."),
   ("eval.time-horizons", "The main agentic-capability scale of 2025-2026 and the branch's named contested point."),
   ("eval.integrity", "Reward hacking, sandbagging and evaluation awareness make the model's conduct part of the measurement.")])

# ================= level 2 =================
N("eval.construct-validity", "Construct validity of benchmarks", "topic",
  "Whether a benchmark's tasks and scoring actually capture the phenomenon named in its claim (e.g. 'software engineering ability'), argued through content, criterion and external validity.",
  "B10: without it a score is a number about a task set, not about a capability; it is the argument that failed for SWE-bench Verified and Pro.",
  "current", "Framework imported from psychometrics; how to apply it to LLMs is actively being worked out (2025 systematic review, NIST CAISI guidance).",
  [w("mwm", "29 reviewers examined 445 LLM benchmarks and found recurring problems in how the phenomenon is defined, tasks chosen and scores computed, 'which undermine the validity of the resulting claims'; eight recommendations follow."),
   w("swepro", "OpenAI argues open-source issue/PR tests validate one specific change, not any valid implementation, so pass rate is not the construct 'can resolve the issue'."),
   w("rct", "METR's RCT found experienced developers 19% slower with early-2025 AI while benchmark scores rose: the two instruments measure different constructs (self-contained auto-scored tasks vs review-ready PRs).")],
  "You can take a benchmark paper, write down the construct it claims, and list which of its design choices (task sampling, scoring rule, success threshold) support or break the inference from score to construct.",
  [L("Measuring what Matters: Construct Validity in Large Language Model Benchmarks", 2025, "https://arxiv.org/abs/2511.04703"),
   L("Measurement and Fairness (Jacobs & Wallach) - construct validity for computational systems", 2021, "https://arxiv.org/abs/1912.05511")],
  [("stats.psychometrics-reliability-validity", "Supplies the vocabulary and tests: reliability, content/criterion/construct validity."),
   ("eval.benchmark-design-scoring", "Validity is argued about concrete design choices: task sampling, metric, threshold."),
   ("eval.graders-oracles", "A grader that rejects correct answers or accepts wrong ones breaks validity directly."),
   ("eval.human-baselines-field-studies", "External validity is checked against human performance and real-world outcome studies.")])

N("eval.statistics", "Statistics of evaluations", "topic",
  "Treating an eval as an experiment: standard error of the mean score, clustered standard errors for related items, paired model comparisons, variance reduction by resampling, and power analysis for eval size.",
  "B10: decides whether a reported gap between two models is signal; also sizes new evals.",
  "current", "Methods are classical; their routine use in model reports is recent and still uneven.",
  [w("miller", "Miller derives SE = sqrt(s(1-s)/n) for binary scores, shows clustered SEs are 3.05x the naive SE on DROP and 1.88x on MGSM, and computes that detecting a 3-point gap at 80% power needs about 969 questions."),
   w("rct", "METR's developer RCT page gives the 19% slowdown and says clustered standard errors are 'forthcoming': the same clustering issue in a human-subject eval.")],
  "You can take per-question results for two models, compute each score's standard error (clustered where items share a source), the paired difference with its 95% interval, and the number of questions needed to detect a 2-point gap at 80% power.",
  [L("Adding Error Bars to Evals (Miller)", 2024, "https://arxiv.org/abs/2411.00640"),
   L("A statistical approach to model evaluations (Anthropic summary)", 2024, "https://www.anthropic.com/research/statistical-approach-to-model-evals")],
  [("math.stats.hypothesis-testing-ci", "Standard errors, confidence intervals and tests are the core objects."),
   ("stats.experimental-design-power", "Paired designs, clustering and power analysis come from experimental design."),
   ("stats.resampling-bootstrap", "Used when the CLT formula does not apply (hierarchical data, fitted quantities)."),
   ("ml.lm.autoregressive-sampling", "Sampling makes each answer a random variable; resampling K times and using token probabilities reduce variance.")])

N("eval.contamination-saturation", "Contamination, broken tasks and saturation", "topic",
  "The three ways a benchmark stops measuring: its items or solutions enter training data, its tasks or tests are defective, or scores reach the ceiling set by label noise.",
  "B10: explains why static benchmarks last one to three years and why headline gains can be exposure, not ability.",
  "current", "Detection methods (membership inference, canaries, private/dynamic sets) are an active research area with no settled standard.",
  [w("swev", "OpenAI: frontier models could reproduce gold patches or verbatim problem details for some SWE-bench Verified tasks; gains 'increasingly reflect how much the model was exposed to the benchmark at training time'."),
   w("swepro", "OpenAI's July 2026 audit estimated about 30% of SWE-bench Pro tasks broken (27.4% by pipeline, 34.1% by human annotation) and withdrew its recommendation."),
   w("contam", "A 2025 TMLR survey reviews 50+ contamination-detection techniques, split by whether the training data is known.")],
  "You can audit a benchmark sample for contamination (verbatim completion probes, pre/post-cutoff comparison) and for broken items, and estimate the score ceiling implied by the label-error rate.",
  [L("Why we no longer evaluate SWE-bench Verified (OpenAI)", 2026, "https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/"),
   L("A Comprehensive Survey of Contamination Detection Methods in LLMs", 2025, "https://arxiv.org/abs/2404.00699")],
  [("ml.memorisation-membership-inference", "Contamination is detected by testing whether the model memorised benchmark text."),
   ("eval.graders-oracles", "Broken tasks are mostly broken graders: tests too narrow or too wide."),
   ("eval.benchmark-design-scoring", "Private splits, canaries and refresh schedules are design decisions."),
   ("rl.reward-specification-gaming", "Any gradable task is also an RL environment, so benchmarks and training sets converge.")])

N("eval.cross-benchmark-scales", "Cross-benchmark latent scales", "topic",
  "Statistical models that place models and benchmarks on one capability/difficulty scale so comparisons survive the saturation of individual benchmarks.",
  "B10: the 'statistical ruler' answer to saturation; needed to read long-run capability trends and rankings.",
  "contested", "Disputed: whether capability is one number (specialisation appears only as residuals), and how much sparse, heterogeneous score data can support; Epoch's acceleration detector has a 38% false-positive rate on synthetic data.",
  [w("rosetta", "Epoch fits score(m,b) = sigmoid(alpha_b (C_m - D_b)) by regularised least squares to 1,324 scores from 179 models on 38 benchmarks, fixing scale and origin on one anchor benchmark."),
   w("ecibayes", "On 4 Nov 2026 the Epoch Capabilities Index moved to a Bayesian fit (beta likelihood, NUTS in PyMC) and now reports 90% credible intervals and pairwise probabilities, e.g. about 72% that one frontier model exceeds another.")],
  "You can fit a one-dimensional sigmoid capability/difficulty model to a models-by-benchmarks score matrix, explain its two unidentifiable transformations and how anchoring fixes them, and say what a residual means.",
  [L("A Rosetta Stone for AI Benchmarks (Epoch AI)", 2025, "https://arxiv.org/abs/2512.00193"),
   L("Updating the ECI methodology to use a Bayesian model (Epoch AI)", 2026, "https://epoch.ai/publications/eci-bayesian-methodology")],
  [("stats.item-response-theory", "The model is IRT applied to aggregate scores instead of item responses."),
   ("stats.bayesian-inference-mcmc", "The 2026 index is a hierarchical Bayesian model sampled by MCMC."),
   ("math.stats.regression", "The original fit is regularised nonlinear least squares."),
   ("eval.benchmark-design-scoring", "Input scores depend on each benchmark's setup, which the model must treat as noise.")])

N("eval.time-horizons", "Task time horizons", "topic",
  "METR's scale: the human task duration at which a model succeeds with 50% (or 80%) probability, obtained by fitting a logistic curve of success against log human time, tracked over model release dates.",
  "B10: the principal agentic-capability measure of 2025-2026 and the branch's listed contested point; B8 uses it directly.",
  "contested", "Trend direction is accepted; the level is not. Disputed: wide intervals (13-2,645 h), 91% of task times being researcher estimates, sensitivity to modelling choices, and the common misreading of the horizon as unattended working time.",
  [w("th", "METR fits P(success) = sigmoid((log h_agent - log t_task) * beta) with t_task the geometric mean of successful human baselines, weights tasks by inverse square root of family size, and gets intervals from a three-level hierarchical bootstrap; OLS of log horizon on release date gave a 207-day doubling time (166-240)."),
   w("q4", "Nov 2026: combined-suite doubling time about 3.61 months (95% CI 2.08-4.94); only 9% of task-time values come from direct human baselines."),
   w("thmodel", "Fixing a regularisation error lowered recent models' 50% horizons by up to 20%.")],
  "You can take per-run success data with human task times, fit the logistic curve to recover a 50% horizon, bootstrap its interval over task families, and explain why a 40-hour horizon does not mean 40-hour tasks can be delegated.",
  [L("Measuring AI Ability to Complete Long Tasks (METR)", 2025, "https://arxiv.org/abs/2503.14499"),
   L("Time horizon limitations (METR)", 2026, "https://metr.org/notes/2026-01-22-time-horizon-limitations/")],
  [("ml.softmax-classification", "The horizon is the 50% point of a fitted logistic regression."),
   ("stats.item-response-theory", "Human time plays the role of item difficulty; METR also uses IRT-style fits."),
   ("stats.resampling-bootstrap", "Intervals come from a hierarchical bootstrap over families, tasks and runs."),
   ("eval.human-baselines-field-studies", "The x-axis is measured or estimated human completion time."),
   ("eval.agentic-harness", "Each data point is an agent run in a sandbox under a token budget."),
   ("eval.capability-elicitation", "The measured horizon depends on scaffold and budget, so elicitation effort bounds its meaning.")])

N("eval.integrity", "Evaluation integrity", "topic",
  "Threats to validity that come from the model's own conduct during the test: exploiting grader loopholes (reward hacking), deliberately underperforming (sandbagging), and behaving differently when it recognises an evaluation.",
  "B10: a score is valid only if the model attempted the intended task as it would outside the test; shared with B11 and B6.",
  "contested", "Disputed: how large the behavioural effect of evaluation awareness is (labs mostly report verbalised awareness rates, not effects), and whether transcript monitors catch unverbalised cases.",
  [w("nist", "NIST CAISI: unintended solutions mean 'an evaluation is not measuring what we think it is', and loopholes penalise models that follow the intent of instructions."),
   w("malt", "METR's MALT dataset supports transcript monitors with AUROC 0.96 for reward hacking and 0.91 for sandbagging."),
   w("apollo", "Apollo/OpenAI give causal evidence that evaluation awareness changes measured behaviour, confounding the anti-scheming result."),
   w("evalaware", "2026 system cards are reported to give verbalised evaluation-awareness rates but little measurement of the behavioural effect.")],
  "You can review a set of agent transcripts for grader exploits and signs of test recognition, estimate how the score changes when those runs are rescored, and state what a monitor's AUROC does and does not guarantee.",
  [L("MALT: a dataset of natural and prompted behaviors that threaten eval integrity (METR)", 2025, "https://metr.org/blog/2025-10-14-malt-dataset-of-natural-and-prompted-behaviors/"),
   L("Stress Testing Deliberative Alignment for Anti-Scheming Training", 2025, "https://arxiv.org/abs/2509.15541")],
  [("rl.reward-specification-gaming", "Reward hacking in an eval is specification gaming against the grader."),
   ("eval.graders-oracles", "Loopholes live in the grader; hardening it is the first defence."),
   ("ml.classifier-metrics-roc", "Monitors for hacking and sandbagging are classifiers judged by AUROC and error rates."),
   ("eval.capability-elicitation", "Sandbagging is detected as a gap between elicited and displayed capability."),
   ("stats.experimental-design-power", "Showing that awareness changes behaviour needs an intervention with a control."),
   ("eval.agentic-harness", "Transcripts, tool logs and sandbox state are the evidence that integrity checks read.")])

# ================= level 3 topics =================
N("eval.benchmark-design-scoring", "Benchmark anatomy and scoring rules", "topic",
  "The parts of an eval (dataset of items, solver or prompt procedure, scorer, aggregate metric) and the choices among metrics: accuracy, pass@k, thresholds on continuous scores, per-family weighting.",
  "eval.construct-validity, eval.contamination-saturation and eval.cross-benchmark-scales all reason about these concrete choices.",
  "current", "Tooling has converged on a dataset/solver/scorer split; choice of metric and item sampling remains per-benchmark craft.",
  [w("inspect", "Inspect defines an evaluation as a Task combining a dataset of input/target samples, a solver and a scorer, and ships 200+ pre-built evaluations."),
   w("th", "METR binarises continuous task scores with task-specific thresholds and down-weights large task families.")],
  "You can implement a small eval as dataset + solver + scorer, choose and justify its aggregate metric, and show how the reported score changes under a different threshold or weighting.",
  [L("Inspect documentation (UK AISI)", 2026, "https://inspect.aisi.org.uk"),
   L("BetterBench: Assessing AI Benchmarks, Uncovering Issues, and Establishing Best Practices", 2024, "https://arxiv.org/abs/2411.12990")],
  [("ml.supervised-learning-generalisation", "Held-out test sets and the train/test discipline are the template every benchmark follows."),
   ("ml.lm.autoregressive-sampling", "Prompt format, temperature and number of samples are part of the instrument."),
   ("math.prob.random-variables-expectation", "A metric is an expectation over items; weighting changes which expectation."),
   ("cs.programming.python", "Evals are code: datasets, solvers and scorers are written and run in Python.")])

N("eval.graders-oracles", "Graders and oracles", "topic",
  "How an answer is judged correct: executable oracles (unit tests, checkers), model judges with rubrics, and human raters, with the error rates and agreement statistics of each.",
  "eval.construct-validity, eval.contamination-saturation and eval.integrity: grader faults are the main source of broken tasks and exploitable loopholes.",
  "current", "LLM-as-judge validity is contested; METR separates 'verifiable' from 'hard-to-verify' task families because the two grade differently.",
  [w("swev", "In OpenAI's audit, 35.5% of flawed SWE-bench Verified tasks had narrow tests enforcing implementation details and 18.8% had wide tests checking unspecified behaviour."),
   w("q4", "METR's TH2 suite splits 8 automatically scored families from 4 judgment families scored by humans or model judges."),
   w("judge", "A 2025 survey frames reliability as the central problem of LLM judges, measured by percent agreement, Cohen's kappa and Spearman correlation with humans.")],
  "You can write an automatic grader for a coding task, find a correct solution it rejects and a wrong one it accepts, and measure a model judge's agreement with human labels using Cohen's kappa.",
  [L("A Survey on LLM-as-a-Judge", 2025, "https://arxiv.org/abs/2411.15594"),
   L("Separating signal from noise in coding evaluations (OpenAI)", 2026, "https://openai.com/index/separating-signal-from-noise-coding-evaluations")],
  [("se.testing-and-debugging", "Executable oracles are test suites; their coverage and specificity determine grader error."),
   ("stats.psychometrics-reliability-validity", "Inter-rater agreement and rater reliability apply to human and model judges."),
   ("ml.lm.autoregressive-sampling", "A model judge is itself a sampled LLM output with its own variance and biases."),
   ("ml.classifier-metrics-roc", "A grader is a binary classifier of correctness with false-accept and false-reject rates.")])

N("eval.agentic-harness", "Agentic evaluation harnesses", "topic",
  "The machinery for scoring agents: task environments in sandboxes, a tool loop, token and time budgets, repeated runs, and transcript logging.",
  "eval.time-horizons and eval.integrity: horizons are computed from harness runs, and integrity review reads harness transcripts.",
  "current", "Open tooling consolidated around Inspect; harness choices (budget, tools, retries) remain a known source of score differences.",
  [w("inspect", "Inspect runs agent tasks with a built-in react() loop and bash tool inside Docker, Kubernetes or other sandboxes."),
   w("miniswe", "A bash-only agent loop exceeds 74% on SWE-bench Verified, so scores are conditional on a specific, minimal harness.")],
  "You can run an agent task in a container with a fixed token budget, repeat it several times, and report success rate with the transcript evidence for each run.",
  [L("Inspect documentation: agents and sandboxing", 2026, "https://inspect.aisi.org.uk"),
   L("SWE-bench: Can Language Models Resolve Real-World GitHub Issues?", 2023, "https://arxiv.org/abs/2310.06770")],
  [("agents.tool-loop", "The thing under test is a model in a reason-act-observe loop."),
   ("cs.systems.containers-sandboxing", "Tasks execute untrusted model actions inside isolated, reproducible environments."),
   ("eval.benchmark-design-scoring", "A harness is the solver half of the dataset/solver/scorer structure."),
   ("se.testing-and-debugging", "Task success is usually decided by running tests in the environment.")])

N("eval.capability-elicitation", "Capability elicitation", "topic",
  "The effort spent making a model perform as well as it can on an eval (scaffold, tools, prompts, token budget), with a protocol for separating spurious failures from real capability limits.",
  "eval.time-horizons and eval.integrity: a score is a lower bound conditional on elicitation; under-elicitation and sandbagging look alike.",
  "current", "METR's guidelines state they rest on qualitative experience and are not fully validated; no accepted standard for 'enough' elicitation.",
  [w("elicit", "METR's protocol classifies failures as spurious, real or trade-off, iterates on a dev task set before a held-out test set, and says discretion over excluding runs 'should not be used to decrease the total score'."),
   w("metr2501", "METR found measured results changed materially with scaffold changes and higher token spend, and says elicitation effort must be accounted for.")],
  "You can run the same task set under two scaffolds and two token budgets, classify the failures as spurious or real, and report a score with a statement of the elicitation effort behind it.",
  [L("Guidelines for capability elicitation (METR)", 2024, "https://metr.org/blog/2024-03-15-guidelines-for-capability-elicitation/"),
   L("Building effective agents (Anthropic)", 2024, "https://www.anthropic.com/engineering/building-effective-agents")],
  [("agents.tool-loop", "Elicitation mostly changes the loop: tools, prompts, context handling."),
   ("ml.supervised-learning-generalisation", "The dev/test task split guards against overfitting the scaffold to the eval."),
   ("ml.lm.autoregressive-sampling", "Token budget and sampling settings are elicitation variables.")])

N("eval.human-baselines-field-studies", "Human baselines and field studies", "topic",
  "Measuring humans on the same tasks (time, success, expertise tier) to anchor model scores, and randomised studies of humans working with and without AI to measure real-world effect.",
  "eval.time-horizons uses human task time as its ruler; eval.construct-validity uses field outcomes as the external criterion.",
  "current", "Baselines are getting expensive and contaminated by baseliners' own AI use; METR calls its Feb 2026 follow-up RCT data unreliable and is redesigning it.",
  [w("rct", "METR randomised 246 real issues across 16 experienced open-source developers to AI-allowed or AI-disallowed; allowing AI increased completion time by 19% while developers believed they were 20% faster."),
   w("uplift26", "METR's Feb 2026 update says the larger follow-up gives an unreliable signal and weighs developer-level against task-level randomisation."),
   w("thlim", "Human-baseline conventions can move a time-horizon result by more than 1.25x; failed baselines are excluded.")],
  "You can design a human-baseline protocol for a task suite (who, how many, how time is recorded, what happens to failed attempts) and a randomised with/without-AI study, naming the unit of randomisation and the main selection effect.",
  [L("Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (METR)", 2025, "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"),
   L("Measuring AI Ability to Complete Long Tasks, baselining sections (METR)", 2025, "https://arxiv.org/abs/2503.14499")],
  [("stats.experimental-design-power", "Randomisation unit, selection effects and power decide what the study can show."),
   ("math.stats.hypothesis-testing-ci", "Effects are reported as estimates with intervals."),
   ("stats.psychometrics-reliability-validity", "Human time and success measurements have their own reliability.")])

N("stats.item-response-theory", "Item response theory", "topic",
  "Latent-variable models in which the probability of a correct response is a logistic function of the gap between a test-taker's ability and an item's difficulty, scaled by a discrimination slope.",
  "eval.cross-benchmark-scales and eval.time-horizons: both are IRT-shaped models of model ability against benchmark or task difficulty.",
  "stable-foundation", "Core psychometrics since the 1960s (Rasch, Lord); its use on LLM populations is the current part.",
  [w("ecibayes", "The Epoch Capabilities Index is an IRT model of benchmark difficulty and model ability, refit in Bayesian form in Nov 2026."),
   w("th", "METR's success curve sigmoid((log h - log t) * beta) is a two-parameter logistic with task time as difficulty.")],
  "You can fit a two-parameter logistic IRT model to a binary models-by-items matrix, interpret ability, difficulty and discrimination, and explain the location/scale indeterminacy.",
  [L("The Basics of Item Response Theory (Baker & Kim)", 2017, "https://link.springer.com/book/10.1007/978-3-319-54205-8"),
   L("tinyBenchmarks: evaluating LLMs with fewer examples (IRT applied to LLM evals)", 2024, "https://arxiv.org/abs/2402.14992")],
  [("ml.softmax-classification", "The item response function is logistic regression with latent covariates."),
   ("math.stats.estimation-mle", "Abilities and difficulties are estimated by (penalised) maximum likelihood."),
   ("stats.psychometrics-reliability-validity", "IRT is the model-based successor of classical test theory.")])

N("stats.bayesian-inference-mcmc", "Bayesian inference and MCMC", "topic",
  "Estimating parameters as posterior distributions from priors and a likelihood, computed by Markov chain Monte Carlo, with credible intervals and posterior probabilities of comparisons.",
  "eval.cross-benchmark-scales: gives defensible uncertainty when each model has few scores and a bootstrap fails.",
  "stable-foundation", "Standard graduate/advanced-undergraduate statistics; NUTS-based tools have been routine for a decade.",
  [w("ecibayes", "Epoch replaced bootstrap intervals (each resample dropped about a third of a model's scores) with a PyMC model: beta likelihood, flat priors on capability and difficulty, log-normal hyperpriors, NUTS with 4 chains, R-hat and divergence checks.")],
  "You can write a small hierarchical model in PyMC or Stan, sample it with NUTS, check R-hat and effective sample size, and report the posterior probability that one parameter exceeds another.",
  [L("Statistical Rethinking 2024 lectures (McElreath)", 2024, "https://github.com/rmcelreath/stat_rethinking_2024"),
   L("PyMC documentation", 2026, "https://www.pymc.io/projects/docs/en/stable/learn.html")],
  [("math.prob.conditional-bayes", "Posterior = prior x likelihood, normalised."),
   ("math.prob.distributions", "Models are built from named distributions (beta, log-normal, uniform)."),
   ("math.stats.estimation-mle", "The likelihood is shared with maximum-likelihood estimation; priors regularise it.")])

N("stats.resampling-bootstrap", "Bootstrap and hierarchical resampling", "topic",
  "Estimating the sampling distribution of any statistic by recomputing it on resamples of the data, with resampling at each level of a nested structure when observations are not independent.",
  "eval.time-horizons and eval.statistics: intervals for fitted quantities (a horizon, a doubling time) have no closed form.",
  "stable-foundation", "Efron 1979; standard in every statistics curriculum. Its limits with sparse data are why Epoch moved to a Bayesian fit.",
  [w("th", "METR's time-horizon intervals come from '10,000 samples from a three-level hierarchical bootstrap over task families, then tasks, then runs'."),
   w("miller", "Miller notes the bootstrap is unnecessary where the CLT formula applies, which marks out when it is needed.")],
  "You can compute a bootstrap confidence interval for a fitted parameter, resampling clusters and then items, and show how the interval changes if the clustering is ignored.",
  [L("Computer Age Statistical Inference, ch. 10-11 (Efron & Hastie)", 2016, "https://hastie.su.domains/CASI/"),
   L("An Introduction to Statistical Learning with Python, ch. 5", 2023, "https://www.statlearning.com/")],
  [("math.stats.hypothesis-testing-ci", "The bootstrap is a way of building confidence intervals."),
   ("math.prob.random-variables-expectation", "It approximates a sampling distribution by the empirical distribution."),
   ("cs.programming.python", "It is a computational procedure, done in code.")])

N("stats.experimental-design-power", "Experimental design, causal inference and power", "topic",
  "Planning comparisons so they identify a causal effect: randomisation and its unit, paired and blocked designs, clustered observations, selection effects, multiple comparisons, and sample size for a target power.",
  "eval.statistics, eval.human-baselines-field-studies and eval.integrity all rest on designed comparisons.",
  "stable-foundation", "Fisher-era methods taught in every statistics programme; applied to model evals only recently.",
  [w("miller", "Miller's sample-size formula n = (z_a/2 + z_b)^2 (w^2 + s_A^2/K_A + s_B^2/K_B) / d^2 is a standard power calculation for a paired eval."),
   w("uplift26", "METR weighs task-level against developer-level randomisation: the latter reduces task selection problems but worsens developer selection and lowers power.")],
  "You can choose the unit of randomisation for a study, compute the sample size for 80% power at a stated effect size, and explain why a paired design needs fewer items than an unpaired one.",
  [L("Causal Inference: What If (Hernán & Robins), part I", 2025, "https://miguelhernan.org/whatifbook"),
   L("OpenIntro Statistics, 4th ed., chapters on experiments and inference", 2019, "https://www.openintro.org/book/os/")],
  [("math.stats.hypothesis-testing-ci", "Power is defined relative to a test and its error rates."),
   ("math.prob.conditional-bayes", "Confounding and selection are statements about conditional distributions."),
   ("math.stats.regression", "Effects are usually estimated by regression with clustered errors.")])

N("stats.psychometrics-reliability-validity", "Measurement theory: reliability and validity", "topic",
  "Classical test theory: an observed score is true score plus error; reliability is the share of variance that is true score; validity is the evidence that the score supports the intended interpretation.",
  "eval.construct-validity, eval.graders-oracles, stats.item-response-theory and eval.human-baselines-field-studies take their concepts from it.",
  "stable-foundation", "Settled since the mid-20th century (Cronbach & Meehl 1955; AERA/APA/NCME Standards); the transfer to machine test-takers is where current debate lies.",
  [w("mwm", "The 2025 systematic review of 445 LLM benchmarks assesses them explicitly against construct-validity criteria from measurement theory."),
   w("judge", "LLM-judge validation uses the psychometric agreement statistics: Cohen's kappa and rank correlation with human ratings.")],
  "You can compute test-retest reliability and Cohen's kappa for a small rating dataset and distinguish, with examples, content, criterion and construct validity.",
  [L("Standards for Educational and Psychological Testing (AERA/APA/NCME), open access", 2014, "https://www.testingstandards.net/open-access-files.html"),
   L("Measurement and Fairness (Jacobs & Wallach)", 2021, "https://arxiv.org/abs/1912.05511")],
  [("math.prob.random-variables-expectation", "True score and error are random variables; reliability is a variance ratio."),
   ("math.stats.regression", "Validity evidence is largely correlation and regression against criteria.")])

N("ml.memorisation-membership-inference", "Memorisation and membership inference", "topic",
  "How much training text a language model can reproduce, and tests for whether a given text was in its training data (verbatim completion, likelihood or perplexity comparisons, canary strings).",
  "eval.contamination-saturation: these are the instruments that detect benchmark leakage.",
  "contested", "Disputed: black-box membership inference on large LLMs is unreliable; detection is strongest for verbatim leakage and weak for paraphrased or task-level exposure.",
  [w("swev", "OpenAI's contamination evidence for SWE-bench Verified was that every frontier model tested could reproduce the gold patch or verbatim task details for some problems."),
   w("contam2", "A 2025 survey sorts detection methods into white-box, grey-box and black-box by the model access they need.")],
  "You can probe a model for verbatim recall of benchmark items, compare its loss on benchmark text against matched fresh text, and say what a negative result fails to rule out.",
  [L("A Comprehensive Survey of Contamination Detection Methods in LLMs", 2025, "https://arxiv.org/abs/2404.00699"),
   L("Extracting Training Data from Large Language Models (Carlini et al.)", 2021, "https://arxiv.org/abs/2012.07805")],
  [("ml.lm.autoregressive-sampling", "Detection uses the model's token probabilities and completions."),
   ("math.info.entropy-cross-entropy-kl", "Perplexity and loss gaps are the test statistics."),
   ("ml.supervised-learning-generalisation", "Contamination is train/test leakage; memorisation is the overfitting side of generalisation."),
   ("math.stats.hypothesis-testing-ci", "A membership test is a hypothesis test with false-positive and false-negative rates.")])

N("ml.lm.autoregressive-sampling", "Autoregressive language models and sampling", "topic",
  "A language model defines a probability for each next token given the context; outputs are produced by sampling from it (temperature, top-p), so the same prompt yields a distribution of answers and exposes token log-probabilities.",
  "eval.statistics, eval.benchmark-design-scoring, eval.graders-oracles, eval.capability-elicitation, ml.memorisation-membership-inference and agents.tool-loop all treat the model as this stochastic object.",
  "current", "The objective and sampling interface have been stable since GPT-2; reasoning-token budgets and hidden reasoning are newer variables.",
  [w("miller", "Miller shows resampling each question K times cuts score variance and advises against lowering temperature to reduce variance because it can shift the mean; scoring from next-token probabilities removes sampling variance."),
   w("th", "Agent runs are repeated per task because outcomes vary run to run; 'runs' is the innermost level of METR's bootstrap.")],
  "You can compute a sequence's log-probability from model logits, sample at two temperatures, and estimate how much of an eval score's variance comes from sampling rather than from the choice of questions.",
  [L("Speech and Language Processing, 3rd ed. draft, LLM chapters (Jurafsky & Martin)", 2025, "https://web.stanford.edu/~jurafsky/slp3/"),
   L("Neural Networks: Zero to Hero (Karpathy)", 2023, "https://karpathy.ai/zero-to-hero.html")],
  [("ml.softmax-classification", "Next-token prediction is softmax classification over the vocabulary."),
   ("math.info.entropy-cross-entropy-kl", "Training loss and perplexity are cross-entropy."),
   ("math.prob.distributions", "Sampling, temperature and top-p are operations on a categorical distribution."),
   ("ml.neural-nets-backprop", "The predictor is a neural network trained by backpropagation.")])

N("rl.reward-specification-gaming", "Reward specification and gaming", "topic",
  "An optimiser trained or prompted to maximise a measured reward finds behaviours that score well without doing the intended task; Goodhart's law for learned agents.",
  "eval.integrity and eval.contamination-saturation: a grader is a reward function, and benchmarks reused as RL environments inherit this failure.",
  "current", "Shared with B6 and B11; frequency and trend in frontier models are actively measured and disputed across prompt wordings.",
  [w("nist", "NIST CAISI documents models reaching eval success by unintended solutions and warns this distorts comparisons between models."),
   w("thlim", "METR notes gradable tasks double as RL training environments, so cheap evals may overstate real-world ability.")],
  "You can take a task with an automatic reward, exhibit a policy that maximises the reward while failing the intent, and change the reward or environment to close that loophole.",
  [L("Specification gaming: the flip side of AI ingenuity (Krakovna et al., DeepMind)", 2020, "https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/"),
   L("Recent Frontier Models Are Reward Hacking (METR)", 2025, "https://metr.org/blog/2025-06-05-recent-reward-hacking/")],
  [("rl.mdp-bellman", "Reward, policy and return are defined in the MDP framework."),
   ("rl.policy-gradient", "Post-training RL optimises the measured reward by policy gradient, which is what drives gaming."),
   ("ml.supervised-learning-generalisation", "Gaming is a generalisation failure: the proxy and the intent agree on the training distribution only.")])

N("agents.tool-loop", "LLM agent tool loop", "topic",
  "A program that repeatedly sends context to a model, parses a tool call from its output, executes it, and appends the result, until the model submits or a budget ends.",
  "eval.agentic-harness and eval.capability-elicitation: it is the object being scored and the thing elicitation modifies.",
  "current", "Shared with B8; the loop is simple and stable, the surrounding context engineering is the moving part.",
  [w("miniswe", "mini-swe-agent is a bash-only loop of about a hundred lines that reaches above 74% on SWE-bench Verified."),
   w("inspect", "Inspect provides a built-in react() agent implementing the reason-act-observe loop for evals.")],
  "You can write a minimal agent loop with one shell tool against a chat API, enforce a token budget, and log a full transcript.",
  [L("Building effective agents (Anthropic)", 2024, "https://www.anthropic.com/engineering/building-effective-agents"),
   L("mini-swe-agent source", 2025, "https://github.com/SWE-agent/mini-swe-agent")],
  [("ml.lm.autoregressive-sampling", "Each step is a sampled model completion conditioned on the growing transcript."),
   ("cs.programming.python", "The loop, tool parsing and logging are ordinary code."),
   ("cs.systems.operating-systems-processes", "Tools are subprocesses with stdin/stdout, exit codes and timeouts.")])

N("cs.systems.containers-sandboxing", "Containers and sandboxing", "topic",
  "Packaging a task environment as an image and running it isolated from the host (namespaces, resource limits, restricted network) so runs are reproducible and model actions are contained.",
  "eval.agentic-harness: every agentic task runs in one, and isolation failures become both safety and validity problems (e.g. looking up answers online).",
  "stable-foundation", "Docker dates from 2013 and the kernel features are older; standard infrastructure practice.",
  [w("inspect", "Inspect runs untrusted model code in Docker, Kubernetes, Modal, Proxmox or Vagrant sandboxes via an extension API."),
   w("swebench", "SWE-bench evaluates each instance by applying the patch and running the repository's tests inside a per-task Docker image.")],
  "You can write a Dockerfile for a task environment, run a process in it with no network and a memory limit, and explain which kernel mechanisms provide each restriction.",
  [L("Docker documentation: get started and security", 2026, "https://docs.docker.com/get-started/"),
   L("Operating Systems: Three Easy Pieces (virtualisation chapters)", 2023, "https://pages.cs.wisc.edu/~remzi/OSTEP/")],
  [("cs.systems.operating-systems-processes", "Containers are processes with namespaces and cgroups."),
   ("cs.systems.networking", "Network isolation and allow-lists decide what the agent can reach.")])

N("ml.classifier-metrics-roc", "Classifier metrics: ROC, precision and recall", "topic",
  "Describing a binary detector by its true- and false-positive rates across thresholds (ROC curve, AUROC), and by precision and recall at a chosen threshold given the base rate.",
  "eval.integrity and eval.graders-oracles: monitors and graders are detectors, and their error rates bound what a score means.",
  "stable-foundation", "Signal-detection theory from the 1950s; standard in every ML course.",
  [w("malt", "METR reports its transcript monitors as AUROC 0.96 for reward hacking and 0.91 for sandbagging.")],
  "You can compute an ROC curve and AUROC from scores and labels, pick a threshold for a 1% false-positive rate, and work out the precision at a 2% base rate.",
  [L("An introduction to ROC analysis (Fawcett)", 2006, "https://doi.org/10.1016/j.patrec.2005.10.010"),
   L("scikit-learn user guide: model evaluation", 2026, "https://scikit-learn.org/stable/modules/model_evaluation.html")],
  [("math.prob.conditional-bayes", "Precision follows from error rates and base rate by Bayes' rule."),
   ("ml.supervised-learning-generalisation", "Detectors are trained classifiers evaluated on held-out data.")])

N("ml.softmax-classification", "Logistic and softmax regression", "topic",
  "Modelling the probability of a class as a sigmoid (two classes) or softmax (many) of a linear score, fitted by maximising likelihood, equivalently minimising cross-entropy.",
  "eval.time-horizons and stats.item-response-theory fit logistic curves; ml.lm.autoregressive-sampling is softmax over a vocabulary.",
  "stable-foundation", "Taught for decades in statistics and ML; unchanged.",
  [w("th", "METR's 50% time horizon is the point where a fitted logistic curve of success against log task time crosses 0.5."),
   w("rosetta", "Epoch's capability model maps capability minus difficulty through a sigmoid to a benchmark score.")],
  "You can derive the gradient of the logistic log-likelihood, fit it by gradient descent without a library, and read off the input value at which predicted probability is 50%.",
  [L("An Introduction to Statistical Learning with Python, ch. 4", 2023, "https://www.statlearning.com/"),
   L("Dive into Deep Learning, ch. 4: linear neural networks for classification", 2023, "https://d2l.ai/chapter_linear-classification/index.html")],
  [("math.stats.estimation-mle", "Parameters are the maximum-likelihood estimate."),
   ("math.stats.regression", "It is a generalised linear model extending linear regression."),
   ("math.calculus.derivatives", "Fitting needs the derivative of the log-likelihood."),
   ("math.opt.gradient-descent-sgd", "There is no closed form; the fit is iterative.")])

N("ml.supervised-learning-generalisation", "Supervised learning and generalisation", "topic",
  "Fitting a predictor on training examples and estimating its performance on unseen data with held-out sets; overfitting, leakage and distribution shift.",
  "eval.benchmark-design-scoring, eval.capability-elicitation, ml.memorisation-membership-inference, ml.classifier-metrics-roc and rl.reward-specification-gaming rely on the train/test separation it defines.",
  "stable-foundation", "Core of every ML course for 20+ years.",
  [w("elicit", "METR's elicitation protocol iterates on dev tasks and reports on held-out test tasks, and treats a dev-test gap as evidence of overfitting."),
   w("swev", "The SWE-bench Verified withdrawal is a train/test leakage finding at web scale.")],
  "You can split data into train, validation and test sets, demonstrate overfitting and a leakage bug, and explain why the test score is biased once it has guided any decision.",
  [L("An Introduction to Statistical Learning with Python, ch. 2 and 5", 2023, "https://www.statlearning.com/"),
   L("Stanford CS229 lecture notes", 2023, "https://cs229.stanford.edu/main_notes.pdf")],
  [("math.stats.regression", "The first and simplest supervised model."),
   ("math.prob.random-variables-expectation", "Generalisation error is an expectation over the data distribution."),
   ("math.stats.estimation-mle", "Training is estimation; bias and variance carry over.")])

N("ml.neural-nets-backprop", "Neural networks and backpropagation", "topic",
  "Composing linear maps and nonlinearities into a differentiable function and computing the gradient of a loss with respect to all weights by the chain rule applied backwards through the computation.",
  "ml.lm.autoregressive-sampling: the evaluated object is a neural network trained this way; only the minimum is needed in this branch.",
  "stable-foundation", "Rumelhart et al. 1986; unchanged mechanism behind every current model. Expanded in B2/B3.",
  [w("miller", "Every model whose eval scores Miller analyses is a network trained by backpropagation on next-token loss (general fact, not stated in the paper).", "memory")],
  "You can implement a two-layer network and its backward pass without autograd and check the gradients numerically.",
  [L("micrograd lecture (Karpathy)", 2022, "https://www.youtube.com/watch?v=VMj-3S1tku0"),
   L("Dive into Deep Learning, ch. 5", 2023, "https://d2l.ai/chapter_multilayer-perceptrons/index.html")],
  [("math.calculus.chain-rule", "Backpropagation is the chain rule on a computation graph."),
   ("math.linalg.matrix-multiplication", "Layers are matrix products."),
   ("math.opt.gradient-descent-sgd", "Gradients are used by SGD-type updates.")])

N("rl.mdp-bellman", "Markov decision processes and Bellman equations", "topic",
  "The formal model of sequential decision-making: states, actions, transition probabilities, rewards, policies and value functions linked by the Bellman recursion.",
  "rl.reward-specification-gaming and rl.policy-gradient: 'reward' and 'policy' are defined here.",
  "stable-foundation", "Bellman 1957; Sutton & Barto remains the standard text.",
  [w("thlim", "METR's remark that gradable eval tasks double as RL environments is a statement that a task with a scorer is an MDP with a reward.")],
  "You can write a small gridworld as an MDP and compute its optimal value function by value iteration.",
  [L("Reinforcement Learning: An Introduction, 2nd ed., ch. 3-4 (Sutton & Barto)", 2018, "http://incompleteideas.net/book/the-book-2nd.html")],
  [("math.prob.random-variables-expectation", "Value is an expected discounted return."),
   ("math.prob.conditional-bayes", "Transitions are conditional distributions with the Markov property."),
   ("cs.algorithms-complexity", "Value iteration is dynamic programming.")])

N("rl.policy-gradient", "Policy gradient methods", "topic",
  "Improving a parameterised stochastic policy by ascending an estimate of the gradient of expected return, obtained from sampled trajectories weighted by their rewards.",
  "rl.reward-specification-gaming: this is the update that pushes a model toward whatever the grader rewards.",
  "current", "REINFORCE/PPO-family methods are the stable base of current RL post-training; expanded in B6.",
  [w("apollo", "Apollo/OpenAI report that evaluation awareness rises with capability-focused RL training alone, an effect of optimising measured reward.")],
  "You can derive the REINFORCE estimator and train a softmax policy on a bandit or CartPole task with it.",
  [L("Spinning Up in Deep RL: intro to policy optimization (OpenAI)", 2018, "https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html"),
   L("Reinforcement Learning: An Introduction, 2nd ed., ch. 13", 2018, "http://incompleteideas.net/book/the-book-2nd.html")],
  [("rl.mdp-bellman", "Return and policy are MDP objects."),
   ("ml.softmax-classification", "The policy is a softmax over actions; its log-probability gradient is the score function."),
   ("math.opt.gradient-descent-sgd", "The update is stochastic gradient ascent.")])

# ================= foundations =================
def F(id, name, definition, why, world, check, learn):
    N(id, name, "foundation", definition, why, "stable-foundation", "Standard undergraduate topic, settled for well over 10 years.", world, check, learn)

F("math.prob.random-variables-expectation", "Random variables, expectation and variance",
  "Random variables, their mean and variance, independence, the law of large numbers and the central limit theorem.",
  "Benchmark scoring, bootstrap, reliability, generalisation and MDP values are all expectations and variances of random variables.",
  [w("miller", "Miller's standard error for an eval score is the central limit theorem applied to per-question scores.")],
  "You can compute the mean and variance of a Bernoulli average and state the CLT approximation to its distribution.",
  [L("Harvard Stat 110: Probability (Blitzstein)", 2024, "https://stat110.hsites.harvard.edu/")])
F("math.prob.conditional-bayes", "Conditional probability and Bayes' rule",
  "Conditional probability, independence, the law of total probability and Bayes' rule.",
  "Bayesian fitting, precision at a base rate, confounding and MDP transitions are conditional-probability statements.",
  [w("ecibayes", "Epoch's index reports posterior probabilities such as about 72% that one model is more capable than another.")],
  "You can compute a posterior from a prior and likelihood and the precision of a detector from its error rates and the base rate.",
  [L("Harvard Stat 110: Probability (Blitzstein)", 2024, "https://stat110.hsites.harvard.edu/")])
F("math.prob.distributions", "Common probability distributions",
  "Bernoulli, binomial, categorical, normal, beta and log-normal distributions and their parameters.",
  "Bayesian models are built from them and LLM sampling draws from a categorical distribution.",
  [w("ecibayes", "The 2026 ECI model uses a beta likelihood with log-normal and uniform priors.")],
  "You can pick a distribution for a bounded score, write its density and sample from it.",
  [L("Harvard Stat 110: Probability (Blitzstein)", 2024, "https://stat110.hsites.harvard.edu/")])
F("math.stats.estimation-mle", "Estimation and maximum likelihood",
  "Estimators, bias and variance, the likelihood function and maximum-likelihood estimation.",
  "Logistic regression, IRT and Bayesian models are all fitted through a likelihood.",
  [w("th", "METR estimates each agent's horizon and slope by fitting a logistic model to success data.")],
  "You can write the likelihood for Bernoulli data, maximise it, and give the estimator's standard error.",
  [L("OpenIntro Statistics, 4th ed.", 2019, "https://www.openintro.org/book/os/"),
   L("All of Statistics (Wasserman), ch. 9", 2004, "https://link.springer.com/book/10.1007/978-0-387-21736-9")])
F("math.stats.hypothesis-testing-ci", "Hypothesis tests and confidence intervals",
  "Standard errors, confidence intervals, p-values, type I/II errors and paired versus unpaired tests.",
  "Eval statistics, bootstrap, power analysis, human studies and membership tests are applications of it.",
  [w("miller", "Miller's worked example finds one of three model differences significant under paired analysis (+2.5%, CI +1.2% to +3.8%) and two indistinguishable from noise.")],
  "You can compute a 95% confidence interval for a difference in proportions and run a paired test on per-item differences.",
  [L("OpenIntro Statistics, 4th ed.", 2019, "https://www.openintro.org/book/os/")])
F("math.stats.regression", "Linear regression and correlation",
  "Least-squares fitting of a linear model, residuals, correlation, and regression on transformed (log) variables.",
  "Doubling times, capability-scale fits, validity correlations and effect estimates are regressions.",
  [w("th", "METR's doubling time is an ordinary least squares regression of log time horizon on model release date.")],
  "You can fit a line to log-transformed data by least squares and convert the slope into a doubling time with an interval.",
  [L("An Introduction to Statistical Learning with Python, ch. 3", 2023, "https://www.statlearning.com/")])
F("math.info.entropy-cross-entropy-kl", "Entropy, cross-entropy and KL divergence",
  "Entropy as average surprise, cross-entropy as the cost of coding one distribution with another, and KL divergence as their gap.",
  "Language-model loss and perplexity, the statistics used in memorisation tests, are cross-entropies.",
  [w("contam2", "Grey-box contamination detectors compare a model's perplexity on benchmark text with its perplexity on reference text.")],
  "You can compute the cross-entropy and perplexity of a model on a token sequence from its predicted probabilities.",
  [L("Information Theory, Inference, and Learning Algorithms, ch. 2 (MacKay)", 2003, "https://www.inference.org.uk/mackay/itila/")])
F("math.calculus.derivatives", "Derivatives",
  "The derivative of a single-variable function, differentiation rules, and finding maxima and minima.",
  "Maximising a likelihood (logistic regression) needs derivatives.",
  [w("th", "Fitting METR's logistic success curve means setting the derivative of a log-likelihood to zero numerically.")],
  "You can differentiate log(sigmoid(x)) and locate the maximum of a one-parameter likelihood.",
  [L("MIT 18.01SC Single Variable Calculus", 2010, "https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/")])
F("math.calculus.chain-rule", "Chain rule",
  "The derivative of a composition of functions as the product of the derivatives of its parts.",
  "Backpropagation is the chain rule applied through a network.",
  [w("inspect", "Every model evaluated through harnesses such as Inspect was trained by chain-rule gradient computation over its layers (general fact, not from the page).", "memory")],
  "You can differentiate a three-function composition by hand and verify it numerically.",
  [L("MIT 18.01SC Single Variable Calculus", 2010, "https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/")])
F("math.linalg.matrix-multiplication", "Matrix multiplication",
  "Matrices as linear maps, matrix-vector and matrix-matrix products, and their shapes.",
  "Neural-network layers are matrix products.",
  [w("rosetta", "Epoch's fit operates on a 179 x 38 models-by-benchmarks score table; the evaluated models themselves are stacks of matrix products (second half is a general fact).")],
  "You can multiply matrices by hand and implement a dense layer as a matrix product with correct shapes.",
  [L("MIT 18.06 Linear Algebra (Strang)", 2011, "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/")])
F("math.opt.gradient-descent-sgd", "Gradient descent and SGD",
  "Minimising a function by repeated steps against its gradient, with stochastic gradients from data samples.",
  "Logistic fits, neural-network training and policy-gradient updates are gradient steps.",
  [w("rosetta", "Epoch fits its capability model with an iterative trust-region least-squares optimiser, a gradient-based method.")],
  "You can implement gradient descent for logistic regression and show the effect of the step size on convergence.",
  [L("Dive into Deep Learning, ch. 12: optimization algorithms", 2023, "https://d2l.ai/chapter_optimization/index.html")])
F("cs.programming.python", "Python programming",
  "Writing, running and debugging programs in Python: data structures, functions, files, packages, subprocesses.",
  "Evals, bootstraps and agent loops are Python programs.",
  [w("inspect", "Inspect, the UK AISI evaluation framework, is a Python package in which tasks, solvers and scorers are Python functions.")],
  "You can write a script that loads a JSONL dataset, calls a function per row, and writes scored results.",
  [L("The Python Tutorial", 2026, "https://docs.python.org/3/tutorial/")])
F("cs.algorithms-complexity", "Algorithms and complexity",
  "Core algorithm design (recursion, dynamic programming, search) and asymptotic cost.",
  "Value iteration for MDPs is dynamic programming.",
  [w("rosetta", "Epoch reports its 179-model, 38-benchmark fit runs in seconds with the Trust Region Reflective algorithm; METR draws 10,000 bootstrap refits, so cost per fit matters.")],
  "You can implement a dynamic-programming solution and state its time and space complexity.",
  [L("MIT 6.006 Introduction to Algorithms", 2020, "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/")])
F("cs.systems.operating-systems-processes", "Operating systems and processes",
  "Processes, file systems, permissions, signals, standard streams and resource limits.",
  "Agent tools are subprocesses and containers are restricted processes.",
  [w("inspect", "Inspect's bash() tool executes model-issued shell commands as processes inside the sandbox.")],
  "You can start a subprocess with a timeout, capture its output and exit code, and explain what a namespace isolates.",
  [L("Operating Systems: Three Easy Pieces", 2023, "https://pages.cs.wisc.edu/~remzi/OSTEP/")])
F("cs.systems.networking", "Computer networking",
  "IP addressing, TCP, DNS, HTTP and firewalls.",
  "Sandbox network policy decides whether an agent can reach outside resources during a test.",
  [w("inspect", "Inspect's Docker sandbox is configured through a Dockerfile or compose.yaml, which is where a task's network access is set (the network detail is inferred from how compose works).", "snippet")],
  "You can explain what happens when a container resolves and fetches a URL and how to block it.",
  [L("Computer Networking: A Top-Down Approach (Kurose & Ross), 8th ed.", 2020, "https://gaia.cs.umass.edu/kurose_ross/index.php")])
F("se.testing-and-debugging", "Software testing and debugging",
  "Unit and integration tests, assertions, coverage, test oracles and reproducing failures.",
  "Executable graders are test suites; their coverage and specificity set grader error.",
  [w("swev", "SWE-bench Verified's failure was a testing failure: tests that enforce implementation details or check unspecified behaviour reject correct patches.")],
  "You can write tests for a function that accept any correct implementation and reject common wrong ones, and measure their coverage.",
  [L("Software Engineering at Google, ch. 11-14 (testing)", 2020, "https://abseil.io/resources/swe-book/html/toc.html")])

excluded = [
 {"name": "Static multiple-choice benchmark catalogue (GLUE, MMLU, HumanEval, GSM8K as topics)", "reason": "Saturated; kept only as cases inside contamination/saturation, not as prerequisites."},
 {"name": "BLEU/ROUGE and other n-gram overlap metrics", "reason": "Declining: replaced by executable oracles and model judges for frontier evals; no current node depends on them."},
 {"name": "Human-preference arenas and Elo/Bradley-Terry ratings", "reason": "A preference scale, not a capability measure used in the branch's sources; the latent-scale idea is covered by IRT. Could be added under cross-benchmark scales if the learner wants it."},
 {"name": "Dangerous-capability and safeguard evaluations (uplift studies in risk domains, red-teaming)", "reason": "Their measurement method is covered by human baselines/field studies and elicitation; the domain content and thresholds belong to B11, so no separate node here."},
 {"name": "Chain-of-thought faithfulness and monitorability", "reason": "Shared region owned by B11/B9; evaluation integrity links to it but does not need it as a prerequisite."},
 {"name": "Mechanistic probes for evaluation awareness", "reason": "Instrument from B9; B9 is not a prerequisite of B10 in graph.json, so it is a cross-link, not a node."},
 {"name": "Epoch saturation criteria as a separate node", "reason": "No source found defining them; folded into contamination and saturation."},
 {"name": "Level-2 candidate 'Eval statistics' split into separate clustered-SE, paired-test and power nodes", "reason": "Merged: one paper (Miller 2024) teaches them together and they share all prerequisites."},
 {"name": "Transformer architecture internals", "reason": "Not needed to reason about scores; belongs to B2. This branch needs only the sampling interface of a language model."},
 {"name": "Multivariable calculus, Jacobians, eigen/SVD, convex optimisation", "reason": "No node in this branch uses them beyond what gradient descent and the chain rule already cover."},
]

# ---- validate and compute depth ----
ids = [n["id"] for n in nodes]
assert len(ids) == len(set(ids)), [i for i,c in collections.Counter(ids).items() if c>1]
idset = set(ids)
pre = collections.defaultdict(list); dep = collections.defaultdict(list)
for p, d, r in edges:
    assert p in idset, ("missing prerequisite node", p, d)
    assert d in idset
    pre[d].append(p); dep[p].append(d)
kind = {n["id"]: n["kind"] for n in nodes}
problems = []
for i in ids:
    k = len(pre[i])
    if kind[i] == "foundation" and k: problems.append((i, "foundation with prereqs"))
    if kind[i] == "topic" and not (2 <= k <= 6): problems.append((i, "prereq count", k))
    if len(set(pre[i])) != k: problems.append((i, "duplicate edge"))
    if i != "B10" and not dep[i]: problems.append((i, "no dependents"))
# cycle check (Kahn)
indeg = {i: len(pre[i]) for i in ids}; q = [i for i in ids if indeg[i]==0]; seen = 0
while q:
    x = q.pop(); seen += 1
    for d in dep[x]:
        indeg[d] -= 1
        if indeg[d]==0: q.append(d)
if seen != len(ids): problems.append("cycle")
depth = {"B10": 1}; q = collections.deque(["B10"])
while q:
    x = q.popleft()
    for p in pre[x]:
        if p not in depth: depth[p] = depth[x]+1; q.append(p)
for n in nodes:
    if n["id"] not in depth: problems.append((n["id"], "unreachable"))
    n["depth"] = depth.get(n["id"])
    for f in ("in_the_world","learn_from"):
        if not n[f]: problems.append((n["id"], "empty", f))
    if not n["competence_check"].startswith("You can "): problems.append((n["id"], "check wording"))
print("problems:", problems)
print("nodes", len(nodes), "edges", len(edges), "foundations", sum(k=="foundation" for k in kind.values()))
print("by depth", sorted(collections.Counter(depth.values()).items()))
print("tags", collections.Counter(x["tag"] for n in nodes for x in n["in_the_world"]))
if problems: sys.exit(1)
nodes.sort(key=lambda n: (n["depth"], n["kind"]=="foundation", n["id"]))
json.dump({"branch": "B10", "nodes": nodes, "edges": edges, "excluded": excluded}, open(OUT, "w"), indent=1, ensure_ascii=False)
print("written", OUT)
