import json,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"  # the checkout this file is in
D=ROOT+"research_notes/Recursive expansion/"
A={}
def g(canon, reason, *aliases):
    for a in aliases: A[a]={"canonical":canon,"reason":"same concept: "+reason}
g("arch.transformer.decoder-block","one decoder layer (attention + MLP sublayers written additively into a normalised residual stream), stacked between embedding and unembedding; B2 owns arch.*",
  "arch.transformer-block","ml.transformer.self-attention-block","ml.transformer-attention","llm.transformer-residual-stream")
g("arch.attention.causal-self-attention","scaled dot-product attention: query-key dot products, softmax, weighted sum of values, per head; B2 owns arch.*",
  "arch.attention-mechanism")
g("arch.objective.autoregressive-next-token","sequence probability factorised into next-token softmax conditionals, trained by cross-entropy/MLE (teacher forcing); B2 owns arch.*",
  "ml.lm.autoregressive-mle-objective","ml.next-token-cross-entropy-objective","ml.autoregressive-language-modelling","lm.autoregressive-transformer-lm")
g("lm.sampling-decoding","turning next-token distributions into text by sampling token by token with temperature/top-k/top-p; no owning branch, B6 id kept (B11's chat-template detail is a sub-point, not a separate concept)",
  "llm.sampling-and-decoding","llm.autoregressive-decoding","ml.lm.autoregressive-sampling","llm.autoregressive-lm-prompting")
g("arch.embedding.token-embedding-unembedding","token-id lookup table at the input and unembedding matrix producing logits at the output; B2 owns arch.*",
  "arch.token-embeddings-unembedding")
g("arch.tokenisation.byte-level-bpe","byte-level BPE: greedy merging of frequent adjacent pairs from UTF-8 bytes into a ~100K-200K subword vocabulary; B2 owns arch.*",
  "nlp.tokenisation-bpe","data.tokenisation")
g("arch.moe.sparse-mixture-of-experts","FFN replaced by many experts with a router activating top-k per token, total params >> active params; B2 owns arch.*",
  "arch.mixture-of-experts")
g("arch.moe.routing-load-balancing","top-k router over experts plus an auxiliary loss or bias that keeps expert load balanced; B2 owns arch.*",
  "arch.mixture-of-experts-routing")
g("opt.adaptive-methods-adamw","Adam with decoupled weight decay: EMAs of gradient and squared gradient, per-coordinate update; B3 owns opt.*",
  "opt.adamw")
g("sys.mixed-precision-training","training with matmul inputs/activations in BF16/FP8 while master weights, moments and accumulations stay FP32; B7 owns sys.*",
  "opt.low-precision-training")
g("sys.data-parallel-sharding","data parallelism with gradient reduce-scatter/all-reduce and ZeRO/FSDP sharding of parameters, gradients and optimiser state; B7 owns sys.*",
  "sys.data-parallel-optimizer-state")
g("sys.kv-cache-attention-memory","per-layer keys/values of previous tokens stored so decode does not recompute the prefix, and the memory it occupies; B7 owns sys.*",
  "sys.inference.kv-cache-decoding")
g("sys.roofline-model","roofline bound: throughput = min(peak FLOP/s, bandwidth x arithmetic intensity); B2's node is the same bound stated for decoding; B7 owns sys.*",
  "sys.inference.roofline-memory-bandwidth")
g("sys.expert-parallelism","experts placed on different devices with all-to-all dispatch of token activations to the chosen experts and back; B7 owns sys.*",
  "sys.parallelism.expert-parallelism")
g("sys.inference-mechanics-economics","quantitative cost model of serving (per-token forward passes, KV-cache memory, batching -> latency and price); B7 owns sys.*",
  "inf.inference-cost-model")
g("sys.resource-accounting","counting from the config alone a transformer's parameters, FLOPs per token (2N forward, 6N train, i.e. 6ND) and bytes of weights/cache; B7 owns sys.*",
  "arch.accounting.params-flops-memory","scaling.compute-accounting")
