# B3 Optimisation and training dynamics: recursive expansion

Research date: 2026-12-05. Model: claude-fable-5-2. Output: `subgraph_B3.json` (40 nodes, 89 edges after verification — see `verification_B3.md` — depth 1–6, 10 foundations).
The JSON is generated and validated by a script (DAG check, 2–6 prerequisites per non-foundation node, every node reaches B3, depth by breadth-first search). The script is in the session scratchpad, not in the repository.

## The question

"Expand branch B3 'Optimisation and training dynamics' recursively down to its foundations", following `BRIEF.md`. Starting material: `graph.json` (B3 level-2 candidates: backprop, AdamW/Muon, schedules and warmup, stability) and `pretraining_architecture.md`.

## How the branch decomposes

Six direct prerequisites (depth 2):

| Node | What it is | Status |
|---|---|---|
| `opt.adaptive-methods-adamw` | Adam and AdamW | current |
| `opt.muon-orthogonalised-updates` | Muon, MuonClip, Muon Split | contested |
| `opt.lr-schedules-warmup` | Warmup, stable phase, decay | current |
| `opt.training-stability` | Loss spikes, logit explosion, divergence | current |
| `opt.hyperparameter-scaling-transfer` | Predicting hyper-parameters at scale | contested |
| `opt.low-precision-training` | BF16, FP8, FP32 accumulation | current |

Below them, depth 3 holds the mechanisms each one is built from: momentum and moving averages, decoupled weight decay, steepest descent under a norm, the Newton–Schulz iteration, gradient noise and batch size, sharpness and the edge of stability, initialisation and signal propagation, logit growth control, gradient clipping, sharded optimiser state. Two architecture nodes (`arch.transformer-block`, `arch.mixture-of-experts-routing`) appear because stability cannot be stated without them; B2 owns them. Depth 4–5 is classical material with prerequisites of its own (SGD, convex basics, backprop, softmax, SVD, matrix norms, Jacobians, cross-entropy, regression). Ten foundations close every path.

The longest chain is B3 → Muon → steepest descent under a norm → matrix norms and duality → SVD → matrix multiplication. It is the chain that changed most since the first research note: linear algebra beyond "matrix multiplication" (SVD, spectral and nuclear norms, the polar factor) is now a hard prerequisite for reading a frontier optimiser section.

## Decisions, in order

1. **Read the earlier note first, then checked whether it was still current.** The note (written from 2024–2025 reports) said AdamW was the default and Muon was displacing it in one lab. A search for 2026 reports was the first step, because the whole decomposition depends on which optimiser is the live one.
2. **Finding: the default moved.** Four open frontier reports now use Muon for hidden matrices: Kimi K2 (2025), GLM-5 (Feb 2026), Arcee Trinity Large (Feb 2026), DeepSeek-V4 (2026). All keep AdamW for embeddings, head and norm gains. So Muon became a depth-2 node on its own, and AdamW stayed at depth 2 as both baseline and live component. Merging them into one "optimisers" node would have hidden that they have different prerequisites (Muon needs SVD, matrix norms and Newton–Schulz; AdamW does not).
3. **Backprop moved from level 2 to depth 3.** `graph.json` lists it as a level-2 candidate. Every path from B3 to backprop already passes through AdamW (which consumes the gradient), so a direct edge B3 ← backprop would be redundant, and it would have been a seventh prerequisite.
4. **Stability split in two.** "Stability" in the candidates covered both the general skill (diagnose a diverging run) and one specific mechanism (attention-logit control). The reports show four different solutions to the logit problem, so it became its own node (`opt.logit-growth-control`) under the general one.
5. **Added two nodes the candidates did not have.** `opt.hyperparameter-scaling-transfer`, because Qwen3 fits scaling laws for learning rate and batch size and because Porian et al. show scaling-law results depend on it (this is the B3 → B5 edge). `opt.low-precision-training`, because it is the B7 → B3 edge of the level-1 graph and three reports tie precision to convergence.
6. **Foundation rule applied strictly.** A node is `kind: foundation` only if its prerequisites are school-level. Canonical IDs such as `math.opt.gradient-descent-sgd` or `math.linalg.eigen-svd` have real prerequisites, so they are `kind: topic` with `status: stable-foundation` and their own edges. Ten nodes are true foundations.
7. **Shampoo/SOAP folded, not given a node.** They are current in benchmarks but no frontier report uses them and nothing depends on them. They are described inside `opt.steepest-descent-norms` and listed in `excluded` with the condition for promoting them.

