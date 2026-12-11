# Roadmap after Weekend 2: four routes for Weekend 3 and beyond

Written 11/12/2026 by the `lesson-explore` workflow (Rank stage). Exploration only: `graph.json`, the book and the
sheets are unchanged. This file is the only thing written in the repo.

**The question.** Take Weekend 2 as done. See the alternatives for the next weekends, their benefits, rank them, and
say how to go on; if a next step is too big, break it down and say how the graph would change.

**State it starts from.** 17 nodes taught, Weekends 1 and 2 done (`lesson_path.py status`). Target:
`arch.objective.autoregressive-next-token`. `lesson_path.py next lessons/next-word-machine/stamps.json` gives:

- READY `elem.chance-and-likelihood.list-everything-that-can-happen` (child-sized, nothing missing).
- needs `lm.ngram.sentence-probability-chain-rule` (not child-sized, 55 untaught below, missing
  `elem.multiplication-division` and `math.prob.conditional-bayes`).
- the target itself (250 untaught below, 8 parents missing).

The target has 9 parents in `graph.json`. One is taught (`lm.ngram.sampling-from-bigram-model`). The only other parent
whose own parents are partly taught is `lm.ngram.sentence-probability-chain-rule` (taught parents:
`lm.ngram.next-word-relative-frequency`, `lm.ngram.markov-assumption`).

## Ranking

Scores are 1 to 5, 5 is best. Cost 5 means cheap.

| Rank | Route | Goal | Granularity | Hands-on | Continuity | Cost | Sum | Weekends | New nodes / edges |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A. The chance of a whole sentence (a part of a part) | 5 | 3 | 5 | 3 | 3 | 19 | 3 (W3-W5) | 7 / 18 |
| 2 | B. Two words back | 2 | 3 | 4 | 5 | 3 | 17 | 4 (W3-W6) | 10 / 18 + the route's own |
| 3 | D. List everything that can happen | 3 | 3 | 3 | 3 | 3 | 15 | 4 (W3-W6) | 8 / 24 |
| 4 | C. A machine that learns from wins and losses (HER) | 1 | 2 | 5 | 3 | 1 | 12 | 5 to 6 (W3-W8) | 9 / 19 |

**Decision proposed to the mentor: route A, with two small additions taken from the other routes.**

1. Put `elem.chance-and-likelihood.list-everything-that-can-happen` at the front of route A instead of in its
   Weekend 4. It is the one READY node, and `graph.json` has it as a parent of
   `elem.chance-and-likelihood.chance-as-a-part-of-all`, which Weekend 2 already taught: the book is one step ahead
   of the graph there. Route C sizes its bare check (coin and die) at about ten minutes at the table. Cost: Weekend 3
   grows from 145 to about 155-175 minutes; if that is too long, the fold (sitting 3) moves to Sunday morning.
2. Keep route B's Weekend 3 (cover cards and sheet P6) as a one-weekend stop after route A, not before. It finishes
   the trigram half of the `lm.ngram.markov-assumption` check and uses the printed P6. Route B's Weekends 5 and 6
   are not recommended: they rest on the idea the graph rejected (see route B, risks).

Routes C and D are not recommended as routes. D ends where A begins and its useful atoms are already inside A. C is the
best game but is off the path today.

**What every route needs before `lesson` can stamp its Weekend 3.** Every route's first weekend contains at least one
atom that is not in `graph.json`. So `lesson` will stop at Decompose with `MERGE_NEEDED`, or the atoms are merged first
by a research round (graph-research skill). The breakdowns below are the input for that round; nothing is merged yet.

**One decision is the mentor's in every route except B.** `02-weekend2.html:173` ends: "Next weekend: why the machine
says silly things, and what changes when it remembers two words instead of one." Routes A, C and D do something else
next weekend. Either that sentence is edited (it touches a stamped weekend) or Weekend 3 opens with one line that says
the plan changed.

---

## Route A. The chance of a whole sentence (a part of a part)

**Idea.** The child finds how likely a whole sentence of their machine is: a part of a part at every word. Longer
sentences are rarer; one step that never happened gives chance 0.

