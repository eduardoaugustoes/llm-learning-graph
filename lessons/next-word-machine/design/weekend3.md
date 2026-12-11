# Weekend 3 design: A part of a part

How likely is "Baloo sat in"? The child builds a brick road, then measures the machine.

Status: design spec, 11/12/2026. Nothing in `book/` or `kit/` was changed and no build was run. The writing stage
turns this into `book/src/03-weekend3.html` and a `P10` entry in `kit/build.py`.

Paths below are relative to `lessons/next-word-machine/` unless they start with `graph.json` or `research_notes/`.

## The question

Weekend 2 ends: "Next weekend: how likely is a whole sentence, like “Baloo sat in”?" (`book/src/02-weekend2.html:173`,
last sentence of the grown-up box). Weekend 3 opens on that sentence and answers it on Sunday: 1 out of 4.

## Nodes, in order

| # | Node | Day | Min | Graph hours |
|---|------|-----|-----|-------------|
| 1 | `elem.chance-and-likelihood.list-everything-that-can-happen` | Sat, sitting 1 | 10 | 0.5 |
| 2 | `elem.multiplication-division.sharing-equally` | Sat, sitting 1 | 20 | 0.5 |
| 3 | `elem.fractions-ratios-percentages.fraction-of-a-number` | Sat, sitting 2 | 25 | 0.5 |
| 4 | `elem.fractions-ratios-percentages.half-of-a-half` | Sat, sitting 2 | 20 | 0.5 |
| 5 | `lm.ngram.chance-of-two-words-in-a-row` | Sun | 45 + game | 0.75 |

Saturday: 75 minutes in two sittings (30, break, 45). Sunday: 45 minutes, then the game. Total 120 minutes against
165 in the graph.

Order evidence: `python3 tools/lesson_path.py --course lessons/next-word-machine next` (run 11/12/2026) gives node 1
as the only READY node; node 3 is missing node 2; node 4 is missing nodes 2 and 3; node 5 is missing nodes 3 and 4.
Node 1 is not a prerequisite of node 5. It is first because the mentor chose it; it feeds
`elem.chance-and-likelihood.two-in-a-row-by-listing` and through it `lm.ngram.sentence-tree` (Weekend 4).

## Materials (whole weekend)

- 1 coin and 1 die (any board-game die). The die is the only object not already in the kit.
- 12 LEGO bricks of one colour (`book/src/01-weekend1.html:18`).
- Four of the nine Weekend 2 cups with their P4 slips: Baloo, sat, ran, Mowgli. For the extra road: Shere Khan.
  (`book/src/02-weekend2.html:93`; slips and labels at `:25-27`, `kit/build.py:152-155`.)
- 3 small plates or saucers.
- 3 paper strips, about 30 cm by 3 cm, cut from plain paper by the grown-up.
- Pencil, one colouring pencil, glue stick or tape.
- The child's own sheet P2 and sheet P1, as printed, only to read.
- New sheet P10 "Bricks on the slips", two sides.

Cup contents used, recomputed from the story at `kit/build.py:14-16` in this run:
Baloo ran 1, sat 1 (also asserted at `kit/build.py:47`); ran to 3, fast 1 (asserted at `:46`); sat by 1, in 1;
Mowgli ran 1, climbed 1, saw 1; Shere Khan sat 1, (end) 1. The last three rows have no assert today.

## Activity 1. The list (Saturday, 10 min)

Node: `elem.chance-and-likelihood.list-everything-that-can-happen`. Definition in `graph.json`: "Before giving a
chance, write down every result that can happen, each once: a coin has 2 (heads, tails); a die has 6 (1, 2, 3, 4, 5,
6)."

**Materials.** Coin, die, pencil, P10 side 1 (table 1), the Baloo cup, sheet P2.