## Claims tested, and what was overturned

- **Overturned (earlier note): "QK-Clip in the optimiser vs QK-Norm in the architecture" as a two-way split.** There are now four solutions: QK-Norm (Qwen3), QK-Clip (Kimi K2), per-head orthogonalisation "Muon Split" with no clipping (GLM-5), RMSNorm on queries and KV entries with no QK-Clip (DeepSeek-V4). Sources: Qwen3 §architecture, K2 Algorithm 1, GLM-5 pretraining section, DeepSeek-V4 §2.4 (all fetched).
- **Overturned (earlier note): the Muon definition was unsourced.** Keller Jordan's post was fetched this time: 5 Newton–Schulz steps, coefficients (3.4445, −4.7750, 2.0315), AdamW for embeddings, head, scalars and vectors, overhead below 1%.
- **Overturned (my working assumption): "zero loss spikes" is the norm with Muon.** Only K2 claims it (Trinity does not: it reports router drift, expert collapse and a loss plateau, fixed by six un-ablated changes — corrected in verification); DeepSeek-V4 §4.2.3 reports spikes tied to MoE outliers that rollbacks did not cure, fixed by Anticipatory Routing and SwiGLU clamping, with the theory "an open question".
- **Corrected: Moonshot's efficiency claim.** The earlier note said "about 52% of the FLOPs"; the abstract fetched says "∼2× computational efficiency". Same claim, the abstract's wording is used.
- **Not confirmed: the search summary said the MIT paper "Spectral Scaling Laws of Muon" names K2, GLM-5 and DeepSeek-V4.** The abstract only says "recent open-source state-of-the-art models". Each model was confirmed from its own report instead.
- **Not confirmed: weight decay and BF16.** I expected D'Angelo et al. to tie weight decay to BF16 stability; the abstract does not mention precision, so the node does not claim it.

## What is contested

- **How much Muon gains.** Moonshot: about 2× compute efficiency (single lab, abstract). Wen, Hall, Ma, Liang: 1.4× at 0.1B falling to 1.1× at 1.2B against tuned AdamW. Li et al. (Nov 2026): AdamW ahead after fine-tuning once pretraining data is large. No frontier-scale comparison is public; adoption by four labs is the strongest evidence and it is indirect.
- **Hyper-parameter transfer.** muP versus Everett et al. (any parameterisation can transfer; a per-layer rule for the standard one beat muP).
- **FP8.** DeepSeek-V3 reports under 0.25% loss error; Lee et al. find FP8 methods not robust enough and BF16 itself diverging in 18 of 188 nanoGPT runs; Trinity fell back from MXFP8 to BF16.
- **Why Adam beats SGD on text**, why weight decay helps in one-pass training, and why warmup works: each has a recent explanation, none settled.
- **Stability fixes.** Mostly un-ablated. Trinity applied six changes together; DeepSeek-V4 states it has no theory.

## Evidence quality

