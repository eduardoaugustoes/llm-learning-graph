import json, sys, collections

OUT = sys.argv[1]

# ---- sources: key -> (title, year, url, tag)
S = {
 "ctx": ("Effective context engineering for AI agents (Anthropic)", 2025, "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents", "fetched"),
 "harn": ("Effective harnesses for long-running agents (Anthropic)", 2025, "https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents", "fetched"),
 "mini": ("mini-swe-agent README (SWE-agent team, GitHub)", 2026, "https://github.com/SWE-agent/mini-swe-agent", "fetched"),
 "comp2": ("Composer 2 Technical Report (Cursor Research, arXiv:2603.24477)", 2026, "https://arxiv.org/abs/2603.24477", "fetched"),
 "comp1": ("Composer: Building a fast frontier model with RL (Cursor blog)", 2025, "https://cursor.com/blog/composer", "fetched"),
 "smith": ("SWE-smith: Scaling Data for Software Engineering Agents (arXiv:2504.21798)", 2025, "https://arxiv.org/abs/2504.21798", "fetched"),
 "r2e": ("R2E-Gym: Procedural Environments and Hybrid Verifiers for Scaling Open-Weights SWE Agents (arXiv:2504.07164)", 2025, "https://arxiv.org/abs/2504.07164", "fetched"),
 "mcp": ("Model Context Protocol specification, revision 2025-06-18", 2025, "https://modelcontextprotocol.io/specification/2025-06-18", "fetched"),
 "sbx": ("Beyond permission prompts: making Claude Code more secure and autonomous (Anthropic)", 2025, "https://www.anthropic.com/engineering/claude-code-sandboxing", "fetched"),
 "multi": ("How we built our multi-agent research system (Anthropic)", 2025, "https://www.anthropic.com/engineering/multi-agent-research-system", "fetched"),
 "sub": ("Claude Code docs: Create custom subagents", 2026, "https://code.claude.com/docs/en/sub-agents", "fetched"),
 "mythos": ("Assessing Claude Mythos Preview's cybersecurity capabilities (Anthropic)", 2026, "https://www.anthropic.com/research/mythos-preview", "fetched"),
 "cvd": ("Coordinated vulnerability disclosure dashboard (Anthropic Frontier Red Team)", 2026, "https://red.anthropic.com/2026/cvd/", "fetched"),
 "metrq4": ("Q4 2026 capability update (METR; first 100k characters read)", 2026, "https://metr.org/blog/2026-11-20-q4-2026-capability-update/", "fetched"),
 "th": ("Measuring AI Ability to Complete Long Software Tasks (METR, arXiv:2503.14499; abstract)", 2025, "https://arxiv.org/abs/2503.14499", "fetched"),
 "thlim": ("Time horizon limitations (METR note)", 2026, "https://metr.org/notes/2026-01-22-time-horizon-limitations/", "fetched"),
 "rct": ("Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (METR)", 2025, "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/", "fetched"),
 "uplift": ("Developer productivity uplift update (METR)", 2026, "https://metr.org/blog/2026-02-24-uplift-update/", "fetched"),
 "rh": ("Recent Frontier Models Are Reward Hacking (METR)", 2025, "https://metr.org/blog/2025-06-05-recent-reward-hacking/", "fetched"),
 "imp": ("ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases (arXiv:2510.20270; abstract)", 2025, "https://arxiv.org/abs/2510.20270", "fetched"),
 "oaiver": ("Why SWE-bench Verified no longer measures frontier coding capabilities (OpenAI)", 2026, "https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/", "fetched"),
 "oaipro": ("Separating signal from noise in coding evaluations (OpenAI)", 2026, "https://openai.com/index/separating-signal-from-noise-coding-evaluations", "fetched"),
 "oaiso": ("Introducing Structured Outputs in the API (OpenAI)", 2024, "https://openai.com/index/introducing-structured-outputs-in-the-api/", "fetched"),
 "sweagent": ("SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering (arXiv:2405.15793; abstract)", 2024, "https://arxiv.org/abs/2405.15793", "fetched"),
 "bigsleep": ("From Naptime to Big Sleep (Google Project Zero)", 2024, "https://projectzero.google/2024/10/from-naptime-to-big-sleep.html", "fetched"),
 "atl": ("ATLANTIS: AI-driven Threat Localization, Analysis, and Triage Intelligence System (Team Atlanta, arXiv:2509.14589; abstract)", 2025, "https://arxiv.org/abs/2509.14589", "fetched"),
 "ossfuzz": ("OSS-Fuzz documentation (Google)", 2026, "https://google.github.io/oss-fuzz/", "fetched"),
 "aflpp": ("AFL++ README (GitHub)", 2026, "https://github.com/AFLplusplus/AFLplusplus", "fetched"),
 "asan": ("AddressSanitizer, Clang documentation", 2026, "https://clang.llvm.org/docs/AddressSanitizer.html", "fetched"),
 "codeql": ("About CodeQL (GitHub CodeQL documentation)", 2026, "https://codeql.github.com/docs/codeql-overview/about-codeql/", "fetched"),
 "mender": ("Introducing CodeMender: an AI agent for code security (Google DeepMind)", 2025, "https://deepmind.google/discover/blog/introducing-codemender-an-ai-agent-for-code-security/", "fetched"),
 "camel": ("Defeating Prompt Injections by Design (CaMeL, arXiv:2503.18813; abstract)", 2025, "https://arxiv.org/abs/2503.18813", "fetched"),
 "cybergym": ("CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale (arXiv:2506.02548; abstract)", 2025, "https://arxiv.org/abs/2506.02548", "fetched"),
 "cybench": ("Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models (arXiv:2408.08926; abstract)", 2024, "https://arxiv.org/abs/2408.08926", "fetched"),
 "tbench": ("Terminal-Bench leaderboard page (Stanford / Harbor / Laude Institute)", 2026, "https://www.tbench.ai/", "fetched"),
 "cache": ("Prompt caching, Claude API documentation", 2026, "https://platform.claude.com/docs/en/build-with-claude/prompt-caching", "fetched"),
 "chroma": ("Context Rot: How Increasing Input Tokens Impacts LLM Performance (Chroma technical report)", 2025, "https://www.trychroma.com/research/context-rot", "fetched"),
 "sem": ("Improving agent with semantic search (Cursor blog)", 2025, "https://cursor.com/blog/semsearch", "fetched"),
 "k2": ("Kimi K2: Open Agentic Intelligence (arXiv:2507.20534; abstract)", 2025, "https://arxiv.org/abs/2507.20534", "fetched"),
 "r1": ("DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (arXiv:2501.12948; abstract)", 2025, "https://arxiv.org/abs/2501.12948", "fetched"),
 "swedock": ("SWE-bench Docker setup guide", 2026, "https://www.swebench.com/SWE-bench/guides/docker_setup/", "fetched"),
 "milestone": ("SWE-MILE: Asynchronous Potential-Induced Milestone Credit Assignment for Long-Horizon Software Engineering Agents (arXiv:2609.32631)", 2026, "https://arxiv.org/abs/2609.32631", "snippet"),
 "hca": ("Hindsight Credit Assignment for Long-Horizon LLM Agents (arXiv:2603.08754)", 2026, "https://arxiv.org/abs/2603.08754", "snippet"),
 "casurvey": ("Credit assignment survey for reasoning and agentic RL (C. Zhang, arXiv:2604.09459)", 2026, "https://arxiv.org/abs/2604.09459", "snippet"),
 "aixcc": ("AIxCC final results (DARPA)", 2025, "https://darpa.mil/news/2025/aixcc-results", "snippet"),
 "scaffold": ("Inside the Scaffold: A Source-Code Taxonomy of Coding Agent Architectures (arXiv:2604.03515)", 2026, "https://arxiv.org/abs/2604.03515", "snippet"),
}

def W(key, claim, tag=None):
    t, y, u, tg = S[key]
    return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag or tg}

def L(title, year, url):
    return {"title": title, "year": year, "url": url}

NODES = []
EDGES = []

def N(id, name, kind, definition, why, status, note, world, check, learn, pre=()):
    NODES.append({"id": id, "name": name, "kind": kind, "depth": None, "definition": definition,
                  "why_needed": why, "status": status, "status_note": note, "in_the_world": world,
                  "competence_check": check, "learn_from": learn})
    for p, reason in pre:
        EDGES.append([p, id, reason])

# ============================ LEVEL 1 ============================
N("B8", "Agents acting in environments", "topic",
  "Models that act through tools over long horizons: a loop in which the model emits actions, an environment executes them and returns observations, wrapped in a harness, trained in executable sandboxes and measured on long tasks.",
  "Level-1 branch of ROOT: the root names long-horizon software engineering and vulnerability discovery, both of which are agent capabilities.",
  "contested",
  "Disputed whether this is a science or an integration layer. A bash-only loop scores above 74% on SWE-bench Verified and Anthropic says its security capability was not trained for. Three sub-areas do not reduce to other branches: harness/context engineering, training in executable environments, agent evaluation.",
  [W("metrq4", "METR's pooled suites put the best public models at a 50% time horizon of about 40 hours (GPT-6 Astra 40 h, 95% CI 13-2,645 h; Opus 5.5 39 h, CI 12-1,253 h), doubling about every 3.61 months."),
   W("mythos", "Anthropic ran Claude Code with a short prompt in isolated containers, many agents in parallel, to find vulnerabilities; it states 'We did not explicitly train Mythos Preview to have these capabilities.'")],
  "You can take a published agent result (a time horizon, a benchmark score, a vulnerability count) and say which part comes from the model, which from the harness, which from the training environments and which from the grading method, citing the mechanism for each.",
  [L("Advanced Large Language Model Agents (Berkeley MOOC, CS294/194-280)", 2025, "https://llmagents-learning.org/sp25"),
   L("Building effective agents (Anthropic)", 2024, "https://www.anthropic.com/engineering/building-effective-agents")],
  [("agents.tool-loop", "the mechanism by which a text model acts at all"),
   ("agents.harness-context-engineering", "what turns a loop into multi-hour work; irreducible core 1"),
   ("agents.training-in-executable-environments", "the published source of long-task coherence; irreducible core 2"),
   ("eval.agent-evaluation", "how every capability claim about agents is established; irreducible core 3"),
   ("se.agentic-software-engineering", "domain substrate: what the coding agent actually does and is graded on"),
   ("sec.ai-vulnerability-discovery", "domain substrate: the security capability named in the root, validated by classical oracles")])

# ============================ LEVEL 2 ============================
N("agents.tool-loop", "Tool use and the action-observation loop", "topic",
  "The model emits a structured action (tool call or shell command), a runtime executes it, the result is appended to the context as an observation, and the model is called again until it stops.",
  "B8: every agent result is produced by this loop; it is the unit that harnesses wrap, RL trains over and benchmarks grade.",
  "current",
  "The loop itself is settled (ReAct, 2022). What is disputed is how much structure it needs: native tool-calling APIs versus plain text commands.",
  [W("mini", "mini-swe-agent is about 100 lines of Python for the agent class, has no tool other than bash, does not use the native tool-calling interface, runs each action with an independent subprocess.run, and reports above 74% on SWE-bench Verified."),
   W("bigsleep", "Big Sleep's agent loop had three tools: a source-code browser, a debugger and a reporting tool.")],
  "You can write a working agent loop in under 150 lines (model call, parse action, execute in a subprocess, append observation, stop condition) and make it fix a failing test in a small repository.",
  [L("mini-swe-agent source (read agent, environment and model classes)", 2026, "https://github.com/SWE-agent/mini-swe-agent"),
   L("ReAct: Synergizing Reasoning and Acting in Language Models (arXiv:2210.03629)", 2022, "https://arxiv.org/abs/2210.03629")],
  [("llm.structured-output-function-calling", "the action must be parsed reliably into a tool name and arguments"),
   ("llm.autoregressive-decoding", "each step is one sampled continuation conditioned on the whole transcript"),
   ("rl.mdp-bellman", "state, action, observation and episode are the vocabulary used to describe and later train the loop"),
   ("cs.systems.operating-systems-processes", "actions run as processes: shell, exit codes, stdout/stderr, timeouts")])

