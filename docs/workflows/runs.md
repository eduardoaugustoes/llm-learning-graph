# Research runs

One row per run of the `research` workflow, newest first. Profile each run with
`python3 scripts/wf-profile.py <transcript dir> --md` (the Workflow tool prints the dir) and put the lesson where it is
enforced: `.claude/workflows/research.js`, `research_notes/BRIEF_TEMPLATE.md` or `docs/workflows/README.md`.
Before writing a new round config, read the last three rows.

| Date | Run (config) | Wall clock | Agents (retries) | Stops | Parts done / blocked | What changed next |
|---|---|---|---|---|---|---|
| 2026-12-10 | lesson, audit 02-weekend2.html (2nd run, fixed gates), all Fable | 4 min | 7 (0 retries) | 0 | STAMPED in 1 round: off-path 0, precision 0, prefix stop rule met with 5 non-blocking findings, fixed by hand after the stamp | The workflow now fixes a passing round's findings before stamping |
| 2026-12-10 | lesson, audit 02-weekend2.html (1st run), all Fable | 25 min | 43 (0 retries) | 0 | NOT_STAMPED after 4 rounds; 39 fixes applied to Weekend 2 | Two gates could never close: the path gate read taught_in records the fixer may not edit (now a weekend's teaches list overrides them), and the precision gate demanded zero findings while each fresh checker found 3-4 new imprecise ones (now only wrong, outdated and off-path block). The prefix audit read the whole book each round (now only the weekend's ranges). Two earlier launches died on a tool argument bug, and resuming replayed the cached error |
| 2026-12-10 | kid-floor-1 (`docs/workflows/rounds/kid-floor-1.json`), all roles Fable | 29 min (research 25, verify 16, fix 1, merge check 1; floor research 18 is the long pole) | 6 (0 retries) | 0 | 2 done / 0 blocked; floor 51 nodes (20 accept, 31 accept-modified), middle 5 nodes (2 rejected on necessity, removed) | First Fable run with the evidence-only brief: no `reasoning_extraction` stop. Khan Academy pages refuse fetches (Client Challenge) and corestandards.org per-standard pages 404: noted in the README known limits. Parts that may not link to each other need a controller joins file (`subgraph_joins.json`): noted in the README. 21 % of agent time went to curl retries on blocked sites |
| before 2026-12-07 | hand-run rounds: Recursive expansion, Atoms, Lab currency audit | not profiled | not recorded | 8 `reasoning_extraction` stops, on Fable 5.2 and Opus 5.5 (count from the controller; per-round split not recorded) | all rounds finished by hand re-runs | Briefs renamed their why/reason slots to needed_by, link, replaced_by_or_status, evidence; shared template; this runner (README decision 6) |