**Toward the target.** Reaches `lm.ngram.sentence-probability-chain-rule`, a direct parent of the target (edge text:
"the sequence log-likelihood as a sum of next-token log-probabilities is the logarithm of this product"). It is the
only route that teaches a direct parent in 3 weekends. Still missing afterwards for that node:
`elem.multiplication-division` (hub) and `math.prob.conditional-bayes`.

### Weekends

| Weekend | Title | Atoms | Minutes |
|---|---|---|---|
| 3 | A part of a part: how likely is "Baloo sat in"? | sharing-equally, fraction-of-a-number, half-of-a-half (new), chance-of-two-words-in-a-row (new) | 20 + 30 + 25 + 45 = 120, plus the game |
| 4 | The tree of next words | list-everything-that-can-happen, two-in-a-row-by-listing, sentence-tree (new), unequal-branches-share-the-bricks (new) | 20 + 30 + 40 + 40 = 130 |
| 5 | The chance of a whole sentence | share-bricks-down-a-sentence (new), longer-sentence-smaller-chance (new), unseen-step-gives-zero (new), the node's own check with 9 bricks | 45 + 20 + 15 + 30 = 110 |

### Atoms in order

| # | Atom | In graph | Placement at ages 5-9 |
|---|---|---|---|
| 1 | `elem.multiplication-division.sharing-equally` | yes | England Year 1 (non-statutory); Common Core 3.OA.A.2 |
| 2 | `elem.fractions-ratios-percentages.fraction-of-a-number` | yes | England Year 3 statutory, fractions of a discrete set |
| 3 | `elem.fractions-ratios-percentages.half-of-a-half` | new | Victorian Level 2, VC2M2N03; ACARA AC9M2N03 |
| 4 | `lm.ngram.chance-of-two-words-in-a-row` | new | none for the idea; each move placed (Year 3, Level 3) |
| 5 | `elem.chance-and-likelihood.list-everything-that-can-happen` | yes | Victorian Level 3, VC2M3P02 |
| 6 | `elem.chance-and-likelihood.two-in-a-row-by-listing` | yes | none at 5-9 (Common Core Grade 7); NRICH 7312, age 5-11 |
| 7 | `lm.ngram.sentence-tree` (even splits only) | new | none for a chance tree; NRICH 7312 for the tree as a list |
| 8 | `lm.ngram.unequal-branches-share-the-bricks` | new | none; NRICH 9853 works with 10 and 11 year-olds |
| 9 | `lm.ngram.share-bricks-down-a-sentence` | new | none for the path; each step is Year 3 |
| 10 | `lm.ngram.longer-sentence-smaller-chance` | new | none for the idea; the comparison is Year 3 |
| 11 | `lm.ngram.unseen-step-gives-zero` | new | Victorian Level 3, VC2M3P01, for "impossible" only |
| 12 | `lm.ngram.sentence-probability-chain-rule`, check done with bricks | yes | written as a product: England Year 6; with bricks each step is Year 3 |

**Too big, and how it was broken down.** The route as first drawn had a Weekend 4 tree where the child counts the
ends. On the real cups that gives wrong chances (Baloo: ran 1, sat 1; ran: to 3, fast 1; sat: by 1, in 1: one branch
per slip gives 6 ends, one per word gives 1/4 for "Baloo ran fast", true chance 1/8), and the full tree never ends
(river -> ran -> to -> the -> river). So the tree became two atoms: an even tree where counting is right (from "sat"),
and the uneven case done by sharing bricks. The node's own check ("2/3 x 2/3 x 1/2 x 1/2 = 1/9") is Year 6 as written;
with 9 bricks it comes out in whole numbers (9, 6, 4, 2, 1).

**Graph change if merged.** 7 new atoms, 18 new edges, no existing node redefined. Edges 3, 7 and 9 of the breakdown
put `sharing-equally`, `fraction-of-a-number` and `two-in-a-row-by-listing` on the path; today they reach the target
only through a hub (`tools/lesson_path.py:56`, `reaches_target` skips hubs), so a weekend that teaches them fails the
path gate until those edges exist. For Weekend 3 alone: 2 new atoms and edges 1-5.

