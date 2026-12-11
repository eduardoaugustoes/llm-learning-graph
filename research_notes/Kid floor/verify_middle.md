# Verification: part `middle` (kid-floor-1)

Verified 10/12/2026 against `subgraph_middle.json` (7 nodes, 28 edges, 10 excluded) and `notes_middle.md`.
Per-node verdicts with the passages re-read: `verdicts_middle.json`.

## Counts

| verdict | count | nodes |
|---|---|---|
| accept | 0 | |
| accept-modified | 5 | `lm.ngram.bigram-count-table`, `lm.ngram.next-word-relative-frequency`, `lm.ngram.sampling-from-bigram-model`, `lm.ngram.markov-assumption`, `lm.ngram.sentence-probability-chain-rule` |
| reject | 2 | `lm.ngram.sparsity-of-count-tables`, `lm.ngram.mle-relative-frequency` |

Sources dropped: 0. Sources that could not be opened: 0. Fabricated titles, authors, years or URLs: 0.
After the edits, `python3 merge.py --extra "research_notes/Kid floor"` still reports `Problems: 0`.

## Sources re-opened (all fetched in full, 10/12/2026)

| source | what was confirmed |
|---|---|
| SLP3 Chapter 3, https://web.stanford.edu/~jurafsky/slp3/3.pdf | Header "Draft of August 19, 2026"; index page "Here's our August 19, 2026 release!". Every quoted passage found: Figure 3.1 caption (827), Eq. 3.3-3.4, 3.7, 3.10-3.12, the mini-corpus values, 0.000031, Eq. 3.13 and 3.15, section 3.4 sampling text, section 3.5 (N = 884,647, V = 29,066, 844,000,000, 7 x 10^17), section 3.6 zeros, section 3.8 summary line, Historical Notes "two major problems". |
| SLP3 Chapter 7, https://web.stanford.edu/~jurafsky/slp3/7.pdf | Section 7.5 "The Language Modeling Head" (context n-1 versus context window), 7.6.2 "Random sampling", 7.7 Eq. 7.53-7.54. |
| SLP3 Chapter 1, https://web.stanford.edu/~jurafsky/slp3/1.pdf | Figure 1.3 caption, word for word. |
| Infini-gram, https://arxiv.org/html/2401.17377v4 and abs page | Authors Liu, Min, Zettlemoyer, Choi, Hajishirzi; "Published at COLM 2024, spotlight paper"; v4 dated 7 Apr 2025. Count-table sentence, n-gram LM formula, "sparsity issue", 5 trillion tokens, 2 quadrillion n-grams, query types in A.5, 5-gram versus n = 16, effective n (over 90% at least 5, median 7). |
| ConTAM, https://arxiv.org/html/2411.03923v1 | Title as cited; first author Aaditya K. Singh; 06 Nov 2024; "overlapping n-gram spans (termed "matches")"; 13 benchmarks, 7 models; n in {8, 10, 13, 20}. |
| Nguyen, https://arxiv.org/abs/2407.12034 | Title, author Timothy Nguyen, "NeurIPS 2024"; 79% and 68% in the abstract. Abstract page only. |
| Svete and Cotterell, https://arxiv.org/abs/2404.14994 and https://aclanthology.org/2024.naacl-long.381/ | Title and authors; "can exactly represent any n-gram LM"; listed in the NAACL 2024 long papers. Abstract only. |
| Elhage et al., https://transformer-circuits.pub/2021/framework/index.html | "Published Dec 22, 2021"; "Zero layer transformers model bigram statistics. The bigram table can be accessed directly from the weights."; W_U W_E "for every transformer ... The only thing it can affect is the bigram log-likelihoods". |
| Karpathy notebook, https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part1_bigrams.ipynb | Raw file read cell by cell: count loop (cell 10), row normalisation (23), sampling loop (24, 58), log-likelihood loop (26), network loss (57). First commit 08/09/2022. |
| Karpathy lecture, https://youtu.be/PaCmpygFfXo | Title and author by oEmbed; published 07/09/2022; chapter list read in the description. The video itself was not watched. |
| Malagutti et al. https://arxiv.org/abs/2403.17240, OLMoTrace https://arxiv.org/abs/2504.07096 (used only in `excluded`) | Titles, authors, "NAACL 2024", label smoothing / add-lambda equivalence; OLMoTrace v2 dated 8 Jul 2025. |

Repo evidence: `taught_in` lines hold what the nodes say (`01-weekend1.html:105` tally instruction;
`02-weekend2.html:46` chance as part of the cup; `:90` rule card; `:116` "Your machine looks only at the last word").
All seven competence checks were recomputed from the three-sentence corpus and are correct (2/3, 1/3, 1/2, 1/2;
"Sam I am" from 0.70, 0.60, 0.40, 0.55; 1/9; 1/16, 27/256, 729/10,000; 100, 1,000, at least 51 empty).

