# Research runs

One row per run of the `research` workflow, newest first. Profile each run with
`python3 scripts/wf-profile.py <transcript dir> --md` (the Workflow tool prints the dir) and put the lesson where it is
enforced: `.claude/workflows/research.js`, `research_notes/BRIEF_TEMPLATE.md` or `docs/workflows/README.md`.
Before writing a new round config, read the last three rows.

| Date | Run (config) | Wall clock | Agents (retries) | Stops | Parts done / blocked | What changed next |
|---|---|---|---|---|---|---|
| before 2026-12-07 | hand-run rounds: Recursive expansion, Atoms, Lab currency audit | not profiled | not recorded | 8 `reasoning_extraction` stops, on Fable 5.2 and Opus 5.5 (count from the controller; per-round split not recorded) | all rounds finished by hand re-runs | Briefs renamed their why/reason slots to needed_by, link, replaced_by_or_status, evidence; shared template; this runner (README decision 6) |
