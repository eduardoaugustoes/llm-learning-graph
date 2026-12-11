# Notes, part `sentence` (round Kid floor 3)

File: `subgraph_sentence.json`. 5 new atoms, 14 edges, 10 excluded (after the fix round, see the last section; before
it: 6 atoms, 16 edges, 9 excluded). Expands `lm.ngram.sentence-probability-chain-rule`
(not redefined). Every cup number below was recomputed from the story at `lessons/next-word-machine/kit/build.py:14-16`.

## The atoms in teaching order

| Weekend | Atom | Hours | Check (brick numbers) | Dependent whose check uses it |
|---|---|---|---|---|
| 3 | `lm.ngram.chance-of-two-words-in-a-row` | 0.75 | "Baloo sat in" from the Baloo cup: 4, 2, 1; 1 out of 4 | `share-bricks-down-a-sentence`, `sentence-tree` |
| 4 | `lm.ngram.sentence-tree` | 0.67 | tree of the next three words from "sat": 4 ends; "sat in the trees" 1 out of 4; bricks 4, 2, 2, 1 | `unequal-branches-share-the-bricks` |
| 4 | `lm.ngram.unequal-branches-share-the-bricks` | 0.67 | tree from the Baloo cup has 4 ends; 8 bricks: ran 4, then to 3, fast 1; "Baloo ran fast" 1 out of 8 | `share-bricks-down-a-sentence` |
| 5 | `lm.ngram.share-bricks-down-a-sentence` | 0.75 | "Mowgli saw Shere Khan." from the start cup: 18, 6, 2, 2, 1; 1 out of 18 | `sentence-probability-chain-rule` |
| 5 | `lm.ngram.unseen-step-gives-zero` | 0.25 | "Baloo climbed the river.": 9, 2, 0; 0 out of 9 | `sentence-probability-chain-rule` |

Weekend 3 teaches, before the first atom above: `elem.multiplication-division.sharing-equally`,
`elem.fractions-ratios-percentages.fraction-of-a-number`, the coin-and-die listing
(`elem.chance-and-likelihood.list-everything-that-can-happen`) and
`elem.fractions-ratios-percentages.half-of-a-half` (part `floor`). Weekend 4 teaches
`elem.chance-and-likelihood.two-in-a-row-by-listing` before `sentence-tree`.

