# Verification of B1: Learning theory and the LM objective

Verifier: independent agent, 2026-12-05. Files changed in place: `subgraph_B1.json`, `notes_B1.md` (corrected figures plus a pointer to this file). Node IDs untouched. Pre-verification copies: `<scratchpad>/verify-1/backup/`.

## Method

- **Sources.** Every `in_the_world` entry was re-opened (100%, not a sample): arXiv abstract and HTML/PDF where a number lived in the body, lab and course pages directly, LessWrong through its greaterwrong.com mirror (LessWrong returns 403 to automated fetches). Each number, date, model name and strong qualitative claim was checked against page text. Verdicts and the quoted evidence are in `<scratchpad>/verify-1/verdicts_*.json`. Every surviving entry is now tagged `fetched`, because the verifier read it.
- **learn_from.** Every unique URL was requested with `curl -s -o /dev/null -L --max-time 30 -w "%{http_code} %{url_effective}"` (browser user-agent), and each page's `<title>` was compared with the title claimed in the JSON. Non-200 answers were followed up by WebFetch and web search.
- **Outdated, actionable, edges.** Read every node's status and note, every competence check and every edge reason against the brief.

## Counts

| Category | Checked | Confirmed | Corrected | Removed / replaced |
|---|---|---|---|---|
| `in_the_world` sources | 106 of 106 | 96 | 10 | 0 |
| tag changes | 14 `snippet` -> `fetched` (verifier read them) | | | |
| `learn_from` (96 entries, 55 unique URLs) | 55 | 54 | 1 URL replaced (Gelman BDA moved host) | 0 |
| status / outdated | 48 nodes | 48 | 0 | 0 |
| competence checks | 48 | 45 | 3 rewritten | 0 |
| edges | 110 | 109 | 0 | 1 removed, 0 added |
| nodes | 48 | 48 | | 0 dropped |

After verification: 48 nodes, 109 edges, 13 exclusions, all JSON valid (schema keys, acyclic, every topic 2-6 prerequisites, every foundation none, depths recomputed by breadth-first search; no depth changed).

## What was wrong, in short

No fabricated source and no dead link. The 10 errors were all of the same kind: abstracts paraphrased more strongly than they read. The original notes say B1's `fetched` meant "abstract only", and the paraphrases drifted:

- a number attached to the wrong denominator (μP tuning cost is 7% of *total pretraining* cost, not of tuning cost);
- a hedge removed ("preliminary evidence" became "fixes it"; "some trends" became all trends);
- a finding credited to a paper that only cites it (Kubo et al. 2026 cite Davies et al. 2023 for the feature-learning-speed link to grokking);
- the hallucination bound misstated (the Good-Turing bound is about the *fraction* of facts seen once, over arbitrary facts, under a bounded-probability assumption);
- a function vector described as "read from the residual stream" when it is summed from attention-head outputs and *added* to it;
- a quotation with words dropped without an ellipsis (Wilson 2025);
- "every report read for this project" generalised from one GPT-4 sentence;
- "the test problems" for what the source gives as examples (parity, multiplication).

## learn_from

- 53 URLs answered 200 and their page titles matched the claimed resource (title-overlap check, then reading of every low-overlap case: all were real matches such as book home pages without a `<title>`).
- `http://www.stat.columbia.edu/~gelman/book/` -> `https://sites.stat.columbia.edu/gelman/book/`. The old host answers 403 to scripts; web search shows the book's home page is now on `sites.stat.columbia.edu`, which answers 200. Source: search result "sites.stat.columbia.edu/gelman/book" plus curl.
- `https://stat110.hsites.harvard.edu/` answers 403 to every automated client (curl and WebFetch). Kept: web search shows it is the live Stat 110 site, with the free 2nd-edition book and lecture videos. **Not opened by the verifier.**

## Outdated check