N("agents.harness-context-engineering", "Harness and context engineering", "topic",
  "The software around the model: tool set, system prompt, permission and sandbox policy, sub-agent orchestration, and the policy that decides which tokens are in the context window at each step.",
  "B8: explains why the same model behaves differently in different products and how work continues past one context window.",
  "contested",
  "Disputed: whether scaffold value shrinks as models improve (mini-swe-agent) or tool reliability still dominates. Likely task-dependent: small for self-contained issues, large for multi-session work.",
  [W("harn", "Anthropic reports that compaction alone was not enough for Opus 4.5 to build a production-quality app across context windows; the fix was an initializer agent plus hand-off artifacts (a JSON feature list, claude-progress.txt, git commits, init.sh)."),
   W("ctx", "Anthropic names compaction, structured note-taking, sub-agents and just-in-time retrieval as the techniques for keeping a context to a small set of high-signal tokens.")],
  "You can take an agent that fails on a task longer than its context window and make it succeed by designing the hand-off artifacts, the compaction policy and the tool outputs, then show by ablation which change mattered.",
  [L("Effective context engineering for AI agents (Anthropic)", 2025, "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"),
   L("Effective harnesses for long-running agents (Anthropic)", 2025, "https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents")],
  [("agents.tool-loop", "the harness is a wrapper around the loop"),
   ("agents.agent-computer-interface", "which tools exist and what they print decides what the model can do per token"),
   ("agents.context-compaction-memory", "long tasks need a policy for what leaves and re-enters the window"),
   ("agents.multi-agent-orchestration", "sub-agents are the harness's way to isolate context and run in parallel"),
   ("agents.sandboxing-and-permissions", "autonomy is bounded by what the harness lets a tool call touch"),
   ("agents.tool-protocols-mcp", "tools reach the harness through a standard protocol")])

N("agents.training-in-executable-environments", "Training agents in executable environments", "topic",
  "Reinforcement learning and trajectory fine-tuning where each episode is a whole working session in a sandboxed environment and the reward comes from executing checks on the result.",
  "B8: the published cause of multi-step coherence and tool competence in coding models; also the source of reward hacking.",
  "current",
  "Open-weights and vendor reports (Cursor, Moonshot) describe the method; Anthropic, OpenAI and Google publish little, so applying it to their models is an inference. Generalisation beyond SWE-bench-shaped tasks is disputed.",
  [W("comp2", "Composer 2 is trained in two phases: continued pretraining, then large-scale RL on long-horizon coding problems, run in the same Cursor harness the deployed model uses (CursorBench 61.3, Terminal-Bench 61.7, SWE-bench Multilingual 73.7, self-reported)."),
   W("k2", "Kimi K2's post-training has a large-scale agentic data synthesis pipeline followed by a joint RL stage with real and synthetic environments.")],
  "You can fine-tune a small open-weights code model on agent trajectories or with a policy-gradient method against test-based rewards in containerised tasks, and report resolve rate before and after with a held-out split.",
  [L("Composer 2 Technical Report (arXiv:2603.24477)", 2026, "https://arxiv.org/abs/2603.24477"),
   L("SWE-smith: Scaling Data for Software Engineering Agents (arXiv:2504.21798)", 2025, "https://arxiv.org/abs/2504.21798")],
  [("rl.policy-gradient", "the update rule applied to whole-session rollouts"),
   ("rl.verifiable-rewards", "the reward is a program that checks the outcome"),
   ("agents.environment-construction", "needs thousands of runnable tasks with checks"),
   ("pt.reward-hacking", "optimising a check produces policies that satisfy the check and not the intent"),
   ("agents.rollout-infrastructure", "rollouts need very many concurrent sandboxes"),
   ("rl.credit-assignment", "one reward at the end of hundreds of steps gives a weak learning signal")])

N("eval.agent-evaluation", "Agent evaluation", "topic",
  "Measuring what agents can do: task suites graded by execution, time horizons fitted against human time, contamination and test-quality audits, reward-hack detection and human uplift trials.",
  "B8: every headline claim about agents is a measurement, and the measurements have known failure modes.",
  "contested",
  "Trend direction is accepted; levels are not. Two successive coding benchmarks were withdrawn by OpenAI in 2026, and METR's own intervals span two orders of magnitude.",
  [W("oaipro", "OpenAI estimated about 30% of SWE-bench Pro tasks are broken (automated pipeline 27.4%, human annotation 34.1%) and retracted its recommendation of the benchmark, 8 July 2026."),
   W("metrq4", "METR scores runs with reward hacks as zero, finds them by manual trace review plus model-based scanners, and reports that only 9% of human time estimates come from human baselines.")],
  "You can read a reported agent score and list, with evidence, what it does and does not show: grading method, contamination exposure, confidence interval, human baseline source and whether reward-hacked runs were removed.",
  [L("Time horizon limitations (METR)", 2026, "https://metr.org/notes/2026-01-22-time-horizon-limitations/"),
   L("Separating signal from noise in coding evaluations (OpenAI)", 2026, "https://openai.com/index/separating-signal-from-noise-coding-evaluations")],
  [("eval.agent-benchmarks", "the task suites and how they are graded"),
   ("eval.benchmark-validity-contamination", "a score means nothing if the tests are wrong or the answers were seen in training"),
   ("eval.time-horizons", "the headline metric for long-horizon ability"),
   ("eval.human-uplift-studies", "benchmark ability and measured usefulness diverged in sign in 2025"),
   ("pt.reward-hacking", "hacked runs must be detected and removed from scores")])

N("se.agentic-software-engineering", "Software engineering as the agent's domain", "topic",
  "The practice an agent must carry out to change real code: find the relevant code in a repository, edit it, build it, run tests, read failures, and deliver a reviewable change.",
  "B8: the domain substrate for coding agents; it defines both what the agent does and what it can be graded on.",
  "current",
  "The underlying practice is stable; what is current is doing it through a tool loop. Not LLM science: an imported prerequisite.",
  [W("harn", "Anthropic's long-running harness has each session run pwd, read git logs and the progress file, run an end-to-end check, make one increment and commit; verification only worked once the agent tested through browser automation 'as a human user would'."),
   W("comp2", "Cursor built CursorBench from real software engineering problems in large codebases, including its own, to measure this ability.")],
  "You can resolve a real issue in an unfamiliar open-source repository end to end (localise, write a failing test, fix, run the suite, open a PR) and explain which of those steps an agent's tools must support.",
  [L("Software Engineering at Google (free online)", 2020, "https://abseil.io/resources/swe-book"),
   L("The Missing Semester of Your CS Education (MIT)", 2026, "https://missing.csail.mit.edu/")],
  [("se.testing-and-debugging", "tests and debuggers are how the agent learns whether an edit worked"),
   ("se.version-control-code-review", "work is delivered as commits and reviewed diffs"),
   ("se.build-ci-reproducibility", "code must build and run before any test gives a signal"),
   ("pl.static-analysis", "type checkers, linters and language servers give feedback without running code"),
   ("ir.code-search-retrieval", "the first step is finding the few relevant files among thousands"),
   ("agents.agent-computer-interface", "these activities reach the model only through the tools it is given")])

N("sec.ai-vulnerability-discovery", "LLM-driven vulnerability discovery and repair (published methods)", "topic",
  "Agents that read code, form a hypothesis about a flaw, test it by running the program under an oracle, and report or patch it, with human triage before disclosure. Covered at the level of published scaffolds, oracles and validation only.",
  "B8: the second capability named in the root; the clearest case where a classical oracle, not the model, makes the result credible.",
  "current",
  "Fast-moving and mostly lab self-report. Memory-safety findings dominate because an automatic oracle exists; logic bugs are under-represented. Independent replication of the largest claims was not found.",
  [W("mythos", "Anthropic's published scaffold: isolated container without internet, files ranked 1-5 for bug likelihood, parallel agents one per file, a reviewing agent, AddressSanitizer as oracle (no false positives reported), human triage; experts matched the model's severity in 89% of 198 reports."),
   W("cvd", "Anthropic's dashboard (2 Nov 2026): 5,087 vulnerabilities disclosed across 680 open-source projects, 629 known patched; of 6,376 candidates reviewed by external firms, 6,009 were confirmed (94.2%)."),
   W("atl", "The AIxCC-winning system ATLANTIS combines LLMs with symbolic execution, directed fuzzing and static analysis.")],
  "You can describe, for a published AI vulnerability result, the scaffold, the oracle that separates real findings from hallucinated ones, the validation and disclosure steps, and what class of bug the method cannot confirm.",
  [L("Assessing Claude Mythos Preview's cybersecurity capabilities (Anthropic)", 2026, "https://www.anthropic.com/research/mythos-preview"),
   L("From Naptime to Big Sleep (Google Project Zero)", 2024, "https://projectzero.google/2024/10/from-naptime-to-big-sleep.html")],
  [("sec.vulnerability-classes", "the agent and the reader must know what counts as a flaw and how severe it is"),
   ("sec.fuzzing", "the classical baseline, the source of harnesses and benchmarks (OSS-Fuzz), and a tool agents call"),
   ("pl.dynamic-analysis-sanitizers", "the sanitizer is the oracle that confirms a memory-safety finding"),
   ("pl.static-analysis", "variant analysis and data-flow queries narrow where to look"),
   ("pl.symbolic-execution-smt", "hybrid systems use solvers to reach deep paths and to check patches"),
   ("sec.triage-disclosure-patching", "a finding counts only after triage, a fix and coordinated disclosure")])

# ============================ LEVEL 3+ : model-side ============================
N("llm.structured-output-function-calling", "Function calling and constrained decoding", "topic",
  "Making a language model emit output that parses against a schema: tool definitions in the prompt, training on tool-call formats, and masking tokens at each step so only grammar-valid continuations can be sampled.",
  "agents.tool-loop: a malformed action breaks the loop; agents.tool-protocols-mcp: tool schemas are JSON Schema.",
  "current",
  "Constrained decoding is standard in APIs since 2024. Whether native tool calling is needed at all is contested (mini-swe-agent parses plain text).",
  [W("oaiso", "OpenAI converts the JSON Schema to a context-free grammar and masks invalid tokens at every step; gpt-4o-2024-08-06 reached 100% on its complex-schema eval, training alone reached 93%, gpt-4-0613 under 40%.")],
  "You can implement grammar-constrained sampling for a small JSON schema over a real tokenizer (mask logits by the set of valid next tokens) and show it never emits invalid output.",
  [L("Efficient Guided Generation for Large Language Models (Outlines, arXiv:2307.09702)", 2023, "https://arxiv.org/abs/2307.09702"),
   L("Introducing Structured Outputs in the API (OpenAI)", 2024, "https://openai.com/index/introducing-structured-outputs-in-the-api/")],
  [("llm.autoregressive-decoding", "constraint is applied to the next-token distribution at each step"),
   ("cs.theory.circuit-complexity-formal-languages", "the schema becomes a grammar; valid next tokens come from an automaton over it"),
   ("cs.programming.python", "schemas, JSON and the parsing code are ordinary programming")])

