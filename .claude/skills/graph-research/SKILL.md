---
name: graph-research
description: Run a research round on the LLM learning graph (~/llm-learning-graph) with the `research` workflow - write the round brief from the template, scan it for reasoning or why slots, write the config, run it, merge into graph.json, profile the run and feed the lessons back. Use whenever expanding, verifying or auditing the graph with research agents.
---

# Graph research round

The runner, its config fields, stages and safety rule are documented in `docs/workflows/README.md`. This is the
controller's checklist.

## Before

1. Read the last 3 rows of `docs/workflows/runs.md` and apply what they changed.
2. Create the round folder `research_notes/<Round name>/` and write its `BRIEF.md` from
   `research_notes/BRIEF_TEMPLATE.md`. The round brief adds only the scope: the leaves or branches, the id prefixes per
   part, the stop rule for this round, the shared ids to reuse, the output file names. It does not restate the template.
3. Scan the brief, the config and any `context` or `note` text for reasoning or why slots:
   `grep -nEi "why|reason|rationale|thinking|explain your|justify" <brief> <config>`.
   Every hit that asks the agent for its reasoning, in a field or a fixed format, is rewritten to ask for a decision,
   evidence (URL plus the passage re-read, or file:line) or a consequence. The field names are `needed_by`, `link`,
   `replaced_by_or_status` and `evidence`.
4. Write `docs/workflows/rounds/<id>.json` (copy `example-two-parts.json`). `scratch` is the session scratchpad plus
   `research-<id>`. Models default to `opus` for researcher, verifier and writer.

## Run

Read the config and pass the object: `Workflow({name: "research", args: <config object>})`.
If the runner was edited in this session, run it through `scriptPath` instead (the named workflow is read at session
start).

## After

1. Read every `verify_<part>.md` and the merge check. Resolve id conflicts with an alias or an id change in the round's
   files. Parts that came back BLOCKED: isolate the trigger with `claude -p --safe-mode "<brief text>"`, fix the
   wording, and rerun those parts only.
2. The controller merges: add the round folder to the subgraph globs in `merge.py`, run `python3 merge.py --write`,
   check `Problems: 0`, add the `iterations` entry, and commit `graph.json` with the round's files. One commit per
   iteration, as the top-level README requires. Historical `subgraph_*`, `verdicts_*` and `notes_*` files are never
   rewritten.
3. Profile the run: `python3 scripts/wf-profile.py <transcript dir> --md`, and add a row at the top of
   `docs/workflows/runs.md` (wall clock, agents and retries, stops, parts done/blocked, what changed).
4. Put each lesson where it is enforced: the prompts in `.claude/workflows/research.js`, the template, or
   `docs/workflows/README.md`. After editing the runner, run `node --check` on a `.mjs` copy in scratch; the only
   accepted error is `Illegal return statement`.
