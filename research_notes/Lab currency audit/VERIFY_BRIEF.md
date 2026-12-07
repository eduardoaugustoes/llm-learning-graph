# Brief: verify the lab currency-audit proposals

Five auditors read their labs' 2024–2026 publications and proposed changes to the graph in
~/llm-learning-graph/research_notes/Lab currency audit/proposals_<lab>.json (see BRIEF.md there for the
rule they applied: only what is still current belongs; superseded methods are excluded or marked declining).
Nothing has been applied yet. Your job is to decide, independently, which proposals survive.

For every proposal assigned to you:
1. Re-open each evidence source (do not trust the auditor's summary). Does the source say what the claim says,
   with the numbers, dates and model names given? Abstract-only or snippet evidence must be read in full where possible.
2. Judge the action:
   - supersedes: is the replacement real across the field, not one lab? Who still uses the old way (look for it)?
     Verdict may be downgraded to "declining" or "contests".
   - missing: is it a current method a frontier capability depends on, used by >=2 labs or clearly field-wide?
     Is it not already covered by an existing node (search the subgraph files and aliases.json)?
     Are parent/prerequisite ids real and acyclic? Is competence_check concrete ("You can ...")?
   - contests / confirms: does the evidence change the node's status or note? Write the exact new status_note text.
3. Cross-lab: several labs proposed the same missing node (on-policy distillation, multi-token prediction drafting,
   train–inference mismatch correction, process-supervision decline). Merge duplicates into one decision.

Output: verdicts_<part>.json with
{"verdicts":[{"lab":"...","index":<position in that lab's proposals>,"node":"...","action":"...",
  "verdict":"accept|accept-modified|reject","evidence":"URL and the passage re-read that decides it","source_check":"what you re-read and found",
  "apply":{"set_status":"...","status_note":"...","add_sources":[...],"new_node":{...},"add_edges":[[pre,dep]],
           "remove_edges":[[pre,dep]]}}]}
and verify_<part>.md: counts, every rejection and modification with its evidence, what you could not open.
Do NOT edit subgraph files. Temporary files only in <scratchpad>/verify-audit-<part>/ ;
never use rm — discard with mv … ~/.Trash/.
