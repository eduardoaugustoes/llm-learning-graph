# Brief: recursive expansion of one level-1 branch down to its foundations

You expand ONE branch of the graph rooted at "Deep understanding of frontier LLMs" (late 2026).
The 11 branches and their sources are in ~/llm-learning-graph/graph.json and
~/llm-learning-graph/reports/Frontier LLM science branches.md. Read both first, and the
research note(s) for your branch in ~/llm-learning-graph/research_notes/Frontier LLM science branches/.

## The task

Starting from your branch (level 1), find its direct prerequisites (level 2), then theirs (level 3), and so on,
until every path ends in a FOUNDATION node. The structure is a DAG: a node may have several prerequisites and
may be a prerequisite of several nodes. Use web search and read sources; prefer 2023–2026 material
(papers, lab technical reports, current course syllabi, textbooks still in use).

## What a node must have (otherwise cut it)

Every node must be actionable and happening in the world, not just a word:
- `in_the_world`: at least one concrete, current use, e.g. "DeepSeek-V3 trains GEMMs in FP8 with tile-wise scaling",
  with source title, year, URL and a tag: `fetched` (you read the page), `snippet` (search result only), `memory`.
  Foundations count too: cite where a current frontier system relies on them.
- `competence_check`: one sentence, "You can ..." — a task that proves understanding
  (e.g. "derive the gradient of softmax cross-entropy and implement it without autograd").
- `learn_from`: 1–2 current resources (course, book chapter, paper, lecture) with URL.
- `status`: `current` (active area), `stable-foundation` (settled, taught for 10+ years, still used),
  `contested` (say what is disputed), or `declining` (kept only if a parent truly needs it; name that parent and the step that uses it).
- `needed_by`: the dependent node that needs it and the concrete mechanism it uses.

Outdated material: do not include it as a prerequisite unless a current node genuinely depends on it.
List what you dropped in `excluded` with what replaced it or its status (e.g. "LSTMs: replaced by attention; only historical").

## When to stop (foundation)

A node is a FOUNDATION (`kind: "foundation"`, no further prerequisites) when it is a standard undergraduate
topic in mathematics, statistics, computer science, physics or engineering, settled for 10+ years, whose own
prerequisites are only general schooling (school algebra, basic programming). Stop there. Keep each node to
2–6 prerequisites; prefer depth over sprawl. A branch typically yields 25–60 nodes.

## Shared IDs (so branches can be merged)

IDs are lowercase dotted kebab-case with a domain prefix. REUSE these canonical IDs whenever the concept matches;
add new ones in the same style only when none fits:

math.linalg.vectors-dot-product, math.linalg.matrix-multiplication, math.linalg.norms-projections,
math.linalg.eigen-svd, math.calculus.derivatives, math.calculus.chain-rule, math.calculus.multivariable-gradients,
math.calculus.jacobians, math.prob.random-variables-expectation, math.prob.conditional-bayes,
math.prob.distributions, math.stats.estimation-mle, math.stats.hypothesis-testing-ci, math.stats.regression,
math.info.entropy-cross-entropy-kl, math.opt.convex-basics, math.opt.gradient-descent-sgd,
math.numerics.floating-point, math.discrete.graphs, cs.algorithms-complexity,
cs.theory.circuit-complexity-formal-languages, cs.programming.python, cs.programming.pytorch-autodiff,
cs.systems.memory-hierarchy, cs.systems.parallel-computing, cs.systems.networking,
cs.systems.operating-systems-processes, ml.supervised-learning-generalisation, ml.neural-nets-backprop,
ml.softmax-classification, rl.mdp-bellman, rl.policy-gradient, se.testing-and-debugging,
sec.vulnerability-classes, logic.formal-proof-type-theory

Your branch node itself uses its graph id (e.g. "B6"). Level-2 candidates already listed for your branch in
graph.json are a starting point, not a constraint: keep, merge, drop or add, each with its evidence.

## Output (write early, update as you go — if you are interrupted, the file must still be valid)

1. `subgraph_<B#>.json`:
```json
{"branch": "B6",
 "nodes": [{"id": "...", "name": "...", "kind": "topic|foundation", "depth": 2,
            "definition": "...", "needed_by": "...", "status": "current|stable-foundation|contested|declining",
            "status_note": "...",
            "in_the_world": [{"claim": "...", "title": "...", "year": 2025, "url": "...", "tag": "fetched|snippet|memory"}],
            "competence_check": "You can ...",
            "learn_from": [{"title": "...", "year": 2025, "url": "..."}]}],
 "edges": [["prerequisite-id", "dependent-id", "link"]],
 "excluded": [{"name": "...", "replaced_by_or_status": "..."}]}
```
   `depth` = shortest distance from your branch node (branch = 1). Edges go prerequisite -> dependent; `link` names what the dependent uses from the prerequisite.
2. `notes_<B#>.md`: short narrative — how the branch decomposes, the key sources, what is contested, gaps.

Both files go in ~/llm-learning-graph/research_notes/Recursive expansion/.
Create no other files there. Temporary files only in <scratchpad>/<B#>/ .
Never use rm — discard with `mv … ~/.Trash/`.
