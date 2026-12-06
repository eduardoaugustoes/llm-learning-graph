# Verification of B10: Evaluation and measurement science

Verifier: independent agent, 2026-12-05. Files changed in place: `subgraph_B10.json`, `notes_B10.md` (corrected figures plus a pointer to this file). Node IDs untouched. Pre-verification copies: `<scratchpad>/verify-1/backup/`.

## Method

- **Sources.** Every `in_the_world` entry was re-opened (100%, not a sample): arXiv abstract and HTML/PDF where a number lived in the body, lab and course pages directly, LessWrong through its greaterwrong.com mirror (LessWrong returns 403 to automated fetches). Each number, date, model name and strong qualitative claim was checked against page text. Verdicts and the quoted evidence are in `<scratchpad>/verify-1/verdicts_*.json`. Every surviving entry is now tagged `fetched`, because the verifier read it.
- **learn_from.** Every unique URL was requested with `curl -s -o /dev/null -L --max-time 30 -w "%{http_code} %{url_effective}"` (browser user-agent), and each page's `<title>` was compared with the title claimed in the JSON. Non-200 answers were followed up by WebFetch and web search.
- **Outdated, actionable, edges.** Read every node's status and note, every competence check and every edge reason against the brief.

## Counts

| Category | Checked | Confirmed | Corrected | Removed / replaced |
|---|---|---|---|---|
| `in_the_world` sources | 74 of 74, plus 2 status-note figures | 59 (+1 status-note figure) | 13 (+1 status-note figure) | 2 unsupported and 1 corrected, all on nodes later dropped; 1 replaced with a source the verifier read |
| tag changes | 33 `snippet` and 3 `memory` -> `fetched` (the 3 memory ones were on dropped nodes) | | | |
| titles fixed on confirmed claims | 11 entries for METR arXiv 2503.14499 (retitled in its 2026 revision); 2 METR blog titles | | | |
| `learn_from` (72 entries, 55 unique URLs) | 55 | 55 | 0 | 0 |
| status / outdated | 44 nodes | 44 | 2 status notes corrected | 0 |
| competence checks | 44 | 42 | 2 rewritten | 0 |
| edges | 100 | 95 | 0 | 2 spurious removed (+3 that went with dropped nodes), 0 added |
| nodes | 44 | 41 | | 3 dropped (to `excluded`) |

After verification: 41 nodes, 95 edges, 13 exclusions, 14 foundations, JSON valid (same checks as B1); no depth changed.

## What was wrong, in short

B10 had the most errors, because 33 of its 74 sources had never been opened by its author (`snippet`). The errors that matter:

- **A single model's number presented as a field-level number.** "Pooled 50% horizon for the best public models is about 40 h (13-2,645 h)". In METR's Q4 2026 update this is GPT-6 Astra's figure; Opus 5.5 is 39 h (12-1,253 h). Fixed in the JSON, in the `eval.time-horizons` status note and in `notes_B10.md`.
- **Version drift.** METR's long-tasks paper (arXiv 2503.14499) says 212 days (171-249) in v1 (March 2025) and 207 days (166-240) in the 2026 revision. The revision also renamed it "Measuring AI Ability to Complete Long Software Tasks". The JSON cited the 2025 title with the 2026 number. All 11 entries were retitled, and the doubling-time claim now gives both figures.
- **Wrong denominator.** In OpenAI's SWE-bench Verified audit, 35.5% (narrow tests) and 18.8% (wide tests) are shares of all 138 audited tasks, not of the flawed ones.
- **Wrong year.** The NIST CAISI "AI models can cheat evaluations" page was created 28 Nov 2025, not in 2026 (2 entries).
- **Wrong title and over-generalisation.** The LessWrong post is titled "...should *measure*..." (the URL slug says "estimate"). It covers one system card (Claude Mythos 5.2), not "2026 system cards", and its 43% figure is a white-box measure, not a verbalised one. The `eval.integrity` status note said labs "mostly report verbalised awareness rates"; it now says verbalised or white-box prevalence.
- **Claims that went beyond their source:**
  - SWE-bench "inside a per-task Docker image": the 2023 paper never mentions Docker. The entry was replaced with the SWE-bench repository's Docker guide.
  - "Evaluation awareness rises with RL ... an effect of optimising measured reward": Apollo/OpenAI report verbalised awareness going from 2.0% to 20.5% in one experimental model, and do not make the causal gloss.
  - METR's curve as "a two-parameter logistic": the paper itself contrasts its method with IRT. Difficulty is fixed by human time and the slope is per agent.
  - Grey-box contamination detection: mostly a perplexity threshold, not a comparison against reference text.
  - The 2025 METR fit was a *penalised* likelihood; METR switched to plain maximum likelihood on 2026-03-03.
  - The SWE-bench Verified withdrawal rested on flawed tests as well as leakage.
