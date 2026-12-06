# Verification of B3 (Optimisation and training dynamics)

Verifier: independent pass on 2026-12-05 over `subgraph_B3.json` and `notes_B3.md`, using the rules in `BRIEF.md`. Every cited URL was downloaded with curl and converted to text: arXiv HTML or abstract pages, and the DeepSeek-V4 PDF through `pdftotext`. Each claim was then checked by grepping that text and reading the passage around the match. Edits were applied with a script (`scratchpad/verify-2/B3/patch.py`) that also checks the JSON is valid, the schema is intact, every non-foundation node keeps 2–6 prerequisites, and depths are recomputed by BFS. No depth changed.

**`build_B3.py` is now stale.** The JSON was edited directly. Re-running the build script would undo every correction below.

## Counts

| Category | Checked | Confirmed unchanged | Corrected | Removed | Added |
|---|---|---|---|---|---|
| `in_the_world` sources | 95 / 95 | 85 | 9 (8 claim rewrites; 3 retags snippet→fetched, 2 of which overlap a rewrite) | 1 | 1 (replacement) |
| `learn_from` links | 50 entries (48 distinct URLs) | 46 | 4 | 0 | 0 |
| status / outdated | 40 nodes + 18 exclusions | 40 statuses kept | 0 statuses; 4 `why_needed` texts corrected | 0 nodes | 0 |
| `competence_check` | 40 | 38 | 2 rewritten | – | – |
| edges | 91 | 88 | 1 reason rewritten | 2 | 0 |
| `notes_B3.md` | whole file | – | 4 passages | – | – |

Totals after the edits: 40 nodes, 89 edges, 18 exclusions. All 95 `in_the_world` entries are now `fetched`.

## Primary-source existence: 2026 and Muon claims

Every arXiv ID resolves to the title cited:

- 2606.19348 DeepSeek-V4
- 2602.15763 GLM-5
- 2602.17004 Arcee Trinity Large
- 2606.04058 Spectral Scaling Laws of Muon
- 2611.03633 Muon-AdamW fine-tuning gap
- 2601.19156 Convergence of Muon with Newton–Schulz
- 2506.15054 Muon Optimizes Under Spectral Norm Constraints

**Muon adoption is confirmed from each model's own report:**

| Model | Evidence |
|---|---|
| Kimi K2 | MuonClip, Algorithm 1 |
| GLM-5 | "we follow the setting of GLM-4.5, including the Muon optimizer", plus Muon Split |
| Trinity | "we use the Muon optimizer for hidden layers and the AdamW optimizer for the embedding and output layers" |
| DeepSeek-V4 | §2.4: "Muon … for the majority of modules" |

**DeepSeek-V4 date:**
- The PDF stamp reads "arXiv:2606.19348v1 [cs.CL] 26 Apr 2026", and the arXiv abstract page says "Submitted on 26 Apr 2026".
- The Hugging Face papers page is dated 19 Jun 2026.
- DeepSeek's release post (https://api-docs.deepseek.com/news/news260424, found by web search, not fetched) dates the preview release 24 Apr 2026.
- The report calls itself a *preview version*.
- The April submission date is consistent across sources. Why the ID carries the 2606 prefix is unexplained; this is left open.

DeepSeek-V4 figures confirmed verbatim in the PDF (§2.4, §3.4.1, §4.2.1–4.2.3):

- Pro: 1.6T parameters, 49B active, 33T tokens.
- Flash: 32T tokens.
- AdamW: β1 0.9, β2 0.95, ε 1e-20, weight decay 0.1.
- Muon: momentum 0.95, weight decay 0.1, update RMS 0.18.
- Hybrid Newton–Schulz: 8 + 2 steps with the quoted coefficients.
- Warmup over 2000 steps; learning rate 2.7e-4 decaying to 2.7e-5.
- Batch size 75.5M tokens (Flash) and 94.4M (Pro).
- 1 shared + 384 routed experts, 6 active; bias update speed 0.001; balance loss weight 0.0001.
- Knapsack assignment with under 10% padding; BF16 stochastic rounding; all-to-all exchange followed by a local FP32 sum.
- mHC: doubly stochastic, spectral norm ≤ 1, n_hc = 4.
- RMSNorm on queries and KV entries, so QK-Clip is not used.

Also confirmed:
- **Kimi K2:** 1.04T parameters, 15.5T tokens, zero loss spikes, τ = 100, 0.2·√max(n,m), 500-step warmup, 2e-4 for 10T tokens then decay to 2e-5 over 5.5T, 67M-token batch.
- **GLM-5:** 744B parameters, 28.5T tokens, Muon Split matches GQA-8, "without any clipping strategy".
- **Trinity:** SMEBU λ 5e-4, β 0.5, κ 2; z-loss 1e-6; 2.4x and 4.23x; σ = 0.5/√d truncated at 3σ; √d embedding scale; 1/√L gain; six un-ablated fixes.

## Source corrections (before → after)

