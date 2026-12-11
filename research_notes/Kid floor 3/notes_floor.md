# Notes: part `floor` (run kid-floor-w3)

File: `subgraph_floor.json` — 1 node (`atom`), 3 edges, 4 excluded. The two leaves
(`elem.multiplication-division.sharing-equally`, `elem.fractions-ratios-percentages.fraction-of-a-number`) have no
node entry here: they exist in `graph.json` and are child-sized (checks "12 ÷ 3 = 4 by dealing out", "2/3 of 12 is 8").

## The atom, in teaching order

Weekend 3, after `sharing-equally` and `fraction-of-a-number`, before `lm.ngram.chance-of-two-words-in-a-row`
(`lessons/next-word-machine/design/roadmap-weekend3.md:110`, Saturday sitting 3).

| Id | Kind | Hours | Check | Dependent and the step that needs it |
|---|---|---|---|---|
| `elem.fractions-ratios-percentages.half-of-a-half` | atom | 0.5 | Fold a strip in half 2 times, open, count: "half of a half is 1 out of 4"; third fold: "1 out of 8"; halve 4 bricks 2 times: 4, 2, 1, "1 out of 4". | `lm.ngram.chance-of-two-words-in-a-row` (written by part `sentence`; check in `BRIEF.md:98`): the last step, naming the 1 brick that reaches "in" as 1 out of the 4 at the start. |

Cup numbers used (`lessons/next-word-machine/kit/build.py:14`, as copied in `BRIEF.md:29-32`): Baloo: ran 1, sat 1;
sat: by 1, in 1. Both cups split in 2, so the walk Baloo -> sat -> in is two halvings: 4, 2, 1.

Answers are in the form "so many out of so many". The check writes no product of fractions and renames no fraction
(`BRIEF.md:50`).

## Curriculum passages re-read

- **Victorian Curriculum F-10 Version 2.0, Mathematics, Level 2, VC2M2N03**
  (https://f10.vcaa.vic.edu.au/learning-areas/mathematics/curriculum, content descriptions and elaborations read from
  the page data, as in `research_notes/Kid floor/notes_floor.md:140`): "recognise and describe one-half as one of 2
  equal parts of a whole and connect halves, quarters and eighths through repeated halving". Elaboration: "using
  repeated halving to subdivide shapes and objects in different ways to make corresponding halves, quarters and
  eighths; naming the parts and comparing the size of them to notice that they are all the same size; and
  demonstrating that a quarter is a half of a half and that an eighth is a half of a quarter". Elaboration: "equally
  folding a strip of paper, dividing a lump of playdough or separating a cup of water into 2 equal parts ... or
  comparing half of a collection of 10 counters with half of a shape or object". Level 2 achievement standard on the
  same page: "Students identify and represent part-whole relationships of halves, quarters and eighths in measurement
  contexts."
- **Australian Curriculum v9, Mathematics, Year 2, AC9M2N03** (ACARA download "Mathematics curriculum content F-6",
  https://v9.australiancurriculum.edu.au/content/dam/en/curriculum/ac-version-9/downloads/mathematics/mathematics-curriculum-content-f-6-v9.docx,
  copyright line "© Australian Curriculum, Assessment and Reporting Authority 2022"): the same content description,
  and the elaboration "... demonstrating that a quarter is a half of a half and that an eighth is a half of a
  quarter".
- **England National Curriculum, mathematics** (gov.uk, "Updated 28 September 2021"): Year 1 statutory, "recognise,
  find and name a half as 1 of 2 equal parts of an object, shape or quantity" and "recognise, find and name a quarter
  as 1 of 4 equal parts of an object, shape or quantity"; Year 2 non-statutory, "40 ÷ 2 = 20, 20 is a half of 40".
  The Year 1 and Year 2 text does not state that a quarter is a half of a half.