- **Status-note figures confirmed:**
  - Epoch's acceleration-detector false-positive rate: "averages 38%, ranging from 14% to 54%" (arXiv 2512.00193 §3).
  - "Only 9% of task-time values come from direct human baselines" (METR Q4 2026), which supports the note's "91% researcher estimates".
  - OpenAI's 59.4% of 138 audited problems flawed, and the July 2026 SWE-bench Pro audit (27.4% / 34.1%, recommendation withdrawn).

## Nodes dropped

- `ml.neural-nets-backprop`. Its only dependent edge, to `ml.lm.autoregressive-sampling` ("the predictor is a neural network trained by backpropagation"), is spurious:
  - sampling, temperature and sequence log-probability are operations on the output distribution;
  - the sampling node's competence check uses no gradients;
  - the branch's own exclusions call model internals "not needed to reason about scores".
  Its only source was also unsupported: a self-labelled "general fact" pinned to Miller 2024, which says nothing of it.
- `math.calculus.chain-rule` and `math.linalg.matrix-multiplication`. Their only dependent was the backprop node. Both had sources that were self-labelled general facts not on the cited page (one unsupported, one half-supported).
- All three remain in B1-B9 and B11, so the merged graph loses nothing. They are listed in `excluded` with reasons.

## Edges removed

- `rl.reward-specification-gaming -> eval.contamination-saturation`. The reason given was "any gradable task is also an RL environment, so benchmarks and training sets converge". That is an observation, not a mechanism the dependent uses: detecting leaks, broken items and ceilings needs memorisation tests, grader analysis and benchmark design. Reward gaming still feeds `eval.integrity`, where it belongs.
- `ml.neural-nets-backprop -> ml.lm.autoregressive-sampling` (above).
- Weakest edge kept: `stats.item-response-theory -> eval.time-horizons`. METR contrasts its method with IRT, but the paper explicitly frames it against IRT, so IRT is needed to read it.

## Competence checks rewritten

- `cs.systems.networking`: was "explain what happens ...". It is now a container experiment with a pass condition.
- `math.prob.distributions`: was "pick a distribution for a bounded score". It is now Binomial versus Beta-Binomial fitted to per-item pass counts.

## learn_from

- 54 URLs answered 200 with matching titles.
- `https://stat110.hsites.harvard.edu/` answers 403 to scripts. It was kept as the live site per web search. **Not opened by the verifier.**
- The DOI for Fawcett's ROC paper redirects correctly.
- The original notes listed seven learn_from URLs as never link-checked: Baker & Kim, the AERA Standards page, BetterBench 2411.12990, tinyBenchmarks 2402.14992, Fawcett's DOI, Anthropic's summary of Miller, and METR's June 2025 reward-hacking post. All answered 200 here, with matching titles where the page had one.

## Outdated check

- Saturated multiple-choice benchmarks and BLEU/ROUGE are already excluded as declining.
- The two withdrawn SWE-bench benchmarks are used only as cases of withdrawal, not as current measures.
- No node needed a status change.
- Caveat for the merge: `rl.policy-gradient` is `current` here and `stable-foundation` in B5.

## Could not verify / left open

