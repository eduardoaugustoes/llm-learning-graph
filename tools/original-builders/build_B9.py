import json, collections
OUT = "~/llm-learning-graph/research_notes/Recursive expansion/subgraph_B9.json"

# ---- sources: key -> (title, year, url, tag) ----
S = {
 "methods": ("Circuit Tracing: Revealing Computational Graphs in Language Models (Anthropic)", 2025, "https://transformer-circuits.pub/2025/attribution-graphs/methods.html", "fetched"),
 "biology": ("On the Biology of a Large Language Model (Anthropic)", 2025, "https://transformer-circuits.pub/2025/attribution-graphs/biology.html", "snippet"),
 "tracer": ("circuit-tracer (open-source attribution graphs; PyPI)", 2025, "https://pypi.org/project/circuit-tracer/", "snippet"),
 "gdmprobes": ("Building Production-Ready Probes For Gemini (Kramar et al., Google DeepMind)", 2026, "https://arxiv.org/abs/2601.11516", "fetched"),
 "pragmatic": ("A Pragmatic Vision for Interpretability (Nanda et al., GDM mech interp team)", 2025, "https://www.lesswrong.com/posts/StENzDcD3kpfGJssR/a-pragmatic-vision-for-interpretability", "fetched"),
 "openproblems": ("Open Problems in Mechanistic Interpretability (Sharkey et al.)", 2025, "https://arxiv.org/abs/2501.16496", "fetched"),
 "saebench": ("SAEBench: A Comprehensive Benchmark for Sparse Autoencoders in Language Model Interpretability (ICML 2025)", 2025, "https://arxiv.org/abs/2503.09532", "fetched"),
 "refusal": ("Refusal in Language Models Is Mediated by a Single Direction (Arditi et al.)", 2024, "https://arxiv.org/abs/2406.11717", "fetched"),
 "bau": ("CS 7180 Neural Mechanics, Northeastern, Spring 2026 (David Bau)", 2026, "https://neural-mechanics.baulab.info/", "fetched"),
 "persona": ("Persona Vectors: Monitoring and Controlling Character Traits in Language Models (Chen et al., Anthropic)", 2025, "https://arxiv.org/abs/2507.21509", "snippet"),
 "scaling": ("Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet (Anthropic)", 2024, "https://transformer-circuits.pub/2024/scaling-monosemanticity/", "snippet"),
 "oaisae": ("Scaling and evaluating sparse autoencoders (Gao et al., OpenAI)", 2024, "https://arxiv.org/abs/2406.04093", "snippet"),
 "gs2": ("Gemma Scope 2 (Google DeepMind)", 2025, "https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior", "snippet"),
 "sparseprobing": ("Are Sparse Autoencoders Useful? A Case Study in Sparse Probing (Kantamneni et al., ICML 2025)", 2025, "https://arxiv.org/abs/2502.16681", "snippet"),
 "sanity": ("Sanity Checks for Sparse Autoencoders: Do SAEs Beat Random Baselines? (Korznikov et al.)", 2026, "https://arxiv.org/abs/2602.14111", "snippet"),
 "position": ("Position: Use Sparse Autoencoders to Discover Unknown Concepts, Not to Act on Known Concepts", 2025, "https://arxiv.org/abs/2506.23845", "snippet"),
 "crosscoders": ("Sparse Crosscoders for Cross-Layer Features and Model Diffing (Lindsey et al., Anthropic)", 2024, "https://transformer-circuits.pub/2024/crosscoders/index.html", "snippet"),
 "syscard": ("Claude Fable 5 & Claude Mythos 5 System Card (Anthropic)", 2026, "https://www-cdn.anthropic.com/2f9323abbcc4abe219577539efe19a623c9ca2bd/Claude%20Fable%205%20%26%20Claude%20Mythos%205%20System%20Card.pdf", "snippet"),
 "syscards": ("Anthropic system cards index (Claude Opus 4.6, Feb 2026; Claude Mythos Preview, Apr 2026)", 2026, "https://www.anthropic.com/system-cards", "snippet"),
 "heimersheim": ("How to use and interpret activation patching (Heimersheim & Nanda)", 2024, "https://arxiv.org/abs/2404.15255", "snippet"),
 "zhang": ("Towards Best Practices of Activation Patching in Language Models: Metrics and Methods (Zhang & Nanda, ICLR 2024)", 2024, "https://arxiv.org/abs/2309.16042", "snippet"),
 "atp": ("AtP*: An efficient and scalable method for localizing LLM behaviour to components (Kramar et al., GDM)", 2024, "https://arxiv.org/abs/2403.00745", "snippet"),
 "eapig": ("Have Faith in Faithfulness: Going Beyond Circuit Overlap When Finding Model Mechanisms (Hanna et al.)", 2024, "https://arxiv.org/abs/2403.17806", "snippet"),
 "causalabs": ("Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability (Geiger et al., JMLR 26)", 2025, "https://jmlr.org/papers/v26/23-0058.html", "snippet"),
 "autointerp": ("Automatically Interpreting Millions of Features in Large Language Models (Paulo et al., EleutherAI)", 2024, "https://arxiv.org/abs/2410.13928", "snippet"),
 "autoaudit": ("Scoring Explanations Without Reading Them: Structural Shortcuts in Automated-Interpretability Evaluation Data", 2026, "https://arxiv.org/abs/2610.37676", "snippet"),
 "hewittlrh": ("Do Not Rely on the Linear Representation Hypothesis (John Hewitt)", 2026, "https://www.cs.columbia.edu/~johnhew/do-not-rely-linearity.html", "snippet"),
 "morerefusal": ("There Is More to Refusal in Large Language Models", 2026, "https://arxiv.org/abs/2602.02132", "snippet"),
 "tunedlens": ("Eliciting Latent Predictions from Transformers with the Tuned Lens (Belrose et al.)", 2023, "https://arxiv.org/abs/2303.08112", "snippet"),
 "arena": ("ARENA 3.0, chapter 1: Transformer Interpretability", 2026, "https://github.com/callummcdougall/ARENA_3.0", "snippet"),
 "probetext": ("arXiv 2509.21344 (title not confirmed; search summary only)", 2025, "https://arxiv.org/abs/2509.21344", "snippet"),
 "openproblems_s": ("Open Problems in Mechanistic Interpretability (Sharkey et al.)", 2025, "https://arxiv.org/abs/2501.16496", "snippet"),
 # memory
 "toy": ("Toy Models of Superposition (Elhage et al., Anthropic)", 2022, "https://transformer-circuits.pub/2022/toy_model/index.html", "memory"),
 "framework": ("A Mathematical Framework for Transformer Circuits (Elhage et al., Anthropic)", 2021, "https://transformer-circuits.pub/2021/framework/index.html", "memory"),
 "mono": ("Towards Monosemanticity: Decomposing Language Models With Dictionary Learning (Anthropic)", 2023, "https://transformer-circuits.pub/2023/monosemantic-features", "memory"),
 "park": ("The Linear Representation Hypothesis and the Geometry of Large Language Models (Park, Choe, Veitch)", 2023, "https://arxiv.org/abs/2311.03658", "memory"),
 "control": ("Designing and Interpreting Probes with Control Tasks (Hewitt & Liang)", 2019, "https://arxiv.org/abs/1909.03368", "memory"),
 "whatif": ("Causal Inference: What If (Hernan & Robins), chapters 1-3", 2020, "https://miguelhernan.org/whatifbook", "memory"),
 "tlens": ("TransformerLens (library and docs)", 2025, "https://github.com/TransformerLensOrg/TransformerLens", "memory"),
 "nnsight": ("nnsight (library and docs)", 2025, "https://nnsight.net/", "memory"),
 "vershynin": ("High-Dimensional Probability (Vershynin), chapters 0-3 and 5", 2018, "https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-book.html", "memory"),
 "mml": ("Mathematics for Machine Learning (Deisenroth, Faisal, Ong)", 2020, "https://mml-book.github.io/", "memory"),
 "strang": ("MIT 18.06SC Linear Algebra (Strang)", 2011, "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/", "memory"),
 "3b1b": ("3Blue1Brown: Essence of Linear Algebra", 2016, "https://www.3blue1brown.com/topics/linear-algebra", "memory"),
 "karpathy": ("Neural Networks: Zero to Hero (Karpathy)", 2023, "https://karpathy.ai/zero-to-hero.html", "memory"),
 "cs336": ("Stanford CS336: Language Modeling from Scratch", 2025, "https://cs336.stanford.edu/", "memory"),
 "slp3": ("Speech and Language Processing, 3rd ed. draft (Jurafsky & Martin)", 2025, "https://web.stanford.edu/~jurafsky/slp3/", "memory"),
 "stat110": ("Harvard Stat 110: Probability (Blitzstein)", 2019, "https://projects.iq.harvard.edu/stat110", "memory"),
 "islp": ("An Introduction to Statistical Learning with Applications in Python (James et al.)", 2023, "https://www.statlearning.com/", "memory"),
 "boyd": ("Convex Optimization (Boyd & Vandenberghe), chapters 2-4 and 6", 2004, "https://web.stanford.edu/~boyd/cvxbook/", "memory"),
 "mackay": ("Information Theory, Inference, and Learning Algorithms (MacKay), chapters 2 and 4", 2003, "https://www.inference.org.uk/itila/book.html", "memory"),
 "autograd": ("PyTorch tutorial: A Gentle Introduction to torch.autograd", 2025, "https://pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html", "memory"),
 "pytut": ("The Python Tutorial (python.org)", 2025, "https://docs.python.org/3/tutorial/", "memory"),
 "udl": ("Understanding Deep Learning (Prince)", 2023, "https://udlbook.github.io/udlbook/", "memory"),
 "dlbook14": ("Deep Learning (Goodfellow, Bengio, Courville), ch. 14 Autoencoders", 2016, "https://www.deeplearningbook.org/contents/autoencoders.html", "memory"),
 "mcs": ("MIT 6.042J Mathematics for Computer Science (graph chapters)", 2010, "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/", "memory"),
 "openintro": ("OpenIntro Statistics, 4th ed.", 2019, "https://www.openintro.org/book/os/", "memory"),
 "khanmv": ("Khan Academy: Multivariable calculus", 2016, "https://www.khanacademy.org/math/multivariable-calculus", "memory"),
}
def W(key, claim):
    t, y, u, tag = S[key]; return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag}