No node is presented as current that 2025-2026 work has displaced. Checked specifically:
- ICL-as-gradient-descent is already `contested`, with Fu et al. (Newton-like) and Raventós et al. recorded.
- Expressivity is `current`, with 2025 lower-bound and log-depth papers (all confirmed to exist).
- Information-bottleneck theory, Turing-completeness with unbounded precision, RNN/LSTM LMs and universal approximation are already in `excluded` with reasons that still hold.
- One wording was too strong for current understanding: the implicit-bias competence check said an NTK-parametrised network "cannot learn features". That holds only in the infinite-width limit, so the check was rewritten (see Structural).

## Edges

- Removed `cs.programming.pytorch-autodiff -> ml.neural-nets-backprop`. Backprop is the chain rule on a computation graph, and its own competence check (build a scalar autograd engine) uses no framework. The dependency runs the other way, and `chain-rule -> pytorch-autodiff` already carries it. PyTorch still feeds `interp.circuits.induction-heads-task-vectors`, so it stays at depth 4.
- The other 109 edges were each read against both nodes' definitions. Borderline but kept: `math.opt.gradient-descent-sgd -> ml.supervised-learning-generalisation` (empirical risk minimisation is taught through it) and `math.numerics.floating-point -> theory.info.source-coding-arithmetic-coding` (finite-precision coders are part of the construction).
- No missing edge was clear enough to add.

## Competence checks rewritten

See Structural below: the B1 root (it named no task and no pass condition), `cs.programming.python` (no deliverable), and `theory.dynamics.implicit-bias-feature-learning` (overstated claim). The other 45 are concrete tasks with a checkable output.

## Could not verify / left open

- Venues and affiliations that arXiv pages do not show were checked through proceedings (Malach ICML 2024 via PMLR 235; ICLR proceedings). Not confirmed: Delétang ICLR 2024 venue, "Meta" for the KoLMogorov Test, "DeepMind" for Grau-Moya. Each is stated in a title string only.
- "100K-200K vocabulary for frontier models" rests on DeepSeek-V3 (128K) alone.
- "CS336 teaches none of it" is an inference from the lecture schedule; the page does not say it.
- Gelman BDA and Stat 110 pages were not opened (bot-blocked); their existence rests on search results.
- Merrill & Sabharwal log-step class (L versus L-uniform TC0) is still unresolved, as the original notes say. Not re-investigated.

## Full correction log (before -> after, with the evidence read)

### Source corrections