**The child does.**
1. Holds the coin and looks at both sides. Writes the list before tossing, each result once: heads, tails. Counts: 2.
2. Turns the die in their fingers. Writes each face once: 1, 2, 3, 4, 5, 6. Counts: 6.
3. Game "Catch me out". The grown-up tosses the coin 10 times and rolls the die 12 times, and tries to get a result
   that is not on the list. The child puts one tally mark beside the result each time. A result with no place on the
   list is a point for the grown-up. There is none, so the child wins.
4. Looks at the table. Every mark sits beside a result on the list. A die face with no mark stays on the list.
5. Bridge to the cups. Tips out the Baloo cup and writes its list the same way: ran, sat. 2 results. The list was
   already there: it is the Baloo row of their sheet P2.

**Check (P10 part A).** Two empty boxes: "Write every result of one coin toss. How many?" and "Write every result of
one roll of a die. How many?" Expected: heads, tails, 2; 1 2 3 4 5 6, 6. This is the node's competence_check: "You can
write all the results of one coin toss and of one roll of a die, and count how many there are of each."

**Book check.** "You roll a die once. How many results are on the list?" 6 (correct) / 1 (that is one roll, not the
list) / 12 (that is how many times we rolled) / 2 (that is the coin).

**Reuses.** The tally mark and the row of sheet P2 (`book/src/01-weekend1.html:103`); "a cup is the row, made into
slips" (`book/src/02-weekend2.html:29`).

**Limit.** List only a cup where each slip is a different word (Baloo). The ran cup has 2 words on 4 slips; "each
result once" there would suggest a chance of 1/2 for "fast". Weekend 3 does not list that cup.

## Activity 2. Deal them out (Saturday, 20 min)

Node: `elem.multiplication-division.sharing-equally`. Definition: "Dividing shares a number into equal groups:
12 ÷ 3 = 4 because 12 things dealt out to 3 people give 4 each."

**Materials.** 12 bricks, 3 plates (a fourth place can be a slip of scrap), the ran cup, P10 side 1 (table 2).

**The child does.**
1. Puts 3 plates in a row and names them Mowgli, Baloo, Bagheera. Deals 12 bricks one at a time, plate after plate,
   until none is left. Counts one plate: 4. Checks that the others are the same.
2. Learns the sign ÷ ("shared into") and writes 12 ÷ 3 = 4 in table 2.
3. Does three more deals with their hands, one row and one ÷ line each: 12 into 2, 12 into 4, then the cup.
4. The cup: tips out the ran cup, lays its 4 slips in a row (to, to, to, fast), and deals 8 bricks, one onto each slip
   in turn. 2 on each slip: 8 ÷ 4 = 2. The slips stay on the table with their bricks.

Only numbers that deal evenly are used. Leftovers are not in the node.

**Check (P10 part B).** 12 sweets drawn in a row, 3 children drawn below. The child crosses out one sweet and draws
it under one child, one at a time and in turn. Then the child writes "12 ÷ 3 = __" and "each child gets __". Expected 4 and
4. This is the competence_check: "You can deal 12 drawn sweets to 3 children one at a time, and write 12 ÷ 3 and how
many each gets."

**Book check.** "8 bricks are dealt onto 4 slips. How many on each slip?" 2 (correct) / 4 (that is the number of
slips) / 8 (that is all the bricks) / 12 (that adds, it does not share).

**Reuses.** The bricks (`book/src/01-weekend1.html:18`); the ran cup and its four slips
(`book/src/02-weekend2.html:42`, `:93`).

## Activity 3. A part of the bricks (Saturday, 25 min)

Node: `elem.fractions-ratios-percentages.fraction-of-a-number`. Definition: "To find 2/3 of 12, share 12 into 3 equal
groups (4 in each) and take 2 of the groups (8)."

**Materials.** 12 bricks, the ran, Mowgli and Baloo cups, P10 side 1 (table 3), colouring pencil.

**The child does.**
1. The ran slips are still on the table, 2 bricks on each. The child slides the three "to" slips together with their bricks
   and counts: 6. Then reads last weekend's 3/4 in a new way: 3/4 of 8 is 6. The "fast" slip holds 1/4 of 8: 2.