def L(*keys):
    return [{"title": S[k][0], "year": S[k][1], "url": S[k][2]} for k in keys]

nodes, edges = [], []
def N(id, name, kind, definition, why, status, note, world, check, learn, pre=()):
    nodes.append({"id": id, "name": name, "kind": kind, "depth": None, "definition": definition,
                  "why_needed": why, "status": status, "status_note": note,
                  "in_the_world": world, "competence_check": check, "learn_from": learn})
    for p, reason in pre: edges.append([p, id, reason])

SF = "stable-foundation"

# ================= depth 1 =================
N("B9", "Mechanistic interpretability", "topic",
  "Causal, intervention-tested accounts of the computation inside a trained network, stated in terms of internal variables (directions, features, circuits).",
  "Level-1 branch of ROOT: the only branch whose claims are about mechanism rather than behaviour; supplies white-box evidence to B11.",
  "current", "Active and partly contested: the main instrument (SAEs) lost to simple baselines on several downstream tasks, and GDM pivoted to 'pragmatic interpretability' in Dec 2025.",
  [W("biology", "Attribution graphs on Claude 3.5 Haiku show an intermediate 'Texas' step in multi-hop answers, rhyme words planned ahead, and a 'known entity' circuit behind hallucination; authors report satisfying insight on about a quarter of prompts tried."),
   W("syscard", "Anthropic's 2026 system cards use interpretability (SAE features, attribution graphs, steering on evaluation-awareness representations) inside the pre-release alignment assessment."),
   W("gdmprobes", "Activation probes informed by this work are deployed for misuse mitigation in user-facing Gemini.")],
  "You can take a behaviour of an open-weights model (e.g. Gemma 3), produce a mechanism hypothesis with an attribution graph or patching, test it with an intervention, compare against a simple baseline, and state what fraction of the effect remains unexplained.",
  L("arena", "openproblems"),
  [("interp.attribution-graphs-circuit-tracing", "The 2025 headline results (multi-hop, planning, hallucination circuit) are attribution-graph results; reading them requires knowing how the graph is built and what it omits."),
   ("interp.sparse-dictionary-learning-saes", "Features, the unit of analysis in almost all 2024-2026 work, are dictionary-learning latents."),
   ("interp.causal-interventions-patching", "The field's standard of evidence is intervention on activations, not correlation."),
   ("interp.probing", "Probes are the cheapest way to test whether a known concept is represented, and the form that reached production."),
   ("interp.activation-steering", "Steering is both the main test that a direction is causal and the main applied output (persona vectors, evaluation-awareness inhibition)."),
   ("interp.validation-baselines-faithfulness", "Without baselines and faithfulness measures an interpretation cannot be told from a plausible story; this is the content of the SAE dispute.")])

# ================= depth 2 =================
N("interp.attribution-graphs-circuit-tracing", "Attribution graphs and circuit tracing", "topic",
  "For one prompt, replace MLPs by a cross-layer transcoder, freeze attention patterns and normalisation, and compute linear edge weights between active features, error nodes, input tokens and output logits; prune and group into a readable circuit, then test it by perturbing features.",
  "B9: the method behind the production-model circuit findings; edges are exact only in the local replacement model, so the reader must know what is frozen.",
  "current", "Method from 2025; open-sourced; limits stated by the authors (no QK/attention-pattern explanation, reconstruction error, about 25% of prompts give satisfying graphs).",
  [W("methods", "Edge weight is A(s->t) = a_s * w(s->t) computed with backward Jacobians under stop-gradients on attention patterns and normalisation denominators; CLTs of 300K-30M features on Claude 3.5 Haiku; default pruning cuts nodes about 10x for about 20% loss of explained behaviour."),
   W("tracer", "The circuit-tracer package generates graphs on open-weights models, viewable and editable on Neuronpedia."),
   W("syscards", "The Claude Opus 4.6 system card (Feb 2026) lists attribution graphs among the tools used in the alignment assessment.")],
  "You can generate an attribution graph for a two-hop factual prompt with circuit-tracer, name the intermediate-entity supernode, flip the answer by swapping that feature, and report the share of influence flowing through error nodes.",
  L("methods", "tracer"),
  [("interp.transcoders-replacement-models", "Graph nodes are transcoder features; the graph describes the replacement model, not the original."),
   ("interp.residual-stream-circuits-framework", "Edges are sums of linear paths through the residual stream with attention frozen (OV paths kept, QK ignored)."),
   ("interp.gradient-attribution", "Edge weights are activation times a gradient taken through a linearised model."),
   ("interp.causal-interventions-patching", "A graph is a hypothesis; it is validated by constrained patching and steering of features."),
   ("interp.automated-interpretability", "Thousands of feature nodes need labels before a graph can be read; labels come from activating examples and LLM explainers."),
   ("math.discrete.graphs", "The object is a weighted DAG; pruning uses indirect influence summed over all paths.")])