### First project: Weekend 3, "A part of a part"

- **Materials.** 12 bricks of one colour; the Weekend 2 cups with P4 slips; P2, P5, P1 as printed; 3 paper strips;
  one new sheet P10 "Bricks and roads".
- **Saturday, 75 min, three sittings.** (1) Deal 8 bricks onto the piles of the "the" cup, then onto the 4 slips of
  the "ran" cup: 8 ÷ 2 = 4, 8 ÷ 4 = 2. (2) Slide the three "to" slips together with their bricks: 3/4 of 8 is 6;
  then 1/3 and 2/3 of 12 on the Mowgli cup, 1/2 of 4 on the Baloo cup. (3) Fold a strip twice: half of a half is a
  quarter; three folds: 1/8; write ran / sat, then by / in on the third strip.
- **Sunday, 45 min plus a game.** On the P10 road Baloo -> sat -> in: 4 bricks, deal on the Baloo cup (2 go on to
  "sat"), deal on the sat cup (1 goes on to "in"). Write "1 out of 4"; the folded strip shows the same quarter. Again
  with 12 bricks (6, 3), then run the machine from the Baloo cup 12 times and tally. Game "Brick bet": bet on the
  ending from Shere Khan, then 12 runs.
- **Check, on P10.** A: 12 sweets to 3 children, 12 ÷ 3 = 4. B: 12 dots, 3 groups, colour 2, "2/3 of 12 is 8".
  C: stick the folded strip, write the two "half of" lines. D: brick numbers under the road (4, 2, 1), "1 out of 4",
  and the 12-run tally. Each is the atom's competence check itself.
- **New sheet.** P10, two sides, not printed, so free to design. No frozen sheet changes.

### Benefits

- The only route that reaches a direct parent of the target, in 3 weekends.
- The child's hands do the concept: the bricks that move along the road are the chance. The check is the same action.
- Payoff in the first weekend: a prediction (about 3 of 12) that the real machine then confirms or misses.
- Its floor atoms (sharing, fraction of a number, listing, two in a row) are the ones routes B and D also need.
- Weekend 2 already planted the hook: "Baloo climbed the river" cannot be written (`02-weekend2.html:119-123`).

### Risks

- 6 of 12 pieces have no source at ages 5-9 for the idea itself; only the single moves are placed. The graph already
  carries atoms on that footing (`two-in-a-row-by-listing`, `chance-as-a-part-of-all`). A strict reading of the
  child-atom definition would reject them. Mentor's call.
- `unequal-branches-share-the-bricks` (Weekend 4) is the hardest atom; nearest source is age 10-11.
- No slack: 360 minutes in 12 sittings. Weekend 3 has four atoms and five new words or signs (÷, half, quarter,
  1/8, "of").
- Equal fractions are not taught (`same-amount-two-names` was cut from Weekend 2, commit a971329). Every answer must
  stay "so many out of so many"; the text must never say 3/12 is 1/4.
- The 12-run tally shows 2, 3 or 4 with chance 0.68. The text needs "about 3".
- Brick counts limit the sentences: 18 bricks ("Mowgli saw Shere Khan."), 36 ("Baloo sat in the trees."). "Baloo
  sat in the river." from the start cup needs 288; do not use it.
- P6 stays unused for three weekends and line 173 of Weekend 2 promises another topic.
- Not verified: whether a tenth sheet changes the frozen hashes. `kit/build.py:229-234` hashes only the sheets in
  `PRINTED`, one hash each, which suggests not; the build was not run.

### choose (Weekend 3)

```
elem.multiplication-division.sharing-equally
elem.fractions-ratios-percentages.fraction-of-a-number
elem.fractions-ratios-percentages.half-of-a-half        (new, merge first)
lm.ngram.chance-of-two-words-in-a-row                   (new, merge first)
```

With addition 1 above, put `elem.chance-and-likelihood.list-everything-that-can-happen` first in this list.

---

## Route B. Two words back

**Idea.** A longer memory with the printed P6: it stops one silly sentence, not all, and more memory means more rows
with fewer marks in each.