2. Mowgli cup: lays out its 3 slips (ran, climbed, saw) and deals 12 bricks, 4 on each. Pushes one slip away: 1/3 of
   12 is 4. Pushes two slips together: 2/3 of 12 is 8.
3. Baloo cup: 2 slips (ran, sat), deals 4 bricks, 2 on each: 1/2 of 4 is 2. The word "half" is taught here: 1/2 is
   one of 2 equal parts, and its short name is a half.
4. Fills table 3, one row per cup: all the bricks, slips, bricks on one slip, the part, bricks in the part.
   ran 8, 4, 2, 3/4, 6. Mowgli 12, 3, 4, 2/3, 8. Baloo 4, 2, 2, 1/2, 2.
5. Says the rule in two moves: share into as many groups as the second number says; take as many groups as the first
   number says.

**Check (P10 part C).** An empty box. "Draw 12 dots. Ring them in 3 equal groups. Colour 2 groups. Write: 2/3 of 12 is
__." Expected 8. This is the competence_check: "You can draw 12 dots, ring them in 3 equal groups, colour 2 groups,
and write 2/3 of 12."

**Book check.** "What is 3/4 of 8?" 6 (correct) / 2 (that is one group, 1/4 of 8) / 4 (that is the number of groups) /
3 (that is how many groups you take, not the bricks in them).

**Reuses.** 3/4 as "three out of four" on the ran cup (`book/src/02-weekend2.html:51-53`); the Mowgli cup of the 1/3
quiz (`book/src/02-weekend2.html:55`).

## Activity 4. Half of a half (Saturday, 20 min)

Node: `elem.fractions-ratios-percentages.half-of-a-half`. Definition: "Halve a thing, then halve one of the halves:
the piece you hold is 1 of 4 equal parts of the whole, a quarter. Halve once more and it is 1 of 8 equal parts. ...
4 bricks halved 2 times go 4, 2, 1, and the 1 brick left is 1 out of the 4."

**Materials.** Strips 1 and 2, 4 bricks, colouring pencil, glue, P10 side 2 (table 4). No cups in this activity.

**The child does.**
1. Strip 1: folds it in half, opens it, counts 2 equal parts, colours one: a half.
2. Folds strip 1 in half and in half again without opening. Holds the folded piece: half of a half. Opens and counts:
   4 equal parts. One part is 1 out of 4. Its name is a quarter.
3. Strip 2: three folds, opens, counts 8. One part is "1 out of 8", written only in those words.
4. Writes what they counted in table 4: times folded 1, 2, 3; equal parts 2, 4, 8.
5. Bricks: 4 in a row, pushes half away (2 left), pushes half of those away (1 left). Writes 4, 2, 1. The brick left
   is 1 out of the 4, not 1 out of 2.

**Check (P10 part D).** The child glues strip 1 on the sheet and writes "half of a half is 1 out of __" (4). Then writes "1 out
of __" (8) for strip 2. Under four drawn bricks they cross out half two times and writes __, __, __ (4, 2, 1) and "1
out of __" (4). These are the three parts of the competence_check, in its order: "fold a paper strip in half 2 times,
open it, count the equal parts and write 'half of a half is 1 out of 4'; fold it a third time and write '1 out of 8';
then halve 4 bricks 2 times, write 4, 2, 1 under them and write '1 out of 4'."

**Book check.** "You fold a strip in half 2 times and open it. How many equal parts?" 4 (correct) / 2 (that is one
fold) / 3 (count the parts, not the fold lines) / 8 (that is three folds).

**Reuses.** "So many out of all" (`book/src/02-weekend2.html:51`); the word "half" from activity 3.

**Limit.** The node's status_note: "The eighth is used only as '1 out of 8 equal parts'; the written forms 1/8 and
1/2 x 1/2 are not part of this atom." The roadmap line "three folds: 1/8" (`design/roadmap-weekend3.md:111`) is not
copied.

## Activity 5. The brick road (Sunday, 45 min, then the game)