N("interp.sparse-dictionary-learning-saes", "Sparse dictionary learning: SAEs and crosscoders", "topic",
  "Train a wide, sparse autoencoder on a model's activations so that each latent ('feature') fires on few inputs and the activation is reconstructed as a sparse sum of decoder directions. Variants: TopK/BatchTopK, JumpReLU, Gated, Matryoshka; crosscoders read/write several layers or two models (model diffing).",
  "B9: supplies the feature basis in which circuits, monitors and diffs are expressed, as an answer to superposition.",
  "contested", "Disputed whether SAE latents are the model's own variables or an artefact of the dictionary: SAE probes did not beat plain probes, random baselines matched trained SAEs on standard metrics (2026), GDM deprioritised SAE research (2025) yet shipped Gemma Scope 2. Narrower consensus: useful for discovering unknown concepts, not for acting on known ones.",
  [W("scaling", "Anthropic trained SAEs of about 1M, 4M and 34M features on Claude 3 Sonnet."),
   W("oaisae", "OpenAI trained a 16M-latent TopK autoencoder on GPT-4 activations over 40B tokens."),
   W("gs2", "Gemma Scope 2 ships SAEs and transcoders for every layer of every Gemma 3 size (270M-27B), including Matryoshka SAEs and cross-layer transcoders."),
   W("syscards", "White-box model diffing and SAE features appear in 2026 Claude system cards.")],
  "You can train a TopK SAE on a residual-stream layer of a small open model, report normalised MSE, L0, dead-latent fraction and the change in downstream cross-entropy when the reconstruction is spliced in, and show one feature's top activations and its steering effect.",
  L("arena", "oaisae"),
  [("interp.superposition-polysemanticity", "The reason to learn an overcomplete sparse basis is the hypothesis that the model packs more features than dimensions."),
   ("ml.autoencoders-sparse-coding", "An SAE is an autoencoder with a sparsity constraint; its loss, dead latents and shrinkage are autoencoder/sparse-coding phenomena."),
   ("interp.activation-access-tooling", "Training needs billions of cached activations from a chosen hook point.")])

N("interp.causal-interventions-patching", "Causal interventions: ablation and activation patching", "topic",
  "Change an internal activation during a forward pass (zero, mean or resample ablation; patching in the activation from a contrasting prompt; path patching) and measure the change in an output metric to decide whether a component is causally involved.",
  "B9 and attribution graphs: this is the evidence standard; every circuit claim is checked by an intervention.",
  "current", "Settled as the core method since about 2022; details still matter (results are sensitive to corruption method and metric).",
  [W("methods", "Circuit tracing validates graphs by constrained patching of features over a layer range with attention fixed; perturbation effects match at about 0.8 cosine similarity one layer downstream and degrade with depth."),
   W("zhang", "Localisation results change with corruption method (Gaussian noise vs token replacement) and metric (probability vs logit difference)."),
   W("bau", "Causal tracing, activation patching and function vectors are week 5 of the Spring 2026 Northeastern course.")],
  "You can localise the indirect-object-identification behaviour in GPT-2 small by patching residual stream, then heads, then paths, using logit difference on clean/corrupted prompt pairs, and explain why zero-ablation would mislead.",
  L("heimersheim", "arena"),
  [("interp.residual-stream-circuits-framework", "You patch named components (residual stream at a position, head outputs, MLP outputs); the framework says what those are and how they add."),
   ("stats.causal-inference-interventions", "Patching is a do-operation; choosing the counterfactual (corrupted prompt) decides what the result means."),
   ("interp.activation-access-tooling", "Interventions are implemented as forward hooks that overwrite cached activations."),
   ("interp.gradient-attribution", "Exhaustive patching costs one forward pass per component; attribution patching approximates it to pre-filter candidates.")])

N("interp.probing", "Probing: linear and attention probes on activations", "topic",
  "Train a small supervised classifier (usually logistic regression) on stored activations to predict a labelled property; accuracy shows the property is linearly decodable there, not that the model uses it.",
  "B9: cheapest test for a known concept and the baseline that SAE-based methods must beat; also the technique actually deployed.",
  "current", "Method is settled; what a probe proves is the standing caveat (correlational; probes can read surface text).",
  [W("gdmprobes", "Google DeepMind deployed activation probes for cyber-misuse detection in user-facing Gemini; probes trained on short inputs failed on long contexts until the architecture and training distribution were changed."),
   W("sparseprobing", "Plain probes on activations matched SAE-based probes across the tested regimes."),
   W("probetext", "Reported that probes for behaviour detection relied on textual evidence in the scenarios studied.")],
  "You can train a logistic-regression probe for a binary concept on one layer, report held-out and out-of-distribution AUROC against a control task with shuffled labels, and then test causality by ablating the probe direction.",
  L("gdmprobes", "control"),
  [("interp.linear-representation-hypothesis", "A linear probe only makes sense if concepts are directions; the probe weight is an estimate of that direction."),
   ("ml.softmax-classification", "The probe is logistic/softmax regression trained with cross-entropy."),
   ("ml.supervised-learning-generalisation", "Probe claims rest on held-out and distribution-shift performance and on control tasks for probe capacity."),
   ("interp.activation-access-tooling", "The training set is activations extracted at chosen layers and token positions."),
   ("math.stats.regression", "Regularised linear models, collinearity and coefficient interpretation are regression topics.")])

N("interp.activation-steering", "Activation steering and direction ablation", "topic",
  "Add a vector to (or project a direction out of) the residual stream at inference to change behaviour; the vector is usually a difference of mean activations between contrasting prompt sets, or an SAE decoder direction.",
  "B9: turns a representational claim into a causal one and is the main applied product of the field.",
  "current", "Works reliably for some traits and not others; whether one direction per concept is the right picture is disputed (refusal has several distinct directions with similar effects).",
  [W("refusal", "In 13 open chat models up to 72B, erasing one residual-stream direction stops refusals and adding it causes refusals of harmless requests."),
   W("persona", "Persona vectors (evil, sycophancy, hallucination) monitor trait shifts, steer at inference and, added during fine-tuning, prevent acquisition of the trait."),
   W("pragmatic", "GDM reports plain steering beat SAEs for suppressing evaluation awareness."),
   W("syscards", "2026 Claude system cards include a section on inhibiting internal representations of evaluation awareness.")],
  "You can compute a difference-of-means direction for refusal on an open chat model, show dose-response of adding it at several layers, ablate it by projection, and measure the side effect on unrelated-task loss.",
  L("refusal", "persona"),
  [("interp.linear-representation-hypothesis", "Adding a vector changes a concept only if the concept is a direction with roughly additive effect."),
   ("interp.residual-stream-circuits-framework", "The vector is added to the residual stream at a layer; later layers read it linearly."),
   ("interp.activation-access-tooling", "Needs hooks to read contrast activations and to write the vector during generation."),
   ("math.linalg.norms-projections", "Directional ablation is x - (x.r)r for unit r; steering strength is set relative to activation norm.")])