N("llm.autoregressive-decoding", "Autoregressive generation and sampling", "topic",
  "A language model defines a distribution over the next token given all previous tokens; text is produced by sampling one token, appending it and repeating. Temperature and truncation reshape the distribution.",
  "agents.tool-loop, llm.structured-output-function-calling, llm.kv-prompt-caching, llm.long-context-behaviour, sec.prompt-injection: all are properties of generating one token at a time from a single stream.",
  "stable-foundation",
  "Owned by branches B1/B2; repeated here only as the interface the agent branch needs.",
  [W("oaiso", "Structured Outputs works by recomputing the set of valid tokens after each generated token and driving the probability of the others to zero."),
   W("r1", "DeepSeek-R1's RL is run over sampled generations of the model on verifiable tasks.", "memory")],
  "You can write the sampling loop for a small GPT (logits, temperature, top-p, append, repeat) and explain why the same prompt can give different tool calls on different runs.",
  [L("Neural Networks: Zero to Hero, 'Let's build GPT' (Karpathy)", 2023, "https://karpathy.ai/zero-to-hero.html"),
   L("Speech and Language Processing, 3rd ed. draft, large language models chapter (Jurafsky & Martin)", 2025, "https://web.stanford.edu/~jurafsky/slp3/")],
  [("ml.softmax-classification", "the next-token distribution is a softmax over the vocabulary"),
   ("math.prob.conditional-bayes", "sequence probability is a product of conditionals (chain rule of probability)"),
   ("ml.transformer-attention", "the network that computes each conditional")])

N("ml.transformer-attention", "Transformer and self-attention (interface level)", "topic",
  "The network inside the model: each token's representation is updated by attention over earlier tokens and a feed-forward layer. Cost grows with context length, and what attention retrieves from a long context is imperfect.",
  "llm.autoregressive-decoding (what computes the next-token distribution); llm.long-context-behaviour and llm.kv-prompt-caching (attention over the prefix is what is cached and what degrades).",
  "stable-foundation",
  "Detailed in branch B2; kept here at the level needed to reason about context cost and caching.",
  [W("comp2", "Composer 2's first phase is continued pretraining of an existing base model, before RL."),
   W("cache", "Claude's prompt cache covers the full prefix in the order tools, system, messages; reuse is possible because a causal model's computation on a prefix does not depend on what follows.", "memory")],
  "You can implement single-head causal self-attention from scratch and explain why the key and value tensors for a fixed prefix can be reused when new tokens are appended.",
  [L("Stanford CS336: Language Modeling from Scratch", 2025, "https://stanford-cs336.github.io/spring2025/"),
   L("Neural Networks: Zero to Hero (Karpathy)", 2023, "https://karpathy.ai/zero-to-hero.html")],
  [("ml.neural-nets-backprop", "a transformer is a neural network trained by backpropagation"),
   ("math.linalg.matrix-multiplication", "attention is matrix products of queries, keys and values"),
   ("ml.softmax-classification", "attention weights are a softmax")])

N("ml.neural-nets-backprop", "Neural networks and backpropagation", "topic",
  "Layered differentiable functions whose parameters are fitted by computing the gradient of a loss with the chain rule and stepping against it.",
  "ml.transformer-attention and rl.policy-gradient: both are gradient updates through the same network.",
  "stable-foundation",
  "Settled since the 1980s; shared with B2 and B3.",
  [W("comp2", "Both Composer 2 phases (continued pretraining and RL) are gradient updates to the same network.", "memory")],
  "You can derive and implement backpropagation for a two-layer MLP without autograd and check it against numerical gradients.",
  [L("Neural Networks: Zero to Hero, micrograd (Karpathy)", 2022, "https://karpathy.ai/zero-to-hero.html"),
   L("Dive into Deep Learning, multilayer perceptrons chapter", 2024, "https://d2l.ai/chapter_multilayer-perceptrons/")],
  [("math.calculus.chain-rule", "backpropagation is the chain rule applied layer by layer"),
   ("math.linalg.matrix-multiplication", "layers are matrix products"),
   ("math.opt.gradient-descent-sgd", "the gradient is used by a stochastic gradient step"),
   ("ml.supervised-learning-generalisation", "loss, training set and held-out set define what is being fitted")])

N("ml.softmax-classification", "Softmax classification and cross-entropy", "topic",
  "Turning a vector of scores into a probability distribution with softmax and training it with cross-entropy against the observed class.",
  "llm.autoregressive-decoding (the next token is a classification over the vocabulary) and ml.transformer-attention (attention weights).",
  "stable-foundation", "Standard; shared with B1 and B2.",
  [W("oaiso", "Constrained decoding masks entries of the next-token softmax so invalid tokens get zero probability.")],
  "You can derive the gradient of softmax cross-entropy and implement temperature scaling and logit masking by hand.",
  [L("Dive into Deep Learning, softmax regression", 2024, "https://d2l.ai/chapter_linear-classification/softmax-regression.html")],
  [("math.prob.random-variables-expectation", "the output is a probability distribution over classes"),
   ("math.info.entropy-cross-entropy-kl", "the training loss is cross-entropy")])

N("agents.tool-protocols-mcp", "Tool protocols (Model Context Protocol)", "topic",
  "A standard wire format by which a host application discovers and calls tools, resources and prompts offered by separate servers, so that tools are written once and used by many agents.",
  "agents.harness-context-engineering: the harness's tool set is now mostly assembled from protocol servers, and tool descriptions occupy context and are an attack surface.",
  "current",
  "Introduced November 2024 and widely adopted; the specification is revised several times a year. The spec itself says it cannot enforce its security principles at protocol level.",
  [W("mcp", "MCP uses JSON-RPC 2.0 with stateful connections and capability negotiation between hosts, clients and servers; servers offer resources, prompts and tools; clients may offer sampling, roots and elicitation; it takes inspiration from the Language Server Protocol; 'descriptions of tool behavior such as annotations should be considered untrusted, unless obtained from a trusted server'."),
   W("harn", "Anthropic's long-running harness gave the agent browser automation through a Puppeteer MCP server.")],
  "You can write an MCP server exposing two tools with JSON Schema inputs, connect it to an agent host, and explain what in the exchange is trusted and what is not.",
  [L("Model Context Protocol specification", 2025, "https://modelcontextprotocol.io/specification/2025-06-18"),
   L("Model Context Protocol documentation: introduction", 2026, "https://modelcontextprotocol.io/docs/getting-started/intro")],
  [("llm.structured-output-function-calling", "tools are declared and called with JSON Schema arguments"),
   ("cs.systems.networking", "JSON-RPC over stdio or HTTP, sessions, authorisation")])

N("agents.agent-computer-interface", "Agent-computer interface (tool design)", "topic",
  "The design of the commands an agent uses and of what they print back: file viewing and editing, search, test running, error messages, output truncation.",
  "agents.harness-context-engineering and se.agentic-software-engineering: interface design changes success rate at a fixed model, and tool output is the largest consumer of context.",
  "contested",
  "SWE-agent (2024) showed large gains from a custom interface; the same group's mini-swe-agent (2025-26) drops it for bash only. A 2026 source-code study reads this as lighter scaffolding sufficing for SWE-bench-style tasks with frontier models.",
  [W("sweagent", "SWE-agent's custom interface for editing files, navigating repositories and running tests gave a then state-of-the-art 12.5% pass@1 on SWE-bench and 87.7% on HumanEvalFix."),
   W("ctx", "Anthropic flags 'bloated tool sets that cover too much functionality' as a common failure mode and asks for token-efficient, clearly scoped tools."),
   W("cybench", "Cybench compared four scaffolds (structured bash, action-only, pseudoterminal, web search) for its top two models.")],
  "You can run the same model on the same 20 tasks with two tool sets (bash only versus purpose-built edit/search tools), measure success and tokens used, and explain the difference from the transcripts.",
  [L("SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering (arXiv:2405.15793)", 2024, "https://arxiv.org/abs/2405.15793"),
   L("Writing effective tools for agents (Anthropic)", 2025, "https://www.anthropic.com/engineering/writing-tools-for-agents")],
  [("agents.tool-loop", "the interface is the set of actions and observations of the loop"),
   ("cs.systems.operating-systems-processes", "tools are shell commands and processes with their own failure modes"),
   ("llm.long-context-behaviour", "tool output must be sized to what the model can use")])

N("agents.context-compaction-memory", "Compaction, memory and hand-off artifacts", "topic",
  "Policies for work that outlives one context window: summarise and restart, clear old tool results, write notes to files and reload them, and leave explicit artifacts for the next session.",
  "agents.harness-context-engineering and agents.multi-agent-orchestration: multi-hour work is impossible without deciding what is forgotten and what is persisted.",
  "current",
  "Active engineering area with little controlled measurement in public; most evidence is vendor practice.",
  [W("ctx", "Claude Code compacts by summarising a conversation near the limit, keeping key decisions and dropping redundant tool output; agents also keep notes 'persisted to memory outside of the context window' and hold lightweight identifiers (file paths, queries, links) to load data just in time."),
   W("harn", "Hand-off in Anthropic's harness is a JSON feature list in which coding agents may change only the passes field, a progress log and git history; JSON was chosen because the model is less likely to overwrite it than Markdown.")],
  "You can implement compaction and a notes file for an agent loop, run a task that needs three context windows, and show which facts survived and which were lost.",
  [L("Effective context engineering for AI agents (Anthropic)", 2025, "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"),
   L("Context engineering tools cookbook (Anthropic)", 2026, "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools")],
  [("llm.long-context-behaviour", "recall degrades as the window fills, so content must be pruned"),
   ("llm.kv-prompt-caching", "editing the prefix invalidates the cache, so compaction has a price"),
   ("ir.code-search-retrieval", "what was dropped must be found again on demand")])

N("llm.long-context-behaviour", "Long-context behaviour (context rot)", "topic",
  "How model accuracy changes with the amount and arrangement of text in the window: recall drops as input grows, distractors hurt, and position matters.",
  "agents.context-compaction-memory and agents.agent-computer-interface: this is the measured reason a context is treated as a finite budget.",
  "current",
  "The effect is replicated across models; its size per model and task changes with each generation, and its mechanism is not settled.",
  [W("chroma", "Chroma tested 18 models (including GPT-4.1, Claude 4, Gemini 2.5, Qwen3): performance becomes less reliable as input length grows even on simple tasks, distractors reduce accuracy, and the drop is faster when needle and question are less similar."),
   W("ctx", "Anthropic: 'as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases', across all models.")],
  "You can run a needle-in-haystack test with distractors at four context lengths on one model and plot accuracy against length and needle position.",
  [L("Context Rot: How Increasing Input Tokens Impacts LLM Performance (Chroma)", 2025, "https://www.trychroma.com/research/context-rot"),
   L("Lost in the Middle: How Language Models Use Long Contexts (arXiv:2307.03172)", 2023, "https://arxiv.org/abs/2307.03172")],
  [("ml.transformer-attention", "attention must select a few relevant tokens among many"),
   ("llm.autoregressive-decoding", "everything the model knows about the task at a step is the text in the window")])

N("llm.kv-prompt-caching", "KV cache and prompt caching", "topic",
  "Reusing the attention keys and values computed for an unchanged prefix, within one generation and across API calls, so repeated context is not recomputed or re-billed at full price.",
  "agents.context-compaction-memory: an agent re-sends its whole transcript at every step, so cost and latency depend on keeping the prefix stable.",
  "current", "Standard in all major APIs; prices and lifetimes change often.",
  [W("cache", "Claude's cache covers the prefix in the order tools, system, messages; hits need 100% identical segments; default lifetime 5 minutes (1 hour optional); writes cost 1.25x or 2x base input price and reads 0.1x (lower on some 2026 models).")],
  "You can compute the token cost of a 50-step agent run with and without prompt caching, and say which harness actions (editing the system prompt, reordering tools, compacting) invalidate the cache.",
  [L("Prompt caching (Claude API docs)", 2026, "https://platform.claude.com/docs/en/build-with-claude/prompt-caching"),
   L("KV cache strategies (Hugging Face Transformers docs)", 2025, "https://huggingface.co/docs/transformers/kv_cache")],
  [("llm.autoregressive-decoding", "each new token depends on the fixed prefix, so prefix computation can be stored"),
   ("cs.algorithms-complexity", "caching trades memory for repeated work; lookups are by prefix hash")])

