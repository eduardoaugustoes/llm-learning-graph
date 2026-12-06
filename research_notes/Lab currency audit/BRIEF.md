# Brief: currency audit of the graph, lab by lab

The graph rooted at "Deep understanding of frontier LLMs" (late 2026) is in ~/llm-learning-graph/.
Run `python3 merge.py` to see it; node files are research_notes/Recursive expansion/subgraph_B*.json (aliases in
aliases.json there; always use canonical ids) and research_notes/Atoms/subgraph_*.json.

## The rule this audit enforces

Only what is still relevant today belongs in the graph. If a method or source mattered once but the literature has
since found another way to do the thing, it is NOT a prerequisite: it is superseded. Examples of the kind of shift to
catch: PPO -> GRPO-style critic-free RL in open recipes; process reward models dropped in favour of outcome rewards
in R1-style training; multi-head attention -> GQA/MLA; dense -> MoE; AdamW -> Muon for hidden matrices at several labs.
"Current" = used in a 2025–2026 frontier report, system card, or the current open recipe; or an undisputed foundation
that current work still relies on. Background or history that no current method needs is excluded.

## Your task

Work through your labs' publications from 2024 to now (technical reports, model and system cards, research papers,
engineering and research blog posts). For each one that bears on a node in the graph, decide:

- `confirms`: the node is still current; add this as a stronger/newer source if it is better than what is there.
- `supersedes`: the node (or one of its sources) describes a way the field no longer uses; say what replaced it,
  with the source and date. Be strict: one lab dropping a method is not the field dropping it; say who still uses it.
- `missing`: a current method/concept the graph lacks that a frontier capability depends on; propose the node with
  definition, the parent it attaches to, its prerequisites (existing ids), competence_check and learn_from.
- `contests`: evidence that changes a contested node's balance (e.g. hybrids, RL adds vs sharpens, synthetic data).

Read primary sources (tag fetched only if you read the page). Be adversarial with your own findings: no proposal
without a source you read.

## Output (do NOT edit the subgraph files; changes are applied after verification)

`proposals_<lab>.json` and `notes_<lab>.md` in ~/llm-learning-graph/research_notes/Lab currency audit/ :
```json
{"lab": "openai", "proposals": [
  {"action": "confirms|supersedes|missing|contests", "node": "<canonical id or proposed new id>",
   "summary": "...", "replaced_by": "...", "still_used_by": "...",
   "evidence": [{"claim": "...", "title": "...", "year": 2026, "url": "...", "tag": "fetched|snippet"}],
   "new_node": {"name": "...", "definition": "...", "parent": "...", "prerequisites": ["..."],
                "competence_check": "You can ...", "learn_from": [{"title": "...", "url": "..."}]}}]}
```
Notes: the publications reviewed (with dates), what you found superseded, what is missing, what you could not access.
Temporary files only in <scratchpad>/lab-<lab>/ ; never use rm — discard with mv … ~/.Trash/.