No atom was split: each is 0.75 hours or less. One was left out in the fix round:
`lm.ngram.longer-sentence-smaller-chance` (0.33 hours; no dependent's check uses it; see "Fix round").

## The leaf's own check, done with bricks

Cups of the three sentences (SLP3 section 3.1.2): start mark: I 2, Sam 1. I: am 2, do 1. am: Sam 1, end mark 1.
Sam: end mark 1, I 1. Walk for "I am Sam": 9 at the start mark, 6 on I, 4 on am, 2 on Sam, 1 on the end mark: 1 out of 9
(the leaf's 2/3 x 2/3 x 1/2 x 1/2 = 1/9). Atoms used by that walk:

- `lm.ngram.share-bricks-down-a-sentence`: the walk from the start mark to the end mark and the answer "1 out of 9".
- `lm.ngram.unequal-branches-share-the-bricks`: start mark (I has 2 of 3 slips: 6 of 9) and the I cup (am has 2 of
  3 slips: 4 of 6).
- `lm.ngram.chance-of-two-words-in-a-row`: each deal-and-carry step.
- `elem.fractions-ratios-percentages.fraction-of-a-number`: 2/3 of 9 is 6, 2/3 of 6 is 4.
- `elem.fractions-ratios-percentages.half-of-a-half`: the last two steps, 4, 2, 1.
- `lm.ngram.next-word-relative-frequency` (taught): reading each cup's chance.
- `lm.ngram.unseen-step-gives-zero`: "I am ham" stops at the am cup (no "ham" slip): 0 out of 9.

## Sources opened and the passages re-read

Jurafsky and Martin, Speech and Language Processing, 3rd ed. draft of August 19, 2026, chapter 3,
https://web.stanford.edu/~jurafsky/slp3/3.pdf (PDF downloaded, text extracted with `pdftotext`):

| Atom | Passage |
|---|---|
| chance-of-two-words-in-a-row | section 3.1.1, Eq. 3.9: "we can compute the probability of a complete word sequence by substituting Eq. 3.7 into Eq. 3.4"; section 3.1.2: "P(am\|I) = 2/3", "P(Sam\|am) = 1/2" |
| sentence-tree | section 3.1.2, footnote 1: "Without an end-symbol, instead of the sentence probabilities of all sentences summing to one, the sentence probabilities for all sentences of a given length would sum to one."; section 3.4: "We next choose a random bigram starting with w" |
| unequal-branches-share-the-bricks | section 3.1.2, Eq. 3.10: "normalize by the sum of all the bigrams that share the same first word"; "P(I\|<s>) = 2/3", "P(Sam\|<s>) = 1/3" |
| share-bricks-down-a-sentence | section 3.1.2, after Figure 3.2: "by simply multiplying the appropriate bigram probabilities together … = 0.25 × 0.33 × 0.0011 × 0.5 × 0.68 = 0.000031" |
| longer-sentence-smaller-chance (left out; the passage backs the `excluded` entry) | section 3.1.3: "the more probabilities we multiply together, the smaller the product becomes"; section 3.3: "the probability of a test set gets smaller the longer the text" |
| unseen-step-gives-zero | section 3.6: "if the probability of any word in the test set is 0, the probability of the whole test set is 0" |

Curriculum pages:

- England National Curriculum, mathematics programmes of study (gov.uk,
  https://www.gov.uk/government/publications/national-curriculum-in-england-mathematics-programmes-of-study/national-curriculum-in-england-mathematics-programmes-of-study).
  Year 2: "write simple fractions, for example 1/2 of 6 = 3 and recognise the equivalence of 2/4 and 1/2". Year 3:
  "recognise, find and write fractions of a discrete set of objects: unit fractions and non-unit fractions with small
  denominators"; "compare and order unit fractions, and fractions with the same denominators"; "compare and order
  numbers up to 1,000"; note: "Pupils understand the relation between unit fractions as operators (fractions of), and
  division by integers." Year 6: "multiply simple pairs of proper fractions, writing the answer in its simplest form
  [for example, 1/4 × 1/2 = 1/8]".
- Victorian Curriculum F-10 Version 2.0, Mathematics (https://f10.vcaa.vic.edu.au/learning-areas/mathematics/curriculum;
  content descriptions read from the page's embedded data). VC2M1N06 (equal sharing), VC2M2N03 ("connect halves,
  quarters and eighths through repeated halving"), VC2M3P01 ("identify some events as ‘certain’ or ‘impossible’"),
  VC2M3P02 ("identify and describe possible outcomes"), VC2M5P01 ("equally likely outcomes and compare to those that
  are not equally likely").
- Common Core State Standards for Mathematics (https://corestandards.org/wp-content/uploads/2023/09/Math_Standards1.pdf):
  3.OA.A.2 (shares), 7.SP.C.8 and 8b (tree diagrams, Grade 7).
- NRICH. The two numbers in the brief are articles, not tasks: https://nrich.maths.org/7312 redirects to "Progression
  in Primary Probability" (Lynne McClure, 2011, age 5 to 11, https://nrich.maths.org/articles/progression-primary-probability)
  and https://nrich.maths.org/9853 to "Why Start With Tree Diagrams?" (Jenny Gage, 2013, listed age 11 to 14,
  https://nrich.maths.org/articles/why-start-tree-diagrams). Tasks opened: "The Hair Colour Game" (age 7 to 11,
  https://nrich.maths.org/problems/hair-colour-game) and "Which Team Will Win?" (age 11 to 14,
  https://nrich.maths.org/problems/which-team-will-win).

Finding with a consequence for the book: the NRICH article "Why Start With Tree Diagrams?" describes the brick method
under another name. It fills a tree "with the expected number of each outcome at each stage … to find expected results
in whole numbers (natural frequencies)", reports that "10 and 11 year-old students were quite comfortable" doing so for
a die with four yellow and two blue faces over 36 games, and states "It is crucial not to rush into fractions too
soon." It is the nearest published source for `unequal-branches-share-the-bricks` and
`share-bricks-down-a-sentence`; its pupils are 10 to 11, not 8.

## Atoms with no placement of the whole idea at age 5 to 9

| Atom | Nearest placement of the whole idea | Single moves placed at 5 to 9 |
|---|---|---|
| chance-of-two-words-in-a-row | Common Core Grade 7 (7.SP.C.8); as a product, England Year 6 | sharing (Victorian Level 1, Common Core Grade 3); 1/2 of a set (England Year 2); fraction of a set (England Year 3); repeated halving (Victorian Level 2) |
| sentence-tree | Common Core Grade 7 (7.SP.C.8b); NRICH: "lower years of secondary school" | tree for sorting (NRICH Hair Colour Game, age 7 to 11); possible outcomes (Victorian Level 3) |
| unequal-branches-share-the-bricks | Victorian Level 5 (VC2M5P01); NRICH lessons with ages 10 to 11 | fraction of a set (England Year 3); sharing (Victorian Level 1, Common Core Grade 3) |
| share-bricks-down-a-sentence | England Year 6 (product); Common Core Grade 7 | fraction of a set and "fractions of" as division (England Year 3); sharing (Common Core Grade 3) |
| unseen-step-gives-zero | none found for "one impossible step makes the whole run impossible" | the word "impossible" (Victorian Level 3, VC2M3P01) |

All five stand on the footing the brief allows (one entry per single move, stated in `status_note`), the same footing as
the existing `elem.chance-and-likelihood.two-in-a-row-by-listing`.

## Edges kept and dropped

Brief edges 4 to 18: 13 kept, each with a `link` that names the cup numbers. One edge added. Edges 14 and 17 dropped
in the fix round with their node.

| # | Edge | Decision | Step of the dependent's check that uses it |
|---|---|---|---|
| 4 | half-of-a-half -> chance-of-two-words-in-a-row | kept | 4, 2, 1 is halving twice; the answer "1 out of 4" |
| 5 | fraction-of-a-number -> chance-of-two-words-in-a-row | kept | 1/2 of 4 is 2, 1/2 of 2 is 1 |
| 6 | next-word-relative-frequency -> chance-of-two-words-in-a-row | kept | "sat" is 1 slip of 2, "in" is 1 slip of 2 |
| 7 | two-in-a-row-by-listing -> sentence-tree | kept | counting 4 ends, one is 1 of 4 |
| 8 | sampling-from-bigram-model -> sentence-tree | kept | each branch is one draw; "in" has no cup and goes to "the" |
| 9 | chance-of-two-words-in-a-row -> sentence-tree | kept | the brick check 4, 2, 2, 1 |
| 10 | sentence-tree -> unequal-branches-share-the-bricks | kept | the tree from Baloo and its 4 ends |
| 11 | fraction-of-a-number -> unequal-branches-share-the-bricks | kept | 3/4 of 4 and 1/4 of 4 on the ran cup |
| 12 | chance-of-two-words-in-a-row -> share-bricks-down-a-sentence | kept | the step repeated: 18, 6, 2, 2, 1 |
| 13 | unequal-branches-share-the-bricks -> share-bricks-down-a-sentence | kept | start cup: 18 bricks on 9 slips, Mowgli 6 |
| 14 | share-bricks-down-a-sentence -> longer-sentence-smaller-chance | dropped (fix round) | the node is left out |
| 15 | share-bricks-down-a-sentence -> unseen-step-gives-zero | kept | the walk 9, 2, 0 |
| 16 | share-bricks-down-a-sentence -> sentence-probability-chain-rule | kept | "compute … = 1/9", as 9, 6, 4, 2, 1 |
| 17 | longer-sentence-smaller-chance -> sentence-probability-chain-rule | dropped (fix round) | no step of the leaf's check uses it; see below |
| 18 | unseen-step-gives-zero -> sentence-probability-chain-rule | kept | "say why I am ham gets 0" |
| new | elem.chance-and-likelihood.more-likely-less-likely -> unseen-step-gives-zero | added | "impossible": the taught node's check has "name one word that is impossible to draw" |

**Edge 17 and the atom `longer-sentence-smaller-chance`.** The leaf's `competence_check` in `graph.json` reads
"compute the chance of '<s> I am Sam </s>' … as 2/3 x 2/3 x 1/2 x 1/2 = 1/9, and say why '<s> I am ham </s>' gets 0".
Both steps work without this atom. What the leaf holds of it is the last sentence of its `definition`: "Longer sentences
get smaller products." The brief's rule ("an atom that no dependent's check uses is left out") read strictly would
leaves the atom out. Decision (fix round, after the verifier's reject): the atom and edges 14 and 17 are removed and the
atom is listed in `excluded`. Consequence: nothing else changes; none of the 10 chains below passes through it.

**The added edge.** `elem.chance-and-likelihood.more-likely-less-likely` is taught (`stamps.json`, Weekend 2, line 42).
It is a two-dot node, so the edge does not end at or pass through a hub.

Edges considered and not added: `sharing-equally` -> `chance-of-two-words-in-a-row` (the dealing is already carried by
the existing edge `sharing-equally` -> `fraction-of-a-number` and by floor edge 2).

## The 10 chains of the path condition

Checked by script on `graph.json` plus this file's edges plus floor edges 1 to 3: no cycle; no edge of this part ends
at a one-dot `elem.*` node; every dependent is an `lm.ngram.*` node; no edge repeats one already in `graph.json`.
Every node in every chain is a two-dot `elem.*` node or an `lm.ngram.*` node.

1. `elem.multiplication-division.sharing-equally` -> `elem.fractions-ratios-percentages.fraction-of-a-number` ->
   `lm.ngram.chance-of-two-words-in-a-row` -> `lm.ngram.share-bricks-down-a-sentence` ->
   `lm.ngram.sentence-probability-chain-rule`
2. `elem.fractions-ratios-percentages.fraction-of-a-number` -> `lm.ngram.chance-of-two-words-in-a-row` ->
   `lm.ngram.share-bricks-down-a-sentence` -> `lm.ngram.sentence-probability-chain-rule`
3. `elem.chance-and-likelihood.list-everything-that-can-happen` ->
   `elem.chance-and-likelihood.two-in-a-row-by-listing` -> `lm.ngram.sentence-tree` ->
   `lm.ngram.unequal-branches-share-the-bricks` -> `lm.ngram.share-bricks-down-a-sentence` ->
   `lm.ngram.sentence-probability-chain-rule`
4. `elem.chance-and-likelihood.two-in-a-row-by-listing` -> `lm.ngram.sentence-tree` ->
   `lm.ngram.unequal-branches-share-the-bricks` -> `lm.ngram.share-bricks-down-a-sentence` ->
   `lm.ngram.sentence-probability-chain-rule`
5. `elem.fractions-ratios-percentages.half-of-a-half` -> `lm.ngram.chance-of-two-words-in-a-row` ->
   `lm.ngram.share-bricks-down-a-sentence` -> `lm.ngram.sentence-probability-chain-rule`
6. `lm.ngram.chance-of-two-words-in-a-row` -> `lm.ngram.share-bricks-down-a-sentence` ->
   `lm.ngram.sentence-probability-chain-rule`
7. `lm.ngram.sentence-tree` -> `lm.ngram.unequal-branches-share-the-bricks` ->
   `lm.ngram.share-bricks-down-a-sentence` -> `lm.ngram.sentence-probability-chain-rule`
8. `lm.ngram.unequal-branches-share-the-bricks` -> `lm.ngram.share-bricks-down-a-sentence` ->
   `lm.ngram.sentence-probability-chain-rule`
9. `lm.ngram.share-bricks-down-a-sentence` -> `lm.ngram.sentence-probability-chain-rule`
10. `lm.ngram.unseen-step-gives-zero` -> `lm.ngram.sentence-probability-chain-rule`

The brief asked for 11 chains; the eleventh was `lm.ngram.longer-sentence-smaller-chance` ->
`lm.ngram.sentence-probability-chain-rule`, removed with its node in the fix round.

Chain 5 needs no floor edge. Chain 3 already had a second route in `graph.json` before this round:
`list-everything-that-can-happen` -> `elem.chance-and-likelihood.chance-as-a-part-of-all` ->
`lm.ngram.next-word-relative-frequency` -> `lm.ngram.sentence-probability-chain-rule`.

Stop rule, first half: every path this part adds ends in `lm.ngram.next-word-relative-frequency`,
`lm.ngram.sampling-from-bigram-model` or `elem.chance-and-likelihood.more-likely-less-likely` (taught, Weekend 2,
`python3 tools/lesson_path.py --course lessons/next-word-machine status`), in the `elementary` atom
`elem.multiplication-division.sharing-equally`, or in atoms this route teaches in Weekends 3 and 4.

## Findings that change what the book can write

- **The "the" cup breaks dealing by slips.** The cup has 8 slips (river 4, trees 4). In "Baloo sat in the trees." with
  36 bricks, and in the tree from "sat" with 4 bricks, only 2 bricks arrive there: 2 bricks cannot go onto 8 slips.
  The walk stays in whole numbers only when the child deals one brick to each of the two equal piles. The
  `sentence-tree` check says so in words; `share-bricks-down-a-sentence` uses "Mowgli saw Shere Khan." (18 bricks),
  which never passes the "the" cup. Dealing by single slips through "the" from the start cup needs 144 bricks for
  "Baloo sat in the trees.".
- **"Impossible" is not yet a book word.** `02-weekend2.html:121-122` says "can never"; the word "impossible" does
  not occur in `02-weekend2.html`. The `unseen-step-gives-zero` check accepts "can never write it".
- **Line numbers.** The brief's `02-weekend2.html:119` is right for the "Baloo climbed the river" question. The
  edge links here use the lines of `stamps.json` (chance 3/4 at :51, row chance at :53, the steps at :97); the older
  `taught_in` values in `graph.json` (:44, :46, :90) point at earlier line numbers of the same file.
- **Brick numbers recomputed.** "Baloo sat in": 4, 2, 1 and 12, 6, 3. "Baloo ran fast": 8, 4, 1. "Mowgli saw Shere
  Khan.": 18, 6, 2, 2, 1. "Baloo sat in the trees.": 36, 8, 4, 2, 2, 1, 1. "Baloo sat in the river.": 288, 64, 32,
  16, 16, 8, 6. "I am Sam": 9, 6, 4, 2, 1. All agree with the brief.

## Contested

Nothing in the language-model content. The open point is the placement: no curriculum source read puts chained chances
at age 5 to 9 in any form, and the nearest classroom report (NRICH) is for ages 10 to 11.

## Gaps and what could not be opened

- Not tried, by the brief: Khan Academy pages and corestandards.org per-standard pages.
- The Australian Curriculum v9 site was not opened in this part; no claim rests on it (AC9M2N03 belongs to part
  `floor`).
- The Victorian page states each code's content description in its embedded data; the level of each code was read
  from the code itself (VC2M3… is Level 3), not from a heading next to it.
- The NRICH worksheets linked from "Which Team Will Win?" (the tree and 2-way table) were not opened.
- No source was found for a child of 8 doing whole-number shares along a path of three or more dependent draws; the
  claim that it fits 45 minutes is the route's estimate (`roadmap-weekend3.md`, route A, minutes column), not a
  sourced fact.
- The Maths Is Fun page named in `learn_from` of `sentence-tree`
  (https://www.mathsisfun.com/data/probability-tree-diagrams.html) opened (HTTP 200, "two tosses of a coin"); it gives
  no school year and is used only as a resource, not as a placement.
- `verdicts_sentence.json` and `verify_sentence.md` are the verifier's files; the researcher did not write them.

## Fix round

- Left out: `lm.ngram.longer-sentence-smaller-chance` ("One more word never makes the chance bigger", 0.33 hours),
  with brief edges 14 and 17. Evidence: `graph.json`, node `lm.ngram.sentence-probability-chain-rule`,
  `competence_check` ("compute ... = 1/9, and say why '<s> I am ham </s>' gets 0"): neither step uses the atom, and the
  leaf was its only dependent. Rules: `research_notes/BRIEF_TEMPLATE.md` section 3; `BRIEF.md`, field `necessity`.
- The file now has 5 atoms, 14 edges, 10 excluded; the path condition covers 10 nodes (4 existing atoms, `half-of-a-half`
  of part `floor`, 5 atoms of this part).
- Consequence for the book: Weekend 5 loses a graph atom of 20 minutes. The idea can stay as a remark on the row
  18, 6, 2, 2, 1; a stamp for it has no node to point at.
- Consequence for the brief: `BRIEF.md` lines 102, 132 and 135 still name the id and edges 14 and 17; the brief was not
  edited.
- Open, the mentor's call: give the idea a node by adding a dependent whose check uses it (the leaf's check would have
  to change, which this round may not do).
