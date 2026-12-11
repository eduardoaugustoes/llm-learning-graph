# Notes: part `middle` — from a bigram tally table to the next-token objective

Round kid-floor-1, 10/12/2026. Output: `subgraph_middle.json` (7 nodes, 28 edges, 10 excluded). Expands only the
counting path below `arch.objective.autoregressive-next-token`. Check run:
`python3 merge.py --extra "research_notes/Kid floor"` reports `Problems: 0` with `middle:7`.

## Decomposition

| # | id | idea | taught in the book |
|---|---|---|---|
| 1 | `lm.ngram.bigram-count-table` | count which word followed which, with start and end marks | `lessons/next-word-machine/book/src/01-weekend1.html:105` (sheet P2) |
| 2 | `lm.ngram.next-word-relative-frequency` | chance of next word = cell / row total; each row adds to 1 | `lessons/next-word-machine/book/src/02-weekend2.html:46` (slips in a cup) |
| 3 | `lm.ngram.sampling-from-bigram-model` | draw, write, repeat, stop at the end mark | `lessons/next-word-machine/book/src/02-weekend2.html:90` (rule card) |
| 4 | `lm.ngram.markov-assumption` | only the last word is seen; trigram = two words back | first half only: `02-weekend2.html:116` ("Your machine looks only at the last word"). Trigram half is planned, not written: `lessons/next-word-machine/next-word-machine-course-plan.md:56-57` (Weekend 3, concepts 8-9) |
| 5 | `lm.ngram.sparsity-of-count-tables` | V^n cells, most empty, unseen pair gets 0 | not taught; planned as Weekend 3 concept 10, `next-word-machine-course-plan.md:58` |
| 6 | `lm.ngram.mle-relative-frequency` | the count ratio is the maximum-likelihood estimate | not taught, not in the plan |
| 7 | `lm.ngram.sentence-probability-chain-rule` | chance of a sentence = product of next-word chances | not taught, not in the plan |

Edges inside the part: 1 -> 2; 2 -> 3, 4, 6, 7; 4 -> 5, 7; 1 -> 5.
Edges into the leaf: 3 (generation is sequential), 7 (log-likelihood is the log of the product), 6 (cross-entropy
training is maximum likelihood; counts are its closed form), 5 (zero cells give infinite loss and V^n rows, hence
softmax conditionals from a network).
Edges down, only to nodes the brief lists: `elem.counting-and-place-value`, `elem.reading-graphs-and-tables`,
`elem.fractions-ratios-percentages`, `elem.chance-and-likelihood`, `elem.step-by-step-instructions`,
`elem.multiplication-division`, `elem.powers-and-roots`, `math.prob.equally-likely-outcomes`,
`math.prob.categorical-distribution`, `math.prob.sampling-discrete-cumulative`, `math.prob.conditional-bayes`,
`math.stats.estimation-mle`. No edge goes to a `floor` atom.

All seven competence checks use one corpus, the three-sentence "I am Sam" mini-corpus of SLP3 section 3.1.2, plus
the book's "ran" row (to 3, fast 1) for node 6. Numbers checked by hand: P(I|<s>) = 2/3, P(am|I) = 2/3,
P(Sam|am) = 1/2, P(</s>|Sam) = 1/2, product 1/9; random numbers 0.70, 0.60, 0.40, 0.55 give "Sam I am" then the
end mark; (1/2)^4 = 1/16, (3/4)^3 (1/4) = 27/256, (9/10)^3 (1/10) = 729/10,000.

## Key sources (all opened and the passage re-read on 10/12/2026)

- Jurafsky and Martin, *Speech and Language Processing*, 3rd ed. draft of **August 19, 2026**, Chapter 3 "N-gram
  Language Models", https://web.stanford.edu/~jurafsky/slp3/3.pdf — sections 3.1 (chain rule, Eq. 3.3-3.4), 3.1.1
  (Markov assumption, Eq. 3.7), 3.1.2 (MLE, relative frequency, Eq. 3.10-3.12, Figures 3.1-3.2, worked product
  0.000031), 3.1.3 (log probabilities, longer context, infini-gram), 3.3 (perplexity "used for evaluating large
  language models as well as n-gram models"), 3.4 (sampling), 3.5 (V^2 = 844,000,000, V^4 = 7 x 10^17), 3.6 (zeros),
  Historical Notes ("two major problems with n-grams"). The release date is on the index page
  https://web.stanford.edu/~jurafsky/slp3/ ("Here's our August 19, 2026 release!").
- Same draft, Chapter 1 (Figure 1.3, repeated sampling makes an autoregressive model),
  https://web.stanford.edu/~jurafsky/slp3/1.pdf, and Chapter 7 (7.5 context size n-1 versus context window; 7.6.2
  random sampling until EOS; 7.7 Eq. 7.53-7.54 loss = -log of the chance of the correct next token),
  https://web.stanford.edu/~jurafsky/slp3/7.pdf.
