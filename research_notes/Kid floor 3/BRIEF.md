# Round brief: Kid floor 3 — the chance of a whole sentence, in child atoms

Read `research_notes/BRIEF_TEMPLATE.md` first. This brief adds only the scope. Where they disagree, this brief wins.

## What this round adds

The read-together book `lessons/next-word-machine/` (text: `book/src/*.html`; sheets: `kit/build.py`) has taught an
8-year-old a bigram machine made of paper cups: one cup per word, one slip per time a word came next
(`stamps.json`, Weekends 1 and 2, done). The next three weekends follow route A of
`lessons/next-word-machine/design/roadmap-weekend3.md` (section "Route A. The chance of a whole sentence"): the child
finds how likely a whole sentence of the machine is, by sharing bricks along the words. The route ends at the existing
node `lm.ngram.sentence-probability-chain-rule`, a direct parent of the course target
`arch.objective.autoregressive-next-token`.

`lm.ngram.sentence-probability-chain-rule` is not child-sized: its check is "2/3 x 2/3 x 1/2 x 1/2 = 1/9", a product
of fractions (England Year 6 as written). This round writes the **7 child atoms** between the taught nodes and that
node, and the **edges** that put the atoms, and four existing atoms, on the path to it. One round covers Weekends 3, 4
and 5.

Two parts:

- **Part `floor`** (prefix `elem.`): one new atom, `elem.fractions-ratios-percentages.half-of-a-half`, and the edges
  into it.
- **Part `sentence`** (prefix `lm.ngram.`): six new atoms below `lm.ngram.sentence-probability-chain-rule`, and every
  edge whose dependent is an `lm.ngram.*` node.

## The machine (use these numbers in checks; source `lessons/next-word-machine/kit/build.py:14`)

Start cup, 9 slips: Mowgli 3, Baloo 2, Bagheera 2, the 1, Shere Khan 1. Word cups: Mowgli: ran 1, climbed 1, saw 1.
Baloo: ran 1, sat 1. Bagheera: ran 1, slept 1. ran: to 3, fast 1. sat: by 1, in 1. to: the 3. the: river 4, trees 4.
river: (end) 3, ran 1. trees: (end) 4. Shere Khan: sat 1, (end) 1. in: the 2. by: the 1. saw: Shere Khan 1.
climbed: the 1. slept: in 1. fast: (end) 1.

Brick walks that come out in whole numbers: from the Baloo cup, "Baloo sat in" with 4 bricks (4, 2, 1) or 12 bricks
(12, 6, 3); from the start cup, "Mowgli saw Shere Khan." with 18 bricks; "Baloo sat in the trees." with 36 bricks.
"Baloo sat in the river." from the start cup needs 288 bricks: do not use it in a check.

## The unit: a child atom (both parts)

As in `research_notes/Kid floor/BRIEF.md`: one idea that an 8-year-old learns in **one sitting of 45 minutes or
less**, with paper, cups, slips or bricks, and shows with **one check done on paper**. Assumed knowledge: reads short
English sentences, counts and adds past 20, knows 1/2 and 1/4 as pictures. Anything else an atom needs is another atom,
with an edge.

Fields per node (template section 4, with these changes):

- `kind`: `"atom"`, or `"elementary"` when it needs only the assumed knowledge.
- `competence_check`: "You can …", a task done on paper or with bricks in under 5 minutes, with the cup numbers above.
  Answers stay in the form "so many out of so many" (e.g. "1 out of 4"). The book does not teach equal fractions: no
  check may ask the child to turn 3/12 into 1/4, and none may ask for a written product of fractions.
- `necessity`: the dependent id, and the step of the dependent's competence_check that the child cannot do without
  this atom. An atom that no dependent's check uses is left out and listed in the notes.
- `curriculum`: at least one source that places the idea at age 5–9 or grades K–3. Same entry shape as
  `in_the_world`: claim (with the grade or year and the code), title, year, url, tag. When no source you opened places
  the whole idea at 5–9, give one entry per single move the child makes (sharing, a fraction of a set, halving,
  "impossible") with its placement, and state in `status_note`: the nearest placement of the whole idea, and that no
  source read places it at 5–9. The graph already holds atoms on that footing
  (`elem.chance-and-likelihood.two-in-a-row-by-listing`). Do not write a placement that the page does not state.