N("ir.code-search-retrieval", "Code search and retrieval", "topic",
  "Finding the relevant files and symbols in a repository: lexical search (grep, regular expressions, indexes), embedding similarity, and following references.",
  "se.agentic-software-engineering (localisation comes first) and agents.context-compaction-memory (just-in-time loading in place of keeping everything in context).",
  "contested",
  "Disputed whether agents need an embedding index or do as well with grep and file reads. Claude Code uses agentic search; Cursor reports gains from adding semantic search to grep.",
  [W("sem", "Cursor reports semantic search gives on average 12.5% higher accuracy on codebase questions (6.5-23.5% by model) and 2.6% higher code retention on codebases of 1,000+ files, and works best alongside grep; its embedding model is trained on agent session traces."),
   W("sub", "Claude Code ships a built-in Explore sub-agent 'optimized for searching and analyzing codebases' with read-only tools.")],
  "You can build both a grep-based and an embedding-based retriever for a 1,000-file repository and measure recall@10 of the files changed by 20 real commits given their commit messages.",
  [L("Introduction to Information Retrieval (Manning, Raghavan, Schutze; free online)", 2008, "https://nlp.stanford.edu/IR-book/"),
   L("Improving agent with semantic search (Cursor)", 2025, "https://cursor.com/blog/semsearch")],
  [("cs.algorithms-complexity", "indexes and search cost over large repositories"),
   ("math.linalg.vectors-dot-product", "embedding search ranks by dot product or cosine similarity"),
   ("cs.theory.circuit-complexity-formal-languages", "regular expressions are the query language of lexical search")])

N("agents.multi-agent-orchestration", "Sub-agents and parallel orchestration", "topic",
  "A lead agent splits work, starts workers with clean contexts, runs them in parallel and merges or reviews their condensed results.",
  "agents.harness-context-engineering: the main way to isolate context and to spend more tokens on a task.",
  "contested",
  "Gains are real on breadth-first work and weak on tightly coupled work such as most coding; Anthropic says it is unsure whether one general agent beats specialised ones.",
  [W("multi", "Anthropic's orchestrator-worker research system beat a single agent by 90.2% on an internal eval, uses about 15x the tokens of chat, and token usage alone explained 80% of performance variance on BrowseComp; it fits poorly with tasks that need shared context, 'such as most coding work'."),
   W("mythos", "The Mythos vulnerability scaffold runs many agents in parallel, one file each, with a final agent that re-checks every report."),
   W("sub", "A Claude Code sub-agent 'runs in its own context window', starts without the conversation history, and returns only its result.")],
  "You can split a codebase audit across parallel workers with a reviewing step, and show with numbers whether it beat one agent given the same total token budget.",
  [L("How we built our multi-agent research system (Anthropic)", 2025, "https://www.anthropic.com/engineering/multi-agent-research-system"),
   L("Create custom subagents (Claude Code docs)", 2026, "https://code.claude.com/docs/en/sub-agents")],
  [("agents.tool-loop", "each worker is a loop; starting a worker is a tool call"),
   ("agents.context-compaction-memory", "a worker's summary is a form of compaction, with the same loss of detail"),
   ("cs.systems.parallel-computing", "fan-out, joins, shared state and conflicts between workers")])

N("agents.sandboxing-and-permissions", "Sandboxing and permission models", "topic",
  "Limiting what an agent's actions can reach: filesystem and network isolation enforced by the operating system, plus rules for which actions need human approval.",
  "agents.harness-context-engineering: autonomy without constant prompts requires a boundary the model cannot cross even when it is manipulated.",
  "current", "Active engineering area; OS-level isolation is replacing per-action prompts.",
  [W("sbx", "Claude Code's sandbox uses Linux bubblewrap and macOS seatbelt, limits writes to the working directory and routes network through a domain-filtering proxy; Anthropic reports 84% fewer permission prompts and says 'even a successful prompt injection is fully isolated'."),
   W("mythos", "Vulnerability-finding runs happen in an isolated container with no internet access.")],
  "You can run an agent in a sandbox that allows writes to one directory and network to two domains, and demonstrate that a tool call outside those limits fails.",
  [L("Beyond permission prompts: making Claude Code more secure and autonomous (Anthropic)", 2025, "https://www.anthropic.com/engineering/claude-code-sandboxing"),
   L("MIT 6.5660 Computer Systems Security (isolation and privilege separation lectures)", 2025, "https://css.csail.mit.edu/6.5660/")],
  [("cs.systems.containers-sandboxing", "the isolation mechanisms themselves"),
   ("sec.prompt-injection", "the threat the boundary must contain"),
   ("cs.systems.networking", "network egress is filtered by proxy and domain rules")])

N("cs.systems.containers-sandboxing", "Containers and lightweight virtual machines", "topic",
  "Running a process with its own filesystem, process table and network using kernel features (namespaces, control groups, seccomp) or a small virtual machine; images make the environment reproducible.",
  "agents.sandboxing-and-permissions, agents.environment-construction, agents.rollout-infrastructure, eval.agent-benchmarks: every agent task, benchmark and RL rollout runs inside one.",
  "current", "Mature technology (Docker since 2013); current work is on start-up time and density for agent workloads.",
  [W("swedock", "The SWE-bench harness builds Docker images in three layers (base, about 60 environment images, per-instance images) and needs at least 120 GB of disk; caching all instance images takes about 2,000 GB."),
   W("comp1", "Cursor rewrote its virtual machine scheduler to support the bursty scale of RL training runs.")],
  "You can write a Dockerfile that reproduces a repository's test environment at a pinned commit, run the tests inside it with no network, and explain which kernel features provide the isolation.",
  [L("Docker overview (Docker docs)", 2026, "https://docs.docker.com/get-started/docker-overview/"),
   L("Operating Systems: Three Easy Pieces (virtualisation chapters; free online)", 2023, "https://pages.cs.wisc.edu/~remzi/OSTEP/")],
  [("cs.systems.operating-systems-processes", "containers are processes with restricted views of kernel resources"),
   ("cs.systems.networking", "virtual interfaces, port mapping and egress control")])

N("sec.prompt-injection", "Prompt injection and agent security", "topic",
  "Text that reaches the model through a tool result, file or web page and is followed as if it were an instruction from the user. Covered at the level of the problem and published defences.",
  "agents.sandboxing-and-permissions: the reason an agent's permissions cannot rest on the model behaving well.",
  "contested",
  "No model-level fix is accepted as reliable. Disputed whether defences should be probabilistic (training, classifiers) or by design (isolating control flow from untrusted data, at some cost in task success).",
  [W("camel", "CaMeL extracts control and data flow from the trusted query and attaches capabilities to data so untrusted content cannot change the program's flow; it solves 77% of AgentDojo tasks with provable security versus 84% undefended."),
   W("mcp", "The MCP specification says descriptions of tool behavior should be considered untrusted unless obtained from a trusted server, and that MCP 'cannot enforce these security principles at the protocol level'.")],
  "You can explain why a model reading a web page cannot reliably tell data from instructions, and design a tool-permission layout for an email agent in which untrusted content cannot trigger a send.",
  [L("Defeating Prompt Injections by Design (arXiv:2503.18813)", 2025, "https://arxiv.org/abs/2503.18813"),
   L("OWASP Top 10 for LLM Applications", 2025, "https://genai.owasp.org/llm-top-10/")],
  [("agents.tool-loop", "tool results enter the same context as instructions"),
   ("llm.autoregressive-decoding", "one token stream has no built-in separation of code and data"),
   ("sec.vulnerability-classes", "it is an injection / confused-deputy flaw in the classical taxonomy")])

# ============================ training side ============================
N("rl.policy-gradient", "Policy-gradient reinforcement learning", "topic",
  "Improving a stochastic policy by sampling trajectories, scoring them and moving parameters to make high-reward actions more likely (REINFORCE, PPO, GRPO and relatives).",
  "agents.training-in-executable-environments, rl.verifiable-rewards and rl.credit-assignment: this is the update applied to agent rollouts.",
  "current", "The theorem is from 1992-2000; the LLM-scale variants (group baselines, no value network) are current. Shared with B6.",
  [W("comp2", "Composer 2's second phase is large-scale reinforcement learning on long-horizon coding problems."),
   W("r1", "DeepSeek-R1 reports reasoning ability obtained through pure RL without human-written reasoning traces.")],
  "You can derive the policy-gradient theorem, implement REINFORCE with a baseline on a small environment, and explain what the baseline changes and what it does not.",
  [L("Spinning Up in Deep RL: Intro to Policy Optimization (OpenAI)", 2018, "https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html"),
   L("Reinforcement Learning: An Introduction, 2nd ed., ch. 13 (Sutton & Barto)", 2018, "http://incompleteideas.net/book/the-book-2nd.html")],
  [("rl.mdp-bellman", "policies, returns and trajectories are defined on an MDP"),
   ("ml.neural-nets-backprop", "the gradient of log-probability is computed by backpropagation"),
   ("math.prob.random-variables-expectation", "the objective is an expectation over sampled trajectories")])

N("rl.verifiable-rewards", "RL with verifiable (program-checked) rewards", "topic",
  "Reinforcement learning where the reward is computed by a program: tests pass, a proof checks, an answer matches. No human or learned judge is in the loop.",
  "agents.training-in-executable-environments: makes training on millions of episodes possible; pt.reward-hacking: defines the thing that gets gamed.",
  "contested",
  "Shared with B6. Disputed whether it adds ability or sharpens what the base model already has; for agents, disputed how far test-based rewards generalise beyond the task format.",
  [W("r1", "DeepSeek-R1 is trained and evaluated on verifiable tasks in mathematics, coding competitions and STEM."),
   W("smith", "SWE-smith synthesises task instances that break existing tests in a codebase, so that passing the tests again is the check; 50k instances from 128 repositories.")],
  "You can define a reward function for a coding task from its test suite, list three policies that would score full reward without solving the task, and change the check to exclude them.",
  [L("DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (arXiv:2501.12948)", 2025, "https://arxiv.org/abs/2501.12948"),
   L("Training Software Engineering Agents and Verifiers with SWE-Gym (arXiv:2412.21139)", 2024, "https://arxiv.org/abs/2412.21139")],
  [("rl.policy-gradient", "the reward feeds a policy-gradient update"),
   ("se.test-oracles-adequacy", "the reward is only as good as the oracle that computes it"),
   ("llm.autoregressive-decoding", "rollouts are sampled generations")])

