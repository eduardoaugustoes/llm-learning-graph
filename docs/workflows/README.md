# Workflows: research rounds from a config

A research round on the graph runs from **one round config** and **one runner**. The runner is the named workflow
`research` (`.claude/workflows/research.js`). Each run's config lives in `docs/workflows/rounds/<id>.json`, and every
run gets a row in `docs/workflows/runs.md`. The project skill `.claude/skills/graph-research/SKILL.md` is the
controller's checklist. The runner is modelled on the Celeiro lane runner, scaled down: no tests, no worktree per part,
one merge check instead of a ship step.

## The config

```json
{
  "id": "atoms-2",                          // run id; the file is docs/workflows/rounds/<id>.json
  "root": "/path/to/llm-learning-graph",  // repo or worktree the agents write in (default: the repo)
  "round": "research_notes/<Round name>",   // round folder, relative to root; every output file goes here
  "brief": "research_notes/<Round name>/BRIEF.md",  // the round's scope, written from the template
  "template": "research_notes/BRIEF_TEMPLATE.md",   // optional; this is the default
  "scratch": "<session scratchpad>/research-<id>",  // required; each part gets <scratch>/<key>/
  "context": "one paragraph every agent reads",     // optional
  "defaults": { "researcher": "opus", "verifier": "opus", "writer": "opus", "maxFixRounds": 1 },
  "parts": [{
    "key": "rl",                            // short, unique; used in labels and scratch folders
    "area": "RL post-training mechanisms",  // one line
    "prefixes": ["rl.", "pt."],             // id prefixes this part owns
    "leaves": ["rl.policy-gradient"],       // canonical ids to expand
    "model": "opus",                        // optional researcher override for this part
    "note": "…",                            // optional line added to every prompt of this part
    "out": { "subgraph": "subgraph_rl.json", "notes": "notes_rl.md",
             "verdicts": "verdicts_rl.json", "verifyNotes": "verify_rl.md" }
  }]
}
```

`docs/workflows/rounds/example-two-parts.json` shows every field. Unknown fields (such as `example`) are ignored.
`writer` is the model for the fix step and the merge check. `maxFixRounds` is 0 or 1.

## The stages

Parts run through three stages with `pipeline`, so one part can be in verify while another is still researching.

1. **research**: the agent reads the template and the round brief, writes `out.subgraph` early (valid JSON at all
   times) and `out.notes` at the end. It returns DONE, PARTIAL (valid files, leaves left) or BLOCKED, with counts.
2. **verify**: a fresh agent re-opens every cited source and checks each node against the template. It returns per-node
   verdicts (accept, accept-modified or reject) with evidence, written to `out.verdicts` and `out.verifyNotes`. It
   corrects accept-modified nodes in place and drops sources with fabricated titles and snippet-only sources. Rejected
   nodes stay in the file for the fix step.
3. **fix**: runs only if there are rejects, at most once. Each rejected node is re-sourced (a fetched source), folded
   into an existing id, or removed, and edges are repaired. Nothing re-verifies the fix; the runner logs how many
   nodes were re-sourced, so the controller knows what no verifier saw.

Then one **merge-check** agent runs `python3 merge.py` and `python3 merge.py --extra "<round folder>"` (check only;
`--extra` refuses `--write`). It reports the summary lines verbatim, every problem, cycle and id conflict. It never
writes `graph.json` and never commits.

The workflow returns, per part: status, the step where it was blocked, counts, the verdict summary, the fix counts and
gaps. It also returns the blocked parts, every safety stop, and the merge check.

### After the run (the controller)