## Rejects

### `lm.ngram.sparsity-of-count-tables`: fails the necessity test

- Evidence: the leaf's check (`research_notes/Recursive expansion/subgraph_B2.json`,
  `arch.objective.autoregressive-next-token`) is "write the sequence log-likelihood as a sum of next-token
  log-probabilities, compute a model's loss and perplexity on a text by hand from its logits, and explain why
  training is parallel over positions while generation is not". No step counts table cells or meets a zero count.
  `notes_middle.md` states the same: "the leaf's competence_check can be done without ever seeing a count table".
  No other bridge node depends on this one.
- Sources: all four confirmed; none dropped.
- Fix (one of): move it to `excluded` as "not on the necessity path; planned as Weekend 3 concept 10
  (`next-word-machine-course-plan.md:58`)"; or attach it to a dependent whose check uses V^n or the zero cell; or
  the controller records that the brief's list overrides the necessity test for it.

### `lm.ngram.mle-relative-frequency`: fails the necessity test, and overlaps two existing nodes

- Evidence: the step named in `needed_by` ("compute a model's loss on a text by hand") does not need the count
  ratio to be the maximiser. `notes_middle.md`: "the leaf's check asks for a loss computed by hand, not for a
  derivation that counts minimise it. The existing edge `math.stats.estimation-mle ->
  arch.objective.autoregressive-next-token` already carries the general statement." The node's check is the
  two-outcome case of `math.prob.likelihood-of-iid-data` ("write the probability of seeing counts (5, 3, 2) ... and
  compare it with another candidate p", `research_notes/Atoms/subgraph_probability.json`) followed by the Bernoulli
  MLE of `math.stats.estimation-mle` (`subgraph_B9.json`).
- Two statements go beyond the sources: `status_note` says the network "reaches the same table" (notebook saved
  outputs: 2.4818 for the network, 2.4765 for the add-one count table); the Chapter 7 claim ends with a clause
  ("the quantity the count-ratio table minimises on its own training text") that is not in section 7.7.
- Sources: all four confirmed; none dropped.
- Fix (one of): remove the node and its 4 edges; or re-point it as a numeric step below
  `math.stats.estimation-mle`; or the controller records the brief override. If kept: correct the two statements
  above and add the chapter locators 00:50:14 and 01:02:57 to the Karpathy entry.

## Modifications made in `subgraph_middle.json`

| node | field | before | after | evidence |
|---|---|---|---|---|
| `bigram-count-table`, `next-word-relative-frequency`, `sampling-from-bigram-model`, `sentence-probability-chain-rule` | Karpathy `learn_from` title | "the part that ..." with no locator in a 1h57m video | chapter timestamps (00:09:24 and 00:12:45; 00:36:17; 00:24:02 and 01:54:31; 00:50:14) and the publish date | chapter list in the video description, https://www.youtube.com/watch?v=PaCmpygFfXo |
| `markov-assumption` | `learn_from` title | "section 3.1.3 'Longer context'" | "section 3.1.3 'Dealing with scale in large n-gram models', paragraph 'Longer context'" | SLP3 3.pdf: heading "3.1.3 Dealing with scale in large n-gram models" |
| `markov-assumption` | `learn_from` title | "section 3.5 (Figure of ...)" | "section 3.5 'Generalizing vs. overfitting the training set', Figure 3.4 (...)" | SLP3 3.pdf: "Figure 3.4 Eight sentences randomly generated from four n-gram models computed from Shakespeare's works" |
| `sentence-probability-chain-rule` | `learn_from` and one `in_the_world` title | "section 3.1.3 'Log probabilities'", "sections 3.1.3 and 3.3" | section 3.1.3 named by its real title, 'Log probabilities' as the paragraph | same heading |
| `sampling-from-bigram-model` | `status_note` | "sections 1 and 7.6.2" | "Chapter 1 Figure 1.3 and section 7.6.2" | SLP3 1.pdf Figure 1.3 |

No claim text, number, id, edge or `excluded` entry was changed. The two rejected nodes were not edited.

## Could not open

Nothing. Read only as an abstract page: Nguyen 2024, Svete and Cotterell 2024, Malagutti et al. 2024, OLMoTrace
2025 (the quoted statements are in those abstracts). The Karpathy video was not watched; its content claims rest on
the notebook and the chapter list.

## Concerns for the controller

- `lm.ngram.sentence-probability-chain-rule` is the existing atom `math.prob.product-rule-chain-rule` ("compute the
  probability of a 4-token sequence from a table of next-token probabilities") applied to a count-built bigram
  table. Accepted because the round brief lists it; at merge, re-point its lower edge from
  `math.prob.conditional-bayes` to that atom, or merge the two.
- If `sparsity-of-count-tables` is dropped, the trigram half of the `markov-assumption` check has no dependent left.
- Every node's current-use evidence rests mainly on one textbook (SLP3, August 2026) plus infini-gram and ConTAM
  (2024). No 2025-2026 lab report or system card is cited; `notes_middle.md` lists this gap.
- The Svete and Cotterell entry under `sentence-probability-chain-rule` is accurate but concerns what transformers
  can represent, not sentence scoring.
- Three of the seven nodes (`sparsity`, `mle`, `chain-rule`) have an empty `taught_in`; the first is planned for
  Weekend 3, the other two are not in the course plan.

## Fix round (10/12/2026)

One round, no re-verification. Both rejected nodes were removed. No new source was fetched: the verifier confirmed
all eight sources, and both rejections were on the necessity test, which a further source does not change.

| rejected node | done | evidence |
|---|---|---|
| `lm.ngram.sparsity-of-count-tables` | Removed with its 5 edges (verifier's fix a). Listed in `excluded`. | The leaf's competence_check (`research_notes/Recursive expansion/subgraph_B2.json`, `arch.objective.autoregressive-next-token`) has no step that counts table cells or meets a zero count; `notes_middle.md`: "the leaf's competence_check can be done without ever seeing a count table". No bridge node had an edge out of it except into the leaf. Planned in the book as Weekend 3 concept 10, `lessons/next-word-machine/next-word-machine-course-plan.md:58`. |
| `lm.ngram.mle-relative-frequency` | Removed with its 4 edges (verifier's fix a). Listed in `excluded`. Not folded: no field of an existing node was changed, since the existing edge already carries the statement. | Existing edge `math.stats.estimation-mle -> arch.objective.autoregressive-next-token` (`subgraph_B2.json`); the node's check repeated `math.prob.likelihood-of-iid-data` (`research_notes/Atoms/subgraph_probability.json`) plus the Bernoulli MLE of `math.stats.estimation-mle` (`subgraph_B9.json`). The two statements beyond the sources ("reaches the same table"; the clause after "(Eq. 7.54)") left the file with the node. |

Options not taken, and what each would need:

- Sparsity, fix b (re-point into a node whose check uses V^n or the zero cell): no remaining bridge node has such a
  check, and accepted nodes were not to be edited.
- MLE, fix b (a numeric step `math.prob.likelihood-of-iid-data -> node -> math.stats.estimation-mle`):
  `math.prob.likelihood-of-iid-data` is not in the round brief's list of nodes to link down to (`BRIEF.md`, "Link
  each bridge node down to existing nodes").
- Fix c for either (the brief's list overrides the necessity test): a controller decision, not recorded here.

Edges removed (9):

- `lm.ngram.markov-assumption -> lm.ngram.sparsity-of-count-tables`
- `lm.ngram.bigram-count-table -> lm.ngram.sparsity-of-count-tables`
- `elem.multiplication-division -> lm.ngram.sparsity-of-count-tables`
- `elem.powers-and-roots -> lm.ngram.sparsity-of-count-tables`
- `lm.ngram.sparsity-of-count-tables -> arch.objective.autoregressive-next-token`
- `lm.ngram.next-word-relative-frequency -> lm.ngram.mle-relative-frequency`
- `math.stats.estimation-mle -> lm.ngram.mle-relative-frequency`
- `elem.multiplication-division -> lm.ngram.mle-relative-frequency`
- `lm.ngram.mle-relative-frequency -> arch.objective.autoregressive-next-token`

State of `subgraph_middle.json` after the fix: 5 nodes, 19 edges, 12 `excluded` entries (10 before, plus the two
removed nodes). Checked by script: no edge names a removed id; each of the 5 nodes reaches
`arch.objective.autoregressive-next-token` (`bigram-count-table -> next-word-relative-frequency ->
sampling-from-bigram-model -> leaf`; `next-word-relative-frequency -> markov-assumption ->
sentence-probability-chain-rule -> leaf`); the 5 accepted nodes are byte-identical to before. `elem.powers-and-roots`
and `math.stats.estimation-mle` no longer appear in any edge of this part. Copy of the file before the fix:
`<scratchpad>/research-kid-floor-1/middle/subgraph_middle.before-fix.json`.

Left for the controller:

- `lm.ngram.markov-assumption` is an accepted node and was not edited. Its `needed_by` text
  (`subgraph_middle.json:168`) still names `lm.ngram.sparsity-of-count-tables`, and the trigram half of its check
  now has no dependent.
- `notes_middle.md` rows 5 and 6 of its node table (lines 15-16) and `verdicts_middle.json` still describe the two
  removed nodes; both were left as the record of the round before the fix.
- The brief lists sparsity and MLE among the things to cover. If the brief's list is meant to override the
  necessity test, both nodes can be restored from the scratch copy, with the three corrections the verifier gave for
  the MLE node.