**Toward the target.** No new parent of the target. `lm.ngram.markov-assumption` is already marked taught
(`stamps.json`, teaches, line 153); Weekend 3 finishes the trigram half of its check. Its only child is
`lm.ngram.sentence-probability-chain-rule`.

### Weekends

| Weekend | Title | Atoms | Minutes |
|---|---|---|---|
| 3 | The machine that looks two words back | last-word-only (new), trigram-count-table (new), same-place-two-rows (new) | 25 + 40 + 25 = 90 |
| 4 | The two-word machine | two-word-machine-sampling (new), longer-context-fewer-marks (new), equal-groups | 45 + 30 + 30 = 105 (first two assumed) |
| 5 | Rows that could exist | rows-and-columns-of-dots, all-pairs-in-a-grid (new), seen-rows-and-empty-rows (new) | 30 + 35 + 30 = 95 |
| 6 | One more word back | one-more-word-back-times-again (new), no-table-for-every-history (new) | 30 + 30 = 60 (second assumed) |

### Atoms in order

| # | Atom | In graph | Placement at ages 5-9 |
|---|---|---|---|
| 1 | `lm.ngram.markov-assumption.last-word-only` | new | none for the idea; table skill England Year 2, Common Core 1.MD.C.4 |
| 2 | `lm.ngram.trigram-count-table` | new | England Year 2 statistics (tally charts and tables); none for the two-word label |
| 3 | `lm.ngram.markov-assumption.same-place-two-rows` | new | none for comparing two tables |
| 4 | `lm.ngram.two-word-machine-sampling` | new | not sized in the breakdown |
| 5 | `lm.ngram.longer-context-fewer-marks` | new | not sized in the breakdown |
| 6 | `elem.multiplication-division.equal-groups` | yes | Common Core 3.OA.A.1; England Year 2 |
| 7 | `elem.multiplication-division.rows-and-columns-of-dots` | yes | Common Core 2.OA.C.4; England Year 2 |
| 8 | `math.discrete.counting.all-pairs-in-a-grid` | new | England Year 3 correspondence problems; NRICH The School Trip, age 5-7 |
| 9 | `lm.ngram.rows-grow-with-context.seen-rows-and-empty-rows` | new | none for empty rows |
| 10 | `lm.ngram.rows-grow-with-context.one-more-word-back-times-again` | new | doubling: England Year 1 note, NRICH Magic Plant (quoted from graph.json, not re-fetched) |
| 11 | `arch.objective.no-table-for-every-history` | new | not sized in the breakdown |

**Too big, and how it was broken down.** "16 groups of 16" is two-digit times two-digit (England Year 5). The child
does the idea on lists they can draw: 3 words give 9 rows, 5 words give 25 (5 in the story, 20 empty), and 2 words give
2, 4, 8 rows for one, two, three words back. The book states 16, 21, 256 without asking them to compute. Weekend 5 as
first drawn held about 185 minutes and became two weekends.

**Graph change if merged.** 6 new atoms and 18 edges from the breakdown, plus the route's own 4 new nodes: 10 in all.
The Weekend 2 stamp "teaches `lm.ngram.markov-assumption`, line 153" would move to `last-word-only`. For Weekend 3
alone: 3 new atoms and edges 1-8.

### First project: Weekend 3, "The machine that looks two words back"

- **Materials.** P1, the child's P2, P5, P6 (key folded under), the Weekend 2 cups, two plain cover cards, one more
  cup, one hand-written "fast" slip, three paper strips. No new sheet.
- **Saturday, 90 min, three steps.** (1) Cover all but the last word of "Mowgli ran" and "The river ran": both show
  "ran", same P2 row; circle the hidden word; then write the dictated "The river ran to the trees." (2) Slide two
  cover cards along P1 with a two-word gap and tally the four blank rows of P6; unfold the key. (3) For the place
  after "The river ran" copy both rows, write 3/4 and 0 out of 1 for "to", make a "river ran" cup and pull ten times
  from each.
- **Sunday, 45 min: "The checker".** The grown-up runs the one-word machine; the child checks each new word from
  the third on against the P6 key and says "go on" or "stop". Ten sentences into three piles. Then two dictated
  sentences: "The river ran to the trees." is stopped; "Mowgli ran to the river ran fast." is not.
