# LLM learning graph

A personal prerequisite graph (DAG) of the science behind frontier LLMs. `graph.json` is the source of truth; see
`README.md` for the decisions so far.

- Research rounds run through the `research` workflow. Follow `.claude/skills/graph-research/SKILL.md`; the config,
  stages, safety rule and known limits are in `docs/workflows/README.md`.
- Book weekends (`lessons/next-word-machine/`) are snapshots of the graph and run through the `lesson` workflow
  (`docs/workflows/README.md`, "The lesson workflow"); `tools/lesson_path.py` says what is taught and what is next.
  To compare routes for the next weekends before writing one, run `lesson-explore` first.
- Every research brief starts from `research_notes/BRIEF_TEMPLATE.md`. Ask agents for decisions, evidence and
  consequences, never for their reasoning or "why" in a field or fixed format (README decision 6).
- Historical `research_notes/**/subgraph_*.json`, `verdicts_*.json` and `notes_*.md` are records: never rewrite them.
