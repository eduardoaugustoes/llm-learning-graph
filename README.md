# LLM learning graph

Prerequisite graph for one goal: **deep understanding of LLMs** (how they work inside, not only how to use them).
Starting point: Joel Grus, *Data Science do Zero*, 2nd ed. (Alta Books, 2021).

- `graph.json` is the source of truth. Edges are `[prerequisite, dependent]`. The graph is a DAG, not a tree: one node can feed many.
- `python3 stats.py` prints levels, shared nodes, book coverage per node, chapter usage and gaps.
- Each expansion is one entry in `iterations` and one git commit, so `git log -p graph.json` shows how the graph grew.

## Decisions so far

1. The book was first split into direct and side chapters, then into four tiers: Core, Foundation, Harvest one idea, Dated/off-goal.
   Ch 16 (logistic regression) moved to Core because it leads to softmax and cross-entropy; ch 17 matters for entropy.
2. Dated/off-goal chapters (9 Getting Data, 22 Network Analysis, 24 SQL, 25 MapReduce) are excluded from the graph.
3. Level 1 (iteration 1, model claude-fable-5-2): eight direct prerequisites, N1–N8.
   The book feeds N1, N3, N4 and N5 partly. N6 (transformer), N7 (training at scale) and N8 (behaviour and interpretability) are not covered at all.
4. Chapter contents come from the model's memory of the 2nd edition and have not been checked against a copy (unverified).

## Open

- Expansion order proposed by Fable: N4, N3, N1, then N6. The learner decides.
- `candidates` lists nodes expected at level 2 (softmax, dot product, conditional probability and logs, chain rule).