- **Check.** One hand-written page, parts A, B, C, one per atom; together they are the child-sized form of the
  `lm.ngram.markov-assumption` check, except its start-mark context.

### Benefits

- Best continuity: it is the weekend line 173 of Weekend 2 promises, and P6 is already printed for it.
- Cheapest first weekend: no new sheet, 90 minutes, three atoms.
- Closes a real gap: Weekend 2 covers "looks only at the last word" in one sentence with no exercise
  (`02-weekend2.html:153`).
- The checker game is a good make-and-play, and it reuses the Weekend 1 action (one pass, one mark per thing).

### Risks

- No progress toward a new parent of the target. `lesson_path.py next` will show the same frontier afterwards
  unless the three atoms are merged and the Weekend 2 stamp is moved.
- Weekends 5 and 6 repeat a node the graph rejected: `lm.ngram.sparsity-of-count-tables` "fails the necessity test"
  (`research_notes/Kid floor/verify_middle.md:40`; listed under reject at line 12). Merging
  `rows-grow-with-context` and `no-table-for-every-history -> target` needs a controller decision, or they stay
  book-only and off the path.
- P6 has no start rows (`kit/build.py:36-37`), so the checker starts at the third word and the graph check's
  start context is not proven. P6 cannot change.
- The key silly sentence comes out 1 time in 192, so it is dictated.
- The two-word machine mostly copies the story (16 of 21 rows hold one mark). Ten sentences will look alike.
- "0 out of 1" is new notation; a one-slip cup breaks the Weekend 2 rule that such a row needs no cup
  (`02-weekend2.html:75`). Each needs one sentence.
- Times for three of the route's nodes are assumed, not sized.

### choose (Weekend 3)

```
lm.ngram.markov-assumption.last-word-only          (new, merge first)
lm.ngram.trigram-count-table                       (new, merge first)
lm.ngram.markov-assumption.same-place-two-rows     (new, merge first)
```

Passing `lm.ngram.markov-assumption` instead makes `lesson` stop at Decompose with `MERGE_NEEDED` for these three.

---

## Route D. List everything that can happen

**Idea.** Write down every result before giving a chance: coin, die, a cup, then two in a row.

**Toward the target.** Its first node is the only READY one. It reaches no direct parent; by Weekend 6 it arrives at a
counter version of the chain rule, which is route A's content, one weekend later than route A.

### Weekends

| Weekend | Title | Atoms | Minutes |
|---|---|---|---|
| 3 | Everything that can happen | list-everything-that-can-happen, the-words-a-cup-can-give (new) | 30 + 30 = 60 |
| 4 | Two in a row | two-in-a-row-by-listing, two-draws-listed-as-pairs (new), results-that-fit-a-rule (new) | 30 + 40 + 30 = 100 |
| 5 | The sentence tree | sentence-tree (new), sharing-equally, fraction-of-a-number | 45 + 30 + 30 = 105 |
| 6 | A part of a part | a-part-of-a-part (new), sentence-chance-with-counters (new) | 45 + 45 = 90 |

Left out of the weekends: `two-questions-with-and-or-not`, `two-overlapping-rings` (new) and `multiply-two-fractions`
(new, Year 6). The first two serve only the Venn step of `math.prob.outcomes-events`.

### Atoms in order

| # | Atom | In graph | Placement at ages 5-9 |
|---|---|---|---|
| 1 | `elem.chance-and-likelihood.list-everything-that-can-happen` | yes | Victorian Level 3, VC2M3P02; NZ Level Two S2-3 (mirror) |
| 2 | `lm.ngram.the-words-a-cup-can-give` | new | NZ Level Two S2-3 (mirror; level-to-age from memory); Victorian Level 5 is above the band |
| 3 | `elem.chance-and-likelihood.two-in-a-row-by-listing` | yes | none verified at 5-9 |
| 4 | `lm.ngram.two-draws-listed-as-pairs` | new | England Year 3 correspondence problems; NRICH Three Ball Line Up, age 5-7 |
| 5 | `elem.chance-and-likelihood.results-that-fit-a-rule` | new | none found |
| 6 | `lm.ngram.sentence-tree` | new | none for the tree drawing |
| 7 | `elem.multiplication-division.sharing-equally` | yes | as in route A |
| 8 | `elem.fractions-ratios-percentages.fraction-of-a-number` | yes | as in route A |
| 9 | `lm.ngram.a-part-of-a-part` | new | each step Year 3; none for the idea |
| 10 | `lm.ngram.sentence-chance-with-counters` | new | none for the sentence form |