N("interp.validation-baselines-faithfulness", "Validating interpretability claims: baselines, faithfulness, proxy tasks", "topic",
  "The measurement practice of the field: reconstruction and downstream-loss fidelity, completeness/faithfulness of a circuit, comparison with simple and random baselines, and judging a method by a downstream proxy task.",
  "B9: decides which results can be believed; the contested flag on the branch is a validation question.",
  "contested", "No agreed coverage metric. Proxy metrics (sparsity/reconstruction) do not predict usefulness (SAEBench); random-weight baselines match trained SAEs on common metrics (2026); 'proxy tasks' are proposed as the fix and criticised for Goodhart risk.",
  [W("saebench", "SAEBench (8 metrics, 200+ SAEs): gains on proxy metrics do not reliably translate to practical performance; Matryoshka SAEs look worse on proxies and better on disentanglement."),
   W("sanity", "Random baselines scored 0.87 vs 0.90 (interpretability), 0.69 vs 0.72 (sparse probing), 0.73 vs 0.72 (causal editing) against trained SAEs."),
   W("pragmatic", "GDM: judging SAEs by reconstruction/sparsity was a tactical error; use proxy tasks and try the simplest method first."),
   W("methods", "Circuit tracing reports replacement and completeness scores (0.61 and 0.80 in one example) and error nodes for unexplained computation.")],
  "You can take a published interpretability claim, name the baseline it should be compared with (random direction, random SAE, plain probe, prompting), run it, and report the result with a confidence interval.",
  L("saebench", "pragmatic"),
  [("stats.causal-inference-interventions", "Faithfulness is a causal claim: does the explanation predict the effect of interventions?"),
   ("ml.supervised-learning-generalisation", "Out-of-distribution failure of probes and SAE probes is a generalisation question."),
   ("interp.automated-interpretability", "Interpretability scores (detection, fuzzing) are themselves metrics that need auditing."),
   ("math.stats.hypothesis-testing-ci", "0.87 vs 0.90 means nothing without a standard error; comparisons need paired tests and intervals."),
   ("interp.causal-interventions-patching", "Circuit faithfulness and completeness are measured by ablating everything outside (or inside) the circuit.")])

# ================= depth 3+ =================
N("interp.transcoders-replacement-models", "Transcoders, cross-layer transcoders and replacement models", "topic",
  "A transcoder is a sparse dictionary trained to map an MLP's input to its output (not to reconstruct one activation); a cross-layer transcoder (CLT) reads the residual stream at one layer and writes to all later MLP outputs. Substituting it for the MLPs gives a replacement model whose feature-to-feature interactions are linear once attention is frozen.",
  "Attribution graphs: nodes and linear edges exist only because MLP nonlinearities were replaced by transcoder features.",
  "current", "Introduced 2024-2025; mechanistic faithfulness to the real MLPs is an acknowledged open problem.",
  [W("methods", "CLT: a = JumpReLU(W_enc x) per layer, decoders to all later MLP outputs, MSE plus tanh sparsity penalty; largest Haiku CLT (30M features) has 21.7% normalised reconstruction error at L0 235; the 18-layer model's CLT matches the model's top token on about 50% of prompts."),
   W("gs2", "Gemma Scope 2 publishes transcoders, skip-transcoders and cross-layer transcoders for Gemma 3.")],
  "You can explain why an SAE on the residual stream cannot give input-independent feature-to-feature weights while a transcoder can, and compute replacement-model agreement with the base model on a batch of prompts.",
  L("methods", "arena"),
  [("interp.sparse-dictionary-learning-saes", "Same architecture and training tricks (JumpReLU, sparsity penalty) with a different target."),
   ("arch.transformer-block", "You must know what the MLP sublayer reads and writes to replace it.")])

N("interp.superposition-polysemanticity", "Superposition and polysemanticity", "topic",
  "The hypothesis that a network stores more sparse features than it has dimensions by using nearly orthogonal directions, paying interference; individual neurons then respond to unrelated things (polysemantic).",
  "Dictionary learning: motivates an overcomplete sparse basis and predicts feature splitting and absorption.",
  "current", "Well supported in toy models; in large models it is the working assumption, not a measured fact.",
  [W("methods", "Circuit tracing lists feature splitting/absorption and reconstruction 'dark matter' as limits, both consequences of approximating superposed features with a finite dictionary."),
   W("bau", "Toy Models of Superposition is assigned reading in week 2 of the Spring 2026 Northeastern course."),
   W("scaling", "34M features extracted from a residual stream of a few thousand dimensions.")],
  "You can reproduce the toy model (n sparse features through m<n hidden dims with ReLU output), plot the feature geometry as sparsity rises, and explain why interference is tolerable only when features are sparse.",
  L("toy", "arena"),
  [("interp.linear-representation-hypothesis", "Superposition is a claim about how linear feature directions are packed."),
   ("math.prob.high-dimensional-geometry", "The capacity argument is that exponentially many nearly orthogonal directions fit in d dimensions."),
   ("ml.neural-nets-backprop", "The evidence is a trained ReLU network; the ReLU is what filters interference.")])

N("interp.linear-representation-hypothesis", "Linear representation hypothesis", "topic",
  "Concepts correspond to directions in activation space; their presence is a projection and their effect is additive.",
  "Probing, steering, superposition: all three assume concepts are directions.",
  "contested", "Disputed as a universal claim: known non-linear (e.g. circular) features, several distinct refusal directions with the same effect, and one vector steering several tasks at different strengths.",
  [W("refusal", "One direction mediates refusal across 13 chat models."),
   W("morerefusal", "Refusal-related directions are geometrically distinct yet steer almost identically."),
   W("hewittlrh", "Argues practitioners should not rely on the hypothesis; a single steering vector steers four tasks at different coefficients."),
   W("bau", "Representation geometry (PCA, linear directions, vector arithmetic) is week 4 of the 2026 course.")],
  "You can estimate a concept direction three ways (difference of means, logistic probe, top PCA component of contrast pairs), compare their cosine similarities, and say which predicts the steering effect best.",
  L("park", "hewittlrh"),
  [("interp.residual-stream-circuits-framework", "Directions live in the residual stream, the shared space all layers read and write linearly."),
   ("arch.token-embeddings-unembedding", "The first evidence and the readout are both linear: embedding arithmetic and logits as dot products with unembedding rows."),
   ("math.linalg.norms-projections", "Presence of a concept is a projection; similarity is cosine."),
   ("math.linalg.eigen-svd", "Directions are found with PCA/SVD of activation differences.")])

