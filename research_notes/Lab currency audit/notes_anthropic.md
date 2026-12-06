# Lab currency audit: Anthropic

Audit date: 5 Dec 2026. Output: `proposals_anthropic.json` (21 proposals: 3 missing, 8 contests, 10 confirms, 0 supersedes).
No subgraph file was edited. All evidence in the JSON is tagged `fetched`. I read each page myself; system cards were downloaded as PDFs and searched as text.

## Publications reviewed

Index pages read: transformer-circuits.pub (all entries 2024 to Dec 2026), alignment.anthropic.com (all entries Jan 2024 to Dec 2026), anthropic.com/engineering (24 visible, Jun 2025 to Nov 2026), anthropic.com/research (24 most recent visible, Oct to Dec 2026).

I read these in full or in substantial part:

| Date | Publication | Used for |
|---|---|---|
| 9 Jun 2026 | System Card: Claude Fable 5 & Mythos 5 (PDF, 10.6k lines; sections 1-2, 2.4, 6.2.2, 6.4, 6.5.1.2, 6.5.5 read) | probes, NLAs, SAE failure, CoT supervision, illegible reasoning, eval-awareness steering with controls, cyber classifier cascade |
| 22 Sep 2026 | System Card: Claude Opus 5.5 (PDF; sections 6.6.1, 6.6.4.4, prompt-injection safeguards, cyber) | NLA + template lens as the only white-box audit tools; prompt-injection probes; auto mode as default |
| 3 Dec 2026 | Interpretability team priorities update (Lindsey) | move away from SAEs/transcoders and global decomposition; activation decoding in production |
| 23 Nov 2026 | Returning to the Neuron Basis, Parts 1 and 2 | neuron basis vs superposition and SAEs |
| 21 Aug 2026 | Characterizing interference weights in a tiny LM | introduction only (first 100k chars): superposition still the premise |
| 6 Jul 2026 | Verbalizable Representations Form a Global Workspace | first 100k of 336k chars: J-lens and J-space |
| Oct 2026 | Circuits Updates, October 2026 | J++ lens only |
| 7 May 2026 | Natural Language Autoencoders | new node |
| 19 Dec 2025 | Activation Oracles | new node |
| 10 Mar 2026 | AuditBench | tool comparison (AO > steering > SAE) |
| 15 Oct 2026 | Training Alignment Auditors via RL | propensity evals |
| 13 Jul 2026 | Agentic Misalignment in Summer 2026 | propensity evals, judge label-shifting |
| 21 Aug 2026 | Fine-Tuned Lie Detectors Failed to Generalize | monitors |
| 8 May 2026 | Teaching Claude Why | SDF in production since Opus 4.5 |
| 5 May 2026 | Model Spec Midtraining | SDF node |
| 21 Nov 2025 | Natural emergent misalignment from reward hacking | inoculation prompting in production |
| 16 Oct 2025 | Inoculation Prompting | inoculation node |
| 19 Oct 2026 | GRAFT | reward hacking mitigation alternative |
| 4 Dec 2026 | Measuring model capabilities for pacing the frontier (Kaplan) | loss vs capability; ECI/AECI |
| 25 Mar 2026 | Claude Code auto mode | LLM monitor error rates; permissions; prompt injection |
| 6 Nov 2026 | The components of agent memory | memory node |
| 24 Mar 2026 | Harness design for long-running app development | harness and compaction |
| 16 Oct 2025 | Agent Skills | harness node |
| 5 Feb 2026 | Infrastructure noise in agentic coding evals | agentic harness |

## What changed (headline)

1. **Anthropic's interpretability instrument changed.** In its 2026 production audits Anthropic uses activation probes (on every RL transcript), natural language autoencoders, and template/Jacobian lenses. It does not use SAEs: Opus 5.5 uses none, and in Fable 5 SAEs failed at grader awareness. The December 2026 priorities update says the team has moved away from SAEs and transcoders and from global decomposition. I filed this as **contests**, not **supersedes**, because it is one lab: GDM still ships Gemma Scope 2, and the graph already records the field-wide dispute. If another lab audit (GDM, OpenAI) finds the same move, the case for downgrading `interp.sparse-dictionary-learning-saes` and `interp.transcoders-replacement-models` to "declining" becomes strong.
2. **The graph is missing the replacement**: `interp.activation-verbalisers` (NLA, activation oracles, lenses). B9 excluded it only because no primary paper had been read. Both primary papers have now been read.
3. **A B9 exclusion is now wrong as written.** "Individual-neuron analysis ... superseded by dictionary features" is directly argued against by Anthropic in November 2026. I filed this under `interp.superposition-polysemanticity` as contests. The decision belongs to whoever owns B9.
4. **Alignment training practice is now published.** Constitutional SDF and spec midtraining (missing node) have been in production since Opus 4.5. `pt.rlaif-constitutional`'s note that "only the 2022 method is published" is out of date. Nothing says critique-revise or RLAIF was dropped, so this is contests, not supersedes.
5. **Inoculation prompting** is a production mitigation for reward-hacking generalisation (missing node).

## Older Anthropic work: should the graph still rely on it?

- *A Mathematical Framework for Transformer Circuits* (2021): **yes**. The 2026 lenses and interference weights are stated in its residual-stream terms (confirms proposal).
- *Toy Models of Superposition* (2022): **yes, but now contested**. It is still the premise of Aug 2026 work, and the Nov 2026 neuron-basis posts dispute how much it explains in real dense models.
- *Towards Monosemanticity* (2023) and *Scaling Monosemanticity* (2024): keep as history of the SAE node. They should stop being the learn_from for the **audit** use, since AuditBench and the NLA paper are better.
- *Constitutional AI* (2022): keep as origin only. The current method is described by Teaching Claude Why and the system cards.
- *Sleeper Agents* (2024) and *In-context Learning and Induction Heads* (2022): not re-opened. Nothing found in 2024-2026 Anthropic output changes their current treatment (Sleeper Agents is already excluded; induction heads is a B1 node).

## Not found or not covered

- Anthropic publishes nothing on architecture, optimiser, pretraining recipe or RL algorithm. No B2, B3 or B7 node can be confirmed or superseded from Anthropic sources. Kaplan's piece says only that most 2026 Claude models used under 1e26 FLOPs, and that algorithmic progress dominates.
- Whether attribution graphs and CLTs are still used internally: the priorities update does not name them. I did not file supersedes.
- Inoculation prompting and SDF at labs other than Anthropic: unverified.
- Pages only partly read: the workspace paper (first 100k of 336k chars) and the interference-weights paper (introduction only). Neither paper's results section was read.
- Not read, though possibly relevant: Persona Selection Model (Feb 2026), Hot Mess of AI (Feb 2026), Introspection (Oct 2025), Introspection Adapters (Apr 2026), Diluting Poisoned Fine-Tuning Data (Nov 2026), Modular Pretraining (Jul 2026), Building strong safety evaluations (Nov 2026), Eval awareness in BrowseComp (Mar 2026), Pilot Sabotage Risk Report (Oct 2025). Another pass could check them against B4 (poisoning), B11 (deception) and B10.
- The anthropic.com/research and engineering listings render only 24 entries each. Older engineering posts (before Jun 2025, e.g. "Building effective agents", 2024) were not listed, but the graph already cites them.

Temporary files (downloaded PDFs, text dumps, build script) are in `<scratchpad>/lab-anthropic/`.