Node: `lm.ngram.chance-of-two-words-in-a-row`. Definition: "put bricks on the cup, deal them equally onto its slips,
carry the bricks of the first next word to that word's cup, deal them there, and look at the bricks on the second
next word. Those bricks, out of the bricks at the start, are the chance of the two words in a row."

**Materials.** 12 bricks, the Baloo and sat cups, strip 3, P10 side 2 (the road, table 5), the machine's steps in the
book (`book/src/02-weekend2.html:97`). For the extra road: the Shere Khan cup.

**Build (20 min).** The grown-up reads the question that closed Weekend 2.
1. Stands the Baloo cup and the sat cup on the table. Lays each cup's slips in a row in front of it: ran, sat; by, in.
2. Puts 4 bricks on the Baloo cup. Writes 4 under "Baloo" on the road.
3. Deals them onto the two slips, one at a time: 2 and 2.
4. Picks up the bricks on "sat" and carries them to the sat cup. Writes 2 under "sat". The 2 bricks on "ran" stay.
5. Deals them onto "by" and "in": 1 and 1. Writes 1 under "in".
6. Reads the road: 1 brick arrived, out of the 4 at the start. The chance that Baloo's next two words are "sat in" is
   1 out of 4.
7. Strip 3, the Baloo strip. Folds it in half, opens it, writes "ran" on one half and "sat" on the other. Then folds
   only the sat end in to the middle line, opens it, writes "by" and "in" on the two small parts, and colours "in".
   The coloured part is half of a half: the same 1 out of 4. The ran half has no second fold.
8. Does the road again with 12 bricks: 12, 6, 3. Writes: "the bricks say 3 out of 12".

**Measure, with the Brick bet (25 min).**
9. Before the runs, the text says: the bricks tell what happens most often, not every time.
10. Child and grown-up each write a guess: how many of 12 runs will give "sat in"?
11. The slips go back in the two cups. The child runs the machine from the Baloo cup 12 times: draw from Baloo; if it
    says "sat", draw from the sat cup; each slip goes back. After each run, one tally mark in table 5, in the row
    "sat in" or the row "something else".
12. Counts the "sat in" row and writes "the bricks said 3 out of 12; the machine gave __ out of 12". The nearer guess
    wins a brick. About 3, not always 3: you cannot know the next slip.

**If there is time.** The road "Shere Khan sat in", alone: 4 bricks on the Shere Khan cup (sat 2, (end) 2), carry the
sat bricks, deal (by 1, in 1). 4, 2, 1 again.

**Check (P10 part E).** Under the printed words "Baloo sat in", three empty boxes for the brick numbers (4, 2, 1) and
the line "The chance that Baloo's next two words are sat in: __ out of __" (1 out of 4). Filled while the bricks are
on the cups, then once more with the bricks put away. This is the competence_check: "put 4 bricks on the Baloo cup
(ran 1, sat 1), deal them onto the slips, carry the bricks of 'sat' to the sat cup (by 1, in 1), deal again, write the
brick numbers 4, 2, 1 under 'Baloo sat in', and write the chance that Baloo's next two words are 'sat in': 1 out of
4."

**Book checks.** (a) "You start with 4 bricks on the Baloo cup. How many reach in?" 1 (correct) / 2 (those reached
sat; deal them once more) / 4 (those are the bricks at the start) / 0 (sat has an in slip, so a brick gets there).
(b) "What is the chance of sat in after Baloo?" 1 out of 4 (correct) / 1 out of 2 (count from the bricks at the
start, not from the sat cup) / 2 out of 4 (that is the chance of sat alone) / 4 out of 4 (not every brick arrives).

**Reuses.** The walk-through that drew "Baloo", "sat", "in" (`book/src/02-weekend2.html:115`); steps 2 and 3 of the
machine (`book/src/02-weekend2.html:97`, same text as P5 at `kit/build.py:156-162`; sheet P5 itself is not needed);
draw, write, put back, count (`book/src/02-weekend2.html:38-40`); "you cannot know the next one"
(`stamps.json`, Weekend 2, line 38); the Baloo strip uses the fold of activity 4.