N("interp.residual-stream-circuits-framework", "Residual stream and the transformer-circuits framework", "topic",
  "Reading a transformer as a sum of paths: every attention head and MLP reads from and adds to one residual stream; a head factors into a QK circuit (where to attend) and an OV circuit (what to move); logits are a linear function of the final stream (direct logit attribution, logit lens).",
  "Interventions, attribution graphs, steering, LRH: gives names to the things that are patched and makes linear attribution possible.",
  "current", "Stable vocabulary since 2021; normalisation layers and attention-pattern (QK) computation are where the linear picture breaks.",
  [W("methods", "CLT features read the residual stream; attribution freezes attention patterns and normalisation denominators, so QK circuits are not explained."),
   W("bau", "Logit lens and intermediate representations are week 1 of the 2026 course."),
   W("tunedlens", "Tuned lens corrects the logit lens with a per-layer affine map; reported as more reliable on models up to 20B parameters.")],
  "You can decompose the final logit difference of a small model into per-head and per-MLP direct contributions, and find an induction head in a 2-layer model from its QK and OV behaviour.",
  L("framework", "arena"),
  [("arch.transformer-block", "The framework is a re-reading of the block's equations."),
   ("arch.attention-mechanism", "QK/OV factorisation is of the attention head."),
   ("arch.token-embeddings-unembedding", "Direct logit attribution and logit lens multiply by the unembedding matrix."),
   ("math.linalg.matrix-multiplication", "Paths are products of weight matrices (e.g. W_U W_OV W_E).")])

N("interp.gradient-attribution", "Gradient-based attribution and linearisation", "topic",
  "Estimate the effect of changing an activation by a first-order Taylor term (activation difference times gradient): attribution patching, AtP*, edge attribution patching with integrated gradients; made exact by freezing nonlinear parts (stop-gradients).",
  "Attribution graphs (edge weights) and patching (cheap pre-filter).",
  "current", "Known failure modes: saturated attention and cancellation; integrated-gradient and relevance variants are still being compared.",
  [W("methods", "Edge weights are computed with backward Jacobians through a model with stop-gradients on MLP outputs, attention patterns and normalisation."),
   W("atp", "Exhaustive patching needs millions to billions of forward passes in large models; AtP* fixes attention saturation and cancellation and bounds false negatives."),
   W("eapig", "Integrated-gradient edge attribution gives more faithful circuits than plain gradients on many tasks.")],
  "You can implement attribution patching for all heads of GPT-2 small in two forward passes and one backward pass, and plot it against true activation patching to show where the linear approximation fails.",
  L("atp", "arena"),
  [("ml.neural-nets-backprop", "The gradient is obtained by backpropagation to internal activations rather than weights."),
   ("cs.programming.pytorch-autodiff", "Needs backward hooks, detach/stop-gradient and vector-Jacobian products."),
   ("math.calculus.jacobians", "Edge weights are entries of Jacobians between feature activations."),
   ("math.calculus.multivariable-gradients", "The method is a first-order Taylor expansion.")])

N("stats.causal-inference-interventions", "Causal inference: interventions and counterfactuals", "topic",
  "The difference between conditioning and intervening; a causal model as a graph of mechanisms; counterfactual contrasts; mediation (direct vs indirect effect); causal abstraction as the claim that a high-level algorithm matches the network under aligned interventions.",
  "Patching and validation: says what a patching result licenses and what 'the explanation is faithful' means.",
  "current", "The statistics is settled; its use as a formal basis for interpretability (causal abstraction) is recent (JMLR 2025).",
  [W("causalabs", "Causal abstraction unifies activation patching (interchange interventions), distributed alignment search, SAEs and steering in one formal language."),
   W("openproblems_s", "The consensus review lists as an open problem that probes detect correlations rather than causal variables (search summary quoted in the iteration-2 research note; only the abstract was opened here)."),
   W("heimersheim", "Different corrupted prompts answer different causal questions; denoising and noising are not symmetric.")],
  "You can state, for a given patching experiment, the intervention, the counterfactual distribution and the estimated effect, and give an example where a variable is perfectly decodable but has zero causal effect on the output.",
  L("whatif", "causalabs"),
  [("math.prob.conditional-bayes", "P(y | x) versus P(y | do(x)) starts from conditional probability."),
   ("math.discrete.graphs", "Causal models are DAGs; mediation is about paths."),
   ("math.stats.hypothesis-testing-ci", "Effects are estimated over prompt samples and need intervals."),
   ("math.prob.random-variables-expectation", "Average treatment and indirect effects are expectations over a prompt distribution.")])

N("interp.automated-interpretability", "Automated interpretability: labelling and scoring features", "topic",
  "Using a language model to write an explanation of a feature from its top-activating examples, and scoring the explanation by how well it predicts activations (detection, fuzzing, simulation).",
  "Attribution graphs and validation: millions of latents cannot be labelled by hand, and the 'interpretability score' used to compare SAEs is this procedure.",
  "contested", "Scores are disputed as evidence: random SAEs score nearly as well, and a 2026 audit reports structural shortcuts in the scoring data.",
  [W("autointerp", "EleutherAI's open pipeline explains and scores millions of SAE features; detection and fuzzing are cheap enough for small scorer models."),
   W("autoaudit", "An audit of Neuronpedia/Delphi scoring data reports shortcuts that allow scoring without reading the explanation."),
   W("saebench", "Automated interpretability is one of SAEBench's metrics, hosted on Neuronpedia.")],
  "You can generate explanations for 100 SAE latents with an LLM, score them by detection on held-out examples with a balanced negative set, and identify which scores are inflated by token-level shortcuts.",
  L("autointerp", "arena"),
  [("interp.sparse-dictionary-learning-saes", "The things being labelled are dictionary latents and their activation distributions."),
   ("ml.supervised-learning-generalisation", "Detection scoring is a classification task with precision/recall on held-out examples."),
   ("math.stats.hypothesis-testing-ci", "Comparing score distributions between dictionaries needs sampling error.")])

N("interp.activation-access-tooling", "Activation access: hooks, caching, intervention libraries", "topic",
  "Reading and overwriting intermediate tensors of a running model (PyTorch forward/backward hooks; TransformerLens, nnsight, SAELens), choosing hook points and token positions, and storing activations at scale.",
  "SAEs, probes, steering, patching: every method starts from activations at a named point and most write back to it.",
  "current", "Tooling changes yearly; the hook mechanism itself is stable.",
  [W("arena", "ARENA chapter 1 uses TransformerLens for induction heads and IOI, and SAELens with Neuronpedia for SAE exercises."),
   W("tracer", "circuit-tracer ships hooks and transcoders for supported open-weights models."),
   W("oaisae", "SAE training at lab scale reads activations over 40B tokens.")],
  "You can write a raw PyTorch forward hook that caches the residual stream at layer L for a batch, and a second hook that replaces one head's output with its value from another prompt, without a helper library.",
  L("tlens", "nnsight"),
  [("cs.programming.pytorch-autodiff", "Hooks, tensors, devices and no-grad contexts are PyTorch mechanics."),
   ("arch.transformer-block", "Hook points are the block's named sub-outputs (resid_pre, attn_out, mlp_out)."),
   ("cs.programming.python", "The libraries are Python; experiments are scripts and notebooks.")])