- `in_the_world` (part `sentence` only, in addition to `curriculum`): one current use of the idea in language
  modelling, e.g. the passage of Jurafsky and Martin, Speech and Language Processing, 3rd ed. draft, chapter 3
  (https://web.stanford.edu/~jurafsky/slp3/3.pdf) that the atom is the paper form of.
- `learn_from`: a specific unit, task or lesson page with URL.
- `hours`: 0.75 or less. More means split it, with the new id under the same prefix, and say so in the notes.
- `taught_in`: `""` for every new atom (the book has not taught them; `stamps.json` records what a weekend teaches).
- `status`: `"stable-foundation"`.

Sources that open for agents: the Common Core standards PDF
(https://corestandards.org/wp-content/uploads/2023/09/Math_Standards1.pdf), the England National Curriculum
mathematics programmes of study on gov.uk, the Victorian Curriculum F-10 Version 2.0
(https://f10.vcaa.vic.edu.au/learning-areas/mathematics/curriculum), the Australian Curriculum v9
(https://v9.australiancurriculum.edu.au), NRICH task pages. Khan Academy pages and corestandards.org per-standard
pages refuse agents (`docs/workflows/README.md`, "Known limits"): do not retry them.

## The atoms, with fixed ids

The ids below are fixed. Both parts may name any of them in an edge, also the ones the other part writes. A part
writes node entries only for its own new ids.

Existing, child-sized, **edges only** (do not redefine them, do not add fields to them):

| Id | Its check today |
|---|---|
| `elem.multiplication-division.sharing-equally` | 12 ÷ 3 = 4 by dealing out |
| `elem.fractions-ratios-percentages.fraction-of-a-number` | 2/3 of 12 is 8 |
| `elem.chance-and-likelihood.list-everything-that-can-happen` | all results of a coin and of a die |
| `elem.chance-and-likelihood.two-in-a-row-by-listing` | HH, HT, TH, TT; two heads is 1 of 4 |

New, part `floor`:

| Id | The idea | Placement found in the roadmap stage (re-open it) |
|---|---|---|
| `elem.fractions-ratios-percentages.half-of-a-half` | Half of a half is a quarter; once more is one of 8 parts. Shown by folding a paper strip two and three times, and by halving 4 bricks twice (4, 2, 1). | Victorian Level 2, VC2M2N03; ACARA AC9M2N03 |

New, part `sentence`, in teaching order:

| Id | The idea | Placement found in the roadmap stage (re-open it) |
|---|---|---|
| `lm.ngram.chance-of-two-words-in-a-row` | Put bricks on a cup, deal them onto its slips, move one word's share to the next cup, deal again. "Baloo sat in" from the Baloo cup: 4 bricks, 2 go to "sat", 1 goes to "in": 1 out of 4. | none for the idea; each move England Year 3 or Victorian Level 3 |
| `lm.ngram.sentence-tree` | Every sentence the machine can write from one cup, drawn as a tree, one branch per next word. Only where each cup splits evenly (from "sat": by, in), so that counting the ends gives the right chance. | none for a chance tree; NRICH 7312 (age 5–11) for a tree as a list |
| `lm.ngram.unequal-branches-share-the-bricks` | When a cup has more slips of one word (ran: to 3, fast 1), the ends of the tree are not equally likely. Sharing bricks by slips gives the right number; counting ends gives a wrong one ("Baloo ran fast": 1 out of 8, not 1 out of 4). | none; NRICH 9853 works with ages 10–11 |
| `lm.ngram.share-bricks-down-a-sentence` | The two-word walk repeated to the end mark, starting at the start cup: the bricks left at (end), out of the bricks at the start, are the chance of the whole sentence. | none for the path; each step England Year 3 |
| `lm.ngram.longer-sentence-smaller-chance` | Each word keeps all or a part of the bricks, never more, so a sentence with one more word never has a bigger chance. | none for the idea; the comparison is England Year 3 |
| `lm.ngram.unseen-step-gives-zero` | A step the story never had has no slip, so no brick moves on: the sentence has chance 0 ("Baloo climbed the river"; the book raises it at `lessons/next-word-machine/book/src/02-weekend2.html:119`). | Victorian Level 3, VC2M3P01, for "impossible" |

The existing node's own check is then done with bricks: "I am Sam" with 9 bricks goes 9, 6, 4, 2, 1. That is the
route's last step and needs no new node; record in `notes_sentence.md` which atoms that brick walk uses.

## Edges

Edges go prerequisite -> dependent; `link` names what the dependent uses, with the cup numbers or the book line.
The list below is the starting set from the route. For each one: keep it with its `link`, or drop it and record in
the notes the step of the dependent's check that works without it. Add an edge the list lacks when a check needs it.

Part `floor` (dependent is `half-of-a-half`):

1. `elem.fractions-ratios-percentages.fraction-of-a-number` -> `elem.fractions-ratios-percentages.half-of-a-half`
2. `elem.multiplication-division.sharing-equally` -> `elem.fractions-ratios-percentages.half-of-a-half`
3. `elem.fractions-ratios-percentages.so-many-parts-out-of-all` -> `elem.fractions-ratios-percentages.half-of-a-half`

Part `sentence` (dependent is an `lm.ngram.*` node):

4. `elem.fractions-ratios-percentages.half-of-a-half` -> `lm.ngram.chance-of-two-words-in-a-row`
5. `elem.fractions-ratios-percentages.fraction-of-a-number` -> `lm.ngram.chance-of-two-words-in-a-row`
6. `lm.ngram.next-word-relative-frequency` -> `lm.ngram.chance-of-two-words-in-a-row`
7. `elem.chance-and-likelihood.two-in-a-row-by-listing` -> `lm.ngram.sentence-tree`
8. `lm.ngram.sampling-from-bigram-model` -> `lm.ngram.sentence-tree`
9. `lm.ngram.chance-of-two-words-in-a-row` -> `lm.ngram.sentence-tree`
10. `lm.ngram.sentence-tree` -> `lm.ngram.unequal-branches-share-the-bricks`
11. `elem.fractions-ratios-percentages.fraction-of-a-number` -> `lm.ngram.unequal-branches-share-the-bricks`
12. `lm.ngram.chance-of-two-words-in-a-row` -> `lm.ngram.share-bricks-down-a-sentence`
13. `lm.ngram.unequal-branches-share-the-bricks` -> `lm.ngram.share-bricks-down-a-sentence`
14. `lm.ngram.share-bricks-down-a-sentence` -> `lm.ngram.longer-sentence-smaller-chance`
15. `lm.ngram.share-bricks-down-a-sentence` -> `lm.ngram.unseen-step-gives-zero`
16. `lm.ngram.share-bricks-down-a-sentence` -> `lm.ngram.sentence-probability-chain-rule`
17. `lm.ngram.longer-sentence-smaller-chance` -> `lm.ngram.sentence-probability-chain-rule`
18. `lm.ngram.unseen-step-gives-zero` -> `lm.ngram.sentence-probability-chain-rule`

Already in `graph.json`, not to be repeated: `sharing-equally` -> `fraction-of-a-number`;
`list-everything-that-can-happen` -> `two-in-a-row-by-listing`; `so-many-parts-out-of-all` -> `fraction-of-a-number`.

**Path condition (the stop rule's second half).** `tools/lesson_path.py:56` counts a node as on the path only when it
reaches the target through nodes that are not hubs; every one-dot `elem.*` node is a hub. After this round each of the
7 new atoms and each of the 4 existing atoms above must reach `lm.ngram.sentence-probability-chain-rule` through
two-dot `elem.*` and `lm.ngram.*` nodes only. In the notes, give for each of the 11 one such chain of ids. No edge of
this round may end at a one-dot `elem.*` node, and none may create a cycle.

## Stop rule

Stop when: the 7 atoms are written or left out with evidence; every path below
`lm.ngram.sentence-probability-chain-rule` that this round adds ends in a node the book has taught
(`python3 tools/lesson_path.py --course lessons/next-word-machine status`) or in an `elementary` atom; and the path
condition holds. Do not expand the other prerequisites of `lm.ngram.sentence-probability-chain-rule`
(`math.prob.conditional-bayes`, `elem.multiplication-division`), and do not add neighbouring topics (equal fractions,
multiplying fractions, percentages, trigrams, smoothing for the zero).

## Output files

In `research_notes/Kid floor 3/`: `subgraph_floor.json` and `notes_floor.md`; `subgraph_sentence.json` and
`notes_sentence.md`, as the runner names them. `subgraph_*.json` uses the template's shape with `"area": "<part>"` and
`"expands"`: for `floor`, `["elem.multiplication-division.sharing-equally",
"elem.fractions-ratios-percentages.fraction-of-a-number"]`; for `sentence`,
`["lm.ngram.sentence-probability-chain-rule"]`.

Notes: the atoms in teaching order with weekend (3: half-of-a-half, chance-of-two-words-in-a-row, after the two
existing fraction atoms and the coin-and-die listing; 4: sentence-tree, unequal-branches-share-the-bricks, after
two-in-a-row-by-listing; 5: the rest), the curriculum passages re-read with URL, the atoms with no placement of the
whole idea at 5–9, the edges kept and dropped, the 11 chains of the path condition, the gaps, and what you could not
open.
