# Verification: part `sentence` (run kid-floor-w3)

Input: `subgraph_sentence.json` (6 nodes, 16 edges, 9 excluded) and `notes_sentence.md`.

## Counts

| accept | accept-modified | reject | sources dropped |
|---|---|---|---|
| 4 | 1 | 1 | 0 |

Accept: `chance-of-two-words-in-a-row`, `sentence-tree`, `unequal-branches-share-the-bricks`,
`share-bricks-down-a-sentence`. Accept-modified: `unseen-step-gives-zero`. Reject: `longer-sentence-smaller-chance`.

## Reject

`lm.ngram.longer-sentence-smaller-chance`: fails the necessity test. Its sources are confirmed.

- Evidence: `graph.json`, node `lm.ngram.sentence-probability-chain-rule`, `competence_check`: "You can compute the
  chance of '<s> I am Sam </s>' ... as 2/3 x 2/3 x 1/2 x 1/2 = 1/9, and say why '<s> I am ham </s>' gets 0." Neither
  step uses the atom. The node's own `necessity` field says so: "The check as written ... has no step that names this
  idea". Its only outgoing edge is edge 17, to that leaf.
- Rules: `research_notes/BRIEF_TEMPLATE.md`, section 3 ("If someone could pass the parent's check without it, do not
  add it"); `BRIEF.md`, field `necessity` ("An atom that no dependent's check uses is left out and listed in the
  notes"). `notes_sentence.md` ("Edge 17 and the atom") records the same finding and leaves the decision open.
- Fix: drop the node with edges 14 and 17 and list it in the notes as left out; the path condition then covers 10
  nodes. Nothing else changes: no other chain passes through it. Keeping it needs a dependent whose check uses it; the
  leaf may not be redefined in this round, so that is the mentor's decision.
- The node is left in the file for the fix step.

## Modification

`lm.ngram.unseen-step-gives-zero`, field `status_note`.

- Was: "The entry below places the word 'impossible' at Victorian Level 3 (VC2M3P01); the book has so far said ...".
- Now: "The first entry below places the word 'impossible' at Victorian Level 3 (VC2M3P01); the second places equal
  sharing (Victorian Level 1, VC2M1N06), the move that puts the 9 bricks on the 9 slips of the start cup. The book has
  so far said ...".
- Evidence: the node's `curriculum` holds two entries (VC2M3P01 and VC2M1N06); both are verbatim in the Victorian
  page data.

## Sources re-opened (all HTTP 200, read in full, every quote found verbatim)

| Source | Found |
|---|---|
| https://web.stanford.edu/~jurafsky/slp3/3.pdf | 26 pages; header "Speech and Language Processing. Daniel Jurafsky & James H. Martin. Copyright © 2026. All rights reserved. Draft of August 19, 2026"; chapter 3, N-gram Language Models. Section 3.1.1 The Markov assumption: Eq. 3.9 and its lead-in sentence. Section 3.1.2 How to estimate probabilities: Eq. 3.10 ("normalize by the sum of all the bigrams that share the same first word"), 3.11, the mini-corpus values P(I\|<s>) = 2/3, P(Sam\|<s>) = 1/3, P(am\|I) = 2/3, P(Sam\|am) = 1/2, footnote 1, and after Figure 3.2 the product 0.25 × 0.33 × 0.0011 × 0.5 × 0.68 = 0.000031. Section 3.1.3 Dealing with scale in large n-gram models, paragraph "Log probabilities". Section 3.3 Evaluating Language Models: Perplexity ("gets smaller the longer the text"; "used for evaluating large language models as well as n-gram models"). Section 3.4 Sampling sentences from a language model. Section 3.6 Smoothing, Interpolation, and Backoff ("ruby slippers"; "the probability of the whole test set is 0"). |
| gov.uk, National curriculum in England: mathematics programmes of study | "Updated 28 September 2021". Under "Year 2 programme of study": "write simple fractions, for example 1/2 of 6 = 3 and recognise the equivalence of 2/4 and 1/2". Under Year 3: "recognise, find and write fractions of a discrete set of objects: unit fractions and non-unit fractions with small denominators"; "compare and order unit fractions, and fractions with the same denominators"; "compare and order numbers up to 1,000"; note "Pupils understand the relation between unit fractions as operators (fractions of), and division by integers." Under Year 6: "multiply simple pairs of proper fractions, writing the answer in its simplest form [for example, 1/4 × 1/2 = 1/8]". |
| https://f10.vcaa.vic.edu.au/learning-areas/mathematics/curriculum | Title "Curriculum - Victorian Curriculum F-10"; "Version 2.0" on the page. Content descriptions verbatim in the page data, each inside an object with its level: VC2M1N06 (Level 1), VC2M2N03 (Level 2), VC2M3P01 and VC2M3P02 (Level 3), VC2M5P01 (Level 5). No year on the page (entries carry `year: null`). |
| https://corestandards.org/wp-content/uploads/2023/09/Math_Standards1.pdf | "Common Core State Standards for Mathematics", PDF created 2010. Grade 3, item 2 ("Interpret whole-number quotients ... 56 ÷ 8 ..."); Grade 7, item 8 and 8b (compound events, tree diagrams). |
| https://nrich.maths.org/problems/hair-colour-game | "The Hair Colour Game", "Age 7 to 11"; the tree-diagram passage and the Teachers' Resources sentence. No chance on the page. |
| https://nrich.maths.org/articles/progression-primary-probability | "Age 5 to 11, Article by Lynne McClure, Published 01/02/2011"; "taught formally in the lower years of secondary school". https://nrich.maths.org/7312 redirects here. |
| https://nrich.maths.org/articles/why-start-tree-diagrams | "Age 11 to 14, Article by Jenny Gage, Published 12/03/2013"; the three quotes. https://nrich.maths.org/9853 redirects here. |
| https://nrich.maths.org/problems/which-team-will-win | "Which Team Will Win?", "Age 11 to 14"; die with four yellow and two blue faces, games to two goals, 36 games, results and expected numbers on a tree diagram. |
| https://www.mathsisfun.com/data/probability-tree-diagrams.html | "Probability Tree Diagrams"; "two tosses of a coin". No year and no school level; used in `learn_from` only. |

## Template checks

- Every `competence_check` starts "You can", is done with bricks and the cup numbers, and answers "so many out of so
  many"; none asks for a written product or a renamed fraction.
- Brick numbers recomputed from the story (`lessons/next-word-machine/kit/build.py:14-16`): "Baloo sat in" 4, 2, 1;
  "sat in the trees" 4, 2, 2, 1; "Baloo ran fast" 8, 4, 1; "Mowgli saw Shere Khan (end)" 18, 6, 2, 2, 1; "Baloo
  climbed" 9, 2, 0; "Baloo sat in the trees (end)" 36, 8, 4, 2, 2, 1, 1. All agree with the file.
- Fields: `kind` atom, `status` stable-foundation, `taught_in` "", `hours` 0.25 to 0.75 on all six; each has
  `curriculum` entries per single move, one SLP3 `in_the_world` entry and a `status_note` naming the nearest placement
  of the whole idea.
- Canonical ids: none of the six concepts is in `graph.json` (744 nodes) or in
  `research_notes/Recursive expansion/aliases.json`.
- Edges: 16; all endpoints exist in `graph.json` or are new ids of this round; none is already in `graph.json`; every
  dependent is an `lm.ngram.*` node; no prerequisite is a one-dot `elem.*` node. `python3 merge.py --extra
  "research_notes/Kid floor 3"`: `Problems: 0`.
- File lines cited in links and notes: `02-weekend2.html:51` ("three out of four"), `:97` (the steps), `:103`, `:115`,
  `:119`, `:121-122` ("can never"); `build.py:44-47` (the asserts); `stamps.json` lists `more-likely-less-likely`,
  `next-word-relative-frequency` and `sampling-from-bigram-model` under Weekend 2. All as stated.

## Concerns (no verdict changed)

- `sentence-tree`, `in_the_world`: the SLP3 quotes are exact; the sentence that maps them to a tree ("The ends of a
  tree cut after a set number of words are the 'sentences of a given length'") is the entry's own reading. SLP3
  chapter 3 has no tree diagram.
- `sentence-tree`, `learn_from`: the Maths Is Fun page multiplies decimals along the branches (0.5×0.5 = 0.25), the
  method this round lists in `excluded` for the child. It serves the adult only.
- `sentence-tree`, check: 2 bricks reach the "the" cup, which has 8 slips; the check deals "one brick to each of the
  two equal piles", a different move from the "deal onto the slips" of the other atoms. `notes_sentence.md` records it.
- No source places any of the six whole ideas at age 5 to 9; each `status_note` says so. The nearest classroom
  report (NRICH, Gage 2013) is for ages 10 to 11.

## Could not open

Nothing. All cited URLs opened. Not opened and not cited as evidence: the NRICH worksheets linked from "Which Team
Will Win?".

## Fix round

One rejected node; no re-verification follows. Accepted nodes were not touched.

| Rejected node | Done | Counts after |
|---|---|---|
| `lm.ngram.longer-sentence-smaller-chance` | removed, with edges 14 and 17; listed in `excluded` and in `notes_sentence.md` as left out | 5 nodes, 14 edges, 10 excluded |

- Not re-sourced: the reject is on necessity, not on sources; the verifier confirmed both SLP3 passages and the gov.uk
  Year 3 line verbatim. A new source cannot supply a dependent.
- Not merged: the verifier names no existing id to fold it into. The only node that holds the idea is the leaf
  (`graph.json`, `lm.ngram.sentence-probability-chain-rule`, `definition`: "Longer sentences get smaller products"),
  which this round may not redefine.
- Evidence for the removal: `graph.json`, the leaf's `competence_check` ("compute the chance of '<s> I am Sam </s>'
  ... as 2/3 x 2/3 x 1/2 x 1/2 = 1/9, and say why '<s> I am ham </s>' gets 0"); `research_notes/BRIEF_TEMPLATE.md`
  section 3 ("If someone could pass the parent's check without it, do not add it"); `BRIEF.md`, field `necessity`
  ("An atom that no dependent's check uses is left out and listed in the notes").
- Edges removed: `lm.ngram.share-bricks-down-a-sentence` -> `lm.ngram.longer-sentence-smaller-chance` (14) and
  `lm.ngram.longer-sentence-smaller-chance` -> `lm.ngram.sentence-probability-chain-rule` (17). No other edge named
  the node.
- Checks after the removal (script over `graph.json` plus `subgraph_floor.json` plus this file): 5 nodes, 14
  edges, 10 excluded; no dangling endpoint; no edge repeats one in `graph.json`; every dependent is an `lm.ngram.*`
  node; no prerequisite is a one-dot `elem.*` node; no cycle through a new node; each of the 5 remaining nodes reaches
  `lm.ngram.sentence-probability-chain-rule`; no remaining node or edge names the removed id.
  `python3 merge.py --extra "research_notes/Kid floor 3"` (check only): `Problems: 0`.
- `notes_sentence.md` updated: counts, the atom table, the edge table, the path condition (10 chains) and a "Fix
  round" section. `verdicts_sentence.json` and the sections above in this file are unchanged.
- Open, the mentor's call: whether the idea gets a node in a later round (it needs a dependent whose check uses it), and
  whether `BRIEF.md` (lines 102, 132, 135) is brought in line.