N("ml.autoencoders-sparse-coding", "Autoencoders and sparse coding", "topic",
  "Learn an encoder/decoder that reconstructs its input through a constrained code; with an overcomplete code and an L1 or top-k constraint this is sparse coding / dictionary learning.",
  "SAEs: the SAE objective, shrinkage from L1, dead units and the reconstruction-sparsity frontier are properties of this model class.",
  SF, "Sparse coding dates to the 1990s and autoencoders are textbook; the activation functions (TopK, JumpReLU) are recent.",
  [W("oaisae", "OpenAI's GPT-4 SAE uses a k-sparse (TopK) autoencoder to avoid L1 shrinkage and reports scaling laws in size and sparsity."),
   W("methods", "The CLT uses JumpReLU with a tanh sparsity penalty.")],
  "You can train an overcomplete autoencoder with an L1 penalty on synthetic sparse data, recover the ground-truth dictionary, and show the shrinkage bias that TopK removes.",
  L("dlbook14", "mono"),
  [("ml.neural-nets-backprop", "It is a one-hidden-layer network trained by backprop."),
   ("math.opt.convex-basics", "L1 as the convex surrogate for sparsity (lasso) explains shrinkage."),
   ("math.linalg.norms-projections", "Reconstruction error is an L2 norm; decoder columns are unit-normalised directions."),
   ("math.opt.gradient-descent-sgd", "Trained with Adam on minibatches of activations.")])

N("math.prob.high-dimensional-geometry", "High-dimensional geometry: near-orthogonality and concentration", "topic",
  "In d dimensions random unit vectors have dot products of order 1/sqrt(d), so exponentially many nearly orthogonal directions exist (Johnson-Lindenstrauss); norms concentrate.",
  "Superposition: this is the capacity argument, and it sets the expected size of interference and of random-direction baselines.",
  SF, "Standard graduate-entry material; results are decades old.",
  [W("sanity", "Random baselines are the reference point in the 2026 SAE sanity checks; knowing what a random direction does in d dimensions is required to read them."),
   W("scaling", "Tens of millions of feature directions are fitted in a residual stream of a few thousand dimensions.")],
  "You can sample 10,000 random unit vectors in d=4096, plot the distribution of pairwise cosines, and derive its standard deviation.",
  L("vershynin", "toy"),
  [("math.linalg.norms-projections", "Statements are about dot products and norms."),
   ("math.prob.random-variables-expectation", "Dot products of random vectors are sums of random variables."),
   ("math.prob.distributions", "Concentration uses Gaussian/sub-Gaussian tails.")])

N("arch.transformer-block", "Transformer decoder block", "topic",
  "Pre-norm block: x + Attn(Norm(x)), then x + MLP(Norm(x)), stacked; token embedding in, unembedding out. (Owned by branch B2; kept minimal here.)",
  "Circuits framework, transcoders, tooling: the objects of analysis are this block's sublayers.",
  SF, "Core form unchanged since 2017-2019; current variants (RMSNorm, SwiGLU, RoPE) do not change the interpretability reading.",
  [W("methods", "The replacement model swaps exactly the MLP sublayers and keeps attention; Claude 3.5 Haiku and an 18-layer model are analysed."),
   W("gs2", "Gemma Scope 2 trains dictionaries on every layer and sublayer output of Gemma 3.")],
  "You can implement a decoder-only transformer forward pass from scratch and name the tensor at every hook point.",
  L("karpathy", "cs336"),
  [("arch.attention-mechanism", "First sublayer."),
   ("arch.token-embeddings-unembedding", "Input and output maps."),
   ("ml.neural-nets-backprop", "The MLP sublayer and residual training.")])

N("arch.attention-mechanism", "Scaled dot-product attention", "topic",
  "Each position forms a query, scores keys by dot product, takes a softmax and adds the weighted sum of value vectors, per head.",
  "Circuits framework: QK/OV factorisation; freezing the softmax pattern is what makes attribution linear.",
  SF, "Unchanged in essence since 2017.",
  [W("methods", "Attention patterns are frozen during attribution; missing QK explanation is the first listed limitation."),
   W("atp", "AtP* recomputes the attention softmax when patching queries and keys because gradients fail on saturated attention.")],
  "You can compute one head's attention pattern and output by hand for a 3-token example and say which part is QK and which OV.",
  L("slp3", "karpathy"),
  [("math.linalg.vectors-dot-product", "Scores are dot products."),
   ("math.linalg.matrix-multiplication", "Batched implementation and the QK/OV matrices."),
   ("ml.softmax-classification", "Attention weights are a softmax.")])

N("arch.token-embeddings-unembedding", "Token embeddings and unembedding (logits)", "topic",
  "Tokens map to vectors by table lookup; the final residual vector is multiplied by the unembedding matrix to give logits, then softmax.",
  "Circuits framework and LRH: logit lens and direct logit attribution are projections onto unembedding rows.",
  SF, "Standard since word2vec-era embeddings (2013) and tied output layers.",
  [W("methods", "Attribution graphs start at token-embedding nodes and end at logit nodes."),
   W("bau", "Logit lens is the first technique taught in the 2026 course.")],
  "You can apply the unembedding to every layer's residual stream of a small model (logit lens) and read off when the correct token first becomes top-1.",
  L("slp3", "framework"),
  [("math.linalg.vectors-dot-product", "A logit is a dot product of the residual vector with a token's unembedding row."),
   ("ml.softmax-classification", "Logits become next-token probabilities through softmax.")])

N("ml.neural-nets-backprop", "Neural networks and backpropagation", "topic",
  "Compositions of affine maps and nonlinearities trained by reverse-mode differentiation of a loss.",
  "Transformer block, autoencoders, gradient attribution, superposition toy models.",
  SF, "Taught unchanged for decades.",
  [W("methods", "Attribution uses a backward pass through the frozen replacement model."),
   W("oaisae", "SAEs are one-hidden-layer networks trained by backprop.")],
  "You can derive and implement backprop for a 2-layer MLP without autograd and check it against finite differences.",
  L("karpathy", "udl"),
  [("math.calculus.chain-rule", "Backprop is the chain rule applied in reverse order."),
   ("math.linalg.matrix-multiplication", "Layers are matrix products; gradients are transposed products."),
   ("math.opt.gradient-descent-sgd", "Gradients are used by SGD/Adam."),
   ("math.calculus.multivariable-gradients", "The loss gradient with respect to weight matrices.")])

N("ml.softmax-classification", "Softmax / logistic classification with cross-entropy", "topic",
  "A linear map to logits, softmax to probabilities, trained by minimising cross-entropy (maximum likelihood).",
  "Probing (the probe itself), attention (softmax), unembedding (output layer); logit difference as the patching metric.",
  SF, "Textbook.",
  [W("gdmprobes", "Production probes are trained classifiers on activations."),
   W("zhang", "Patching results depend on using logit difference versus probability, a property of the softmax.")],
  "You can derive the gradient of softmax cross-entropy and explain why logit difference is a better patching metric than probability.",
  L("islp", "slp3"),
  [("math.info.entropy-cross-entropy-kl", "The loss."),
   ("math.stats.regression", "Logistic regression is a generalised linear model."),
   ("math.stats.estimation-mle", "Cross-entropy minimisation is maximum likelihood."),
   ("math.calculus.multivariable-gradients", "Training by gradient.")])

