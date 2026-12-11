# Notes: part `floor` (run kid-floor-1)

Child atoms below ten `elem.*` nodes. File: `subgraph_floor.json` — 51 nodes (16 `elementary`, 35 `atom`), 94 edges,
11 excluded. `python3 merge.py --extra "research_notes/Kid floor"` reports `Problems: 0` with this file present
(run 10/12/2026). Built by a script kept in the scratch folder; the JSON is the record.

## Which competence_check each leaf was tested against

Each of the ten leaves is defined in several `research_notes/Atoms/subgraph_*.json` files with different checks.
`merge.py` keeps the first file read (alphabetical), so the check used for the necessity test is:

| Leaf | Check used | Source |
|---|---|---|
| `elem.patterns-and-sequences` | continue 2, 4, 8, 16, … and 5, 8, 11, … and state each rule | `subgraph_calculus.json:1092` |
| `elem.counting-and-place-value` | count a row starting from 0 or from 1, say which of two numbers is larger, say what the 4 in 4,307 is worth | `subgraph_computing.json:22` |
| `elem.reading-graphs-and-tables` | read a value off a line graph, find the largest entry of a table, say where a curve goes up or down | `subgraph_calculus.json:1144` |
| `elem.sorting-and-grouping` | sort ten cards by number, split a pile of cards into groups by suit | `subgraph_computing.json:324` |
| `elem.chance-and-likelihood` | the chance of heads, of rolling a six, of two heads in a row | `subgraph_calculus.json:832` |
| `elem.fractions-ratios-percentages` | simplify 6/8, compute 2/3 of 12, 4 to 6 is a ratio of 1.5, or +50% | `subgraph_calculus.json:936` |
| `elem.step-by-step-instructions` | follow a five-step recipe of arithmetic operations and report every intermediate result | `subgraph_calculus.json:1196` |
| `elem.if-then-logic` | apply 'if the total is over 10, it is not allowed' to a list of cases | `subgraph_calculus.json:988` |
| `elem.functions-as-rules` | fill an input-output table for 'double it and add one', guess the rule from a finished table | `subgraph_calculus.json:962` |
| `elem.multiplication-division` | multiply 23 × 14 as 23 × 10 + 23 × 4, divide 96 by 8 | `subgraph_calculus.json:1014` |

Five atoms pass the necessity test only against a **variant** check in `subgraph_computing.json`, and their
`necessity` field says so with the line: `step-by-step-instructions.go-back-and-repeat-until-stop` and
`.same-steps-same-result` (line 390), `if-then-logic.if-otherwise` and `.two-questions-with-and-or-not` (line 368),
`functions-as-rules.same-in-same-out` (line 258, and the 'guess the rule' step of the main check). Consequence: if
the controller counts only the merged check, these five are the ones to cut; three of them are taught by the book
(`02-weekend2.html:90`, `:92`).

## Decomposition per leaf

Arrows are edges, prerequisite → dependent. `(E)` = `elementary`. `[book]` = `taught_in` is set.

- **patterns-and-sequences** (5): `repeating-unit` (E) [book] → leaf; `add-the-same-each-time` (E) → `find-the-jump` →
  `same-jump-or-growing-jump` → leaf; `doubling-each-time` (E) → `same-jump-or-growing-jump`; `add-the-same`,
  `find-the-jump`, `doubling` also → leaf.
- **counting-and-place-value** (6): `one-mark-per-thing` (E) [book] → `start-at-zero-or-one` → leaf; `tens-and-ones` (E)
  → `which-number-is-larger` → leaf; `tens-and-ones` → `hundreds` → `thousands-and-zero-holds-a-place` → leaf.
- **reading-graphs-and-tables** (5): `rows-and-columns` (E) [book] → `largest-entry-in-a-table` → leaf;
  `read-a-bar-against-the-scale` (E) → `read-a-point-on-a-line-graph` → `line-going-up-or-down` → leaf.
- **sorting-and-grouping** (4): `group-by-one-property` (E) → `same-group-even-if-it-looks-different` [book] and
  `one-group-per-kind-then-count` [book] → leaf; `put-numbers-in-order` (E) → leaf.
- **chance-and-likelihood** (5): `you-cannot-know-the-next-one` (E) [book] → `more-likely-less-likely` [book] and
  `list-everything-that-can-happen` → `chance-as-a-part-of-all` [book] → `two-in-a-row-by-listing` → leaf.