- After verification all 95 `in_the_world` entries are tagged `fetched` (the 3 former `snippet` entries were read by the verifier; one unsupported claim was replaced). "Fetched" for arXiv abstract pages means only the abstract was read; those titles carry "(abstract)" in the JSON.
- Full-text reads: DeepSeek-V4 (PDF converted with `pdftotext`, sections 2.2, 2.4, 3.4.1, 4.2 read), Kimi K2, DeepSeek-V3, Qwen3, GLM-5, Trinity (first 100,000 characters each), Keller Jordan's and Jeremy Bernstein's posts, Lee et al.
- Llama 3 was read from the local copy `research_notes/Frontier LLM science branches/sources/llama3_herd_of_models_2024.txt` (lines 624–628, 734–738), not re-downloaded.
- The DeepSeek-V4 PDF is stamped "arXiv:2606.19348v1 [cs.CL] 26 Apr 2026". The identifier implies June and the stamp says April. Verifier: the arXiv abstract page says "Submitted on 26 Apr 2026", the Hugging Face papers page is dated 19 Jun 2026, and DeepSeek's own release post (api-docs.deepseek.com/news/news260424) dates the preview report 24 Apr 2026. The report itself is a *preview*; why the ID carries 2606 is still unexplained.
- `learn_from` URLs for textbooks and courses (Boyd, Strang, MML, Stat 110, UDL chapter numbers, Higham) are from memory and were not opened, except CS336 (schedule fetched). The CS336 2026 schedule has no lecture titled optimisation; the optimiser is in assignment 1 and lecture 3 "Architectures, hyperparameters".

## Gaps

- Closed labs (OpenAI, Anthropic, Google) publish no optimiser detail. The graph describes the open-weight recipe.
- No node for optimisation in post-training (RL, fine-tuning); it belongs to B6. The Muon fine-tuning gap is the one place it touches B3.
- Checkpoint averaging (Llama 3) and data ordering as variance control (Trinity's document buffer) are mentioned but have no node.
- Edge-of-stability and central-flow results come from small, mostly full-batch experiments. Their use here as the explanation for warmup and divergence at frontier scale is an inference, not a measured result.
- B2 may name `arch.transformer-block` and `arch.mixture-of-experts-routing` differently; `sys.data-parallel-optimizer-state` may duplicate a B7 node. These three need reconciling at merge.

## Open, and whose call

- **Merger (controller):** reconcile the three shared non-canonical IDs above; decide whether level-1 edges B1 → B3 and B7 → B3 should now point at specific nodes (`ml.softmax-classification`/`math.info.entropy-cross-entropy-kl` and `opt.low-precision-training`).
- **Learner:** whether Muon's prerequisites (SVD, matrix norms, Newton–Schulz) should be studied before or after AdamW is solid. The graph allows either order; the dependency only forces AdamW's own prerequisites first.
- **Next research pass:** read the full text of the papers used at abstract level (Wen et al., Everett et al., Kalra and Barkeshli, Cohen et al.) before quoting their numbers elsewhere.

## ID equivalences seen in sibling subgraphs (checked 2026-12-05 23:12, siblings still being written)

Read with `python3 -c "json.load(...)"` over `subgraph_B2.json`, `subgraph_B5.json`, `subgraph_B6.json`, `subgraph_B7.json`. I did not rename my IDs, because the siblings were not final.

| B3 id | Same concept elsewhere |
|---|---|
| `opt.adaptive-methods-adamw` | B5 `opt.adamw`; B6 `opt.adamw-finetuning` is narrower |
| `opt.lr-schedules-warmup` | B5 `opt.lr-schedules-warmup` (identical id) |
| `arch.transformer-block` | B5 and B7 `arch.transformer-block` (identical); B2 `arch.transformer.decoder-block` |
| `arch.mixture-of-experts-routing` | B2 `arch.moe.routing-load-balancing`; B5 `arch.mixture-of-experts` is broader |
| `opt.logit-growth-control` | B2 `arch.stability.attention-logit-control` (B3's also covers output logits and clamping) |
| `opt.signal-propagation-init` | overlaps B2 `arch.residual.residual-stream-signal-propagation` |
| `opt.low-precision-training` | B7 `sys.mixed-precision-training`, `sys.low-precision-numerics` |
| `sys.data-parallel-optimizer-state` | B7 `sys.data-parallel-sharding` |