N("ml.supervised-learning-generalisation", "Supervised learning and generalisation", "topic",
  "Fit on a training set, evaluate on held-out data; overfitting, regularisation, distribution shift, baselines, precision/recall/AUROC.",
  "Probing, validation, auto-interp scoring: a probe or explanation that only works in-distribution is not evidence.",
  SF, "Textbook.",
  [W("gdmprobes", "Probes trained on short prompts failed on long-context production inputs; the fix was architecture plus more diverse training distributions."),
   W("pragmatic", "SAE probes did not generalise better out of distribution.")],
  "You can design a train/validation/OOD split for a probe, pick a metric, and show a case where in-distribution accuracy is high and OOD accuracy is at chance.",
  L("islp", "udl"),
  [("math.stats.estimation-mle", "Fitting is estimation; regularisation is a prior/penalty."),
   ("math.prob.random-variables-expectation", "Risk is an expectation over a data distribution."),
   ("math.stats.regression", "The simplest instance, and the bias-variance picture.")])

N("cs.programming.pytorch-autodiff", "PyTorch tensors and automatic differentiation", "topic",
  "Tensor programming with a dynamic computation graph, reverse-mode autodiff, modules and hooks.",
  "Tooling and gradient attribution.",
  SF, "PyTorch has been the research default since about 2018.",
  [W("tracer", "The open circuit-tracing and SAE tooling is PyTorch."),
   W("arena", "ARENA's interpretability chapter assumes PyTorch and einops fluency.")],
  "You can compute a vector-Jacobian product with torch.autograd.grad, use detach to block a gradient path, and register forward and backward hooks.",
  L("autograd", "arena"),
  [("cs.programming.python", "Host language."),
   ("math.calculus.chain-rule", "Autodiff mechanises it."),
   ("math.linalg.matrix-multiplication", "Tensor operations generalise matrix products (einsum).")])

# ================= foundations =================
def F(id, name, definition, why, world, check, learn):
    N(id, name, "foundation", definition, why, SF, "Standard undergraduate topic, settled for well over 10 years.", world, check, learn)

F("math.linalg.vectors-dot-product", "Vectors and the dot product", "Vectors, linear combinations, dot product, cosine similarity.",
  "Attention scores, logits and feature activations are dot products.",
  [W("methods", "A CLT feature's pre-activation is the dot product of an encoder row with the residual stream; edge weight is activation times virtual weight.")],
  "You can compute cosine similarity between two activation vectors and explain what a dot product with a unit vector measures.", L("3b1b", "mml"))
F("math.linalg.matrix-multiplication", "Matrices and matrix multiplication", "Matrices as linear maps; composition as multiplication; transpose, rank.",
  "Circuits are products of weight matrices; backprop and einsum code are matrix algebra.",
  [W("methods", "Virtual weights between features are products of decoder, intervening linear maps and encoder.")],
  "You can multiply matrices by hand, state shape rules, and explain why rank(AB) is at most min(rank A, rank B).", L("strang", "3b1b"))
F("math.linalg.norms-projections", "Norms, orthogonality and projections", "Vector norms, orthogonal projection onto a direction or subspace, orthonormal bases.",
  "Directional ablation, steering strength, reconstruction error, near-orthogonality.",
  [W("refusal", "Refusal is removed by erasing (projecting out) one direction from the residual stream.")],
  "You can project a vector out of a direction and verify the result is orthogonal to it.", L("strang", "mml"))
F("math.linalg.eigen-svd", "Eigendecomposition, SVD and PCA", "Eigenvalues/eigenvectors, singular value decomposition, principal components as top singular directions of centred data.",
  "Finding concept directions and low-rank structure in activations and weights.",
  [W("bau", "PCA and linear directions in representation geometry are week 4 of the Spring 2026 course.")],
  "You can run PCA on a matrix of activations via SVD and report variance explained by the top k components.", L("strang", "mml"))
F("math.calculus.chain-rule", "Derivatives and the chain rule", "Derivative of a composition as a product of derivatives.",
  "Backprop and autodiff.",
  [W("methods", "Attribution is a backward pass, i.e. the chain rule, through the frozen replacement model.")],
  "You can differentiate a nested function by hand and match a numerical finite-difference check.", L("khanmv", "mml"))
F("math.calculus.multivariable-gradients", "Partial derivatives, gradients and first-order Taylor expansion", "Gradient of a scalar function of many variables; linear approximation f(x+d) ~ f(x) + grad.d.",
  "Attribution patching is this approximation.",
  [W("atp", "AtP estimates each component's patching effect as (activation difference) dot (gradient).")],
  "You can write the first-order Taylor approximation of a loss around an activation and say when it fails.", L("khanmv", "mml"))
F("math.calculus.jacobians", "Jacobians", "Matrix of partial derivatives of a vector-valued function; composition multiplies Jacobians; vector-Jacobian products.",
  "Edge weights in attribution graphs.",
  [W("methods", "Attribution weights are computed with backward Jacobians.")],
  "You can compute the Jacobian of a small vector function by hand and with autograd, and explain a vector-Jacobian product.", L("mml", "autograd"))
F("math.prob.random-variables-expectation", "Random variables, expectation and variance", "Random variables, mean, variance, sums of independent variables.",
  "Mean ablation, difference of means, average effects, risk.",
  [W("persona", "Persona vectors are differences between mean activations of trait-exhibiting and non-exhibiting responses.")],
  "You can compute the mean and variance of a sum of independent random variables.", L("stat110"))
F("math.prob.conditional-bayes", "Conditional probability and Bayes' rule", "P(A|B), independence, Bayes' rule.",
  "Separating conditioning from intervening; base rates for monitors.",
  [W("gdmprobes", "A production misuse probe is judged by false-positive rate at a base rate where almost all traffic is benign.")],
  "You can compute the precision of a detector from its true/false-positive rates and the base rate.", L("stat110"))
F("math.prob.distributions", "Common distributions (Gaussian, Bernoulli) and tails", "Named distributions, densities, the central limit theorem.",
  "Concentration in high dimensions; Gaussian-noise corruption; sampling error.",
  [W("zhang", "Gaussian-noise corruption is one of the two corruption methods compared for activation patching.")],
  "You can state the CLT and use it to approximate the distribution of a sample mean.", L("stat110"))
F("math.stats.estimation-mle", "Estimation and maximum likelihood", "Estimators, bias/variance, likelihood, MLE.",
  "Probe training and any fitted quantity.",
  [W("gdmprobes", "Probes are fitted classifiers; their weights are estimates from finite labelled activations.")],
  "You can derive the MLE for a Bernoulli parameter and for logistic-regression weights (as a gradient).", L("openintro", "islp"))
