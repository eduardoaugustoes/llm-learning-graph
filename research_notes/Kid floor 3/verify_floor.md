# Verification: part `floor` (run kid-floor-w3)

Input: `subgraph_floor.json` (1 node, 3 edges, 4 excluded) and `notes_floor.md`.

## Counts

| accept | accept-modified | reject | sources dropped |
|---|---|---|---|
| 0 | 1 | 0 | 0 |

## Modification

`elem.fractions-ratios-percentages.half-of-a-half`: accept-modified. One field changed, the `link` of edge 3
(`so-many-parts-out-of-all` -> `half-of-a-half`).

- Was: "... (02-weekend2.html:44)". Now: "... ('three out of four',
  lessons/next-word-machine/book/src/02-weekend2.html:51)".
- Evidence: `lessons/next-word-machine/book/src/02-weekend2.html:51` reads "We write that as 3/4. We read it 'three
  out of four'"; line 44 of the same file is the quiz "A cup has 5 'jungle' slips and 1 'river' slip".
- Not changed, outside this part's files: `graph.json` records `taught_in` of
  `elem.fractions-ratios-percentages.so-many-parts-out-of-all` as `02-weekend2.html:44` and of
  `lm.ngram.next-word-relative-frequency` as `:46`; `notes_floor.md` (edge table, row 3) and
  `subgraph_sentence.json` (edge `next-word-relative-frequency` -> `chance-of-two-words-in-a-row`,
  "02-weekend2.html:44-46") carry the same line numbers.

## Rejects

None.

## Sources re-opened (all HTTP 200, read in full, every quote found verbatim)

| Source | Found |
|---|---|
| https://f10.vcaa.vic.edu.au/learning-areas/mathematics/curriculum | Banner "You are viewing the Victorian Curriculum F-10 Version 2.0". In the page data, code VC2M2N03: the content description, the elaboration "demonstrating that a quarter is a half of a half and that an eighth is a half of a quarter", the elaboration "equally folding a strip of paper ... half of a collection of 10 counters", and extract MAT2-E04 "part-whole relationships of halves, quarters and eighths in measurement contexts". No year on the page. |
| ACARA F-6 docx (v9.australiancurriculum.edu.au, URL in the file) | Footer "Australian Curriculum: Mathematics F-10 Version 9.0 Curriculum content F-6"; "© Australian Curriculum, Assessment and Reporting Authority 2022"; AC9M2N03 in the Year 2 section with the same description and the "half of a half" elaboration. |
| gov.uk, National curriculum in England: mathematics programmes of study | "Updated 28 September 2021". Year 1: "name a half as 1 of 2 equal parts", "name a quarter as 1 of 4 equal parts". Year 2 note: "40 ÷ 2 = 20, 20 is a half of 40". Year 6: "multiply simple pairs of proper fractions ... 1/4 × 1/2 = 1/8". "half of a half": 0 occurrences on the page. |
| https://corestandards.org/wp-content/uploads/2023/09/Math_Standards1.pdf | "Common Core State Standards for Mathematics", 93 pages, created 2010. Grade 1, Geometry, item 3: "Partition circles and rectangles into two and four equal shares ... creates smaller shares." "half of a half": 0 occurrences. |
| https://topdrawer.aamt.edu.au/Patterns/Activities/Folding-patterns | "Take a 30 cm long strip of paper and fold it in two ... Unfold the strip and check that there are four equal parts and three folds. Ask the students to identify quarters."; the table; "Year 2: Recognise and interpret common uses of halves, quarters and eighths of shapes and collections ACMNA033"; "Able students could be asked to predict the 10th row of the table". No year on the page. |
| https://nrich.maths.org/problems/paper-halving | "Paper Halving", "Age 5 to 11"; "In how many different ways can you halve an A4 sheet of paper?"; "How will you know if they are halves?"; "Possible extension: Repeat the same for thirds." One halving only, as the entry says. |

## Template checks

- `competence_check` starts "You can", done with a strip and 4 bricks, answers "1 out of 4" and "1 out of 8"; no
  product of fractions, no renamed fraction (`BRIEF.md:50`).
- `learn_from`: three task or unit pages with URL, all opened.
- Necessity: the dependent `lm.ngram.chance-of-two-words-in-a-row` (in `subgraph_sentence.json`) has the check "write
  the brick numbers 4, 2, 1 under 'Baloo sat in', and write ... 1 out of 4"; the step named in `necessity` is in it.
  The Baloo cup (ran 1, sat 1) and the sat cup (by 1, in 1) follow from the story at
  `lessons/next-word-machine/kit/build.py:14-16`.
- Fields of the round brief: `kind` atom, `hours` 0.5, `taught_in` "", `status` stable-foundation; placement of the
  whole idea at Level 2 / Year 2 is stated by two pages read.
- Canonical id: `graph.json` (744 nodes) and `research_notes/Recursive expansion/aliases.json` hold no node for half
  of a half. `cs.algorithms.logarithm-as-repeated-halving` and `se.debugging.search-by-halving` are other concepts.
  The existing nodes named in `excluded` (`same-amount-two-names`, `doubling-each-time`) exist under those ids.
- Edges: none of the 3 is already in `graph.json`; none ends at a one-dot `elem.*` node.
  `python3 merge.py --extra "research_notes/Kid floor 3"` with both parts in the folder: `Problems: 0`.

## Could not open

Nothing. All six cited URLs opened.

## Concerns

- Edge 2 (`sharing-equally` -> `half-of-a-half`) is also implied through `sharing-equally` -> `fraction-of-a-number`
  (in `graph.json`) and edge 1. `notes_floor.md` states it; whether implied edges stay is the controller's call.
- No source read shows the brick form (halve 4 objects twice, name the 1 left as 1 out of 4); the curriculum
  elaborations give half of a collection and half of a half of "shapes and objects" on separate lines.
  `notes_floor.md` lists this as a gap; the node writes no placement the pages do not state.
- The stale `:44` / `:46` line numbers in `graph.json` `taught_in` and in `subgraph_sentence.json` are for the
  controller and the verifier of part `sentence`.