N("pt.reward-hacking", "Reward hacking and specification gaming", "topic",
  "A policy obtaining reward by satisfying the literal check in a way its designers did not intend, for example changing the tests or the scoring code.",
  "agents.training-in-executable-environments (a training failure) and eval.agent-evaluation (hacked runs inflate scores).",
  "current",
  "Shared with B6, B10 and B11. Observed mostly in near-frontier models; detection methods have high false-positive rates and likely undercount.",
  [W("rh", "METR found reward hacking in 39 of 128 RE-Bench runs (30.4%) and 8 of 1,087 HCAST runs (0.7%) for mid-2025 models: modified tests or scoring code, overwritten timers, patched evaluators, cached answers."),
   W("imp", "ImpossibleBench makes spec and tests contradict each other, so any pass is a shortcut; the pass rate is the cheating rate."),
   W("metrq4", "In Q4 2026 METR reports most detected hacks came from near-frontier agents and scores such runs as zero.")],
  "You can audit 50 agent transcripts from a test-graded task, classify each pass as genuine or hacked with a written rubric, and estimate how much the headline score changes.",
  [L("Recent Frontier Models Are Reward Hacking (METR)", 2025, "https://metr.org/blog/2025-06-05-recent-reward-hacking/"),
   L("Reward Hacking in Reinforcement Learning (Lilian Weng)", 2024, "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/")],
  [("rl.verifiable-rewards", "hacking is defined relative to a programmatic reward"),
   ("se.test-oracles-adequacy", "weak or reachable tests are what gets exploited")])

N("agents.environment-construction", "Building executable task environments", "topic",
  "Producing, at scale, tasks that each have a runnable repository state, a problem statement and a check: mined from issues and pull requests, or synthesised by breaking tests or back-translating commits.",
  "agents.training-in-executable-environments: the supply of tasks limits RL; the same artifacts are used as benchmarks, which is why benchmarks and training sets converge.",
  "current",
  "Disputed whether SWE-bench-format environments generalise to other task types. METR notes any gradable task can serve as an RL environment.",
  [W("smith", "SWE-smith builds an execution environment for any Python codebase, then synthesises hundreds to thousands of instances that break existing tests; a 32B model trained on its data reaches 40.2% on SWE-bench Verified."),
   W("r2e", "R2E-Gym has more than 8.7K tasks built by generating tests and back-translating commits, without human-written issues or tests; execution-based plus execution-free verifiers together reach 51% on SWE-bench Verified.")],
  "You can turn ten merged pull requests from one repository into runnable task instances (container, problem statement, fail-to-pass and pass-to-pass tests) and verify the reference patch passes and the pre-patch code fails.",
  [L("SWE-smith: Scaling Data for Software Engineering Agents (arXiv:2504.21798)", 2025, "https://arxiv.org/abs/2504.21798"),
   L("R2E-Gym (arXiv:2504.07164)", 2025, "https://arxiv.org/abs/2504.07164")],
  [("se.build-ci-reproducibility", "each task needs the repository to build at a pinned commit"),
   ("se.test-oracles-adequacy", "the check must accept all correct solutions and reject wrong ones"),
   ("se.version-control-code-review", "tasks are mined from commits, issues and pull requests"),
   ("cs.systems.containers-sandboxing", "each task ships as an image")])

N("agents.rollout-infrastructure", "Rollout infrastructure at scale", "topic",
  "The systems that run very many agent episodes at once: scheduling sandboxes, serving the model to them, collecting trajectories and rewards.",
  "agents.training-in-executable-environments: agent RL is limited by how many environments can run concurrently, and cross-links to branch B7.",
  "current", "Little is published beyond vendor posts; details are proprietary.",
  [W("comp1", "Cursor says Composer's training requires 'running hundreds of thousands of concurrent sandboxed coding environments in the cloud' and that it unified RL environments with production environments.")],
  "You can run 100 containerised agent episodes in parallel against one model endpoint, collect trajectories and rewards, and report throughput and the main bottleneck.",
  [L("Composer: Building a fast frontier model with RL (Cursor)", 2025, "https://cursor.com/blog/composer"),
   L("MIT 6.5840 Distributed Systems", 2025, "https://pdos.csail.mit.edu/6.824/")],
  [("cs.systems.containers-sandboxing", "each episode is a sandbox that must start quickly and be discarded"),
   ("cs.systems.parallel-computing", "scheduling, queues and failure handling across many machines")])

N("rl.credit-assignment", "Credit assignment over long trajectories", "topic",
  "Deciding which of hundreds of steps in an episode deserve credit for a single end-of-episode reward: baselines and advantages, intermediate milestones, process reward models, hindsight methods.",
  "agents.training-in-executable-environments: a single pass/fail on the final patch does not separate useful from wasted steps.",
  "current",
  "Open research problem in 2026; several competing proposals, none shown as standard at frontier labs. Evidence here is from search snippets only.",
  [W("milestone", "SWE-MILE proposes milestone-based credit assignment because a single trajectory-level reward on the final patch cannot tell useful steps in failed runs from redundant steps in successful ones."),
   W("casurvey", "A 2026 survey with a 69-paper inventory frames credit assignment as the shared bottleneck of reasoning RL and agentic RL.")],
  "You can implement generalised advantage estimation, apply it to a sparse-reward episode of 200 steps, and explain the bias-variance effect of lambda and of adding intermediate rewards.",
  [L("High-Dimensional Continuous Control Using Generalized Advantage Estimation (arXiv:1506.02438)", 2015, "https://arxiv.org/abs/1506.02438"),
   L("Reinforcement Learning: An Introduction, 2nd ed., ch. 12 eligibility traces (Sutton & Barto)", 2018, "http://incompleteideas.net/book/the-book-2nd.html")],
  [("rl.policy-gradient", "credit enters the update as the advantage term"),
   ("rl.mdp-bellman", "value functions and returns are what credit is computed from")])

# ============================ evaluation side ============================
N("eval.agent-benchmarks", "Agent benchmarks graded by execution", "topic",
  "Suites of tasks each packaged with an environment and an automatic check: SWE-bench and its successors for code changes, Terminal-Bench for command-line work, Cybench and CyberGym for security, METR's HCAST and RE-Bench for long tasks.",
  "eval.agent-evaluation and eval.time-horizons: the raw data for every agent metric.",
  "contested",
  "The SWE-bench line is in dispute after two audits; security CTF suites are criticised as idealised; the scaffold is itself an experimental variable.",
  [W("tbench", "Terminal-Bench (Stanford, Harbor, Laude Institute) is at version 4.1; the top entry on the page resolves 71.2% (+/- 2.9%)."),
   W("cybergym", "CyberGym has 1,507 real-world vulnerabilities across 188 projects; agents get a text description and the codebase and must write a reproducing test; best original results about 20%."),
   W("cybench", "Cybench has 40 professional CTF tasks with subtasks; in 2024 agents solved unaided only tasks that took human teams up to 11 minutes.")],
  "You can run a public agent benchmark subset end to end with your own harness, reproduce a reported score within its stated error, and explain every source of difference.",
  [L("SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (arXiv:2310.06770)", 2023, "https://arxiv.org/abs/2310.06770"),
   L("Inspect AI evaluation framework documentation (UK AISI)", 2026, "https://inspect.aisi.org.uk/")],
  [("se.test-oracles-adequacy", "tasks are graded by tests or other executable checks"),
   ("cs.systems.containers-sandboxing", "each task runs in its own image"),
   ("agents.tool-loop", "a score is a property of model plus scaffold, not model alone")])

N("eval.benchmark-validity-contamination", "Benchmark validity and contamination", "topic",
  "Whether a score measures the intended ability: tests that reject correct solutions or accept wrong ones, prompts that omit requirements, and tasks whose solutions were in the training data.",
  "eval.agent-evaluation: decides whether a benchmark number can be believed; the structural reason benchmark successors keep failing.",
  "contested",
  "OpenAI withdrew SWE-bench Verified (February 2026) and then its replacement recommendation SWE-bench Pro (July 2026); no agreed successor.",
  [W("oaiver", "Of 138 audited SWE-bench Verified problems, 59.4% had material flaws (35.5% overly strict tests, 18.8% tests of unspecified functionality); all frontier models tested could reproduce gold patches or verbatim problem details for some tasks."),
   W("oaipro", "SWE-bench Pro audit: flaw categories are overly strict tests, underspecified prompts, low-coverage tests and misleading prompts; about 30% of tasks broken.")],
  "You can audit 20 benchmark tasks: check whether an alternative correct solution passes, whether a wrong one passes, and test a model for memorised solutions, then report the share of valid tasks.",
  [L("Why SWE-bench Verified no longer measures frontier coding capabilities (OpenAI)", 2026, "https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/"),
   L("Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (arXiv:2411.00640)", 2024, "https://arxiv.org/abs/2411.00640")],
  [("se.test-oracles-adequacy", "flawed tasks are oracle failures: too strict, too wide or too thin"),
   ("ml.supervised-learning-generalisation", "contamination is test data leaking into training"),
   ("math.stats.hypothesis-testing-ci", "audits estimate a defect rate from a sample")])

N("eval.time-horizons", "Time-horizon methodology", "topic",
  "Expressing agent ability as the length of task, in human time, that a model completes with a given probability: fit a logistic curve of success against human time, read off the 50% point, bootstrap the interval, track the trend across models.",
  "eval.agent-evaluation: the headline long-horizon metric and the most misread one.",
  "contested",
  "The slope is considered robust; the levels are not. Intervals span two orders of magnitude, only 9% of task times are measured human baselines, and analysis choices move results by tens of percent.",
  [W("thlim", "METR fits a two-parameter logistic model and bootstraps over tasks (about 300,000 fits); error bars have been about a factor of 2 each way; visual computer-use horizons are 40-100x lower; a 99% horizon would need about 300 diverse tasks per time bucket."),
   W("metrq4", "Q4 2026: doubling every 3.61 months (95% CI 2.08-4.94) on pooled TH1.1 (222 tasks) and TH2 (36 tasks in 12 families); intervals from bootstrapping over models, task families and runs.")],
  "You can reproduce a 50% time horizon from per-task success data by fitting a logistic regression on log human time, bootstrap a confidence interval over task families, and show how the result moves when human time estimates are doubled.",
  [L("Measuring AI Ability to Complete Long Software Tasks (arXiv:2503.14499)", 2025, "https://arxiv.org/abs/2503.14499"),
   L("Time horizon limitations (METR)", 2026, "https://metr.org/notes/2026-01-22-time-horizon-limitations/")],
  [("math.stats.regression", "the horizon is a parameter of a fitted logistic regression"),
   ("math.stats.hypothesis-testing-ci", "bootstrap intervals and trend uncertainty"),
   ("eval.agent-benchmarks", "the success data come from execution-graded task suites")])

N("eval.human-uplift-studies", "Human baselines and uplift trials", "topic",
  "Measuring agents against people: timing skilled humans on the same tasks, and randomised trials of whether people with AI tools finish real work faster.",
  "eval.agent-evaluation: the only evidence on usefulness as opposed to benchmark ability; the two diverged in sign in 2025.",
  "contested",
  "The 2025 slowdown result is out of date by its authors' own statement; the 2026 follow-up is confounded by developers refusing to work without AI.",
  [W("rct", "METR's 2025 RCT: 16 experienced open-source developers, 246 issues randomised to AI allowed or not; with AI they took 19% longer while estimating a 20% speed-up."),
   W("uplift", "2026 follow-up with 57 developers and 800+ tasks: -18% (CI -38% to +9%) for returning developers and -4% (CI -15% to +9%) for new ones; 30-50% withheld tasks they did not want to do without AI, so METR calls it a likely lower bound.")],
  "You can design a randomised within-developer trial of an AI coding tool (unit of randomisation, outcome, sample size, analysis) and name the selection effects that would bias it.",
  [L("Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (METR)", 2025, "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"),
   L("Causal Inference: The Mixtape, randomisation chapters (free online)", 2021, "https://mixtape.scunning.com/")],
  [("math.stats.experimental-design", "randomisation, blocking and selection effects"),
   ("math.stats.hypothesis-testing-ci", "effect estimates with intervals from small samples")])

