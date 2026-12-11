# LLM learning graph

Prerequisite graph for one goal: **deep understanding of LLMs** (how they work inside, not only how to use them).
Iteration 1 started from Joel Grus, *Data Science do Zero*, 2nd ed. (Alta Books, 2021); from iteration 2 the book is dropped and the graph tracks the science itself.

- `graph.json` is the source of truth. Edges are `[prerequisite, dependent]`. The graph is a DAG, not a tree: one node can feed many.
- `python3 stats.py` prints levels, in/out degree per branch, entry points, contested points, sources, shared level-2 nodes and open decisions.
- `research_notes/` holds every sourced study (see its README index); `reports/` holds the syntheses.
- Each expansion is one entry in `iterations` and one git commit, so `git log -p graph.json` shows how the graph grew.

## For parents and teachers: the Next-Word Machine

A free book a grown-up and a child of about 8 to 10 read together, one weekend at a time, from a tally table of a
story to how a chatbot picks its next word. Each weekend is a snapshot of one path through this graph, cut to a size a
child can take in, and built by the `lesson-explore` and `lesson` workflows.
**Read or print it at https://eduardoaugustoes.github.io/llm-learning-graph/**; the source is in
[`lessons/next-word-machine/`](lessons/next-word-machine/). Code is MIT; the graph, notes and book are CC BY-SA 4.0
(`LICENSE`).

## Decisions so far

1. The book was first split into direct and side chapters, then into four tiers: Core, Foundation, Harvest one idea, Dated/off-goal.
   Ch 16 (logistic regression) moved to Core because it leads to softmax and cross-entropy; ch 17 matters for entropy.
2. Dated/off-goal chapters (9 Getting Data, 22 Network Analysis, 24 SQL, 25 MapReduce) are excluded from the graph.
3. Level 1 (iteration 1, model claude-fable-5-2): eight direct prerequisites, N1–N8.
   The book feeds N1, N3, N4 and N5 partly. N6 (transformer), N7 (training at scale) and N8 (behaviour and interpretability) are not covered at all.
4. Chapter contents come from the model's memory of the 2nd edition and have not been checked against a copy (unverified).

5. Iteration 2: the learner dropped the book and asked for the frontier science (olympiad math, agentic SWE, vulnerability discovery).
   Four Fable runs answering from memory were stopped by a safeguard flag (`reasoning_extraction`), as was the first Fable report writer.
   Deep research from sources worked: six Fable researchers, writer on Opus 5.5. Result: 11 branches B1–B11
   (`reports/Frontier LLM science branches.md`). Pure math moved to a foundation layer below level 1, per all ten surveyed curricula.
   Old N1–N8 mapping and the five areas they missed are in `graph.json` iterations[1].
6. Research runner (2026-12-07). Eight research agents were stopped by the `reasoning_extraction` safeguard, on Fable 5.2 and Opus 5.5.
   Anthropic's refusals doc defines it as "The request asks the model to reproduce its internal reasoning in the response text"
   (https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback). The stopped agents' briefs all had fixed "why" slots
   in their JSON (Recursive expansion, Atoms, the audit verifier); the one brief without them had no stops.
   The fields were renamed: `why_needed` → `needed_by`, edge `reason` → `link`, excluded `reason` → `replaced_by_or_status`,
   verdict `reason` → `evidence`; `merge.py` reads both, so the historical files merge unchanged. Briefs now start from
   `research_notes/BRIEF_TEMPLATE.md`, and rounds run through the `research` workflow (research → verify → at most one fix → merge check;
   one fresh retry per safety stop). See `docs/workflows/README.md` and the `graph-research` skill.

## Open

- The learner's three calls, from the report: keep B8 agents and B5 scaling as peer branches or demote them; split reward specification out of B6; how deep to go into domain sciences.
- Level 2: 53 candidate sub-nodes are listed per branch in `graph.json`; none expanded yet.