- Read the verify notes and the merge check. Resolve conflicts (an alias in `research_notes/Recursive expansion/aliases.json`
  or an id change in the round's subgraph).
- Add the round folder to the subgraph globs in `merge.py`, run `python3 merge.py --write`, and commit `graph.json` with
  an `iterations` entry: one commit per iteration, as the top-level README requires.
- Profile the run into `runs.md`.

## The safety rule

Eight research agents in this project were stopped by Anthropic's `reasoning_extraction` safeguard, on Fable 5.2 and
on Opus 5.5. Anthropic's refusals doc (https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)
defines the category as "The request asks the model to reproduce its internal reasoning in the response text". It
usually comes from a prompt that asks the model to put its thinking in the output, "either verbatim or in a fixed
format". A JSON field named for reasoning is one of the doc's examples. The wording can sit in a system prompt, skill,
brief or tool description. A retry does not help; the text has to change.

The stopped agents all followed briefs with fixed "why" slots in their JSON (`why_needed`, edge and excluded `reason`,
verdict `reason`). The one brief without such slots (`Lab currency audit/BRIEF.md`) had no stops. The graph's subject
is LLM reasoning (chain of thought, traces, process supervision), so prompts here need extra care.

**Rule:** ask for decisions, evidence (a URL plus the passage re-read, or file:line) and consequences. Never ask an
agent for its reasoning, thinking, rationale or "why", in a slot or a fixed format. The safe field names are
`needed_by`, `link`, `replaced_by_or_status` and `evidence`; `merge.py` still reads the old names in the historical
files.

Before a run, scan the round brief and config: `grep -nEi "why|reason|rationale|thinking|explain your" <brief> <config>`.

**Isolating a trigger.** If an agent stops, rerun its brief alone: `claude -p --safe-mode "<brief text>"`. Then remove
or reword one sentence at a time until it runs. Record the sentence that triggered it in `runs.md`, and fix the
template or the runner prompt.

**Stops in the runner.** An agent that returns nothing, or whose `concerns` mention a safety check, a safeguard, a
classifier, `reasoning_extraction` or the usage policy, gets one fresh retry. The retry carries a note to continue from
the files already on disk. A second stop marks that part BLOCKED; the other parts go on. Every stop is logged and
returned in `stops`.

## Editing the runner

- `export const meta` must be a pure literal.
- The script is plain JavaScript: no `Date.now()`, no `Math.random()`, no argless `new Date()`.
- The prompts are backtick template strings, so a backtick inside them ends the string. Write code names in them
  without backticks.
- After any edit, copy it to a `.mjs` in scratch and run `node --check` on the copy. The one expected error is
  `Illegal return statement` on the last line, because the runner allows a top-level `return`.
- The named workflow is read when the session starts, so an edit made mid-session runs only through `scriptPath`.

## The lesson workflow

The book in `lessons/next-word-machine/` is a snapshot of one section of the graph, cut to what an 8-year-old can
digest. The graph serves the goal; when the two disagree, the book changes (decision of 10/12/2026). The named workflow
`lesson` (`.claude/workflows/lesson.js`) takes the next snapshot, in the order the Kid floor work was done by hand:

| Stage | What it does | Tool or agent |
|---|---|---|
| Locate | what is taught (taught_in fields and stamps.json), what is on the path, candidates for the next step | `tools/lesson_path.py status` and `next` |
| Choose | the smallest set of nodes, in order, one step up the path; flags nodes that are not child-sized | one agent |
| Decompose | only for nodes that are not child-sized: writes a Kid floor round brief and config, runs `research` as a sub-workflow, then **stops with MERGE_NEEDED**: the controller merges and commits, then runs `lesson` again | agent, then the `research` workflow |
| Design | three hands-on project proposals (continuity with the earlier objects; a game; build and measure), a judge scores them and writes `lessons/<course>/design/weekendN.md` | 3 agents and a judge |
| Write | the weekend file, a new sheet if any, the count claims, the snapshot's `teaches` list in stamps.json; `render_pdf.sh` must pass | one agent |
| Audit | per round: path audit (`lesson_path.py audit`), precision check of every statement against graph nodes, the `prefix-audit` workflow; one fixer applies the findings; up to `maxRounds` | tool, agent, workflow, agent |
| Stamp | stamps.json `stamped`, a RESEARCH.md entry, the viewer data rebuilt; no commit | one agent |

**Gates for a stamp:** no taught node off the path, none outside current or stable-foundation, no precision finding
of kind wrong, outdated or off-path (imprecise findings are fixed but do not block: in the first run every fresh
checker found 3 or 4 new ones, so a zero gate never closed), and the prefix-audit stop rule over the weekend's own
blocks (`lesson_path.py ranges`; readers still see every block before them). A weekend's `teaches` list in
stamps.json overrides the `taught_in` records that point at the same file, since records are not edited.

**Resume caveat:** a tool call whose agent finished but returned an error text is cached as a result. After fixing
the tool, start a fresh run; resuming replays the error. A node is **on the path** when it reaches the course target (stamps.json `target`)
without passing through a hub: every coarse `elem.*` node reaches nearly everything, so a route through one proves
nothing. A **next step** is an untaught node on the path with at least one taught parent.

**Args:** `{mode: "next" | "audit", file (audit mode), weekend, date: "YYYY-MM-DD", scratch, maxRounds: 4,
models: {chooser, designer, judge, writer, checker, fixer} (default fable), choose: [node ids] to skip Choose}`.
Mode `next` stops if a weekend is still a draft (not stamped): audit it first. A weekend marked `done` is never
edited; its findings come back as declined.

**The viewer** colours nodes from stamped weekends: magenta for done in a lesson, a magenta ring for stamped and
not done yet. `done` is set by the controller after the weekend happens; nothing automatic sets it.

## The lesson-explore workflow

`.claude/workflows/lesson-explore.js` runs before `lesson`, when the mentor wants to see ahead. It changes nothing in the
book or the graph; it writes one file, `lessons/<course>/design/roadmap-weekendN.md`.

| Stage | Agents | Output |
|---|---|---|
| Routes | 1 | `routes` distinct routes (default 4) for the next `ahead` weekends (default 3), each naming the target's parents it reaches |
| Explore | 2 per route, pipelined | the breakdown into child atoms (with curriculum placement), then the first weekend's hands-on project |
| Rank | 1 | scores on goal, granularity, hands_on, continuity, cost; benefits, risks, and the `choose` list per route |

Args: `scratch` (required), `state: {status, next}` (paths of `lesson_path.py status --json` and `next --json --top 12`,
written by the controller), `ahead`, `routes`, `hints` (route ideas to cover), `models` (default fable).
Then the mentor picks a route, and the controller runs `lesson` with `mode: "next"` and that route's `choose`. If a
chosen node is not child-sized, `lesson` stops at Decompose with `MERGE_NEEDED`: the research round's atoms are merged
into `graph.json` (graph-research skill, After), the viewer data is rebuilt, and `lesson` runs again.

## Known limits

- **No clock in a script.** The runner cannot time an agent or cap it; `wf-profile.py` measures it afterwards.
- **The fix step is not re-verified.** Re-sourced nodes carry the fixer's word only. The count is logged; check them
  by hand or in the next round's verify.
- **One root for all parts.** Parts write in the same round folder, each to its own files. Two parts that both need to
  edit a shared id must settle it in the merge check, not by editing each other's files.
- **The stop detector reads `concerns`.** A stop that returns a normal-looking result with no concern is not caught.
  The empty or partial files then show up in verify.
- **`tools/check.py` fails on main** with `AssertionError: ('removal not an edge', ('cs.programming.pytorch-autodiff',
  'ml.neural-nets-backprop'))`: `edge_removals.json` still lists that edge, but no subgraph file has it any more, and the
  script asserts every removal is a live edge. This was already the case before the runner; `merge.py` (which ignores
  stale removals) is the check that counts.
- **Sites that refuse agents.** Khan Academy serves a "Client Challenge" page to WebFetch and curl, and
  corestandards.org per-standard pages return 404 (kid-floor-1, 2026-12-10). Name the Common Core standards PDF and
  NRICH or national-curriculum pages in the brief instead, so agents do not spend time retrying.
- **Parts cannot link to each other's new ids** while they run in parallel. When a round needs links between parts,
  the controller adds them after the run in `<round>/subgraph_joins.json` (no nodes, edges only, each `link` naming
  its evidence), as in `research_notes/Kid floor/`.
- **Resume.** `resumeFromRunId` works only in the session that started the run, and it needs the same args. From
  another session, rerun only the parts not done: their files are on disk, and the researcher continues from them.