**Too big, and how it was broken down.** Same node as route A (`sentence-probability-chain-rule`), same answer:
counters in place of a product of fractions. The tree is cut at three words deep, because river -> ran loops.

**Graph change if merged.** 8 new nodes, 24 new edges, one field update (a curriculum entry on
`two-in-a-row-by-listing`). For Weekend 3 alone: 1 new atom and 3 edges.

### First project: Weekend 3, "Everything that can happen"

- **Materials.** A coin, a die, the nine cups, P2, P5, sticky notes, new sheet P10 "What can happen?" (a
  hand-ruled page also works).
- **Saturday, 60 min, two sittings.** (1) Write the list for a coin before tossing, toss 10 times and tick; the
  same for a die; the 6 under 1/6 is the length of the list. (2) Tip out the "ran" cup, pile equal slips, write one
  word per pile: 2 words, 4 slips, piles not the same; then the other eight cups. Trap question: "the ran list has 2
  words; is the chance of 'to' 1/2?" (3/4).
- **Sunday.** Make a label for every cup ("This cup can say: to, fast"). Play "Was it on the list?" (12 pulls)
  and "Can it say it?" (follow a spoken sentence by the labels: "Baloo climbed the trees." stops at the Baloo label).
- **Check.** One page, five items; items 1 to 3 are the two competence checks, 4 is the trap, 5 is "climbed".

### Benefits

- Stampable soonest: the first node is READY and its check needs only a coin and a die.
- Lightest weekend (60 minutes of new ideas); no print needed.
- Repairs an order gap: `list-everything-that-can-happen` is a parent of the already taught
  `chance-as-a-part-of-all` in `graph.json`.
- The labelled cups and "Can it say it?" are useful later for chance 0 in route A.

### Risks

- Slowest toward the target: four weekends, no direct parent, and it ends on route A's Weekend 3 content.
- The route's Weekend 4 example was wrong as first drawn: the four Baloo pairs are 3/8, 1/8, 2/8, 2/8, not 1 of 4
  each. Pairs can be listed as possible or not; chances wait for the part-of-a-part atom.
- `the-words-a-cup-can-give` is thin: Weekend 1's piles on Weekend 2's cups. A merge reviewer may fold it into
  node 1 as a second check.
- "Equally likely or not" is placed at Victorian Level 5 (age 10-11); the 7-9 placement rests on a mirror page.
- "Result" changes meaning (a slip in Weekend 2, a different word here); the text must say so.
- Line 173 of Weekend 2 and P6 as in route A, for four weekends instead of three.

### choose (Weekend 3)

```
elem.chance-and-likelihood.list-everything-that-can-happen
lm.ngram.the-words-a-cup-can-give                  (new, merge first)
```

The first id alone can run through `lesson` today with no merge.

---

## Route C. A machine that learns from wins and losses (HER)

**Idea.** A second cup machine plays Hexapawn and gets better because a brick is taken out after each loss.

**Toward the target.** Aims at `ml.neural-nets-backprop` and `ml.softmax-classification` (parents of the target)
through `math.opt.gradient-descent-sgd` and `ml.supervised-learning-generalisation`. No `rl.*` node is an ancestor of
the target, so the HER weekends are off the path. The only on-path node in its first two weekends is
`list-everything-that-can-happen`. Its on-path part is Weekends 6 to 8.

### Weekends

