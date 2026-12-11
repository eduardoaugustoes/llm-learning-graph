# Round brief: Kid floor — below the elementary layer, and the counting path up to next-token

Read `research_notes/BRIEF_TEMPLATE.md` first. This brief adds only the scope. Where they disagree, this brief wins.

## What this round adds

The graph's bottom layer is 26 shared `elem.*` nodes (e.g. `elem.patterns-and-sequences`, check: "continue 2, 4, 8,
16 … and state each rule"). Each one bundles several ideas. A parent is now teaching these ideas to an 8-year-old,
one exercise at a time, in the read-together book `lessons/next-word-machine/` (plan:
`lessons/next-word-machine/next-word-machine-course-plan.md`; text: `lessons/next-word-machine/book/src/*.html`;
sheets: `lessons/next-word-machine/kit/build.py`). Weekend 1 had the child count, for each word of a
short story, which word came after it, as tally marks in a table (sheet P2). No node in the graph holds that idea.

This round does two things:

- **Part `floor`**: split the listed `elem.*` nodes into **child atoms**, one exercise each.
- **Part `middle`**: build the missing chain from "tally what came after each word" up to the existing node
  `arch.objective.autoregressive-next-token`.

## The unit: a child atom (part `floor`)

A child atom is one idea that an 8-year-old learns in **one sitting of 45 minutes or less**, with paper, cups, cards
or bricks, and shows with **one check done on paper**. It is the bottom when it needs nothing beyond the assumed
knowledge: reads short English sentences, counts and adds past 20, knows 1/2 and 1/4. Anything else it needs is
another child atom, with an edge.

Fields per node (template section 4, with these changes):

- `kind`: `"atom"`, or `"elementary"` when it needs only the assumed knowledge.
- `competence_check`: "You can …", a task an 8-year-old does on paper in under 5 minutes, with concrete numbers or
  words (e.g. "You can circle the part that repeats in red, blue, blue, red, blue, blue and draw the next two").
- `necessity`: the parent id, and the step of the parent's competence_check that the child cannot do without this
  atom.
- `curriculum` instead of `in_the_world`: at least one source that places the idea at age 5–9 or grades K–3, e.g. a
  Common Core standard code (corestandards.org), the England National Curriculum programme of study for Years 1–3,
  a Khan Academy unit, or an NRICH task. Same entry shape as `in_the_world`: claim (with the grade or year and the
  standard code), title, year, url, tag.
- `learn_from`: a specific unit, task or lesson page with URL.
- `hours`: 0.75 or less. More means split it.
- `taught_in`: if the book already teaches it, the file and line, e.g.
  `"lessons/next-word-machine/book/src/01-weekend1.html:42"`; if not, `""`.
- `status`: `"stable-foundation"` for these.

Leaves for part `floor`, in this order (the first four are the ones Weekend 1 used):
`elem.patterns-and-sequences`, `elem.counting-and-place-value`, `elem.reading-graphs-and-tables`,
`elem.sorting-and-grouping`, `elem.chance-and-likelihood`, `elem.fractions-ratios-percentages`,
`elem.step-by-step-instructions`, `elem.if-then-logic`, `elem.functions-as-rules`, `elem.multiplication-division`.

Stop rule for `floor`: stop below a leaf when every path under it ends in an `elementary` child atom. Keep only atoms
that pass the necessity test against the leaf's own competence_check; do not add neighbouring topics the check does
not use. Aim for 3–6 atoms per leaf. If a leaf's competence_check is beyond age 8 (e.g. 23 × 14), still decompose
it, and in `notes` list which atoms an 8-year-old can reach and which need later years.

New ids: `elem.<leaf-slug>.<atom-slug>`, e.g. `elem.patterns-and-sequences.repeating-unit`. Edges go atom ->
`elem.<leaf>` (or atom -> atom). Do not redefine the 26 existing `elem.*` nodes; reference them only in edges.

## The unit: a bridge node (part `middle`)

The chain that the book follows from tally table to chatbot, written as graph nodes. Use the template's fields as
they are (`in_the_world`, `needed_by`, `kind: "atom"`), plus `taught_in` as above and `hours`.

Cover, as separate nodes if each passes the necessity test against `arch.objective.autoregressive-next-token` or an
intermediate node:

- a count table of which word followed which (bigram counts) from a text;
- the chance of the next word as its count divided by the row total (conditional relative frequency);
- writing text by drawing the next word again and again from the row of the last word until an end mark (sampling
  from a bigram model);
- the model sees only the last word (the Markov assumption), and two words back (trigram) as a better but larger
  table;
- the table grows as V to the power n and most rows stay empty (sparsity);
- relative frequency as the maximum-likelihood estimate of the next-word distribution;
- the chance of a whole sentence as the product of its next-word chances (chain rule).

Link each bridge node down to existing nodes (`elem.counting-and-place-value`, `elem.reading-graphs-and-tables`,
`elem.chance-and-likelihood`, `elem.fractions-ratios-percentages`, `elem.step-by-step-instructions`,
`elem.multiplication-division`, `elem.powers-and-roots`, `math.prob.equally-likely-outcomes`,
`math.prob.categorical-distribution`, `math.prob.sampling-discrete-cumulative`, `math.prob.conditional-bayes`,
`math.stats.estimation-mle`) and up to `arch.objective.autoregressive-next-token`. Do not link to `floor`'s new atoms;
the controller joins the two parts after the merge.

`in_the_world` for bridge nodes: a current use with a source, e.g. n-gram models in 2024–2026 work (infini-gram,
n-gram overlap for decontamination, n-gram baselines), or the current edition of a textbook chapter that teaches it
(Jurafsky and Martin, Speech and Language Processing, 3rd ed. draft, chapter on n-gram language models).
`learn_from`: a chapter section or lecture with URL (e.g. that chapter's section, or a lecture that builds a bigram
model from counts).

New ids: `lm.ngram.<slug>`. Do not redefine existing nodes; reference them only in edges.

## Output files

In `research_notes/Kid floor/`: `subgraph_<part>.json` and `notes_<part>.md` for each part, as the runner names them.
`subgraph_*.json` uses the template's shape with `"area": "<part>"` and `"expands": [<leaves>]`.
Notes: the decomposition per leaf, the curriculum sources used, the gaps, and the atoms the book already teaches
(with `taught_in`) versus those it does not.
