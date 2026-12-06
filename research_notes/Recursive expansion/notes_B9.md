# B9 Mechanistic interpretability: recursive expansion notes

Run 2026-12-05, model claude-fable-5-2. Output: `subgraph_B9.json` (42 nodes, 89 edges, max depth 5; 24 topics, 18 foundations).
The JSON is generated and validated by a script (unique ids, acyclic, every node reaches B9, 2–6 prerequisites per topic, foundations have none).

## How the branch decomposes

B9 has six direct prerequisites, split by what each one lets you do:

| Level 2 | Role | Rests on (level 3) |
|---|---|---|
| Attribution graphs and circuit tracing | The method behind the 2025 production-model findings | transcoders/replacement models, residual-stream framework, gradient attribution, interventions, automated labelling, graphs |
| Sparse dictionary learning (SAEs, crosscoders) | Supplies the "feature" unit | superposition, autoencoders/sparse coding, activation tooling |
| Causal interventions (ablation, patching) | The evidence standard | residual-stream framework, causal inference, tooling, gradient attribution |
| Probing | Cheapest test for a known concept; the form in production | linear representation hypothesis, softmax classification, supervised learning, regression |
| Activation steering | Makes a direction causal; main applied output | linear representation hypothesis, residual stream, projections |
| Validation: baselines, faithfulness, proxy tasks | Decides what to believe | causal inference, generalisation, auto-interp scoring, hypothesis tests |

Below that there are three layers. The interpretability-specific theory (linear representation hypothesis → superposition; residual-stream framework) sits on the transformer block from B2 (attention, embeddings/unembedding, backprop), which sits on undergraduate linear algebra, calculus, probability, statistics and Python. Causal inference is a second, independent root that the level-1 graph did not show: it enters through patching and validation.

Changes to the level-2 candidates in `graph.json`:
- "Linear representations, superposition" moved down to level 3. They are theory that the instruments assume, not things B9 uses directly.
- "SAEs and transcoders" split: SAEs stay at level 2; transcoders move under attribution graphs, the only place they are needed.
- "Probing and steering" split into two nodes (different prerequisites: probing needs supervised learning, steering does not).
- Added causal interventions and validation as level-2 nodes. The research note already listed both in its suggested chain.

## Key sources

Read this session (tag `fetched`):
- [Circuit Tracing methods paper](https://transformer-circuits.pub/2025/attribution-graphs/methods.html), first 100k of 207k characters: CLT definition, edge formula, frozen components, pruning, limits, error figures.
- [Building Production-Ready Probes For Gemini](https://arxiv.org/abs/2601.11516) (abstract page): probes deployed in user-facing Gemini; short→long context failure.
- [A Pragmatic Vision for Interpretability](https://www.lesswrong.com/posts/StENzDcD3kpfGJssR/a-pragmatic-vision-for-interpretability): GDM's own account of the SAE deprioritisation.
- [SAEBench](https://arxiv.org/abs/2503.09532), [Refusal direction](https://arxiv.org/abs/2406.11717), [Open Problems](https://arxiv.org/abs/2501.16496) (abstract pages only).
- [Northeastern CS 7180 Neural Mechanics, Spring 2026](https://neural-mechanics.baulab.info/): a current syllabus; its prerequisites (linear algebra, probability, deep learning, Python, PyTorch) match the foundation layer found here.

All other 2023–2026 sources are `snippet` (search summary). Older classics appear only in `learn_from` and were cited from memory; their URLs were not re-opened.

## What is contested

1. **SAE latents as the model's variables** (node status `contested`). Plain probes matched SAE probes (2025); random baselines matched trained SAEs on three standard metrics (2026); GDM deprioritised SAE research. The surviving claim is that SAEs help discover unknown concepts.
2. **Linear representation hypothesis.** Refusal has several distinct directions with near-identical steering effect; one vector can steer several tasks. Treated as a working assumption.
3. **Validation itself.** There is no agreed coverage metric. Proxy metrics do not predict usefulness (SAEBench); proxy tasks are proposed instead and criticised for Goodhart risk.
4. **Automated interpretability scores.** A 2026 audit reports shortcuts in the scoring data (snippet only, not read).

One point from the iteration-2 note is now resolved: the tension between "GDM deprioritised SAEs" (Mar 2025) and "GDM shipped Gemma Scope 2" (Dec 2025). The pragmatic-vision post says the team deprioritised SAE research but still considers SAEs useful for unsupervised discovery. That is the team's own statement, not an independent reading.

## Gaps and things to check

- **Foundation rule applied loosely.** The brief defines a foundation as having only school-level prerequisites. I marked all canonical `math.*` ids and `cs.programming.python` as foundations with no internal edges (e.g. eigen/SVD does not point to matrix multiplication). The canonical `ml.*`, `cs.programming.pytorch-autodiff` and the B2-owned `arch.*` nodes are topics with prerequisites. The merger should check this matches the other branches.
- **New ids** not in the shared list: `interp.*` (12), `arch.transformer-block`, `arch.attention-mechanism`, `arch.token-embeddings-unembedding`, `ml.autoencoders-sparse-coding`, `stats.causal-inference-interventions`, `math.prob.high-dimensional-geometry`. The three `arch.*` ids will probably collide with whatever B2 named them.
- **System cards not opened.** Claims about interpretability in the Claude Opus 4.6, Mythos Preview and Fable 5 / Mythos 5 system cards come from a search summary. The Opus 4.6 and Mythos Preview claims point at the system-cards index page, not the specific PDFs.
- **Biology paper** is tagged `snippet` here because I did not re-open it; the iteration-2 researcher read its first 100k characters.
- **Activation oracles / verbalisers** are named in 2026 system cards but I read no method paper, so they are in `excluded`, not in the graph.
- **arXiv 2509.21344** (probes relying on surface text): title not confirmed.
- The second half of the circuit-tracing methods paper and the full text of every arXiv paper were not read.
- No source gives how much of a frontier model's computation is explained; the "about a quarter of prompts" figure is the authors' own and comes from the companion paper.
- Shared level-2 item "chain-of-thought faithfulness" is placed downstream of B9 (a finding made with B9 tools), so it is excluded here; B11 should own it with an edge from B9.

## Verification pass (independent reviewer, 2026-12-05)

All 85 `in_the_world` claims are now `fetched` (sources re-opened; details in `verification_B9.md`). Points that change this note:
- arXiv 2509.21344 is *Linear probes rely on textual evidence: Results from leakage mitigation studies in language models* (Boxo et al.); its numbers are now in `interp.probing`.
- System-card claims now point at the specific cards. Opus 4.6 (Feb 2026) does name attribution graphs, SAE features, white-box model diffing (6.6) and inhibition of evaluation-awareness representations (6.5). The Fable 5 / Mythos 5 card does **not** mention attribution graphs and reports that an SAE attempt to measure grader awareness failed; the B9 claim was corrected.
- The GDM pragmatic-vision post says SAEs "did not beat" steering in the Sonnet 4.5 evaluation-awareness case; it does not say steering beat SAEs.
- "A residual stream of a few thousand dimensions" (Scaling Monosemanticity) is not on the page; Claude 3 Sonnet's width is undisclosed. Removed.
- ARENA's repository moved to github.com/ARENA-education/ARENA_materials; links updated.
