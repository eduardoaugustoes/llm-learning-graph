# Verification: part `floor` (run kid-floor-1)

Independent check of `subgraph_floor.json` (51 nodes, 94 edges, 11 excluded) on 10/12/2026. Per-node verdicts are in
`verdicts_floor.json`.

## Counts

| Verdict | Nodes |
|---|---|
| accept | 20 |
| accept-modified | 31 |
| reject | 0 |

- Sources dropped: 0. No fabricated title, no snippet-only source; all 62 cited URLs were opened.
- Sources not opened: none.
- `python3 merge.py --extra "research_notes/Kid floor"` after the edits: `Problems: 0`.

## How the sources were re-read

- **Common Core** (https://corestandards.org/wp-content/uploads/2023/09/Math_Standards1.pdf, 93 pages, created 2010): downloaded,
  converted with `pdftotext`. All 38 quoted passages are in the text, each inside the grade section its code names
  (K.CC.B.4a and K.MD.B.3 under "Mathematics | Kindergarten"; 3.NBT.A.3 under "Mathematics | Grade 3").
- **England mathematics** (GOV.UK page, "Updated 28 September 2021"): downloaded. All 38 quoted passages found, each under the
  "Year N programme of study" heading the claim names, statutory or "Notes and guidance (non-statutory)" as stated. Fractions
  are rendered as `[Fraction:1/3]` in the page source. The words "probability" and "likely" occur only after the key
  stage 3 heading; none in Years 1-6.
- **England computing** (GOV.UK page, "Published 11 September 2013"): the four quoted lines found under key stage 1, 2 and 3.
- **Victorian Curriculum F-10 Version 2.0 Mathematics**: downloaded (2 MB of page data). All 16 quotes found next to the
  content code named (VC2MFA01, VC2M1A02, VC2M1ST01, VC2M2A01, VC2M2A03, VC2M2A04, VC2M2ST01, VC2M3N09, VC2M3P01, VC2M3P02,
  VC2M4N10, VC2M5P01, VC2M6P01). No publication year on the page; `year` stays `null`.
- **Code.org CS Fundamentals 2020-2021**: lesson pages Course C 3 and 9, Course D 11 and 12 downloaded; titles and lesson
  quotes found. The grade wording is not on the lesson pages; it is on the course overview pages, also downloaded:
  https://curriculum.code.org/csf-20/coursec/ ("Course C was developed for students in and around the second grade") and
  https://curriculum.code.org/csf-20/coursed/ ("Course D was created for students who read at roughly a third grade level").
- **CS Unplugged**: Sorting networks ("Ages 5 to 7"; "Sorting Networks are used to sort values into ascending order by
  comparing pairs of values") and Kidbots Rescue Mission ("Duration: 30 minutes", "Ages 5 to 7: Lesson 1") found.
- **Maths Is Fun** (21 pages): titles and quoted content found on every page (e.g. Tally Marks "The most popular color was
  Blue"; Line Graphs table 8:00 24°, 10:00 32°, 12:00 36°, 14:00 29°; Long Multiplication "612 × 4 (=2,448) ... 612 × 20
  (=12,240)"; Simplifying Fractions "Method 1"; Function "Input, Relationship, Output").
- **NRICH** (31 pages): `curl` gets 403; every page opened with the fetch tool. Title and age band match on all 31. The tool
  returns at most short verbatim quotes, so each quoted sentence in a claim was confirmed with a yes/no re-read (all
  confirmed). "Lots of Biscuits!" (https://nrich.maths.org/problems/lots-biscuits, age 5 to 7), listed in the notes as not
  opened, was opened this time. "I Like ..." was read on the list page only, as the claim states.
- **Repo lines**: the ten leaf checks and three variant checks (`research_notes/Atoms/subgraph_calculus.json`,
  `subgraph_computing.json`) and the 14 `taught_in` lines (`lessons/next-word-machine/book/src/01-weekend1.html`,
  `02-weekend2.html`) were read at the cited line numbers; all match.
- **Template**: all 51 checks start "You can", all `hours` are 0.5 or 0.75, every `elementary` node has no incoming atom
  edge and every `atom` has one, no edge points outside the part's ids and the ten leaves, no new id exists in another
  subgraph file or in `aliases.json`. The arithmetic in every check and definition was recomputed (e.g. 23 × 14 = 322,
  7, 14, 10, 20, 10; 1, 2, 4, 8, 16, 32, 64; 4, 6, 6, 8).

## Rejects

None.

## Modifications (31 nodes, corrected in `subgraph_floor.json`)

Four kinds of correction; fields other than those named were not touched.

1. **`status_note` (29 nodes).** The note read "School content in all three curricula read for this round" on 33 nodes;
   only 4 of them cite Common Core, England and Victoria together (`add-the-same-each-time`, `one-mark-per-thing`,
   `rows-and-columns`, `equal-groups`). Evidence: the `curriculum` entries of each node. The other 29 notes now list the
   placements the entries actually give, and say which curricula are absent.
2. **Code.org claims (6 nodes: `do-the-steps-in-order`, `go-back-and-repeat-until-stop`, `same-steps-same-result`,
   `yes-or-no-question`, `if-yes-then-do`, `if-otherwise`).** The grade quote is not on the cited lesson URL. Each claim
   now names the course overview page that carries it.
3. **Year (2 nodes: `add-the-same-each-time`, `equal-groups`).** Maths Is Fun Skip Counting: `year` 2025 -> 2026 (page
   footer "Copyright © 2026 Rod Pierce").
4. **`learn_from` title (1 node: `start-at-zero-or-one`).** The title said "interactive line marked from 0"; the page
   (https://www.mathsisfun.com/number-line.html) compares positive and negative numbers and does not teach the one-less
   rule. Title now says so.

| Node | Fix |
|---|---|
| `patterns-and-sequences.repeating-unit` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `patterns-and-sequences.add-the-same-each-time` | Maths Is Fun Skip Counting year 2025 -> 2026 (page footer 'Copyright © 2026') |
| `patterns-and-sequences.find-the-jump` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `patterns-and-sequences.doubling-each-time` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `patterns-and-sequences.same-jump-or-growing-jump` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `counting-and-place-value.start-at-zero-or-one` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited; learn_from title corrected to say what the page shows |
| `counting-and-place-value.tens-and-ones` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `counting-and-place-value.which-number-is-larger` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `counting-and-place-value.hundreds` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `reading-graphs-and-tables.largest-entry-in-a-table` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `reading-graphs-and-tables.read-a-bar-against-the-scale` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `sorting-and-grouping.group-by-one-property` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `sorting-and-grouping.same-group-even-if-it-looks-different` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `sorting-and-grouping.one-group-per-kind-then-count` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `sorting-and-grouping.put-numbers-in-order` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `chance-and-likelihood.more-likely-less-likely` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `chance-and-likelihood.list-everything-that-can-happen` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `fractions-ratios-percentages.so-many-parts-out-of-all` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `fractions-ratios-percentages.same-amount-two-names` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `fractions-ratios-percentages.fraction-of-a-number` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `step-by-step-instructions.do-the-steps-in-order` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited; Code.org claim now names the course overview page as the place of the grade wording |
| `step-by-step-instructions.use-the-answer-you-just-got` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `step-by-step-instructions.go-back-and-repeat-until-stop` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited; Code.org claim now names the course overview page as the place of the grade wording |
| `step-by-step-instructions.same-steps-same-result` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited; Code.org claim now names the course overview page as the place of the grade wording |
| `if-then-logic.yes-or-no-question` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited; Code.org claim now names the course overview page as the place of the grade wording |
| `if-then-logic.if-yes-then-do` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited; Code.org claim now names the course overview page as the place of the grade wording |
| `if-then-logic.if-otherwise` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited; Code.org claim now names the course overview page as the place of the grade wording |
| `functions-as-rules.guess-the-rule` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `multiplication-division.equal-groups` | Maths Is Fun Skip Counting year 2025 -> 2026 (page footer 'Copyright © 2026') |
| `multiplication-division.rows-and-columns-of-dots` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |
| `multiplication-division.sharing-equally` | status_note said 'School content in all three curricula read for this round' while the entries cite fewer; replaced with the placements actually cited |

## Concerns for the controller (no verdict changed)

- **Five atoms pass the necessity test only against a variant check of the same leaf id**, not the check `merge.py`
  keeps: `step-by-step-instructions.go-back-and-repeat-until-stop` and `.same-steps-same-result`
  (`subgraph_computing.json:390`), `if-then-logic.if-otherwise` and `.two-questions-with-and-or-not` (`:368`),
  `functions-as-rules.same-in-same-out` (`:258`). The variant lines exist and say what the nodes quote. Accepted on that
  record; if only the merged check counts, these five are the ones to cut. Three of them are taught by the book
  (`02-weekend2.html:90`, `:92`).
- **Three atoms have a thin necessity link to the leaf check**: `patterns-and-sequences.repeating-unit` (the check has only
  number rows), `counting-and-place-value.one-mark-per-thing` (counting a row needs no tally), and
  `sorting-and-grouping.one-group-per-kind-then-count` (the check asks for no count). All three are what Weekend 1
  taught, and the first is the brief's own example.
- **No source at age 5 to 9** for `chance-and-likelihood.chance-as-a-part-of-all` (Victorian Level 6, Grade 7),
  `chance-and-likelihood.two-in-a-row-by-listing` (Grade 7) and `multiplication-division.two-digit-times-two-digit` (Grade 4,
  Year 5). The nodes state it; the brief allows leaves beyond age 8.
- **`learn_from` pages that do not teach the atom's own step**: `start-at-zero-or-one` (above), and
  `multiplication-division.divide-by-splitting` (both pages teach sharing, not 96 = 80 + 16). One search of
  nrich.maths.org, mathsisfun.com and csunplugged.org found no better page for the first.
- **Single-source nodes**: `if-then-logic.two-questions-with-and-or-not` (NRICH Carroll Diagrams only) and
  `functions-as-rules.two-step-machine` (two NRICH tasks; "The Number Crunching Machine" page does not state its rule).
- **Maths Is Fun entries inside `curriculum`** on five nodes give no school year (the claims say so); they are not
  placements. Each of those nodes has another entry, except that `two-in-a-row-by-listing` has only Grade 7 beside it.
- **Adult versions above the leaf already exist** for three ideas: `math.prob.equally-likely-outcomes`,
  `math.prob.outcomes-events`, `math.algebra.distributive-law`. The child atoms sit below the `elem.*` layer with
  child-level checks, so they are not aliases; the controller may want the pairs noted when it joins the parts.
- `more-likely-less-likely`: the book teaches "more likely" (`02-weekend2.html:35`) and "can never come" (`:107`), not the
  words "certain" and "impossible" in the node name.
- `multiplication-division` has 7 atoms against the brief's aim of 3 to 6.
- Khan Academy is not cited anywhere (the notes report it could not be opened); not re-tried.