1. **`opt.low-precision-training` (DeepSeek-V3).**
   - Before: "runs the three GEMMs of **every** Linear … in FP8".
   - After: "the three GEMMs of the Linear operator … in FP8 … the embedding, output head, MoE gating, normalisation and attention operators stay in BF16/FP32".
   - Source: https://arxiv.org/html/2412.19437v2 §3.3.1: "we maintain the original precision (e.g., BF16 or FP32) for … the embedding module, the output head, MoE gating modules, normalization operators, and attention operators."
2. **`opt.training-stability` (DeepSeek-V4).**
   - Before: "SwiGLU clamping to [-10, 10]; … switched on automatically after a short rollback".
   - After: "linear component clamped to [-10, 10], gate component capped above at 10; switched on automatically with a short rollback when a spike is detected".
   - Source: arXiv 2606.19348 §4.2.3.
3. **`opt.muon-orthogonalised-updates` (Kimi K2).**
   - Before: "then QK-Clip on every attention head".
   - After: QK-Clip rescales a head's W_q/W_k by γ_h = τ/S_max^h only when that head exceeds τ.
   - Source: https://arxiv.org/html/2507.20534v2 Algorithm 1 lines 9–14 and §2.1: "only a small subset of heads exhibit exploding logits … per-head QK-Clip".
4. **`ml.softmax-classification` (Kimi K2).**
   - Before: "logits above 1000 destabilised training" (implying K2 itself).
   - After: the >1000 logits occurred in a 9B-active/53B-total vanilla-Muon run, and that level "usually result[s] in instability".
   - Source: same report, §2.1: "we train a mid-scale 9B activated and 53B total parameters … maximum attention logits quickly exceed a magnitude of 1000".
5. **`ml.softmax-classification` (CS336 assignment 1).** Tag changed from snippet to fetched, and the claim was made precise.
   - Source: https://raw.githubusercontent.com/stanford-cs336/assignment1-basics/main/tests/adapters.py defines `run_softmax`, `run_cross_entropy`, `run_gradient_clipping`, `get_adamw_cls` and `run_get_lr_cosine_schedule`.
   - CHANGELOG versions 26.0.1–26.0.3 are dated April 2026.
   - Caveat: the README heading still says "Spring 2025".
6. **`opt.gradient-noise-batch-size` (Trinity).**
   - Before: "Trinity chose Muon because it 'enables a larger critical batch size …'".
   - After: Trinity was trained with Muon, "which … enables a larger critical batch size and has higher sample efficiency". The report does not frame this as the reason Muon was chosen.
   - Source: https://arxiv.org/html/2602.17004v1 §1.
7. **`math.linalg.matrix-norms-duality` (2506.15054).** Tag changed from snippet to fetched.
   - Before: "…convergence is stated with the nuclear norm".
   - After: "Muon corresponds to Lion-K with K the nuclear norm; with decoupled weight decay it implicitly enforces a spectral-norm constraint".
   - Source: https://arxiv.org/html/2506.15054v2 abstract.
8. **`opt.steepest-descent-norms` (2601.19156).** Tag changed from snippet to fetched. The claim is confirmed by the paper: "To our knowledge, we present the first nonconvex convergence guarantees for Muon with a finite number of Newton–Schulz steps"; convergence is "measured by the nuclear norm of the gradient".
9. **`opt.training-stability` (Wortsman et al. 2309.14322).**
   - Before: the instabilities can be "predicted from how activation and gradient norms scale" (stated generally).
   - After: "in two cases instabilities could be predicted before they emerged". The abstract says only "two cases".

**Removed:** `opt.gradient-clipping`, claim citing arXiv 2502.16982: "Contrast: Muon's two scaling fixes are weight decay and update-scale adjustment, not clipping; the update norm is fixed by orthogonalisation." The abstract says nothing about clipping, and the second half is the author's own inference.
- Replaced with: CS336 2026 assignment 1 requires a from-scratch `run_gradient_clipping(parameters, max_l2_norm)` (adapters.py, fetched).
- The node keeps its DeepSeek-V3 support ("The gradient clipping norm is set to 1.0", §4.2).

## `learn_from` corrections

| Before | After | Why |
|---|---|---|
| https://www.3blue1brown.com/topics/calculus | https://www.3blue1brown.com/lessons/essence-of-calculus | `/topics/…` returns 200 but serves the homepage (og:url = homepage). The new URL serves "The Essence of Calculus". |
| https://www.3blue1brown.com/topics/linear-algebra | https://www.3blue1brown.com/lessons/vectors | Same soft redirect. The new URL serves "Vectors", chapter 1 of Essence of Linear Algebra. |
| https://projects.iq.harvard.edu/stat110 | https://stat110.hsites.harvard.edu/ | Old site returns 403. Web search shows the course moved to hsites. The new site also blocks bots (403), so it is search-confirmed only. |
| d2l "ch. 12 Optimization Algorithms" | "chapter 'Optimization Algorithms'" | The live d2l.ai page is titled "9 Optimization Algorithms". The chapter number differs between editions, so it was dropped. |