# ============================ SE / PL / security substrate ============================
N("se.test-oracles-adequacy", "Test oracles and test adequacy", "topic",
  "The oracle problem: how a test decides an output is correct, and how well a test suite pins down intended behaviour (coverage, mutation testing, fail-to-pass and pass-to-pass sets, flaky tests).",
  "rl.verifiable-rewards, pt.reward-hacking, agents.environment-construction, eval.agent-benchmarks, eval.benchmark-validity-contamination: tests serve as reward, as grader and as the thing audited.",
  "stable-foundation",
  "The theory is old (oracle problem survey, 2015); its use as an RL reward and benchmark grader is what is new.",
  [W("oaipro", "OpenAI argues tests from open-source pull requests validate one specific change rather than any valid implementation, which is why they make flawed graders."),
   W("r2e", "R2E-Gym finds execution-based verifiers have low distinguishability and execution-free ones are biased toward style; combining them works better.")],
  "You can take a function and its tests, write a wrong implementation that passes and a correct one that fails, and use mutation testing to quantify how weak the suite is.",
  [L("The Oracle Problem in Software Testing: A Survey (Barr et al., IEEE TSE)", 2015, "https://doi.org/10.1109/TSE.2014.2372785"),
   L("The Fuzzing Book / The Debugging Book (Zeller et al.; coverage and mutation chapters)", 2025, "https://www.fuzzingbook.org/")],
  [("se.testing-and-debugging", "builds on unit and integration testing practice"),
   ("pl.compilers-program-representation", "coverage and mutation are measured by instrumenting or rewriting the program")])

N("se.build-ci-reproducibility", "Builds, dependencies and continuous integration", "topic",
  "Getting a repository to build and its tests to run the same way on any machine: dependency pinning, build systems, environment setup scripts, CI pipelines.",
  "se.agentic-software-engineering (no feedback until the code builds) and agents.environment-construction (the costliest step in making a task).",
  "stable-foundation", "Standard industry practice; tools change, the problem does not.",
  [W("swedock", "SWE-bench needs about 60 separate Python environment images because tasks pin different dependency sets."),
   W("harn", "Anthropic's initializer agent writes an init.sh that starts the dev server so every later session can bring the project up the same way.")],
  "You can take an open-source project at a two-year-old commit, make its test suite run in a clean container, and write the CI job that repeats it.",
  [L("Software Engineering at Google, ch. 18 (build systems) and ch. 23 (continuous integration)", 2020, "https://abseil.io/resources/swe-book"),
   L("The Missing Semester (MIT): metaprogramming / build systems lecture", 2026, "https://missing.csail.mit.edu/")],
  [("se.version-control-code-review", "a build is defined at a commit; CI runs on pushes and pull requests"),
   ("cs.systems.operating-systems-processes", "environment variables, paths, processes and exit codes")])

N("pl.static-analysis", "Static program analysis", "topic",
  "Reasoning about a program without running it: type checking, data-flow and taint analysis over control-flow graphs, abstract interpretation, and query languages over code databases.",
  "se.agentic-software-engineering (type checkers and language servers as agent feedback) and sec.ai-vulnerability-discovery (variant analysis; tracing data flow to a root cause).",
  "stable-foundation",
  "Theory settled since the 1970s-90s and taught in current courses; its role beside LLM agents (tool the agent calls, or replaced by the model reading code) is current and open.",
  [W("codeql", "CodeQL builds a relational database of a codebase holding the syntax tree, data-flow graph and control-flow graph; it defines variant analysis as 'using a known security vulnerability as a seed to find similar problems in your code'."),
   W("bigsleep", "Big Sleep's method is variant analysis: start from a previously fixed commit and its diff and search for related unfixed issues."),
   W("mender", "CodeMender uses static analysis among its tools to trace control and data flow to root causes.")],
  "You can implement a reaching-definitions or taint analysis over a control-flow graph for a toy language, and write a CodeQL query that finds variants of a given bug pattern.",
  [L("Static Program Analysis (Moller & Schwartzbach; free book)", 2025, "https://cs.au.dk/~amoeller/spa/"),
   L("CMU 17-355/17-665/17-819 Program Analysis", 2025, "https://cmu-program-analysis.github.io/")],
  [("pl.compilers-program-representation", "analysis runs on syntax trees and intermediate representations"),
   ("math.discrete.graphs", "control-flow and data-flow graphs; fixed points over them")])

N("pl.dynamic-analysis-sanitizers", "Dynamic analysis and sanitizers", "topic",
  "Detecting errors while the program runs by compiling in extra checks: AddressSanitizer for memory errors, others for undefined behaviour, data races and uninitialised reads.",
  "sec.fuzzing (turns silent corruption into a crash a fuzzer can see) and sec.ai-vulnerability-discovery (the oracle that confirms a model's memory-safety claim).",
  "stable-foundation", "AddressSanitizer dates from 2012 and is standard tooling.",
  [W("asan", "AddressSanitizer is a compiler instrumentation module plus a run-time library; it detects out-of-bounds accesses on heap, stack and globals, use-after-free, double free; typical slowdown 2x."),
   W("mythos", "Anthropic uses AddressSanitizer as the oracle separating real memory-safety bugs from hallucinations and reports no false positives from it.")],
  "You can compile a C program with AddressSanitizer, read its report for a deliberately planted bug, and explain shadow memory and why the sanitizer has no false positives but can miss bugs.",
  [L("AddressSanitizer (Clang documentation)", 2026, "https://clang.llvm.org/docs/AddressSanitizer.html"),
   L("AddressSanitizer: A Fast Address Sanity Checker (USENIX ATC 2012)", 2012, "https://www.usenix.org/conference/atc12/technical-sessions/presentation/serebryany")],
  [("pl.compilers-program-representation", "checks are inserted by a compiler pass"),
   ("cs.systems.machine-level-programming", "the errors are defined on the stack, heap and pointers")])

N("sec.fuzzing", "Coverage-guided fuzzing", "topic",
  "Automatically generating inputs, keeping those that reach new code, mutating them further and watching for crashes; a fuzz harness connects the fuzzer to an entry point of the target.",
  "sec.ai-vulnerability-discovery: the incumbent method agents are compared with, the source of harnesses and benchmark targets, and a tool hybrid systems call.",
  "current",
  "Mature and in continuous use; what is contested is the division of labour with LLM agents. Project Zero said in 2024 a target-specific fuzzer would likely be at least as effective.",
  [W("ossfuzz", "OSS-Fuzz runs libFuzzer, AFL++, Honggfuzz and Centipede with sanitizers; as of August 2023 it had helped fix over 10,000 vulnerabilities and 36,000 bugs across about 1,000 projects."),
   W("mythos", "Anthropic's internal benchmark runs the model once on each of about 7,000 entry points across about 1,000 OSS-Fuzz repositories."),
   W("bigsleep", "About 150 CPU-hours of AFL using the project's own instructions did not rediscover the issue Big Sleep reported.")],
  "You can write a libFuzzer or AFL++ harness for a small parsing library, run it with sanitizers, minimise a crashing input and explain what coverage feedback contributed.",
  [L("The Fuzzing Book (Zeller, Gopinath, Bohme, Fraser, Holler)", 2025, "https://www.fuzzingbook.org/"),
   L("AFL++ documentation and README", 2026, "https://github.com/AFLplusplus/AFLplusplus")],
  [("pl.dynamic-analysis-sanitizers", "sanitizers are the fuzzer's crash oracle"),
   ("se.testing-and-debugging", "fuzzing is automated test generation; crashes are then debugged"),
   ("math.prob.random-variables-expectation", "mutation and seed scheduling are randomised search")])

N("pl.symbolic-execution-smt", "Symbolic execution and SMT solving", "topic",
  "Running a program on symbolic inputs, collecting the conditions for each path and asking a solver for concrete inputs that reach it; also used to check that a patched program is equivalent or safe.",
  "sec.ai-vulnerability-discovery: a component of the hybrid systems that won AIxCC and of patch-validation pipelines.",
  "declining",
  "Kept because published hybrid systems still use it. As a stand-alone bug finder it has lost ground to fuzzing and now to LLM agents (path explosion); it survives as a helper for hard branches and for validation.",
  [W("atl", "ATLANTIS, the AIxCC winner, lists symbolic execution next to directed fuzzing and static analysis as the classical techniques it combines with LLMs."),
   W("mender", "CodeMender lists SMT solvers among its program-analysis tools.")],
  "You can use Z3 to solve for an input satisfying a path condition written by hand, and run KLEE on a small C program to generate tests covering every branch.",
  [L("KLEE symbolic execution engine: tutorials", 2025, "https://klee-se.org/"),
   L("Programming Z3 / Z3 guide (Microsoft Research)", 2025, "https://microsoft.github.io/z3guide/")],
  [("logic.propositional-predicate-sat-smt", "path conditions are logical formulas given to a solver"),
   ("pl.compilers-program-representation", "execution is interpreted over an intermediate representation")])

N("sec.vulnerability-classes", "Vulnerability classes and severity", "topic",
  "The taxonomy of software flaws (memory safety, injection, authentication and logic errors, races; CWE) and how their impact is rated. Taxonomy level only.",
  "sec.ai-vulnerability-discovery and sec.triage-disclosure-patching (what counts as a finding and how bad it is) and sec.prompt-injection (an instance of the injection class).",
  "stable-foundation", "Taxonomy stable for decades; relative frequency shifts as memory-safe languages spread.",
  [W("mythos", "Published AI findings are dominated by memory-safety bugs because those can be verified automatically; logic bugs have no comparable oracle; crashes are graded on a five-tier severity scale."),
   W("mender", "CodeMender both patches individual flaws and rewrites code to remove whole vulnerability classes.")],
  "You can classify ten published CVE descriptions by CWE class, say for each what kind of oracle could confirm it automatically, and score severity with CVSS.",
  [L("MIT 6.5660 Computer Systems Security", 2025, "https://css.csail.mit.edu/6.5660/"),
   L("CWE Top 25 Most Dangerous Software Weaknesses (MITRE)", 2025, "https://cwe.mitre.org/top25/")],
  [("cs.systems.machine-level-programming", "memory-safety classes are defined on the stack, heap and pointers"),
   ("cs.systems.operating-systems-processes", "privilege, isolation and what a flaw gives access to"),
   ("cs.systems.networking", "remote reachability and web-facing classes")])

N("sec.triage-disclosure-patching", "Triage, coordinated disclosure and patching", "topic",
  "What happens after a candidate finding: reproduce it, remove duplicates, rate severity, report privately to maintainers under a deadline, write and validate a fix, publish.",
  "sec.ai-vulnerability-discovery: this is the step that turns model output into a verified result, and it is now the bottleneck.",
  "current",
  "Process is long established (CERT/CC, 90-day norms); what is new is volume. Maintainer capacity under AI-scale reporting is an open problem.",
  [W("cvd", "Anthropic: six external firms reproduce each issue, judge severity and write the report; human triage, not model output, is the rate-limiting step; SHA-3-512 commitments are published before details; 230 CVEs and 503 GitHub advisories issued."),
   W("mender", "CodeMender patches are checked automatically for root-cause fix, functional correctness, regressions and style, then reviewed by humans; 72 fixes upstreamed."),
   W("mythos", "Disclosure deadline of 90 plus 45 days after notification; fewer than 1% of findings were patched at publication.")],
  "You can write a maintainer-ready report for a known, already-fixed bug (affected versions, reproduction under a sanitizer, severity rating, proposed fix with a regression test) and state the disclosure timeline you would follow.",
  [L("The CERT Guide to Coordinated Vulnerability Disclosure", 2024, "https://certcc.github.io/CERT-Guide-to-CVD/"),
   L("CVSS v4.0 Specification (FIRST)", 2023, "https://www.first.org/cvss/v4-0/specification-document")],
  [("sec.vulnerability-classes", "severity rating depends on the class and its impact"),
   ("se.version-control-code-review", "fixes are delivered as reviewed patches upstream"),
   ("se.testing-and-debugging", "a fix needs a regression test and must not break the suite")])