| Weekend | Title | Atoms | On path |
|---|---|---|---|
| 3 | HER, a machine that plays with no plan | Hexapawn rules (activity), list-everything-that-can-happen, a-cup-for-every-position (new) | 1 of 3 |
| 4 | HER learns, part 1 (games 1-20) | change-the-cup-after-a-loss (new) | no |
| 5 | HER learns, part 2 (games 21-40) | line-going-up-or-down, two-ways-to-fill-the-cups (new) | only by a contested edge |
| 6 | Examples that carry their answer | guess-the-rule, test-on-new-examples (new) | yes, if merged |
| 7 | The brick jar | how-far-off (new), change-a-little-and-try-again (new), step-too-big-step-too-small (new) | yes, if merged |
| 8 | The dog cards | points-rule (new), two-step-machine, set-the-points-to-fit (new) | yes, if merged |

### Atoms in order

| # | Atom | In graph | Placement at ages 5-9 |
|---|---|---|---|
| 1 | Hexapawn rules (activity, not a node) | no | AI Unplugged and Candy Computer: "primary school", no age in years |
| 2 | `elem.chance-and-likelihood.list-everything-that-can-happen` | yes | Victorian Level 3 |
| 3 | `ml.learning.a-cup-for-every-position` | new | AI4K12 3-A-vi, grades 3-5 (K-2 "N/A") |
| 4 | `ml.learning.change-the-cup-after-a-loss` | new | AI4K12 3-A-vi, grades 3-5 |
| 5 | `elem.reading-graphs-and-tables.line-going-up-or-down` | yes | England Year 4 (non-statutory) |
| 6 | `ml.learning.two-ways-to-fill-the-cups` | new | AI4K12 3-A-i, K-2 |
| 7 | `elem.functions-as-rules.guess-the-rule` | yes | NRICH, age 5-7 and 7-11 |
| 8 | `ml.learning.test-on-new-examples` | new | AI4K12 3-A-iii, grades 3-5; England science, Years 3-4 |
| 9 | `ml.learning.how-far-off` | new | Common Core 2.MD.A.3-4 |
| 10 | `ml.learning.change-a-little-and-try-again` | new | NRICH trial and improvement, age 5-11 |
| 11 | `ml.learning.step-too-big-step-too-small` | new | none for the idea |
| 12 | `ml.learning.points-rule` | new | AI4K12 3-B-i, grades 3-5 |
| 13 | `elem.functions-as-rules.two-step-machine` | yes | NRICH, age 7-11 |
| 14 | `ml.learning.set-the-points-to-fit` | new | AI4K12 3-B-ii, grades 3-5 (by hand only) |

**Too big, and how it was broken down.** The three ml parents cannot be reached by a child: the learning rule is
AI4K12 grades 6-8 and backpropagation 9-12. The child-sized form is "change the points by hand until the cards come
out right". The HER games are too long for one weekend: 36 games at an estimated 2.5 minutes are about 90 minutes, so
they are split over two weekends. A simulation of the kit's rules gives 4.8 losses in games 1-10 and 0.9 in games
31-40; HER still loses now and then after game 40.

**Graph change if merged.** 9 new atoms, 19 edges. Six of the atoms would be on the path; the two HER atoms come on
only through edge 9 (`two-ways-to-fill-the-cups -> ml.supervised-learning-generalisation`), which fails the necessity
test the Kid floor round used.

### First project: Weekend 3, "HER, a machine that plays a game with no plan"

- **Materials.** P7, P8 (printed), 19 cups, 47 bricks (19 red, 17 blue, 8 yellow, 3 green), a coin, a die, new
  sheet P10 "HER's moves". P9 stays clean for Weekend 4.
- **Saturday, 105 min, three sittings.** (1) Cut the pawns, act out each rule, five games person against person.
  (2) List coin and die results; then for the boards of cups 2, 8 and 6 draw every move HER can make before seeing
  the card (3, 2, 3). (3) Tape cards 1 and 2 to cups, one brick per arrow; draw a brick without looking six times.
- **Sunday, 70 min.** Build all 19 cups (47 bricks for 47 moves), stand them by 1st, 2nd, 3rd move, play ten
  games with the brick always going back. HER wins about 3 or 4 in 10 by luck. Closing question: "What could we do
  to a cup so that HER stops making the same bad move?"