Checked and kept:
- `docs.pytorch.org/docs/stable/{amp,notes/autograd}.html` are redirect stubs that land on the PyTorch 2.15 "torch.amp" and "Autograd mechanics" pages.
- The SIAM DOI 10.1137/1.9780898717778 returns 403, but Crossref confirms it is Higham, "Functions of Matrices".
- The UDL page is a JS shell titled "Understanding Deep Learning".
- The Elsevier Pacheco page, Boyd, MIT OCW, MML, ISLP, MacKay, arXiv, CS336, Keller Jordan, Bernstein and modded-nanogpt all return 200 with the right title.

## Status, `why_needed` and outdated material

No status changed:
- Muon is `contested` (gain size); confirmed by 2509.02046 (1.4x falling to 1.1x) and 2611.03633.
- `opt.hyperparameter-scaling-transfer` is `contested`; confirmed by Everett et al.'s abstract.

`why_needed` texts corrected:
- **`opt.weight-decay-decoupled`.** Before: "0.1 in every report read". After: 0.1 in DeepSeek-V3, Kimi K2 and DeepSeek-V4, while Trinity and GLM-5 state no value in their text. Checked by grep: no weight-decay value appears in the Trinity or GLM-5 text.
- **`opt.adaptive-methods-adamw`.** Before: it implied every Muon deployment rescales to the AdamW RMS. After: Trinity explicitly does not ("Unlike Liu et al. (2025b), we choose not to rescale the RMS of the Muon updates", §3.4). The Molybog et al. reference in this text was verified: arXiv 2304.09871, "A Theory on Adam Instability in Large-Scale Machine Learning".
- **`opt.loss-landscape-sharpness`** and **`opt.steepest-descent-norms`**: rewritten to match the edge removals below.

The 18 exclusions were reviewed and none is wrong. One part is unverified: "no frontier report uses Shampoo/SOAP/Lion/Sophia". Proving a negative was not attempted.

## Competence checks rewritten

- **`cs.systems.parallel-computing`.**
  - Before: "explain all-reduce, estimate speedup with Amdahl's law, and say why …".
  - After: implement ring all-reduce over 4 simulated workers in NumPy and check it against a direct sum; compute the Amdahl speedup for a 95%-parallel step on 8 and 64 workers; show that summing 10,000 float32 values in two orders gives different results.
- **`math.linalg.vectors-dot-product`.**
  - Before: "…explain why a dot product grows with both vectors' lengths".
  - After: compute dot products and angles of 3-D vectors by hand, and show numerically that scaling a query by 10 scales every logit q·k by 10.

The other 38 checks are concrete tasks and were kept.

## Edges

Removed:
- **`opt.steepest-descent-norms → opt.adaptive-methods-adamw`.** Implementing AdamW, and the node's own competence check, need no steepest-descent-under-norms theory. The family view stays reachable through Muon. Depth of `opt.steepest-descent-norms` is unchanged (3, via Muon).
- **`opt.loss-landscape-sharpness → opt.low-precision-training`.** Low-precision training does not require Hessian sharpness. The Lee et al. metric it cited is a logit-perturbation proxy, not the Hessian eigenvalue this node defines.

Reason rewritten:
- **`opt.adaptive-methods-adamw → opt.muon-orthogonalised-updates`.** "Muon's update scale is matched to Adam's RMS" is not universal: Trinity uses a shape-based learning-rate rule instead.

Kept but weak: **`sys.data-parallel-optimizer-state → opt.muon-orthogonalised-updates`**.
- Muon's algorithm does not need ZeRO.
- Reading DeepSeek-V4 §3.4.1 and GLM-5's distributed Muon does need it.
- Moving it to B3 directly would give B3 seven prerequisites.

## `notes_B3.md` corrections

- **Header:** "91 edges" → 89 edges, with a pointer to this file.
- **"Zero loss spikes" paragraph:**
  - Before: "K2 and Trinity claim it".
  - After: only K2 claims it. Trinity reports router drift, expert collapse and a loss plateau. Grep of the Trinity text finds no claim of absent spikes; "spike" appears only in a reference title.
- **Evidence quality:** "92 of 95 fetched, 3 snippet" → all 95 fetched after verification.
- **DeepSeek-V4 date paragraph:** added the April 24 and 26 dates and the June 19 Hugging Face date described above.

## Not verified

- Stat 110's new site returns 403 to curl and WebFetch. Its existence rests on web search results only.
- The SIAM book page returns 403. The DOI's identity rests on Crossref metadata.
- The reason for the 2606 arXiv prefix on a paper submitted 26 Apr 2026.
- Exclusion statements that some optimiser is used by no frontier report (a negative claim).
- "Wortsman et al.", "Everett et al." and "Wen et al." numbers were checked against abstracts only, not full texts. The JSON titles already mark these entries "(abstract)".
- The Llama 3 claims were checked against https://arxiv.org/html/2407.21783 §3.3.4 ("FP32 gradient accumulation … reduce-scatter gradients in FP32"; 4D parallelism [TP, CP, PP, DP]). They are confirmed, but the claim's wording "fixed numerical issues" paraphrases "we fixed several numerical issues that impact training stability".