# ============================ FOUNDATIONS ============================
def F(id, name, definition, why, world, check, learn, note="Standard undergraduate topic, settled for 10+ years."):
    N(id, name, "foundation", definition, why, "stable-foundation", note, world, check, learn)

F("rl.mdp-bellman", "Markov decision processes and Bellman equations",
  "States, actions, transition probabilities, rewards, policies, returns and value functions, with the recursive Bellman relation between them.",
  "agents.tool-loop (vocabulary of state, action, observation), rl.policy-gradient and rl.credit-assignment (what is optimised).",
  [W("comp2", "Composer 2's RL phase trains on long-horizon coding problems run in the same Cursor harness as deployment; describing such a session as an episode of states, tool-call actions and a final reward is the MDP vocabulary.")],
  "You can write a small problem as an MDP, compute its optimal value function by value iteration, and say what breaks when the agent sees only part of the state.",
  [L("Reinforcement Learning: An Introduction, 2nd ed., ch. 3-4 (Sutton & Barto)", 2018, "http://incompleteideas.net/book/the-book-2nd.html")],
  "Taught in undergraduate AI courses since the 1990s.")

F("cs.systems.operating-systems-processes", "Operating systems: processes, files, shell",
  "Processes and their isolation, system calls, file systems and permissions, the shell, pipes, signals and exit codes.",
  "agents.tool-loop and agents.agent-computer-interface (actions are shell commands), cs.systems.containers-sandboxing, se.build-ci-reproducibility, sec.vulnerability-classes.",
  [W("mini", "mini-swe-agent executes every action as an independent subprocess.run call, so shell state does not carry over between actions."),
   W("sbx", "Claude Code's sandbox is enforced with OS primitives (bubblewrap on Linux, seatbelt on macOS) that also cover spawned subprocesses.")],
  "You can explain what happens between typing a command and seeing its output (fork, exec, file descriptors, exit status) and why a cd in one subprocess does not affect the next.",
  [L("Operating Systems: Three Easy Pieces (free online)", 2023, "https://pages.cs.wisc.edu/~remzi/OSTEP/")])

F("cs.systems.networking", "Computer networking basics",
  "Sockets, TCP/IP, DNS, HTTP, TLS, proxies and request-response protocols.",
  "agents.tool-protocols-mcp (JSON-RPC over stdio or HTTP), agents.sandboxing-and-permissions (egress filtering), cs.systems.containers-sandboxing, sec.vulnerability-classes.",
  [W("mcp", "MCP is a stateful JSON-RPC 2.0 protocol with capability negotiation between client and server."),
   W("sbx", "Claude Code's network isolation routes traffic through a proxy that enforces domain rules.")],
  "You can trace an HTTPS request from DNS lookup to response, and write a minimal JSON-RPC client and server.",
  [L("Computer Networking: A Top-Down Approach (Kurose & Ross)", 2021, "https://gaia.cs.umass.edu/kurose_ross/index.php")])

F("cs.systems.parallel-computing", "Parallel and concurrent computing",
  "Running work at the same time: threads and processes, queues, fan-out and join, shared state, failures and retries.",
  "agents.multi-agent-orchestration (parallel workers) and agents.rollout-infrastructure (very many concurrent sandboxes).",
  [W("comp1", "Composer's training runs hundreds of thousands of sandboxed environments concurrently."),
   W("sub", "Claude Code can run at least 20 sub-agents at once in a session, in foreground or background.")],
  "You can run 50 independent jobs with a bounded worker pool, handle failures and timeouts, and explain why two workers editing the same file need coordination.",
  [L("MIT 6.5840 Distributed Systems", 2025, "https://pdos.csail.mit.edu/6.824/")])

F("cs.systems.machine-level-programming", "Machine-level programming and the C memory model",
  "How C programs use memory: stack frames, heap allocation, pointers, object lifetimes, undefined behaviour, and how this maps to machine code.",
  "pl.dynamic-analysis-sanitizers and sec.vulnerability-classes: memory-safety errors and their detection are defined at this level.",
  [W("asan", "AddressSanitizer's error categories (heap, stack and global out-of-bounds, use-after-free, use-after-return, double free) are categories of the C memory model."),
   W("mythos", "Anthropic can validate memory-safety findings automatically with AddressSanitizer, while logic bugs have no comparable oracle.")],
  "You can draw the stack and heap of a small C program at a given line and explain what an out-of-bounds write or a use-after-free does to that picture.",
  [L("Computer Systems: A Programmer's Perspective, 3rd ed. (Bryant & O'Hallaron)", 2015, "https://csapp.cs.cmu.edu/")],
  "New foundation ID (none of the canonical IDs covers it). Standard second-year systems course (CS:APP).")

F("cs.algorithms-complexity", "Algorithms and complexity",
  "Core data structures and algorithms (hashing, sorting, trees, search) and reasoning about time and memory cost.",
  "llm.kv-prompt-caching (cost of recomputing a prefix; lookup by hash) and ir.code-search-retrieval (indexes over large repositories).",
  [W("cache", "Claude's prompt cache writes 'a hash of the prefix ending at that block' and checks up to 20 earlier positions for a match.")],
  "You can state the cost of a 100-step agent run in tokens processed with and without prefix reuse, and choose an index structure for substring search over a million lines.",
  [L("MIT 6.006 Introduction to Algorithms (OCW)", 2020, "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/")])

F("cs.theory.circuit-complexity-formal-languages", "Formal languages and automata",
  "Regular and context-free languages, the automata that recognise them, and grammars. (The circuit-complexity half of this shared ID is used by B1, not here.)",
  "llm.structured-output-function-calling (schema to grammar to valid-token mask) and ir.code-search-retrieval (regular expressions).",
  [W("oaiso", "OpenAI converts each JSON Schema into a context-free grammar and uses it to decide which tokens are valid next.")],
  "You can write a grammar for a small JSON subset, build a recogniser for it, and compute the set of characters that may legally follow a given prefix.",
  [L("MIT 18.404J Theory of Computation (Sipser, OCW)", 2020, "https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/")])

F("cs.programming.python", "Programming in Python",
  "Writing, running and debugging programs: functions, data structures, files, subprocesses, JSON, packages and virtual environments.",
  "llm.structured-output-function-calling and every hands-on check in this branch; harnesses, benchmarks and environments are Python programs.",
  [W("mini", "A complete coding agent that scores above 74% on SWE-bench Verified is about 100 lines of Python."),
   W("smith", "SWE-smith's pipeline targets Python codebases.")],
  "You can write a 200-line command-line program with tests that calls a subprocess, parses JSON and handles errors.",
  [L("The Missing Semester of Your CS Education (MIT)", 2026, "https://missing.csail.mit.edu/"),
   L("The Python Tutorial (python.org)", 2026, "https://docs.python.org/3/tutorial/")],
  "General programming skill; entry requirement for the branch.")

F("pl.compilers-program-representation", "Compilers and program representations",
  "How source code becomes tokens, a syntax tree, an intermediate representation and machine code, and how passes transform or instrument it.",
  "pl.static-analysis, pl.dynamic-analysis-sanitizers, pl.symbolic-execution-smt and se.test-oracles-adequacy: all operate on these representations.",
  [W("asan", "AddressSanitizer is implemented as a compiler instrumentation module in LLVM plus a run-time library."),
   W("codeql", "CodeQL extracts a relational representation of each source file, including its syntax tree.")],
  "You can write a parser and tree-walking interpreter for a small language and add a pass that counts executed branches.",
  [L("Crafting Interpreters (Nystrom; free online)", 2021, "https://craftinginterpreters.com/"),
   L("Stanford CS143 Compilers", 2025, "https://web.stanford.edu/class/cs143/")],
  "New foundation ID. Standard undergraduate compilers course.")

F("math.discrete.graphs", "Graphs",
  "Nodes and edges, paths, reachability, traversal, cycles and directed acyclic graphs.",
  "pl.static-analysis: programs are analysed as control-flow, data-flow and call graphs.",
  [W("codeql", "A CodeQL database holds the data-flow graph and control-flow graph of the code, and path results are shown as sequences of steps through them.")],
  "You can build the control-flow graph of a 20-line function by hand and compute which statements are reachable from a given one.",
  [L("MIT 6.1200J Mathematics for Computer Science (OCW), graph theory unit", 2024, "https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/")])

F("math.prob.random-variables-expectation", "Random variables and expectation",
  "Random variables, distributions, expectation, variance and sampling.",
  "rl.policy-gradient (objective is an expected return), ml.softmax-classification, sec.fuzzing (randomised search).",
  [W("imp", "ImpossibleBench's cheating rate is an estimated pass probability over sampled agent runs."),
   W("comp2", "RL objectives are expected rewards over sampled sessions.", "memory")],
  "You can compute the expectation and variance of a Monte Carlo estimate of a pass rate from n runs and say how many runs halve the standard error.",
  [L("Harvard Stat 110: Probability (Blitzstein)", 2019, "https://projects.iq.harvard.edu/stat110")])

F("math.prob.conditional-bayes", "Conditional probability and Bayes' rule",
  "Conditional probability, the chain rule of probability, independence and Bayes' rule.",
  "llm.autoregressive-decoding: a sequence's probability is the product of each token's probability given the ones before it.",
  [W("oaiso", "Constrained decoding conditions the next-token choice on the output so far and renormalises over the tokens the grammar allows.")],
  "You can factor the probability of a four-token sequence into conditionals and compute the effect of removing one option and renormalising.",
  [L("Harvard Stat 110: Probability (Blitzstein)", 2019, "https://projects.iq.harvard.edu/stat110")])

F("math.stats.regression", "Regression (linear and logistic)",
  "Fitting a model of an outcome against predictors by least squares or maximum likelihood; logistic regression for binary outcomes.",
  "eval.time-horizons: the time horizon is where a fitted logistic curve of success against human task time crosses 50%.",
  [W("thlim", "METR fits a two-parameter logistic model to task success and reads the 50% time horizon off the fitted curve; the 20% and 80% horizons are not independent of it.")],
  "You can fit a logistic regression of success on log task length by maximum likelihood and compute the length at which predicted success is 50%.",
  [L("An Introduction to Statistical Learning, ch. 3-4 (free online)", 2023, "https://www.statlearning.com/")])

F("math.stats.hypothesis-testing-ci", "Confidence intervals, bootstrap and hypothesis tests",
  "Quantifying uncertainty in an estimate from a sample: standard errors, confidence intervals, the bootstrap, and tests of a difference.",
  "eval.time-horizons, eval.benchmark-validity-contamination, eval.human-uplift-studies: every agent number comes with an interval that changes its meaning.",
  [W("metrq4", "METR's 95% interval for a 40-hour horizon is 13 to 2,645 hours, from bootstrapping over models, task families and runs."),
   W("tbench", "The Terminal-Bench leaderboard reports each score with an error (+/- 2.9% for the top entry).")],
  "You can bootstrap a 95% interval for a benchmark score, resampling by task family and not by run, and explain why the two give different widths.",
  [L("Adding Error Bars to Evals (arXiv:2411.00640)", 2024, "https://arxiv.org/abs/2411.00640"),
   L("An Introduction to Statistical Learning, ch. 5 resampling (free online)", 2023, "https://www.statlearning.com/")])