- **theory.generalisation.overparameterised-models** [1] — Deep Learning is Not So Mysterious or Different (Wilson, ICML 2025) (https://arxiv.org/abs/2503.02113)
  - before: Benign overfitting, double descent and over-parameterisation 'can be rigorously characterized using long-standing generalization frameworks such as PAC-Bayes and countable hypothesis bounds'.
  - after: Benign overfitting, double descent and over-parameterisation 'can be intuitively understood, and rigorously characterized, using long-standing generalization frameworks such as PAC-Bayes and countable hypothesis bounds'.
  - evidence: Abstract: these phenomena 'can be intuitively understood, and rigorously characterized, using long-standing generalization frameworks such as PAC-Bayes and countable hypothesis bounds'. The quoted string drops words without ellipsis. ICML 2025 acceptance noted on arXiv.
- **theory.lm.calibration-hallucination-limits** [1] — Calibrated Language Models Must Hallucinate (Kalai & Vempala, STOC 2024) (https://arxiv.org/abs/2311.14648)
  - before: For facts that appear once in training, a calibrated LM hallucinates at a rate close to the Good-Turing estimate, 'having nothing to do with the transformer LM architecture or data quality'.
  - after: For arbitrary facts (not determinable from training data), a calibrated LM hallucinates at a rate close to the fraction of facts that appear exactly once in training (a Good-Turing estimate), a lower bound 'having nothing to do with the transformer LM architecture or data quality'.
  - evidence: Abstract: for 'arbitrary' facts, if max fact probability is bounded, 'the probability of generating a hallucination is close to the fraction of facts that occur exactly once in the training data (a "Good-Turing" estimate)'; framed as a statistical lower bound 'having nothing to do with the transformer LM architecture or data quality'. The rate is over arbitrary facts in general and equals the singleton fraction, not a rate 'for facts that appear once'.
- **theory.lm.calibration-hallucination-limits** [2] — The pitfalls of next-token prediction (Bachmann & Nagarajan, ICML 2024; rev. 2025) (https://arxiv.org/abs/2403.06963)
  - before: Teacher-forced next-token training fails on a minimal planning task for both Transformer and Mamba; a multi-token 'teacherless' objective fixes it.
  - after: Teacher-forced next-token training fails on a minimal planning task for both Transformer and Mamba; preliminary evidence suggests a multi-token 'teacherless' objective circumvents the failure.
  - evidence: Abstract: 'design a minimal planning task where both the Transformer and the Mamba architecture empirically fail'; teacher-forcing 'can simply fail to learn an accurate next-token predictor'; authors give only 'preliminary evidence' that 'teacherless training, a simple modification using dummy tokens that predicts multiple tokens in advance' circumvents it. v3 29 Jul 2025; ICML 2024.
- **ml.lm.autoregressive-mle-objective** [2] — Scaling Laws for Neural Language Models (Kaplan et al.) (https://arxiv.org/abs/2001.08361)
  - before: Scaling laws are stated in this loss: cross-entropy falls as a power law in parameters, data and compute over seven orders of magnitude.
  - after: Scaling laws are stated in this loss: cross-entropy falls as a power law in parameters, data and compute, with some trends spanning more than seven orders of magnitude.
  - evidence: Abstract: 'The loss scales as a power-law with model size, dataset size, and the amount of compute used for training, with some trends spanning more than seven orders of magnitude.' Only some trends span >7 orders, not all three uniformly.
- **theory.dynamics.implicit-bias-feature-learning** [0] — Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer (Yang et al.) (https://arxiv.org/abs/2203.03466)
  - before: Maximal-update parametrisation keeps optimal hyperparameters stable across width; tuned on a 40M-parameter proxy they beat published numbers for the 6.7B GPT-3 at 7% of the tuning cost.
  - after: Maximal-update parametrisation keeps optimal hyperparameters stable across width; tuned on a 40M-parameter proxy they beat published numbers for the 6.7B GPT-3 with a tuning cost of only 7% of the total pretraining cost.
  - evidence: Abstract: 'many optimal HPs remain stable even as model size changes'; 'by transferring from 40M parameters, we outperform published numbers of the 6.7B GPT-3 model, with tuning cost only 7% of total pretraining cost.' The 7% is relative to pretraining cost, not 'of the tuning cost'.
- **theory.generalisation.double-descent-benign-overfitting** [2] — Deep Exploration of Epoch-wise Double Descent in Noisy Data (Kubo et al.) (https://arxiv.org/abs/2601.08316)
  - before: A Jan 2026 paper links epoch-wise double descent and grokking to differences in feature-learning speed.
  - after: A Jan 2026 paper links epoch-wise double descent to benign overfitting and large activations (noisy data are learned after clean data and separate in outer layers), citing prior work that ties epoch-wise double descent and grokking to differences in feature-learning speed.
  - evidence: Kubo, Uda, Iida (13 Jan 2026): abstract links epoch-wise double descent to benign overfitting and large activations (noisy data learned after clean data; activations separate in outer layers). The feature-learning-speed link to grokking appears only in the Introduction as prior work: Davies et al. 'proposed that these phenomena arise from differences in the feature learning speed'. The paper does not itself make or test that link.
- **math.stats.estimation-mle** [0] — GPT-4 Technical Report (as read in this project's pretraining_architecture.md) (https://arxiv.org/abs/2303.08774)
  - before: Frontier pretraining is maximum likelihood on next tokens in every report read for this project.
  - after: GPT-4 is a Transformer pre-trained to predict the next token in a document, i.e. next-token likelihood training.
  - evidence: The GPT-4 report abstract says only 'GPT-4 is a Transformer-based model pre-trained to predict the next token in a document.' It does not say 'maximum likelihood', and one report cannot support 'every report read for this project'.
- **ml.softmax-classification** [1] — Stanford CS224N Winter 2026 (as read in this project's theory_curricula.md) (https://web.stanford.edu/class/cs224n/)
  - before: CS224N Winter 2026 Assignment 2 has students compute tensor derivatives for neural-network foundations by hand.
  - after: CS224N Winter 2026 Assignment 2 covers neural-network foundations and calculating tensor derivatives.
  - evidence: CS224N Winter 2026 page: 'Assignment 2 (14%): Neural network foundations, calculating tensor derivatives, dependency parsing.' Nothing says 'by hand'.
- **math.discrete.logic-boolean-functions** [1] — Lower Bounds for Chain-of-Thought Reasoning in Hard-Attention Transformers (Amiri et al.) (https://arxiv.org/abs/2502.02393)
  - before: Parity and multiplication are the Boolean test problems on which transformers empirically need scratchpads.
  - after: Parity and multiplication are examples of TC0 problems on which empirical evidence suggests transformers need scratchpads.
  - evidence: Abstract: 'Empirical evidence even suggests that transformers need scratchpads even for many problems in TC^0, such as Parity or Multiplication' - cited as prior evidence and given as examples, not as 'the' test problems.
- **math.linalg.norms-projections** [1] — Function Vectors in Large Language Models (Todd et al., ICLR 2024) (https://arxiv.org/abs/2310.15213)
  - before: Function vectors are directions in activation space, added to and read from the residual stream.
  - after: Function vectors are vectors summed from the mean outputs of a few attention heads and added to the residual stream (hidden state) at a layer.
  - evidence: HTML: FV is 'the sum of their average outputs' over a small set of attention heads (Eq. 5), and it is tested 'by adding it to hidden states at any layer' (the residual stream). It is read from attention-head outputs, not from the residual stream; the paper does not call them 'directions'.

### Sources removed or replaced

None.

### Title/year-only fixes on confirmed claims

None recorded in the log.

### Structural

- edge_removed: cs.programming.pytorch-autodiff -> ml.neural-nets-backprop (The practical tool that implements it.) -> None  — Backpropagation is the chain rule on a computation graph; its competence check (build a scalar autograd engine, check against finite differences) uses no framework. A tool that implements a concept is not its prerequisite; the dependency runs the other way (chain-rule -> pytorch-autodiff already exists).
- competence_check: You can take any claim about an LLM ('it compresses', 'it cannot do X in one pass', 'it must hallucinate', 'the ability emerged') and say whether it is a theorem, a fitted empirical law or a contested hypothesis, naming the assumptions. -> You can classify each of these five statements as theorem, fitted empirical law or contested hypothesis, citing the result and its assumptions: (1) cross-entropy in bits equals achievable code length; (2) a constant-depth log-precision transformer without chain of thought cannot solve every NC1-complete problem; (3) a calibrated LM must hallucinate at least at the singleton rate; (4) loss falls as a power law in compute; (5) in-context learning is gradient descent.  — Original ('take any claim ... and say whether it is a theorem ...') named no concrete task or pass condition.
- competence_check: You can write and debug a 200-line program with functions and classes and vectorise a loop with NumPy. -> You can write a 200-line Python program with functions and a class that reads a text file, counts character n-grams, computes per-character entropy with a NumPy-vectorised loop, and passes a unit test you wrote.  — Original ('write and debug a 200-line program') had no concrete deliverable.
- url: http://www.stat.columbia.edu/~gelman/book/ -> https://sites.stat.columbia.edu/gelman/book/  — Old host answers 403 to automated requests; the book's home page is now sites.stat.columbia.edu (curl 200) (1 occurrences)
- competence_check: You can show numerically that gradient descent from zero on under-determined least squares converges to the minimum-norm solution, and explain why a network in the NTK parametrisation cannot learn features while one in μP can. -> You can show numerically that gradient descent from zero on under-determined least squares converges to the minimum-norm solution, and show on an MLP of growing width that hidden features stop moving under the NTK parametrisation but keep moving under μP, explaining why this holds exactly only in the infinite-width limit.  — 'cannot learn features' is true only in the infinite-width limit; the rewrite makes it an experiment with a stated scope.
