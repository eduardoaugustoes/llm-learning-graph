# Research runs

One row per run of the `research` workflow, newest first. Profile each run with
`python3 scripts/wf-profile.py <transcript dir> --md` (the Workflow tool prints the dir) and put the lesson where it is
enforced: `.claude/workflows/research.js`, `research_notes/BRIEF_TEMPLATE.md` or `docs/workflows/README.md`.
Before writing a new round config, read the last three rows.

| Date | Run (config) | Wall clock | Agents (retries) | Stops | Parts done / blocked | What changed next |
|---|---|---|---|---|---|---|
| 2026-12-10 | kid-floor-1 (`docs/workflows/rounds/kid-floor-1.json`), all roles Fable | 29 min (research 25, verify 16, fix 1, merge check 1; floor research 18 is the long pole) | 6 (0 retries) | 0 | 2 done / 0 blocked; floor 51 nodes (20 accept, 31 accept-modified), middle 5 nodes (2 rejected on necessity, removed) | First Fable run with the evidence-only brief: no `reasoning_extraction` stop. Khan Academy pages refuse fetches (Client Challenge) and corestandards.org per-standard pages 404: noted in the README known limits. Parts that may not link to each other need a controller joins file (`subgraph_joins.json`): noted in the README. 21 % of agent time went to curl retries on blocked sites |
| before 2026-12-07 | hand-run rounds: Recursive expansion, Atoms, Lab currency audit | not profiled | not recorded | 8 `reasoning_extraction` stops, on Fable 5.2 and Opus 5.5 (count from the controller; per-round split not recorded) | all rounds finished by hand re-runs | Briefs renamed their why/reason slots to needed_by, link, replaced_by_or_status, evidence; shared template; this runner (README decision 6) |