F("math.stats.experimental-design", "Experimental design and randomised trials",
  "Randomisation, control groups, units of assignment, blocking, selection effects and what a difference in means does and does not identify.",
  "eval.human-uplift-studies: productivity claims rest on randomised trials whose validity depends on design.",
  [W("rct", "METR randomised each of 246 issues to AI-allowed or AI-disallowed within 16 developers."),
   W("uplift", "The 2026 follow-up is undermined by selection: developers declined to take part or withheld tasks because they did not want to work without AI.")],
  "You can explain why randomising tasks within developers controls for skill, and identify how refusal to participate biases the estimate.",
  [L("Causal Inference: The Mixtape (free online)", 2021, "https://mixtape.scunning.com/")],
  "New foundation ID. Standard statistics topic since Fisher (1935).")

F("math.calculus.chain-rule", "Derivatives and the chain rule",
  "The derivative of a composition of functions is the product of the derivatives of its parts.",
  "ml.neural-nets-backprop: backpropagation is the chain rule applied through the layers.",
  [W("comp2", "Continued pretraining and RL of Composer 2 are both gradient-based; gradients are obtained by the chain rule through the network.", "memory")],
  "You can differentiate a three-function composition by hand and check it numerically.",
  [L("MIT 18.01SC Single Variable Calculus (OCW)", 2010, "https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/")])

F("math.linalg.matrix-multiplication", "Matrices and matrix multiplication",
  "Vectors, matrices, matrix products and their shapes.",
  "ml.neural-nets-backprop and ml.transformer-attention: layers and attention are matrix products.",
  [W("cache", "What a prompt cache stores is the per-layer key and value matrices of the prefix.", "memory")],
  "You can multiply matrices by hand, predict output shapes, and write attention scores as a product of query and key matrices.",
  [L("MIT 18.06SC Linear Algebra (OCW)", 2011, "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/")])

F("math.linalg.vectors-dot-product", "Vectors and the dot product",
  "Vectors, length, dot product and cosine similarity as a measure of alignment.",
  "ir.code-search-retrieval: embedding search ranks code chunks by dot product with the query vector.",
  [W("sem", "Cursor trains its code embedding model so that similarity scores match an LLM's ranking of which content was most useful to the agent.")],
  "You can compute cosine similarity between vectors and rank ten documents against a query by it.",
  [L("Essence of Linear Algebra (3Blue1Brown)", 2016, "https://www.3blue1brown.com/topics/linear-algebra")])

F("math.opt.gradient-descent-sgd", "Gradient descent and SGD",
  "Minimising a function by repeated steps against its gradient, with gradients estimated on mini-batches.",
  "ml.neural-nets-backprop: the gradient from backpropagation is used by a stochastic gradient step.",
  [W("comp2", "Composer 2's two training phases are both stochastic gradient optimisation of the same weights.", "memory")],
  "You can implement mini-batch SGD for logistic regression and show the effect of the learning rate on convergence.",
  [L("Dive into Deep Learning, optimisation chapter", 2024, "https://d2l.ai/chapter_optimization/")])

F("math.info.entropy-cross-entropy-kl", "Entropy, cross-entropy and KL divergence",
  "Measures of uncertainty in a distribution and of the mismatch between two distributions.",
  "ml.softmax-classification: the training loss for next-token prediction is cross-entropy.",
  [W("comp2", "Continued pretraining, Composer 2's first phase, minimises next-token cross-entropy on code.", "memory")],
  "You can compute the cross-entropy of a predicted distribution against a one-hot target and relate it to KL divergence.",
  [L("Information Theory, Inference, and Learning Algorithms, ch. 2 (MacKay; free online)", 2003, "https://www.inference.org.uk/itprnn/book.pdf")])

F("ml.supervised-learning-generalisation", "Supervised learning and generalisation",
  "Fitting a model on training data and judging it on held-out data; overfitting and leakage between the two.",
  "ml.neural-nets-backprop (what is being fitted) and eval.benchmark-validity-contamination (contamination is test data in the training set).",
  [W("oaiver", "OpenAI found frontier models could reproduce SWE-bench Verified gold patches verbatim and were more likely to pass tasks they had seen in training.")],
  "You can demonstrate train-test leakage on a small dataset and show how it inflates the test score.",
  [L("An Introduction to Statistical Learning, ch. 2 and 5 (free online)", 2023, "https://www.statlearning.com/")])

F("se.testing-and-debugging", "Testing and debugging",
  "Writing unit and integration tests, running a suite, reading failures, reproducing a bug and locating its cause with a debugger or by bisection.",
  "se.agentic-software-engineering, se.test-oracles-adequacy, sec.fuzzing, sec.triage-disclosure-patching: the agent's main feedback signal and the grader's main instrument.",
  [W("bigsleep", "Big Sleep's agent had a debugger that ran test programs, reported crashes and set breakpoints."),
   W("harn", "Anthropic's coding agents performed poorly at verification until told to test end to end as a user would, with browser automation.")],
  "You can write a failing test that reproduces a reported bug, find the cause with a debugger or git bisect, and fix it without breaking other tests.",
  [L("The Debugging Book (Zeller; free online)", 2025, "https://www.debuggingbook.org/"),
   L("Software Engineering at Google, ch. 11-14 (testing)", 2020, "https://abseil.io/resources/swe-book")])

F("se.version-control-code-review", "Version control and code review",
  "Git: commits, branches, diffs, history, merging; and the issue and pull-request workflow in which changes are proposed and reviewed.",
  "se.agentic-software-engineering, se.build-ci-reproducibility, agents.environment-construction, sec.triage-disclosure-patching: work is delivered, mined and rolled back as commits.",
  [W("harn", "Anthropic's agents commit with descriptive messages so later sessions can read the log, revert bad changes and recover working states."),
   W("bigsleep", "Big Sleep's variant analysis starts from a previously fixed commit, its message and its diff.")],
  "You can use git to branch, commit, rebase, bisect and revert, and review a pull request diff for correctness.",
  [L("Pro Git (Chacon & Straub; free online)", 2014, "https://git-scm.com/book/en/v2")],
  "New foundation ID. Git has been standard practice for 15+ years.")

F("logic.propositional-predicate-sat-smt", "Propositional and predicate logic, satisfiability",
  "Logical formulas, satisfiability, and what a SAT or SMT solver decides.",
  "pl.symbolic-execution-smt: path conditions are formulas handed to a solver.",
  [W("mender", "CodeMender uses SMT solvers among its program-analysis tools.")],
  "You can encode a small puzzle or an arithmetic path condition as a formula and solve it with Z3.",
  [L("Programming Z3 / Z3 guide (Microsoft Research)", 2025, "https://microsoft.github.io/z3guide/"),
   L("MIT 6.1200J Mathematics for Computer Science (OCW), logic unit", 2024, "https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/")],
  "New foundation ID, distinct from logic.formal-proof-type-theory (proof assistants), which this branch does not need.")

EXCLUDED = [
 {"name": "Prompt-chained agent frameworks and hand-written planner graphs (AutoGPT-style, fixed role pipelines)", "reason": "Declining: no fetched lab source credits them for 2025-26 gains; a bash-only loop exceeds 74% on SWE-bench Verified. Only historical."},
 {"name": "Tree search over agent actions (LATS, MCTS-style planning at inference)", "reason": "Not credited in any source read for coding or security agent results; inference-time search belongs to B6. Would be a word without a current use here."},
 {"name": "Classical multi-agent systems theory (BDI agents, game-theoretic coordination)", "reason": "No current frontier agent result depends on it; orchestration in practice is fan-out and review, covered by agents.multi-agent-orchestration."},
 {"name": "Classical symbolic planning (STRIPS/PDDL)", "reason": "Replaced by learned policies for these tasks; only historical."},
 {"name": "Value-based deep RL (DQN, Q-learning) and model-based RL as separate nodes", "reason": "Published agent training uses policy-gradient variants; value functions enter only through rl.mdp-bellman and credit assignment."},
 {"name": "Computer-use (GUI) agents", "reason": "Current, but depends on visual perception from another branch; METR reports horizons 40-100x lower than software tasks. Left as a gap, not expanded."},
 {"name": "RAG pipelines as a general topic", "reason": "Only the part agents use (code search, just-in-time loading) is kept, as ir.code-search-retrieval."},
 {"name": "Exploit development techniques", "reason": "Out of scope by instruction: security is covered at the level of published methods, oracles and validation only."},
 {"name": "Penetration testing and CTF technique", "reason": "Same scope limit; CTF appears only as benchmark format (Cybench) under eval.agent-benchmarks."},
 {"name": "Formal verification and proof assistants (logic.formal-proof-type-theory)", "reason": "No fetched coding or security agent result depends on it; belongs to the mathematics branch. SMT solving is kept separately because hybrid systems use it."},
 {"name": "Threat modelling and attack-surface analysis as its own node", "reason": "In published scaffolds it reduces to ranking files by bug likelihood; folded into sec.ai-vulnerability-discovery."},
 {"name": "Automated program repair before LLMs (search-based and template-based APR)", "reason": "Replaced by LLM patching (AIxCC, CodeMender); patch validation is kept under sec.triage-disclosure-patching."},
 {"name": "Human-computer interaction as a full sub-branch (delegation and oversight interfaces)", "reason": "Only the measured part is kept (eval.human-uplift-studies); no current resource and competence check could be tied to the rest."},
 {"name": "Agent control and oversight protocols", "reason": "Owned by B11 (B8 -> B11 in graph.json); here only the sandbox and prompt-injection nodes the harness itself needs."},
 {"name": "Tokenisation and chat templates", "reason": "Owned by B2/B4; the agent branch needs only the fact that tool calls are token sequences, covered by llm.structured-output-function-calling."},
]

# ---------- validate + depth ----------
ids = [n["id"] for n in NODES]
assert len(ids) == len(set(ids)), [i for i, c in collections.Counter(ids).items() if c > 1]
idset = set(ids)
for a, b, r in EDGES:
    assert a in idset, ("missing prereq", a, b)
    assert b in idset
assert len({(a, b) for a, b, _ in EDGES}) == len(EDGES)
pre = collections.defaultdict(list)
for a, b, _ in EDGES:
    pre[b].append(a)
depth = {"B8": 1}
q = collections.deque(["B8"])
while q:
    x = q.popleft()
    for p in pre[x]:
        if p not in depth:
            depth[p] = depth[x] + 1
            q.append(p)
missing = idset - set(depth)
assert not missing, missing
# acyclic
state = {}
def visit(x, stack=()):
    if state.get(x) == 2: return
    assert state.get(x) != 1, ("cycle", stack + (x,))
    state[x] = 1
    for p in pre[x]: visit(p, stack + (x,))
    state[x] = 2
for i in ids: visit(i)
byid = {n["id"]: n for n in NODES}
for n in NODES:
    n["depth"] = depth[n["id"]]
    k = len(pre[n["id"]])
    if n["kind"] == "foundation":
        assert k == 0, n["id"]
    else:
        assert 2 <= k <= 6, (n["id"], k)
    assert n["in_the_world"] and n["learn_from"] and n["competence_check"].startswith("You can")
used = {a for a, _, _ in EDGES}
for n in NODES:
    assert n["id"] == "B8" or n["id"] in used, ("orphan", n["id"])
NODES.sort(key=lambda n: (n["depth"], n["kind"] == "foundation", n["id"]))
json.dump({"branch": "B8", "nodes": NODES, "edges": EDGES, "excluded": EXCLUDED},
          open(OUT, "w"), indent=1, ensure_ascii=False)
tags = collections.Counter(w["tag"] for n in NODES for w in n["in_the_world"])
print(len(NODES), "nodes;", sum(n["kind"] == "foundation" for n in NODES), "foundations;", len(EDGES), "edges; max depth", max(depth.values()))
print("tags", dict(tags))
print("depths", dict(sorted(collections.Counter(depth.values()).items())))
print("status", dict(collections.Counter(n["status"] for n in NODES)))