- **Check, on P10.** A: mark white's moves and judge three end boards. B: coin, die, and three boards without
  arrows. C: bricks for a card, the cup for a mirror board, the fill-the-gaps sentence, "chance of blue?" (1/3).

### Benefits

- The strongest game of the four; a machine that visibly improves is the first meeting with "learning".
- P7, P8 and P9 are already printed for it.
- Opens the second half of the target's parents (the ml.* side), which no other route touches.
- Reuses the Weekend 2 action (draw without looking; the cup is the list made into bricks).

### Risks

- Off the path: Weekends 3 and 4 cannot be stamped on the graph as it stands; the path gate blocks them.
- No learning happens in Weekend 3; the payoff is in Weekends 4 and 5.
- Most expensive: 5 to 6 weekends, 9 new atoms, 47 bricks in four colours, new sheets for the later weekends.
- Placement is thin: six atoms rest on one source (the AI4K12 chart, a US guideline marked "Draft"), at the lower
  edge of its band (ages 8-11).
- Finding the cup among 19 cards, 16 with mirror pictures, is the hard part of every game.
- The competence checks are drafts, not tried with a child; minutes per game are estimated.

### choose (Weekend 3)

```
elem.chance-and-likelihood.list-everything-that-can-happen
ml.learning.a-cup-for-every-position               (new, merge first; off the path until a link is accepted)
```

---

## What this exploration overturned

- **"The workflow breaks a too-big step down and changes the graph."** Half right. `lesson` stops at Decompose
  with `MERGE_NEEDED`; the graph changes only when a research round's atoms are merged
  (`docs/workflows/README.md:153-155`). This exploration changed nothing in the graph. It lists what each merge
  would add.
- **Route A, "count the leaves of the tree".** Wrong on the real cups; replaced by an even tree plus sharing bricks.
- **Route A, "two atoms in Weekend 3".** Four are needed: the child cannot move "half of the bricks" without
  `sharing-equally` and `fraction-of-a-number`.
- **Route B, "three weekends, 16 groups of 16".** Four weekends; the child never computes 16 x 16.
- **Route C, "three weekends, HER leads to the chatbot".** Five to six weekends, and HER itself is off the path;
  the on-path part is the "how far off, change a little, points rule" group.
- **Route D, "ran-to, ran-fast, sat-by, sat-in like HH, HT, TH, TT".** The four pairs are not equally likely.
- **Old plan and Weekend 2, line 173: "next is two words back".** That weekend finishes a taught node; it does not
  move the frontier.

## Open, and whose call

| Open point | Whose call |
|---|---|
| Which route; whether to take the proposed A plus `list-everything` first, with B's Weekend 3 afterwards | mentor |
| Accept atoms with no curriculum source at 5-9 for the idea itself, when every single move is placed | mentor |
| Edit `02-weekend2.html:173` (a stamped weekend) or open Weekend 3 with one line about the change | mentor |
| Merge of the chosen route's Weekend 3 atoms and edges (research round), then `lesson` with `mode: "next"` | controller |
| Ids outside the Kid floor naming rule (`math.discrete.counting.all-pairs-in-a-grid`, `ml.learning.*`) | controller |
| Does a tenth sheet leave the frozen hashes unchanged (run `kit/build.py` once in the lesson run) | controller |

## Evidence and limits

- Checked in this stage against the repo: the frontier (`lesson_path.py next`); the target's 9 parents and the
  parents and children of the nodes named above (`graph.json` edges); `02-weekend2.html:173`;
  `kit/build.py:229-234`; `verify_middle.md:12` and `:40`; `tools/lesson_path.py:56`;
  `docs/workflows/README.md:140-155`.
- Taken from the Explore stage and not re-checked here: all curriculum passages and URLs, the cup counts and
  brick walks, the simulations of HER, the minutes per atom, the book line numbers other than 173.
- Scores are judgments on the five criteria, not measurements. Sums are a plain addition with equal weights. With
  goal counted twice the sums are A 24, B 19, D 18, C 13: the order does not change, and B and D come close.
- No write-up artifact was published: the workflow names this file as the record, and `lessons/` is private.