**Closing line of the weekend.** Names what comes next without teaching it: every sentence Baloo can start, drawn all
at once, and what happens when a cup is not even.

## New sheet: P10 "Bricks on the slips"

One sheet, two sides, not printed. It is the weekend's record, as P2 was for Weekend 1.

- **Side 1 (Saturday, sitting 1 and activity 3).**
  - Table 1 "What can happen?": a coin list with a tally column, a die list with a tally column, a "how many results"
    box each. Check A: two empty boxes.
  - Table 2 "Deal them out": columns bricks, groups, each gets; rows 12/3, 12/2, 12/4, 8/4; last column empty.
    Check B: 12 drawn sweets, 3 drawn children, "12 ÷ 3 = __", "each child gets __".
  - Table 3 "A part of the bricks": rows ran, Mowgli, Baloo; columns all the bricks, slips, bricks on one slip, the
    part, bricks in the part. Check C: an empty box for 12 dots, "2/3 of 12 is __".
- **Side 2 (activity 4 and Sunday).**
  - Table 4 "Fold and count": times folded 1, 2, 3; equal parts empty. Check D: a glue place for strip 1, "half of a
    half is 1 out of __", "1 out of __", four drawn bricks with three number boxes and "1 out of __".
  - The road "Baloo -> sat -> in", twice, three boxes each (4 bricks, then 12 bricks). Check E: "__ out of __".
  - Two guess lines, then table 5 "Run the machine 12 times": rows "sat in" and "something else", a tally cell and a
    count cell each, and the line "the bricks said 3 out of 12; the machine gave __ out of 12".
  - A blank road for "Shere Khan sat in".

Build notes for the writing stage:
- P10 is a new entry in `SHEETS` (`kit/build.py:226`) and stays out of `PRINTED` (`kit/build.py:229`).
- Its words and numbers are computed from `ONE["Baloo"]`, `ONE["sat"]`, `ONE["ran"]`, `ONE["Mowgli"]` and
  `ONE["Shere Khan"]`, not typed. Add asserts for the three rows that have none (sat, Mowgli, Shere Khan), next to
  `kit/build.py:44-50`.
- No frozen sheet changes. P1, P2 and P4 are used as printed.

## Decisions and evidence

**Winner: proposal 2** ("build the brick road, then measure the machine"). Scores, 1 to 5:

| Proposal | hands_on | proves_check | one_idea_each | continuity | home_materials |
|----------|----------|--------------|---------------|------------|----------------|
| 0 | 5 | 5 | 4 | 5 | 4 |
| 1 | 5 | 4 | 2 | 4 | 4 |
| 2 | 5 | 5 | 4 | 5 | 5 |

- **Proposal 2 over 0.** Both prove all five competence checks on paper and reuse the same objects. Proposal 2 has a
  drafted 4-option book check for every concept (the book rule); proposal 0 has one. Proposal 2 is 120 minutes with a
  75-minute Saturday; proposal 0 is 130 with an 85-minute Saturday in three sittings. Proposal 2 needs no blank
  slips, extra cups or rule card. Its table 5 with two rows keeps the Weekend 4 tree out.
- **Proposal 1 not chosen.** Its games add ideas that are not in the nodes. "Twelve" produces leftovers on a roll of
  5; the node has only equal groups. "Find my part" is a search game. Activity 1 lists the ran cup as "2 results from
  4 slips", which invites 1/2 for "fast". "My word's bricks" uses 4/8 and 3/9 and five cups in 30 minutes. The Brick
  bet with three endings (Baloo ran / sat by / sat in) is the tree of `lm.ngram.sentence-tree`, a later weekend.
  Sunday is 70 minutes. Check C prints the dots; the competence_check says "draw 12 dots".

**Grafted into the winner.**
- From proposal 1: "Catch me out". The grown-up tries to get a result that is not on the list. It makes the tally of
  activity 1 a game at no cost in minutes.
