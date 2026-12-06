# B4 Data: recursive expansion down to foundations

Run on 2026-12-05 (model claude-fable-5-2) from `BRIEF.md`. Output: `subgraph_B4.json` with 47 nodes
(30 topics, 17 foundations), 100 edges, 19 exclusions. Depth runs from 1 (B4) to 5.
Of 117 `in_the_world` claims, 113 come from pages or PDFs read in this run and 4 from search summaries.

This file is also the technical write-up for the task. It sits beside the graph because the brief names
it as the narrative output and allows no other file in this folder; no separate artifact was published.

## The question

"Expand branch B4 'Data' recursively down to its foundations", following `BRIEF.md`, starting from
`pretraining_architecture.md`. The level-2 candidates in `graph.json` were: curation and deduplication,
mixtures and curricula, rephrasing and synthetic data, collapse risk, plus tokenisation shared with B2.

## How the branch decomposes

B4 has six direct prerequisites:

1. **Corpus construction pipeline** (`data.corpus-curation`): acquisition and text extraction, deduplication,
   quality filtering, distributed processing, removal of evaluation data, and provenance/licensing/privacy.
2. **Mixtures, staged pre-training and annealing** (`data.mixtures-and-curricula`): rests on data-mixing laws,
   data-constrained scaling (epochs versus unique tokens), classifiers that bucket the corpus, and SGD.
3. **Rephrasing real text** (`data.rephrasing-augmentation`).
4. **Synthetic generation** (`data.synthetic-generation`): with verifier-filtered data (tests, proof
   checkers) as its trustworthy form.
5. **Model collapse** (`data.model-collapse`).
6. **Tokenisation** (`nlp.tokenisation-bpe`).

Below these, almost everything passes through four hubs: MinHash/LSH, text embeddings with light classifiers,
LLMs used as annotators and judges, and the language model seen as a black box (next-token likelihood plus
sampling). Those hubs rest on classical ML (generalisation, softmax classification, backprop), then on five
maths topics (MLE, tests and intervals, regression, entropy/KL, SGD), then on 17 foundations.

The research note's inference that "synthetic data" is three practices was kept as structure: extraction
sits in acquisition, rephrasing and generation are separate level-2 nodes.

## Decisions, in order

1. **Kept all four level-2 candidates, split one, added one.** "Rephrasing and synthetic data" became two
   nodes because the labs treat them differently (decision 5). Tokenisation was added as a direct
   prerequisite, as `graph.json` `shared_level2` already says.
2. **Grouped the curation stages under one pipeline node** to respect the 2–6 prerequisite limit; B4 would
   otherwise have ten direct prerequisites.
3. **Added nodes the candidates did not list**, each because a fetched lab report does the thing:
   evaluation decontamination (MAI, Phi-4, Llama 3), memorisation (the stated reason for deduplication in
   MAI), data-constrained scaling (MAI's epoch table and cap of 8), LLM annotation distilled into
   classifiers (FineWeb-Edu, Llama 3, Qwen3, Phi-4), verifier-filtered synthetic data (Llama 3, Phi-4,
   AlphaProof), distributed processing, and provenance/licensing.
4. **Treated every model used as a data tool as a black box.** The transformer is B2's. This branch needs
   only "a model that assigns likelihood and can be sampled", so the path to foundations goes through
   softmax classification and the chain rule of probability, not through attention.
5. **Marked synthetic generation as contested, not just collapse.** See "Overturned" below.
6. **Applied the foundation test strictly.** MLE, hypothesis tests, regression, entropy/KL and SGD are
   `kind: "topic"` with `status: "stable-foundation"`, each with two prerequisites, because they require
   probability or calculus and so fail "prerequisites are only general schooling". The same holds for the
   three `ml.*` shared IDs. Another branch may have marked these as foundations; the merge should pick one
   rule. Linear algebra, calculus, basic probability and the systems/programming items are foundations.
7. **Two new foundation IDs**: `cs.data-structures.hashing` and `cs.text.unicode-utf8`. No canonical ID
   fits, and three and two nodes respectively depend on them specifically.
8. **`logic.formal-proof-type-theory` is used as a boundary foundation.** Type theory is not standard
   undergraduate material; this branch needs only the idea of a mechanical proof checker. The branch that
   owns formal mathematics should expand it.

## Claims tested and what was overturned

- **"Frontier corpora are increasingly synthetic" (implied by the research note: Phi-4, Qwen3, Kimi K2).**
  Overturned as a general statement. Microsoft AI's MAI-Thinking-1 report (June 2026; 1T-parameter MoE,
  30T tokens) states it uses no LLM-generated data in pre-training, lets an LLM only keep or remove source
  text during extraction, and filters AI-generated web pages with a detector. So labs disagree on the
  practice itself. Source: MAI report §2.4 and Appendix B.1, read from the PDF.
- **"Small proxy runs can pick the data mixture" (Llama 3, Data Mixing Laws).** Partly overturned. MAI
  reports a case where a STEM-heavy mix won at small scale and a code-heavy mix won at 23B active
  parameters, traced to two low-diversity sources; it now validates across a scale ladder. Hence
  `data.mixture-scaling-laws` is `contested`. Source: MAI §2.5.2, Figure 6.
- **"Deduplicate globally."** Not settled. FineWeb found global MinHash across 96 crawls gave worse models
  than per-crawl dedup (about 4T versus 20T tokens kept); Llama 3 and MAI deduplicate globally and report
  gains. Recorded in the status note of `data.deduplication`.