- Liu, Min, Zettlemoyer, Choi et al., Infini-gram, COLM 2024, arXiv 2401.17377 (v4, 7 April 2025),
  https://arxiv.org/html/2401.17377v4 — count definition of the n-gram LM, "grow almost exponentially wrt n",
  "sparsity issue ... infinite perplexity", query types Count / NgramProb / NgramDist, 5 trillion tokens.
- OLMoTrace: Tracing Language Model Outputs Back to Trillions of Training Tokens, arXiv 2504.07096 (v2, July 2025), https://arxiv.org/abs/2504.07096 — verbatim span matching
  of OLMo outputs against 4.6 trillion training tokens with infini-gram. Cited in `excluded` (tool, not prerequisite).
- Singh et al., ConTAM, arXiv 2411.03923 (November 2024), https://arxiv.org/html/2411.03923v1 — n-gram overlap
  contamination metrics, n in {8, 10, 13, 20}, 13 benchmarks, 7 models.
- Nguyen, Understanding Transformers via N-gram Statistics, NeurIPS 2024, https://arxiv.org/abs/2407.12034 — 79% and
  68% top-1 agreement of N-gram rulesets with transformer predictions (abstract).
- Svete and Cotterell, Transformers Can Represent n-gram Language Models, NAACL 2024,
  https://arxiv.org/abs/2404.14994 (abstract).
- Elhage et al., A Mathematical Framework for Transformer Circuits, 2021,
  https://transformer-circuits.pub/2021/framework/index.html — "Zero layer transformers model bigram statistics".
- Karpathy, Zero to Hero lecture "The spelled-out intro to language modeling: building makemore",
  https://youtu.be/PaCmpygFfXo (title and description read on https://karpathy.ai/zero-to-hero.html), and its
  notebook https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part1_bigrams.ipynb
  (cells read: count loop, row normalisation, sampling loop, log-likelihood loop, one-layer network on the same
  loss; file last committed 08/09/2022 per the GitHub commits API).
- Malagutti et al., The Role of n-gram Smoothing in the Age of Neural Networks, NAACL 2024,
  https://arxiv.org/abs/2403.17240 (abstract) — used only in `excluded`.

## Currency

- All seven nodes are `stable-foundation`. The n-gram table as a deployed language model is in `excluded` as
  replaced by neural models (SLP3 August 2026, Chapter 3, Historical Notes).
- What is current: n-gram counting at corpus scale (infini-gram 2024, OLMoTrace 2025), n-gram overlap as the
  contamination metric (ConTAM 2024), n-gram statistics as a yardstick for transformer behaviour (Nguyen 2024,
  Svete and Cotterell 2024), and the August 2026 SLP3 draft opening its LLM volume with this chapter.
- Nothing in the part is contested.

## Existing nodes found next to this part (not edited, not linked)

- `math.prob.conditional-probability`, `math.prob.product-rule-chain-rule` and `math.prob.likelihood-of-iid-data`
  (`research_notes/Atoms/subgraph_probability.json`) are finer atoms under `math.prob.conditional-bayes` and
  `math.stats.estimation-mle`. The brief's link list names the two coarser nodes, so the edges use those. The
  controller may re-point: 2 and 4 <- `math.prob.conditional-probability`; 7 <- `math.prob.product-rule-chain-rule`;
  6 <- `math.prob.likelihood-of-iid-data`.
- `lm.sampling-decoding` (`subgraph_B6.json`) holds temperature, top-k and top-p. Node 3 is the plain draw loop
  below it; an edge 3 -> `lm.sampling-decoding` is a candidate for the controller and is not in this file because
  the brief limits upward links to the leaf.
- `math.prob.product-rule-chain-rule` has the check "compute the probability of a 4-token sequence from a table of
  next-token probabilities", which overlaps node 7's check. Node 7 differs by building the table from counts and
  using the bigram approximation and the end mark.

## Gaps and weak points

- Node 5's necessity against the leaf rests on the leaf's phrase "from its logits" and on SLP3's statement of why
  neural models replaced tables; the leaf's competence_check can be done without ever seeing a count table. It is
  the weakest of the four edges into the leaf.
- Node 6's necessity is the same kind: the leaf's check asks for a loss computed by hand, not for a derivation that
  counts minimise it. The existing edge `math.stats.estimation-mle -> arch.objective.autoregressive-next-token`
  already carries the general statement.
- No 2025-2026 frontier system card or lab report was found that states n-gram decontamination of its own training
  data; a search returned 2025-2026 reports (NeMo-Curator 8- to 13-gram procedure, an 8-gram sliding window in a
  security-model report) only as search snippets. They were not opened and are not in the JSON.
- The Karpathy lecture video itself was not watched; the claims attributed to it are from its notebook and its
  description page. No timestamps are given in `learn_from`.
- Belrose et al., Neural Networks Learn Statistics of Increasing Complexity (arXiv 2024,
  https://arxiv.org/abs/2402.04362): only the abstract was read (n-gram frequencies learned in order of
  complexity in LLMs); left out of the JSON because the abstract gives no number.
- `taught_in` for node 4 covers only the bigram half; the trigram half has no book line yet.
- This part did not write `verdicts_middle.json` or `verify_middle.md`; those belong to the verifier stage.