- **Common Core, Grade 1, Geometry, standard 3**
  (https://corestandards.org/wp-content/uploads/2023/09/Math_Standards1.pdf): "Partition circles and rectangles into
  two and four equal shares, describe the shares using the words halves, fourths, and quarters, and use the phrases
  half of, fourth of, and quarter of. ... decomposing into more equal shares creates smaller shares."
- **AAMT Top Drawer Teachers, "Folding patterns"**
  (https://topdrawer.aamt.edu.au/Patterns/Activities/Folding-patterns): "Take a 30 cm long strip of paper and fold it
  in two. ... Fold the strip again and then fold it in two a second time. ... Unfold the strip and check that there
  are four equal parts and three folds. Ask the students to identify quarters." Its curriculum link is Year 2,
  ACMNA033, a code of the earlier Australian Curriculum version.
- **NRICH, "Paper Halving", age 5 to 11** (https://nrich.maths.org/problems/paper-halving): "In how many different
  ways can you halve an A4 sheet of paper? ... How will you know if they are halves?" It covers one halving only.

Placement of the whole idea at age 5–9: stated by two sources read (Victorian Level 2, ACARA Year 2). This atom is
not on the "no placement of the whole idea" footing.

## Edges

Kept, all three of the brief's starting set:

| # | Edge | What the dependent uses |
|---|---|---|
| 1 | `fraction-of-a-number` -> `half-of-a-half` | "a half of" a number of bricks, 2 times: 1/2 of 4 is 2, 1/2 of 2 is 1 |
| 2 | `sharing-equally` -> `half-of-a-half` | dealing the bricks onto 2 slips: 4 ÷ 2 = 2, 2 ÷ 2 = 1 |
| 3 | `so-many-parts-out-of-all` -> `half-of-a-half` | naming the piece left: 1 out of 4 parts, 1 out of 8 parts (taught at `02-weekend2.html:44`) |

Dropped: none. Edge 2 is also implied through edge 1 (`sharing-equally` -> `fraction-of-a-number` is in
`graph.json`); it is kept because the brick half of the check is done by dealing, the move of `sharing-equally`
itself. Consequence if the controller wants no implied edges: edge 2 is the one to remove, and nothing on the path
changes.

Added: none. `elem.patterns-and-sequences.doubling-each-time` (2, 4, 8 parts) is not an edge: the check counts the
parts of the opened strip.

No edge of this part ends at a one-dot `elem.*` node.

## Path condition (this part's nodes)

Chains through two-dot `elem.*` and `lm.ngram.*` nodes only. The steps after `half-of-a-half` and after
`fraction-of-a-number` use edges 4, 5, 12 and 16, which part `sentence` writes.

- `elem.fractions-ratios-percentages.half-of-a-half` -> `lm.ngram.chance-of-two-words-in-a-row` ->
  `lm.ngram.share-bricks-down-a-sentence` -> `lm.ngram.sentence-probability-chain-rule`
- `elem.multiplication-division.sharing-equally` -> `elem.fractions-ratios-percentages.half-of-a-half` -> (as above);
  also `sharing-equally` -> `fraction-of-a-number` -> `lm.ngram.chance-of-two-words-in-a-row` -> ...
- `elem.fractions-ratios-percentages.fraction-of-a-number` -> `elem.fractions-ratios-percentages.half-of-a-half` ->
  (as above); also directly by edge 5.
- `elem.fractions-ratios-percentages.so-many-parts-out-of-all` -> `lm.ngram.next-word-relative-frequency` ->
  `lm.ngram.sentence-probability-chain-rule` (already in `graph.json`); also through `half-of-a-half` by edge 3.

The chains of `list-everything-that-can-happen`, `two-in-a-row-by-listing` and the six `lm.ngram.*` atoms belong to
`notes_sentence.md`.

Stop rule, this part: every path below `half-of-a-half` ends at `so-many-parts-out-of-all` (taught, Weekend 2,
`python3 tools/lesson_path.py --course lessons/next-word-machine status`) or at `sharing-equally` (`elementary`).

## Merge check

- `python3 merge.py --extra "research_notes/Kid floor 3"` with only this part's file present: `Nodes 745`,
  `Problems: 1`, "elem.fractions-ratios-percentages.half-of-a-half: does not reach ROOT". Its only outgoing edge is
  edge 4, which part `sentence` writes.
- Same command once `subgraph_sentence.json` was in the folder (run 11/12/2026): `Nodes 751  Edges 2529`,
  `Problems: 0`. That file holds the edge `half-of-a-half` -> `lm.ngram.chance-of-two-words-in-a-row`. No cycle.

## Excluded (4)

The written product 1/2 × 1/2 (England Year 6, passage quoted in the file); equal fractions (existing node
`same-amount-two-names`); sixteenths and the doubling rule; thirds by folding.

## Gaps and what did not open

- **Australian Curriculum v9 website**: the content-description page for AC9M2N03 on
  v9.australiancurriculum.edu.au returns only navigation and footer text to an agent (the content is loaded by
  script). The passage was read from ACARA's own F-6 download on the same site instead; the entry's URL is that file.
- **Victorian Curriculum**: no publication year on the page; `year` is `null`, as in the earlier round. The page gives
  levels, not ages; no age is written in the entry.
- **Top Drawer page**: no publication year found on the page; `year` is `null`. Its curriculum link is to the earlier
  Australian Curriculum code (ACMNA033), stated as such in the entry.
- **New Zealand pages** found by search (nzmaths.co.nz/node/39503, newzealandcurriculum.tahurangi.education.govt.nz):
  the first returned an empty home page, the second a block page (HTTP 403). Nothing from them is cited.
- **No NRICH task read does the second halving.** "Paper Halving", "Halving" and "Happy Halving" (age 5 to 7) each
  halve once. The fold-twice activity cited is the Top Drawer page.
- **Brick form of the idea**: no source read shows "halve 4 objects twice and name the 1 left as 1 out of 4". The
  Victorian and ACARA elaborations give halving a collection ("half of a set of 12 washers") and half of a half for
  "shapes and objects" as separate lines. The brick half of the check combines them.
- **Common Core**: the PDF numbers the standard as Grade 1, Geometry, item 3; the cluster letter (1.G.A.3) is not
  printed in the PDF and is not written in the entry.
