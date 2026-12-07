# Brief: keep recursing until a child could understand the bottom

The graph rooted at "Deep understanding of frontier LLMs" is merged in ~/llm-learning-graph/
(run `python3 merge.py` to see it; branch subgraphs and their notes are in research_notes/Recursive expansion/,
duplicate ids are mapped in its aliases.json — always use the canonical id). Its current leaves are "foundations"
such as math.calculus.chain-rule or math.linalg.matrix-multiplication. They are NOT the bottom.

## The task

Expand the leaves you are given, and then the leaves you create, recursively, with NO depth limit, until every path
ends in an ELEMENTARY node: an idea a curious 10-year-old can understand and use (counting, adding, multiplying,
fractions, comparing numbers, reading a table, following a recipe of steps, if-then rules, simple chance).

## Each new node is an atom

- One idea, about 1–3 hours to learn, with one concrete check: `competence_check` = "You can ...".
- `necessity`: which parent's competence_check fails without this atom, and at which step.
  If someone could do the parent's check without it, do not add it.
- `used_in`: for atoms within two levels of the current leaves, the specific frontier mechanism already in the graph
  that relies on it, with a source (title, year, url, tag fetched|snippet|memory), e.g. "online softmax (running max
  and rescaling) -> FlashAttention". Deeper atoms may instead state the chain to the parent they serve.
- `learn_from`: a specific chapter, lecture, section or unit with URL (e.g. a Khan Academy unit, a 3Blue1Brown video,
  a named textbook section), not a whole book.
- `hours`: estimated hours to learn. Over 3 means split it.
- `kind`: "atom" or "elementary" (elementary = the bottom; no prerequisites).
- `status`: current | stable-foundation | contested | declining (with status_note).

Stay relevant: only what is needed to DO the thing above. No history, no tangents, no outdated methods.
Research-driven: use web sources (courses, textbooks, papers) to confirm decompositions and the frontier uses.

## Shared ids

Reuse ids already in the merged graph. For the bottom layer, reuse these shared elementary ids when the idea matches
(add new `elem.*` ids only when none fits):

elem.counting-and-place-value, elem.addition-subtraction, elem.multiplication-division, elem.negative-numbers,
elem.fractions-ratios-percentages, elem.decimals-and-rounding, elem.powers-and-roots, elem.order-of-operations,
elem.variables-and-expressions, elem.solving-simple-equations, elem.coordinate-plane, elem.functions-as-rules,
elem.reading-graphs-and-tables, elem.patterns-and-sequences, elem.sorting-and-grouping, elem.chance-and-likelihood,
elem.averages, elem.shapes-angles-area, elem.if-then-logic, elem.step-by-step-instructions, elem.binary-numbers,
elem.estimation-and-orders-of-magnitude

Your area owns the id prefix you are given; new atoms outside your prefix only if no other area would own them.

## Output (write early, update as you go; the file must stay valid JSON)

`subgraph_<AREA>.json` and `notes_<AREA>.md` in ~/llm-learning-graph/research_notes/Atoms/ :
```json
{"area": "linalg",
 "expands": ["math.linalg.matrix-multiplication", "..."],
 "nodes": [{"id": "...", "name": "...", "kind": "atom|elementary", "definition": "...", "necessity": "...",
            "used_in": [{"claim": "...", "title": "...", "year": 2025, "url": "...", "tag": "fetched"}],
            "competence_check": "You can ...", "learn_from": [{"title": "...", "url": "..."}],
            "hours": 2, "status": "stable-foundation", "status_note": ""}],
 "edges": [["prerequisite-id", "dependent-id", "link"]],
 "excluded": [{"name": "...", "replaced_by_or_status": "..."}]}
```
Edges go prerequisite -> dependent and must connect your new atoms up to the leaves you expand.
Notes: how you decomposed, which atoms look like hot spots (needed by many parents), sources, gaps.
Temporary files only in <scratchpad>/atoms-<AREA>/ ; never use rm — discard with mv … ~/.Trash/.