- **Model collapse.** The research note had the Nature paper as "not re-fetched". It was read here
  (Edinburgh repository PDF): OPT-125m on wikitext2, five-way beam search, perplexity 20 → 28 with no
  original data kept. The counter-position gained a 2026 theory paper (arXiv 2602.10531) and a position
  paper that reached ICML 2026 under a new title (snippet only). No experiment is at frontier scale.
- **"AlphaProof trained on 80 million auto-formalised statements."** Not confirmed: the figure comes from
  a press summary; the abstract says "millions". The node says so. Nature's page is behind a login redirect.
- **My own assumption that tokenisation needs information theory as a prerequisite** was dropped: the
  reports justify tokenizers by compression rate and integration cost, which needs only bytes, counting
  and an efficient algorithm.

## Key sources

Read in this run (tag `fetched`):
- MAI-Thinking-1 report, Microsoft AI, 2026 — the most detailed data section found; PDF converted with
  `pdftotext` in the scratchpad. https://microsoft.ai/pdf/mai-thinking-1.pdf
- Llama 3 (2024) — read from the local copy `sources/llama3_herd_of_models_2024.txt` (§3.1, §4.3.1, §5.1.4).
- FineWeb (2024, full HTML), Qwen3 (2025), Kimi K2 (2025), Phi-4 (2024, incl. Appendix B), DeepSeek-V3 (2024).
- Claude Opus 5 Training Data Summary (EU AI Act template), read from a third-party archive copy at aial.ie,
  not from Anthropic's own site.
- Hugging Face rephrasing study (arXiv 2604.13977, April 2026); NeMo Curator docs v1.4.0 (26.09).
- Abstract pages only: DCLM, Scaling Data-Constrained LMs, Data Mixing Laws, WRAP, BeyondWeb, Gerstgrasser,
  Bakshi & Chakraborty, Nasr, Kandpal, Consent in Crisis. Claims from these are limited to what the
  abstract states.
- Stanford CS336 Spring 2026 course page (two data lectures, Assignment 4 on Common Crawl filtering and
  dedup); Jurafsky & Martin 3rd-edition draft of 19 Aug 2026 (chapter list).

Search summaries only (tag `snippet`): Apple's Scaling Laws for Optimal Data Mixtures, the model-collapse
position paper, the EU template announcement, the Bartz v. Anthropic settlement, AlphaProof, olmOCR, Olmo 3.

`learn_from` URLs for standard textbooks and courses (MMDS, ISLP, Stat 110, MIT OCW, CS:APP, DDIA, Kurose,
CS50P, Lean) are given from memory and were not opened.

## What is contested

| Node | Dispute |
|---|---|
| `data.synthetic-generation` | Whether LLM-generated text belongs in pre-training: Phi-4, Qwen3, Kimi K2 yes; MAI no. No frontier-scale ablation is public. |
| `data.model-collapse` | Inevitable under replacement (Shumailov) versus bounded under accumulation (Gerstgrasser, Bakshi); eight definitions in use. |
| `data.mixture-scaling-laws` | Whether mixture rankings hold as scale grows (MAI counter-example). |
| `data.provenance-licensing-privacy` | Law unsettled: US fair-use ruling of June 2025 covers lawfully acquired books only; the $1.5B settlement sets no precedent; EU disclosure duty since August 2025. |
| `data.deduplication` (status note) | Global versus per-source scope. |

## Gaps

- Closed labs: OpenAI and Google data pipelines were not found in any detail; Anthropic's is known only
  through the EU summary form.
- Multimodal data is excluded although Anthropic's summary lists more than 1 billion images.
- Data poisoning and supply-chain security of training data were not researched (excluded, pointed to B11).
- PDF extraction with vision-language models is folded into acquisition and sourced by Qwen3 (fetched) and
  olmOCR/Olmo 3 (snippet); it may deserve its own node once B2 defines a vision-language model ID.
- The MAI report was read in its data sections (§2.3–2.5, App. B.1) only; the rest of its 109 pages was
  not read. Kimi K2, Qwen3, DeepSeek-V3, Phi-4 and FineWeb were read to about 100k characters each.
- Tokenisation is defined here as `nlp.tokenisation-bpe`; B2 may have chosen another ID for the same
  concept and the two must be merged.
- No frontier-scale number exists for how much capability each data step contributes; every ablation
  cited is on proxy models of 1–23B parameters.

## Open, and whose call

- **Learner:** whether provenance/licensing (law and policy, not science) stays in the graph. It is kept
  because it changes which data exists to train on.
- **Whoever merges the branches:** the foundation rule for MLE, regression, entropy/KL, SGD and the `ml.*`
  nodes (topic one step above foundations here); the tokenisation ID; whether
  `ml.autoregressive-language-modelling` and `llm.sampling-and-decoding` match IDs chosen by B1, B2 or B6.
- **Next research pass:** multimodal data, data poisoning, and reading the Olmo 3 report, the only fully
  open pipeline at 6T-token scale.

## How it was built

The JSON is generated by a script in the scratchpad (`B4/build.py`) that checks: unique IDs, every
non-foundation node has 2–6 prerequisites, foundations have none, no cycles, every node reaches B4, and
depth by breadth-first search from B4. Last run: 47 nodes, 100 edges, all checks passed.

## Independent verification (2026-12-05)

See `verification_B4.md`. Main fixes: the MAI crawl count after fuzzy dedup is 73.4B English plus 116.5B non-English documents (not 73.4B in total); FineWeb ablations are mostly 28B tokens; the Apple mixture laws extrapolate to 3B/7B LLMs, not 8B; the AlphaProof 80 million figure is from Nature's own press release; Stat 110 and CS:APP links replaced (refused automated clients).