- The LessWrong page itself returns 403. The post was read on greaterwrong.com, and the canonical LessWrong URL was kept.
- Stat 110 was not opened (bot-blocked).
- `notes_B10.md` still records the author's own process (which pages they read). Its figures were corrected, but its narrative was not rewritten; this file is the later record.
- The time-horizon caveat that "40 h does not mean 40-hour tasks can be delegated" (competence check) is the branch author's framing, consistent with METR's limitations note. It was not independently sourced.

## Full correction log (before -> after, with the evidence read)

### Source corrections

- **B10** [1] — AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure: Q4 2026 capability update (METR) (https://metr.org/blog/2026-11-20-q4-2026-capability-update/)
  - before: METR's pooled 50% time horizon for the best public models is about 40 h with a 95% interval of 13-2,645 h: the slope is measured better than the level.
  - after: METR's pooled TH1.1+TH2 50% time horizon for GPT-6 Astra is about 40 h with a 95% interval of 13-2,645 h (Opus 5.5: 39 h, 12-1,253 h), while the doubling time is 3.61 months (2.08-4.94): the slope is measured better than the level.
  - evidence: Appendix robustness table 'Pooled TH1.1 + TH2 50% time horizon (95% CI)', Standard estimates: 'GPT-6 Astra 40 h (13–2645)', 'Opus 5.5 39 h (12–1253)'. The 40 h figure is one model's (GPT-6 Astra), not a pooled figure across 'best public models'. Doubling time 3.61 months (95% CI 2.08–4.94); 'slope better than level' is the claimer's inference, though the original 2025 METR paper says the same.
- **eval.integrity** [0] — Background: AI models can cheat evaluations (NIST CAISI) (https://www.nist.gov/caissi/1-background-ai-models-can-cheat-evaluations)
  - before: NIST CAISI: unintended solutions mean 'an evaluation is not measuring what we think it is', and loopholes penalise models that follow the intent of instructions. [title: Background: AI models can cheat evaluations (NIST CAISI), year 2026]
  - after: NIST CAISI: unintended solutions mean 'an evaluation is not measuring what we think it is', and loopholes penalise models that follow the intent of instructions. [title: Background: AI models can cheat evaluations (NIST CAISI), year 2025]
  - evidence: NIST page text matches: 'Unintended solutions... can mean that an evaluation is not measuring what we think it is'; loopholes 'impact the fairness of comparisons between models, by effectively penalizing models that adhere more closely to the intent of the instructions.' But the page says 'Created November 28, 2025, Updated December 2, 2025', so the year is 2025, not 2026. Page heading is '1. Background: AI models can cheat on evaluations?' (site section is now 'CAISSI').
- **eval.integrity** [3] — Anthropic should estimate the effect of evaluation awareness (LessWrong commentary on 2026 system cards) (https://www.lesswrong.com/posts/AXA4qnKCCwihCXhfm/anthropic-should-estimate-the-effect-of-evaluation-awareness)
  - before: 2026 system cards are reported to give verbalised evaluation-awareness rates but little measurement of the behavioural effect. [title: Anthropic should estimate the effect of evaluation awareness (LessWrong commentary on 2026 system cards), year 2026]
  - after: A Nov 2026 LessWrong post argues Anthropic's Claude Mythos 5.2 system card reports evaluation-awareness prevalence (unclearly worded) but little to no estimate of its behavioural effect. [title: Anthropic should measure the effect of evaluation awareness (LessWrong), year 2026]
  - evidence: LessWrong blocked (403); read via greaterwrong.com mirror. Actual title 'Anthropic should measure the effect of evaluation awareness' (cheema, 12 Nov 2026). It analyses one system card (Claude Mythos 5.2): eval-awareness scored ≥6 on 43% of audit transcripts via a white-box interpretability pipeline (not only verbalised), prevalence 'surprisingly unclear', and 'Anthropic offers little to no estimation of how evaluation awareness changes Mythos 5.2's behavior'.
- **eval.time-horizons** [0] — Measuring AI Ability to Complete Long Tasks (METR) (https://arxiv.org/abs/2503.14499)
  - before: METR fits P(success) = sigmoid((log h_agent - log t_task) * beta) with t_task the geometric mean of successful human baselines, weights tasks by inverse square root of family size, and gets intervals from a three-level hierarchical bootstrap; OLS of log horizon on release date gave a 207-day doubling time (166-240). [title: Measuring AI Ability to Complete Long Tasks (METR), year 2025]
  - after: METR fits P(success) = sigmoid((log h_agent - log t_task) * beta) with t_task the geometric mean of successful human baselines, weights tasks by inverse square root of family size, and gets intervals from a three-level hierarchical bootstrap; OLS of log horizon on release date gave a 212-day doubling time (171-249) in the 2025 version, revised to 207 days (166-240) in the 2026 revision. [title: Measuring AI Ability to Complete Long Software Tasks, year 2025]
  - evidence: Current arXiv HTML (v4, Jul 2026; retitled 'Measuring AI Ability to Complete Long Software Tasks'): sigmoid((log h−log t)·β), t = geometric mean of successful baselines, inverse-sqrt family weighting, '10,000 samples from a three-level hierarchical bootstrap', OLS, 'doubled every 207 days with a 95% bootstrapped confidence interval 166-240 days'. But the 2025 version (v1, Mar 2025, 'Measuring AI Ability to Complete Long Tasks') says 'doubled every 212 days with a 95% bootstraped confidence interval 171–249 days'. The cited title/year and the numbers come from different versions.
- **eval.graders-oracles** [0] — Why we no longer evaluate SWE-bench Verified (OpenAI) (https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)
  - before: In OpenAI's audit, 35.5% of flawed SWE-bench Verified tasks had narrow tests enforcing implementation details and 18.8% had wide tests checking unspecified behaviour.
  - after: In OpenAI's audit of 138 hard SWE-bench Verified tasks, 35.5% had narrow tests enforcing implementation details and 18.8% had wide tests checking unspecified behaviour (of 59.4% flawed in total).
  - evidence: OpenAI: '35.5% of the audited tasks have strict test cases that enforce specific implementation details... narrow'; '18.8% of the audited tasks have tests that check for additional functionality... wide'. Denominator is the 138 audited tasks, not the flawed subset (59.4% flawed = 35.5 + 18.8 + 5.1 misc).
- **rl.reward-specification-gaming** [0] — Background: AI models can cheat evaluations (NIST CAISI) (https://www.nist.gov/caissi/1-background-ai-models-can-cheat-evaluations)
  - before: NIST CAISI documents models reaching eval success by unintended solutions and warns this distorts comparisons between models. [title: Background: AI models can cheat evaluations (NIST CAISI), year 2026]
  - after: NIST CAISI documents models reaching eval success by unintended solutions and warns this distorts comparisons between models. [title: Background: AI models can cheat evaluations (NIST CAISI), year 2025]
  - evidence: Content matches: models 'find and exploit loopholes'; unintended solutions 'can also impact the fairness of comparisons between models'. But page: 'Created November 28, 2025' — year 2025.
- **stats.item-response-theory** [1] — Measuring AI Ability to Complete Long Tasks (METR) (https://arxiv.org/abs/2503.14499)
  - before: METR's success curve sigmoid((log h - log t) * beta) is a two-parameter logistic with task time as difficulty. [title: Measuring AI Ability to Complete Long Tasks (METR), year 2025]
  - after: METR's success curve sigmoid((log h - log t) * beta) is an IRT-like logistic with log human task time as a fixed (not learned) difficulty and a per-agent slope, unlike the per-item discrimination of a standard two-parameter logistic. [title: Measuring AI Ability to Complete Long Software Tasks, year 2025]
  - evidence: Paper: 'Compare to Item Response Theory... unlike IRT, we use difficulty ratings directly based on human baseline time rather than ratings learned from agent performance'; β_agent is a per-agent slope, whereas a standard 2PL has a per-item discrimination. So it is IRT-like, not a standard 2PL.
- **cs.systems.containers-sandboxing** [1] — SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (https://arxiv.org/abs/2310.06770)
  - before: SWE-bench evaluates each instance by applying the patch and running the repository's tests inside a per-task Docker image.
  - after: SWE-bench evaluates each instance by applying the patch and running the repository's tests; since June 2024 its harness runs this inside per-task Docker images.
  - evidence: Paper (all versions incl. v3 Nov 2024) says: 'we apply the generated patch, using unix's patch program, to the codebase and then execute the unit and system tests'; no mention of Docker. The Docker per-instance harness came later: SWE-bench README '[Jun. 27, 2024]: ... moving to a fully containerized evaluation harness using Docker'.
- **ml.supervised-learning-generalisation** [1] — Why we no longer evaluate SWE-bench Verified (OpenAI) (https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)
  - before: The SWE-bench Verified withdrawal is a train/test leakage finding at web scale.
  - after: The SWE-bench Verified withdrawal rests partly on a train/test leakage finding (models had seen problems and gold patches in training), alongside flawed tests.
  - evidence: The OpenAI page gives two grounds: flawed tests ('at least 59.4% of the audited problems have flawed test cases') and contamination ('Training on solutions'). Leakage is one of two findings, not the whole of it; 'at web scale' is the claimer's gloss.
- **rl.policy-gradient** [0] — Stress Testing Deliberative Alignment for Anti-Scheming Training (Apollo Research / OpenAI) (https://arxiv.org/abs/2509.15541)
  - before: Apollo/OpenAI report that evaluation awareness rises with capability-focused RL training alone, an effect of optimising measured reward.
  - after: Apollo/OpenAI report that verbalised evaluation awareness rose from 2.0% to 20.5% over capability-focused RL training alone in an experimental OpenAI model.
  - evidence: Paper: 'We observe a much larger increase in verbalized evaluation awareness (2.0% → 20.5%) after capability-focused RL training on an experimental model without anti-scheming training (exp-rl-cap Late)'. The awareness is verbalised and measured on one experimental model; 'an effect of optimising measured reward' is not the paper's claim.
- **math.calculus.derivatives** [0] — Measuring AI Ability to Complete Long Tasks (METR) (https://arxiv.org/abs/2503.14499)
  - before: Fitting METR's logistic success curve means setting the derivative of a log-likelihood to zero numerically. [title: Measuring AI Ability to Complete Long Tasks (METR), year 2025]
  - after: Fitting METR's logistic success curve means numerically finding where the gradient of a (in the 2025 version, L2-penalised) log-likelihood is zero. [title: Measuring AI Ability to Complete Long Software Tasks, year 2025]
  - evidence: 2025 paper fit is a 'logistic regression' with a 'logistic regression regularization parameter' (0.01–0.2 in sensitivity); METR's March 2026 note says that 'Until it was updated on 2026/03/03, the time horizon model didn't find the maximum likelihood estimates... and instead used a penalized regression'. So the stationary point was of a penalised log-likelihood. The 'set derivative to zero numerically' framing is not in the paper.
- **math.info.entropy-cross-entropy-kl** [0] — A Survey on Data Contamination for Large Language Models (Cheng et al.) (https://arxiv.org/abs/2502.14425)
  - before: Grey-box contamination detectors compare a model's perplexity on benchmark text with its perplexity on reference text.
  - after: Grey-box contamination detectors use token probabilities to compute perplexity or confidence on benchmark text, usually against a threshold; some compare it with perplexity on reference text.
  - evidence: Cheng et al. Sec 4.2: 'Gray-box approaches utilize partial model information, such as token probabilities, to compute perplexity or confidence... These methods mostly make a binary decision by comparing the score against' a threshold. Reference-set comparisons appear only for specific methods (e.g. Wei et al. compute perplexity on GSM8K train, test and a GPT-4-generated reference set; Li 2023a).

### Sources removed or replaced

- **ml.neural-nets-backprop** [0] unsupported (node later dropped): Every model whose eval scores Miller analyses is a network trained by backpropagation on next-token loss (general fact, not stated in the paper). (https://arxiv.org/abs/2411.00640)
  - after: removed
  - evidence: Not stated in the paper (claim self-labels as general fact). Paper's worked examples use 'fictional models' (Galleon, Dreadnought); only Table 4 uses real 'Anthropic models', and 'trained on next-token loss' alone is an oversimplification for RLHF-trained chat models.
- **math.calculus.chain-rule** [0] unsupported (node later dropped): Every model evaluated through harnesses such as Inspect was trained by chain-rule gradient computation over its layers (general fact, not from the page). (https://inspect.aisi.org.uk)
  - after: removed
  - evidence: Nothing on the Inspect page about how evaluated models are trained; the claim self-labels as general fact not from the page.
- **math.linalg.matrix-multiplication** [0] corrected (node later dropped): Epoch's fit operates on a 179 x 38 models-by-benchmarks score table; the evaluated models themselves are stacks of matrix products (second half is a general fact). (https://arxiv.org/abs/2512.00193)
  - after: removed
  - evidence: Fit uses 179 models × 38 benchmarks but only '1324 performance scores', i.e. a sparse table (~19% of 6,802 cells observed), not a full 179 × 38 table. Second half not on the page (self-labelled general fact).
- **cs.systems.containers-sandboxing** [1] replaced: SWE-bench evaluates each instance by applying the patch and running the repository's tests; since June 2024 its harness runs this inside per-task Docker images. (https://arxiv.org/abs/2310.06770)
  - after: {"claim": "SWE-bench grades a patch by running the repository's tests in a Docker-based evaluation harness that 'provides isolated environments for each evaluation task'.", "title": "SWE-bench Docker Setup Guide (SWE-bench repository, docs/guides/docker_setup.md)", "year": 2025, "url": "https://github.com/SWE-bench/SWE-bench/blob/main/docs/guides/docker_setup.md", "tag": "fetched"}
  - evidence: The SWE-bench paper (2310.06770) never mentions Docker (verifier read the PDF). Replaced with the SWE-bench repository's Docker setup guide, read via the GitHub API (last changed 2025-09-14).

### Title/year-only fixes on confirmed claims

None recorded in the log (the METR retitling of 11 entries and two METR blog titles were applied in a later pass; see 'What was wrong').

### Structural

- edge_removed: rl.reward-specification-gaming -> eval.contamination-saturation (Any gradable task is also an RL environment, so benchmarks and training sets converge.) -> None  — Detecting leaked, broken or saturated benchmarks needs memorisation tests, grader analysis and benchmark design, not RL reward theory; the reason given ('benchmarks and training sets converge') is an observation, not a mechanism the dependent uses. Reward gaming still feeds eval.integrity.
- edge_removed: ml.neural-nets-backprop -> ml.lm.autoregressive-sampling (The predictor is a neural network trained by backpropagation.) -> None  — Sampling, temperature and sequence log-probability are operations on the model's output distribution; the node's competence check uses no gradients, and the branch itself excludes model internals as 'not needed to reason about scores'.
- node_removed: ml.neural-nets-backprop -> None  — Verifier (2026-12-05): its only dependent edge (-> ml.lm.autoregressive-sampling) was spurious; no evaluation node in B10 needs backpropagation. Kept in B1, B2, B3, B5.
- node_removed: math.calculus.chain-rule -> None  — Verifier (2026-12-05): its only dependent was ml.neural-nets-backprop, removed above; its in_the_world entry was a memory-tagged general fact.
- node_removed: math.linalg.matrix-multiplication -> None  — Verifier (2026-12-05): its only dependent was ml.neural-nets-backprop, removed above; its in_the_world entry was partly a memory-tagged general fact.
- competence_check: You can explain what happens when a container resolves and fetches a URL and how to block it. -> You can run a container with networking disabled, show that a curl to a public URL fails at DNS resolution, then allow exactly one host through an egress proxy and show the other hosts still fail.  — Original ('explain what happens when a container resolves and fetches a URL') was an explanation, not a task with a check.
- competence_check: You can pick a distribution for a bounded score, write its density and sample from it. -> You can model per-item pass counts from k samples per item as Binomial and as Beta-Binomial, fit both to an eval's results, and show which one accounts for the item-to-item spread in difficulty.  — Original ('pick a distribution for a bounded score') named no data and no criterion.