- From proposal 0: the list of a cup is its row on P2, and only one-slip-per-word cups are listed.
- From proposal 0: check B is cross out a sweet and draw it under a child, one at a time. Lines from 12 sweets to 3
  children tangle.
- From proposal 0: the Baloo strip is made on Sunday inside activity 5, not at the end of the fold sitting. Activity
  4 then holds one idea and no words from the cups.
- From proposal 0: the guesses are written before the 12 runs, so the measure and the Brick bet are the same 12 runs.
- From proposals 0 and 1: the road "Shere Khan sat in" done alone, as an extra.
- From proposal 1: P10 computed from `ONE` in `kit/build.py`, with asserts; and the sentence before the game that the
  bricks tell what happens most often, not every time.

**Changed in this spec, in none of the proposals.**
- Strip 3 gets its second fold only on the sat half (fold the sat end in to the middle line). This is the node's
  "halve one of the halves", and it removes the crease on the ran half that proposal 2 listed as a concern.
- Table 2 has four deals, not six, to fit 20 minutes with a new sign and a check. The Mowgli deal (12 on 3 slips) and
  the Baloo deal (4 on 2 slips) are done in activity 3, where they are needed.

**Claims tested.**
- "Weekend 2 ends 'Next weekend: ...'": true, it is the last sentence of line 173, inside the grown-up box
  (`sed -n 173p book/src/02-weekend2.html`). The child may not have read that box; the opening must restate the
  question, not point back to it.
- Cup rows: recomputed from the story with the tokenisation of `kit/build.py:21-27`; all five match the proposals.
- "The 12-run tally shows 2, 3 or 4 with chance 0.68": recomputed, binomial(12, 1/4): 0.684; chance of zero 0.032.
- "No ÷, half, quarter, coin, die, deal or share in Weekends 1 and 2": grep of `book/src/*.html` finds only "half of
  it" inside a quiz answer (`01-weekend1.html:110`), which does not teach the word.
- "Adding P10 leaves the frozen hashes unchanged": read in the code only. `kit/build.py:231` hashes each sheet in
  `PRINTED` on its own. Not run.

## Concerns and open calls

1. **Saturday load (mentor's call).** Four new ideas in 75 minutes. If it is too long, activity 4 moves to Sunday
   morning (Saturday 55, Sunday 65). That breaks "Saturday is new ideas".
2. **Minutes below the graph.** 120 against 165. The 10 minutes for the list is the mentor's figure against 0.5 h.
3. **Never write that 3 out of 12 is 1 out of 4.** Equal fractions are not taught
   (`design/roadmap-weekend3.md:137-138`). The two results stay separate. If the child asks: "yes, another weekend".
4. **The tally is noisy.** The text says "about 3" and treats a miss as what chance does.
5. **Stay off the ran branch on Sunday.** Carrying Baloo's ran bricks to the ran cup is
   `lm.ngram.unequal-branches-share-the-bricks` (its check: "write the chance of 'Baloo ran fast' as 1 out of 8").
   No tree is drawn and no ends are counted. The Baloo strip is the nearest thing to a tree; if the audit reads it as
   one, drop the words from the strip and keep the colour.
6. **New words and signs, each taught before use with its own check:** result, list, heads, tails, die, deal, share
   equally, ÷, "of" a number, half, quarter, carry. "Half" must come in activity 3, before the fold.
7. **No curriculum placement of the whole idea of node 5 at ages 5 to 9.** Its status_note: "No source read places
   the whole idea (the chance of two dependent draws in a row) at age 5 to 9." Only the single moves are placed.
   Accepted by the mentor with route A (`design/roadmap-weekend3.md:131-133`).
8. **Check E from memory** is a second pass, not part of the competence_check. Drop it if Sunday runs long.
9. **The Brick bet has little choice in it.** The child who trusts the bricks guesses 3; the grown-up must guess
   another number. It is a measure with a stake, not an open contest.
10. **Not done here.** No book text, no `kit/build.py` change, no build, no audit, no stamp. Curriculum URLs were not
    fetched again. This file is the record of the design step; `lessons/` is private, so no artifact was published.