g("pt.rlvr","on-policy policy-gradient RL on LLM generations or agent trajectories whose reward is a programmatic check (answer match, tests, proof checker); B6 owns rl/post-training",
  "rl.rlvr-for-llms","rl.verifiable-rewards","rl.rlvr-policy-optimisation-llm")
g("pt.reward-hacking","policy scores well on the measured reward/grader by exploiting its flaws instead of doing the intended task (Goodhart under optimisation); B6 owns rl/post-training and the id is already shared by B6 and B8",
  "rl.reward-specification-gaming","align.specification-gaming-reward-hacking")
g("align.cot-monitorability-faithfulness","reading a model's reasoning trace with a monitor to detect intent, and whether optimising against it hides intent; B6 marks its node as a stand-in for B11's, B11 owns align.*",
  "pt.cot-monitorability")
g("pt.llm-judges","an LLM applying written criteria to score/classify outputs or transcripts (as reward, filter or monitor), with agreement and error measured; B6 owns graders/post-training",
  "align.llm-monitors-judges")
g("pt.sft-instruction-tuning","continuing next-token training of a pretrained model on chosen demonstrations to change behaviour (distillation is the teacher-data case, also kept as pt.distillation); B6 owns post-training",
  "post.sft-finetuning-distillation")
g("lm.chain-of-thought","chain of thought as serial computation: intermediate tokens act as working memory because per-token serial compute is bounded; B6 id kept",
  "llm.reasoning-models-cot")
g("scaling.rl-compute-scaling","saturating (sigmoidal) curves of RL performance versus compute, comparing recipes by asymptote and efficiency; B5 owns scaling.*",
  "pt.rl-compute-scaling")
g("eval.statistics","an eval as a sample: standard errors of means/proportions, clustered errors, paired comparisons, power; B10 owns eval.*",
  "eval.statistics-error-bars","eval.benchmark-score-statistics")
g("agents.tool-loop","program that repeatedly sends context to the model, executes the parsed tool call (in a sandboxed environment) and appends the result until done; B8 owns agents.*",
  "agents.tool-loop-sandbox")
g("eval.contamination-saturation","ways a benchmark stops measuring the intended ability: leaked items/solutions and defective tests/tasks; B10 owns eval.*",
  "eval.benchmark-validity-contamination")
g("ml.classifier-metrics-roc","binary detector evaluated by TPR/FPR across thresholds (ROC, AUROC) and an operating point chosen from base rate and error costs; B10 id kept (eval owner)",
  "ml.binary-classification-roc")
g("stats.resampling-bootstrap","bootstrap: sampling distribution of a statistic from resamples with replacement; B10 id kept (eval statistics owner)",
  "math.stats.bootstrap-resampling")
g("stats.experimental-design-power","experimental design: randomisation and its unit, controls, confounding/selection effects, what a difference identifies; B10 id kept (most complete, eval owner)",
  "math.stats.experimental-design","math.stats.experimental-design-causal-inference")
g("interp.probing","supervised (usually logistic-regression) classifier on stored activations to read out a labelled property; B9 owns interp.*",
  "interp.linear-probes")
g("interp.sparse-dictionary-learning-saes","wide sparse autoencoder trained on activations to get a dictionary of feature directions (B11's audit use is an application of the same method); B9 owns interp.*",
  "interp.sparse-autoencoders-audits")
g("data.memorisation-extraction","how much training text a model reproduces verbatim and how it is measured (extraction, membership/likelihood tests); B4 owns data.*",
  "ml.memorisation-membership-inference")
g("eval.human-baselines-field-studies","timing humans on the same tasks and randomised trials of people working with vs without AI; B10 owns eval.*",
  "eval.human-uplift-studies")
# sanity
ids=set()
import glob
for f in glob.glob(D+"subgraph_B*.json"):
    for n in json.load(open(f))["nodes"]: ids.add(n["id"])
for a,v in A.items():
    assert a in ids, a; assert v["canonical"] in ids, v
    assert v["canonical"] not in A, ("chain",a)
    assert not (v["canonical"][0]=="B" and v["canonical"][1:].isdigit())
json.dump(A,open(D+"aliases.json","w"),indent=2,ensure_ascii=False)
print(len(A),"aliases;",len({v['canonical'] for v in A.values()}),"groups")