- **fractions-ratios-percentages** (6): `so-many-parts-out-of-all` (E) [book] → `same-amount-two-names` [book] →
  `simplify-by-sharing-top-and-bottom` → leaf; `so-many-parts-out-of-all` → `fraction-of-a-number` → `times-as-much` →
  `percent-as-out-of-100` → leaf.
- **step-by-step-instructions** (4): `do-the-steps-in-order` (E) [book] → `use-the-answer-you-just-got`,
  `go-back-and-repeat-until-stop` [book], `same-steps-same-result` → leaf.
- **if-then-logic** (4): `yes-or-no-question` (E) → `if-yes-then-do` [book] → `if-otherwise` [book] → leaf;
  `yes-or-no-question` → `two-questions-with-and-or-not` → leaf.
- **functions-as-rules** (5): `number-machine` (E) → `same-in-same-out`, `in-out-table` → `two-step-machine`,
  `guess-the-rule` → leaf.
- **multiplication-division** (7): `equal-groups` (E) → `rows-and-columns-of-dots` → `split-a-number-to-multiply` →
  `two-digit-times-two-digit` → leaf; `equal-groups` → `times-ten` → `split…`, `two-digit…`; `sharing-equally` (E) →
  `divide-by-splitting` → leaf.

Edges between leaves (all inside this part's own ids): `fractions….so-many-parts-out-of-all` →
`chance….chance-as-a-part-of-all`; `multiplication-division.sharing-equally` → `fractions….simplify…` and
`fractions….fraction-of-a-number`; `multiplication-division.equal-groups` → `fractions….times-as-much`;
`counting….hundreds` → `multiplication-division.times-ten`; `reading….rows-and-columns` →
`functions….in-out-table`; `step-by-step….use-the-answer-you-just-got` and `patterns….doubling-each-time` →
`functions….two-step-machine`; `patterns….find-the-jump` → `functions….guess-the-rule`.

## What the book already teaches, and what it does not

Taught (14 atoms, `taught_in` set):

| Atom | Where |
|---|---|
| `patterns-and-sequences.repeating-unit` | `01-weekend1.html:20` (and `:22` for a three-item unit) |
| `counting-and-place-value.one-mark-per-thing` | `01-weekend1.html:74` |
| `reading-graphs-and-tables.rows-and-columns` | `01-weekend1.html:83` (reading across a row: `:87`) |
| `sorting-and-grouping.one-group-per-kind-then-count` | `01-weekend1.html:103` |
| `sorting-and-grouping.same-group-even-if-it-looks-different` | `01-weekend1.html:107` ("The" and "the") |
| `chance-and-likelihood.you-cannot-know-the-next-one` | `02-weekend2.html:31` (and `:33`) |
| `chance-and-likelihood.more-likely-less-likely` | `02-weekend2.html:35` |
| `chance-and-likelihood.chance-as-a-part-of-all` | `02-weekend2.html:44` (and `:46`) |
| `fractions-ratios-percentages.so-many-parts-out-of-all` | `02-weekend2.html:44` |
| `fractions-ratios-percentages.same-amount-two-names` | `02-weekend2.html:55` (4/8 is 1/2) |
| `step-by-step-instructions.do-the-steps-in-order` | `02-weekend2.html:88` |
| `step-by-step-instructions.go-back-and-repeat-until-stop` | `02-weekend2.html:92` |
| `if-then-logic.if-yes-then-do` | `02-weekend2.html:90` (rule step 4) |
| `if-then-logic.if-otherwise` | `02-weekend2.html:90` (rule step 3: has a cup / has no cup) |

The Weekend 2 lines are in the book text (run context, 10/12/2026).

Not taught by the book (37 atoms, `taught_in: ""`): all of patterns except `repeating-unit`; all of counting except
tally marks; `largest-entry-in-a-table` and the three graph atoms; `group-by-one-property` and `put-numbers-in-order`;
`list-everything-that-can-happen` and `two-in-a-row-by-listing`; `simplify…`, `fraction-of-a-number`, `times-as-much`,
`percent-as-out-of-100`; `use-the-answer-you-just-got`, `same-steps-same-result`; `yes-or-no-question`,
`two-questions-with-and-or-not`; all five function atoms; all seven multiplication and division atoms.

Consequences for the book:
- The book's "rule" (`02-weekend2.html:88`) is a list of steps; no line of the two weekends teaches a function as
  an in-out machine, though the course plan maps concept 6 to `elem.functions-as-rules`
  (`next-word-machine-course-plan.md`, Weekend 2, concept 6).
- Weekend 2 uses `list-everything-that-can-happen` without naming it (the slips in the cup are the list).
- Weekend 3 concept 10 (5 words → 25 two-word rows) needs `multiplication-division.equal-groups` and
  `rows-and-columns-of-dots`; neither is taught yet.

## Reach: age 8 now, or later school years

Placement is from the curriculum entries in each node (`status_note` carries the summary).

- **Placed at age 5–9 / K–3 by a source read this round (33 atoms):** all of patterns (5); counting except the last
  (5); `rows-and-columns`, `largest-entry-in-a-table`, `read-a-bar-against-the-scale`; all of sorting (4);
  `more-likely-less-likely`, `list-everything-that-can-happen` (Victorian Level 3); `so-many-parts-out-of-all`,
  `same-amount-two-names`, `fraction-of-a-number`; all of step-by-step (4); `yes-or-no-question`, `if-yes-then-do`,
  `if-otherwise` (Code.org Course D, "roughly a third grade level"; Victorian Level 3); `guess-the-rule`;
  `equal-groups`, `rows-and-columns-of-dots`, `sharing-equally`.
- **Edge of the range, Year 4 / Grade 3–4 / NRICH age 7–11 (10 atoms):** `thousands-and-zero-holds-a-place`,
  `read-a-point-on-a-line-graph`, `line-going-up-or-down`, `you-cannot-know-the-next-one` (Victorian Level 3 only),
  `number-machine`, `in-out-table`, `two-step-machine`, `two-questions-with-and-or-not`, `times-ten`,
  `split-a-number-to-multiply`.
- **Later years in every curriculum read (8 atoms):** `chance-as-a-part-of-all` (Victorian Level 6, Common Core
  Grade 7), `two-in-a-row-by-listing` (Grade 7), `simplify-by-sharing-top-and-bottom` (England Year 6 statutory),
  `times-as-much` with a non-whole factor (Year 6 / Grade 6), `percent-as-out-of-100` (Year 5 / Grade 6),
  `same-in-same-out` (named only in Grade 8), `two-digit-times-two-digit` (Grade 4 / Year 5),
  `divide-by-splitting` (Grade 4).
- Leaves whose check an 8-year-old cannot fully pass from school content alone: `chance-and-likelihood`,
  `fractions-ratios-percentages`, `multiplication-division`, and the line-graph part of
  `reading-graphs-and-tables`. The book already teaches `chance-as-a-part-of-all` at 8 with slips, using only
  1/2, 1/4, 3/4 and 1/3 (`02-weekend2.html:44`–`:55`).

## Curriculum sources used (all opened; passages quoted in the `curriculum` entries)

- **Common Core State Standards for Mathematics** (2010), full PDF:
  https://corestandards.org/wp-content/uploads/2023/09/Math_Standards1.pdf. The per-standard pages
  (`corestandards.org/Math/Content/3/OA/` and the like) return 404 since the site was rebuilt, so every entry cites
  the PDF with the standard code in the claim.
- **National curriculum in England: mathematics programmes of study** (published 2013, page updated 28/09/2021),
  Years 1–6, statutory lines and non-statutory notes marked as such:
  https://www.gov.uk/government/publications/national-curriculum-in-england-mathematics-programmes-of-study/national-curriculum-in-england-mathematics-programmes-of-study
- **National curriculum in England: computing programmes of study** (2013), key stages 1–3:
  https://www.gov.uk/government/publications/national-curriculum-in-england-computing-programmes-of-study/national-curriculum-in-england-computing-programmes-of-study
- **Victorian Curriculum F–10 Version 2.0, Mathematics** (content descriptions read from the page data):
  https://f10.vcaa.vic.edu.au/learning-areas/mathematics/curriculum. Added to the four sources the round names
  because it is the only one read that places chance (Level 3: VC2M3P01, VC2M3P02), the repeating unit (Level 1:
  VC2M1A02), tally marks (Level 1: VC2M1ST01) and "algorithms involving a sequence of steps and decisions" (Level 3:
  VC2M3N09) in the primary years.
- **NRICH** task pages, each opened: Repeating Patterns, Buzzy Bee, Magic Plant, The Tomato and the Bean, Snail One
  Hundred, The Thousands Game, Nice or Nasty, Ladybird Count, Sticky Data, Sort the Street, Sorting Numbers, Carroll
  Diagrams, Odds or Sixes?, Probable Words, Domino Pick, Follow the Numbers, Function Machines, The Number Crunching
  Machine, What's in the Box?, Take Your Dog for a Walk, Fair Feast, Matching Fractions, Doughnut Percents, Pumpkin Pie
  Problem, Share Bears, Lots of Lollies, Clapping Times, Double or Halve?, Which is Quicker?.
- **Code.org CS Fundamentals 2020–2021**: Course C lessons 3 and 9, Course D lessons 11 and 12
  (https://curriculum.code.org/csf-20/coursed/11/). **CS Unplugged**: Kidbots (Rescue Mission), Sorting networks.
- **Maths Is Fun** pages, used for `learn_from` and for three `curriculum` entries where the claim says the page
  gives no school year.

Facts the sources settle:
- Common Core has no probability before Grade 7 (7.SP.C.5–8), and the England primary mathematics programme of study
  has no probability strand in Years 1–6 (no match for "probab", "chance" or "likel" in Years 1–6 of the page as
  fetched; not checked against the PDF version).
- England names Boolean AND, OR, NOT only at key stage 3; "selection" and "repetition" are key stage 2 (ages 7–11).
- England places position-to-term rules for sequences at key stage 3; the term-to-term rule is in the Year 5
  non-statutory notes.

## Gaps

- **Khan Academy**: no unit page could be opened (`khanacademy.org` served a "Client Challenge" page to both the
  fetch tool and curl). No Khan unit is cited in any `curriculum` or `learn_from` entry.
- **NRICH pages**: the fetch tool returned the title, age band and opening lines verbatim, and a summary for the
  rest. Entries that rest on a summary say "(page summary as fetched)": The Tomato and the Bean, Take Your Dog for a
  Walk, Sorting Numbers, What's in the Box?. `https://nrich.maths.org/probability-ks2` returned 403.
- **NRICH `learn_from` entries not opened as task pages** (seen only on an opened NRICH list page): "Lots of
  Biscuits!" (`divide-by-splitting`) and "I Like ..." (`guess-the-rule`, curriculum entry citing the list page).
- **Victorian Curriculum**: the publication year was not found on the page; `year` is `null` in those entries.
  NRICH and some Maths Is Fun entries also have `year: null`.
- **No K–3 source found** for: `two-in-a-row-by-listing` (only Grade 7), `same-in-same-out` (only Grade 8 and NRICH
  7–11), `two-questions-with-and-or-not` (only NRICH 5–11; England puts it at key stage 3).
- **`start-at-zero-or-one`**: the `learn_from` page (Maths Is Fun, Number Line) shows a line through 0 with negative
  numbers; no page was found that teaches "labels from 0: the last label is one less than the count" to a child.
- **`times-ten`**, **`split-a-number-to-multiply`**, **`rows-and-columns-of-dots`**: no NRICH task page was found
  for arrays or the split; `learn_from` is a Maths Is Fun page or a definition page.
- **Not expanded** (in `excluded`): remainders and halving to 1 (asked only by the computing-area variant of
  `elem.multiplication-division`), 'or', decimal 1.5 (`elem.decimals-and-rounding`), plotting
  (`elem.coordinate-plane`), times-table fluency.
- Common Core standard 3.OA.C.7 and England Year 4 (tables to 12 × 12) are needed in practice by `split…`,
  `two-digit…` and `divide-by-splitting` (for 8 × 2, 23 × 4); the facts are treated as built from `equal-groups`
  on the spot, not as a separate atom.

## Points for the verifier

- `patterns-and-sequences.repeating-unit` rests on the word "continue" in the leaf check; the check itself has only
  number rows. It is the brief's own example id and the one pattern atom the book teaches.
- `counting-and-place-value.one-mark-per-thing` rests on "count the items in a row"; an adult passes that step
  without tally marks. It is the atom Weekend 1 used (`01-weekend1.html:74`).
- `sorting-and-grouping.one-group-per-kind-then-count`: the leaf check does not ask for the count; Common Core
  K.MD.B.3 and England Year 2 both join classify and count in one statement.
- `multiplication-division` has 7 atoms against the 3–6 aim.
- Leaf edges were added from nine atoms that also reach the leaf through another atom (`hundreds`,
  `rows-and-columns`, `group-by-one-property`, `more-likely-less-likely`, `so-many-parts-out-of-all`,
  `do-the-steps-in-order`, `in-out-table`, `same-in-same-out`, `split-a-number-to-multiply`), each with a `link`
  naming the step of the leaf check that uses it directly.
