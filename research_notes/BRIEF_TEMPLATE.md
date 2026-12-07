# Brief template: one research round on the graph

Every research agent reads this file first, then the round's own `BRIEF.md`, which adds only the scope: which leaves or
branches to expand, the id prefix the part owns, the stop rule for this round and the output file names. Where the
round brief and this template disagree, the round brief wins.

The graph rooted at "Deep understanding of frontier LLMs" lives in ~/llm-learning-graph/ (or the worktree
the runner names). Run `python3 merge.py` to see the merged graph. Subgraphs are in `research_notes/Recursive
expansion/subgraph_B*.json` and `research_notes/Atoms/subgraph_*.json`; duplicate ids are mapped in
`research_notes/Recursive expansion/aliases.json`. Always use the canonical id.

## 1. Sourced deep research, from current sources

- Use web search and read the pages. A claim enters a node only with a source: title, year, URL and a tag.
  - `fetched`: you opened the page and read the passage.
  - `snippet`: you saw only a search result. Snippet-only claims are weak; the verifier drops them unless re-read.
  - `memory`: allowed only for settled foundations, and the verifier will try to replace it.
- Prefer 2024–2026 material: papers, lab technical reports, system cards, current course syllabi, textbooks still in use.
- Never invent a title, author, year or URL. If you cannot find a source, leave the claim out and list it as a gap in
  the notes.

## 2. The currency rule

Only what is still relevant today belongs in the graph.

- "Current" means used in a 2025–2026 frontier report, system card or current open recipe, or an undisputed
  foundation that current work still relies on.
- A method the field has replaced is not a prerequisite. Put it in `excluded` with `replaced_by_or_status`, naming
  what replaced it, with a source and date (e.g. "PPO as the default LLM RL optimiser: replaced by GRPO-style
  critic-free RL in open recipes, DeepSeek-R1 2025").
- One lab dropping a method is not the field dropping it. If others still use it, use `status: "contested"` or
  `"declining"` and say who still uses it in `status_note`.
- No history, no tangents. Background that no current node needs is excluded.

## 3. What makes a node actionable (otherwise cut it)

Every node must be something you can do and that is happening in the world, not just a word.

- **Real use with a source**: `in_the_world` (or `used_in` for atoms) holds at least one concrete current use, e.g.
  "DeepSeek-V3 trains GEMMs in FP8 with tile-wise scaling", with its source as in section 1. Foundations count too:
  cite where a current frontier system relies on them.
- **Competence check**: `competence_check` is one sentence starting "You can ...", a task that proves understanding
  (e.g. "You can derive the gradient of softmax cross-entropy and implement it without autograd").
- **A specific resource**: `learn_from` names a chapter, lecture, section or unit with a URL, not a whole book.
- **Necessity test**: name the parent node whose competence_check fails without this node, and the step at which it
  fails. If someone could pass the parent's check without it, do not add it. This goes in `needed_by` (or
  `necessity` in atom rounds).
- `status`: `current`, `stable-foundation` (settled, taught for 10+ years, still used), `contested` (state what is
  disputed and by whom) or `declining` (kept only if a parent needs it; name that parent). Put the detail in
  `status_note`.

## 4. Output shape (write early and update as you go: the file must stay valid JSON if you are interrupted)

```json
{"branch": "<part key, or use \"area\" in atom rounds>",
 "expands": ["<leaf id you were given>", "..."],
 "nodes": [{"id": "domain.dotted.kebab-id", "name": "...", "kind": "topic|foundation|atom|elementary",
            "definition": "...",
            "needed_by": "<dependent id>: the concrete mechanism it uses",
            "status": "current|stable-foundation|contested|declining", "status_note": "...",
            "in_the_world": [{"claim": "...", "title": "...", "year": 2025, "url": "...", "tag": "fetched|snippet|memory"}],
            "competence_check": "You can ...",
            "learn_from": [{"title": "...", "year": 2025, "url": "..."}]}],
 "edges": [["prerequisite-id", "dependent-id", "link"]],
 "excluded": [{"name": "...", "replaced_by_or_status": "..."}]}
```

- Edges go prerequisite -> dependent. The third element, `link`, names what the dependent uses from the prerequisite
  (e.g. "online softmax: running max and rescaling").
- Atom rounds may use `area`, `necessity`, `used_in` and `hours` as their round brief says.
- Next to the JSON, write a short notes file: how the part decomposes, the key sources, what is contested, the gaps
  and what you could not open.

## 5. Evidence, never reasoning

Write decisions, evidence and consequences. Evidence is a URL plus the passage you re-read, or a file:line in this
repo. Do not write out your thinking, deliberation or a narrative of how you decided, in any field or in the notes.
Every field above asks for a fact about the world (who uses it, what replaced it, which step fails), not for an
account of your own process.

This rule exists because research agents on this project were stopped by Anthropic's `reasoning_extraction`
safeguard when their briefs asked for a justification in a fixed JSON slot
(https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback). The graph's own subject (chain of
thought, reasoning traces, process supervision) is fine to research and describe as a topic.

## 6. House rules

- Write only the output files your round brief names, in the round folder. Do not edit other subgraph, verdict or
  notes files: they are records.
- Temporary files only in the scratch folder the runner gives you. Never use `rm`; discard with `mv … ~/.Trash/`.
- Do not commit and do not touch `graph.json`; the controller merges.