F("math.stats.hypothesis-testing-ci", "Hypothesis tests and confidence intervals", "Standard error, confidence interval, paired comparison, rank correlation.",
  "Deciding whether a method beats a baseline.",
  [W("sanity", "Trained vs random SAEs differ by 0.03 or less on three metrics; whether that is a difference is a testing question."),
   W("methods", "Circuit tracing reports a Spearman correlation of 0.72 for feature-to-feature influence.")],
  "You can put a bootstrap confidence interval on the difference between two methods scored on the same prompts.", L("openintro"))
F("math.stats.regression", "Linear and logistic regression", "Least squares, regularisation (ridge/lasso), logistic regression, coefficient interpretation.",
  "Probes; linear readouts.",
  [W("sparseprobing", "The SAE-vs-baseline comparison is between regularised logistic regressions on different feature sets.")],
  "You can fit ridge and L1-regularised logistic regression and explain how the penalty changes the coefficients.", L("islp"))
F("math.info.entropy-cross-entropy-kl", "Entropy, cross-entropy and KL divergence", "Entropy of a distribution; cross-entropy and KL between two.",
  "Loss of the model and of probes; 'change in downstream loss' as SAE fidelity.",
  [W("oaisae", "SAE quality is reported as the change in the language model's downstream loss when the reconstruction is spliced in.")],
  "You can compute cross-entropy and KL between two next-token distributions and state which is asymmetric.", L("mackay"))
F("math.opt.convex-basics", "Convex optimisation basics and L1 regularisation", "Convex functions and sets; L1 as convex surrogate for sparsity; lasso.",
  "Sparse coding and sparse probes.",
  [W("saebench", "L1-penalised (ReLU, Gated, P-anneal) and constraint-based (TopK) SAEs are compared side by side.")],
  "You can explain geometrically why an L1 penalty yields exact zeros and an L2 penalty does not.", L("boyd"))
F("math.opt.gradient-descent-sgd", "Gradient descent and SGD", "Iterative minimisation by gradient steps on minibatches; learning rate; Adam as the usual variant.",
  "Training SAEs, transcoders and probes.",
  [W("oaisae", "A 16M-latent autoencoder trained by minibatch optimisation over 40B tokens.")],
  "You can implement minibatch SGD for linear regression and show divergence when the learning rate is too high.", L("udl", "karpathy"))
F("math.discrete.graphs", "Graphs and DAGs", "Nodes, edges, paths, directed acyclic graphs, topological order, path counting.",
  "Attribution graphs and causal models.",
  [W("methods", "Graph pruning keeps nodes by total influence on logits over all paths (a matrix-power sum on a DAG).")],
  "You can compute total path weight from each node to a sink in a weighted DAG.", L("mcs"))
F("cs.programming.python", "Python programming", "Functions, data structures, numpy-style array code, notebooks.",
  "All tooling.",
  [W("tracer", "circuit-tracer, SAELens and sae-bench are pip-installable Python packages.")],
  "You can write and debug a 200-line Python script that loads data, transforms arrays and plots a result.", L("pytut"))

excluded = [
 {"name": "Saliency maps and feature visualisation for vision CNNs (Grad-CAM, DeepDream)", "reason": "Different model class; only integrated gradients survives as a current tool and is kept inside gradient attribution."},
 {"name": "Individual-neuron analysis as the unit of interpretation", "reason": "Superseded by dictionary features because of polysemanticity; kept only as the motivation inside superposition."},
 {"name": "Attention-weight visualisation as explanation (BertViz-style)", "reason": "Attention patterns are not causal explanations; replaced by patching and QK/OV analysis."},
 {"name": "LIME/SHAP and tabular explainable-AI", "reason": "Input-attribution for black-box models; not used in the 2024-2026 LLM mechanism literature surveyed."},
 {"name": "ROME/MEMIT model editing", "reason": "Causal tracing is kept under patching; weight editing as a product is declining and no current B9 node depends on it."},
 {"name": "ACDC and automated circuit discovery on small models", "reason": "Folded into patching and gradient attribution; at frontier scale replaced by attribution graphs."},
 {"name": "Causal scrubbing as a separate node", "reason": "Search returned only passing mentions for 2024-2026; covered by causal abstraction in the causal-inference node."},
 {"name": "Grokking / modular-arithmetic circuits and training-dynamics interpretability", "reason": "Toy-model results; no node on the path to production-model circuits depends on them. Candidate cross-link to B3, not a prerequisite."},
 {"name": "Introspection and concept-injection experiments", "reason": "An application of steering (a downstream result), not a prerequisite."},
 {"name": "Activation oracles / activation verbalisers", "reason": "Named in 2026 system cards but no primary method paper was read this session; omitted rather than described from a snippet. Gap, see notes."},
 {"name": "Model diffing with crosscoders as its own node", "reason": "Merged into the dictionary-learning node to keep B9 at six direct prerequisites."},
 {"name": "Chain-of-thought faithfulness", "reason": "Shared level-2 item (B6, B9, B11); it is a finding that uses B9 tools, so it belongs downstream (B11), not among B9's prerequisites."},
 {"name": "Compressed-sensing theory (RIP, recovery guarantees)", "reason": "Cited as intuition in superposition work but no current method uses the theorems; L1/sparse-coding basics suffice."},
 {"name": "Full do-calculus and identification theory", "reason": "Interventions on a network are directly performable, so identification from observational data is not needed."},
]

# ---- validate + depths ----
ids = [n["id"] for n in nodes]
assert len(ids) == len(set(ids)), "dup ids"
for p, d, r in edges: assert p in ids and d in ids, (p, d)
assert len(edges) == len({(p, d) for p, d, _ in edges}), "dup edges"
pre = collections.defaultdict(list); dep = collections.defaultdict(list)
for p, d, _ in edges: pre[d].append(p); dep[p].append(d)
depth = {"B9": 1}; q = collections.deque(["B9"])
while q:
    x = q.popleft()
    for p in pre[x]:
        if p not in depth: depth[p] = depth[x] + 1; q.append(p)
assert set(depth) == set(ids), set(ids) - set(depth)
# acyclic
state = {}
def visit(x):
    if state.get(x) == 1: raise SystemExit("cycle at " + x)
    if state.get(x) == 2: return
    state[x] = 1
    for p in pre[x]: visit(p)
    state[x] = 2
for i in ids: visit(i)
for n in nodes:
    n["depth"] = depth[n["id"]]
    k = len(pre[n["id"]])
    if n["kind"] == "foundation": assert k == 0, n["id"]
    else: assert 2 <= k <= 6, (n["id"], k)
    assert n["in_the_world"] and n["competence_check"].startswith("You can") and n["learn_from"]
nodes.sort(key=lambda n: (n["depth"], n["kind"] == "foundation", n["id"]))
json.dump({"branch": "B9", "nodes": nodes, "edges": edges, "excluded": excluded}, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(nodes), "nodes", len(edges), "edges", "max depth", max(depth.values()))
print(collections.Counter(n["kind"] for n in nodes), collections.Counter(n["status"] for n in nodes))
print(collections.Counter(w["tag"] for n in nodes for w in n["in_the_world"]))
for n in nodes: print(n["depth"], n["kind"][:5], n["id"], len(pre[n["id"]]), len(dep[n["id"]]))
