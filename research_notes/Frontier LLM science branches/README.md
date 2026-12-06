# Research: Frontier LLM science branches

Run on 2026-12-05 to find, from published sources, the level-1 branches of the graph whose root is
"Deep understanding of frontier LLMs". Six researchers (model claude-fable-5-2) each covered one area with web
search and page reads; a writer synthesises them into `reports/Frontier LLM science branches.md`.

Every claim in the notes carries a link and a tag saying how it was obtained: read from the primary page,
taken from a search summary, or cited from memory (older foundations). Treat the last two as needing a check
before quoting.

## Notes

| File | Scope | Main findings | Known gaps |
|---|---|---|---|
| `pretraining_architecture.md` | Architecture, tokenisation, objective, optimisers, scaling laws, data | Decoder-only transformer still standard; MoE is the big 2024–26 shift (400B–1T total, 17–37B active); labs rank data first; Chinchilla form holds, its fit contested (Epoch 2024); Muon/MuonClip at 1T (Kimi K2) | Closed labs disclose almost nothing; several sources snippet-only; long pages read to ~100k chars |
| `post_training_rl.md` | SFT, RLHF/DPO, RL with verifiable rewards, test-time compute, distillation | RL on checkable tasks + more inference compute drove math/code gains; DeepSeek-R1 the only fully documented recipe (AIME 15.6% → 71.0%); "does RL add or only sharpen ability" contested; post-training uses a narrow slice of RL | o1/o3, Anthropic and Qwen cards not opened; DPO comparisons missing |
| `agents_coding_security.md` | Tool use, agent harnesses, RL in sandboxes, SWE benchmarks, METR horizons, vulnerability discovery | "Agents" is an integration layer, not its own science; SWE-bench Verified dropped Feb 2026, SWE-bench Pro recommendation retracted Jul 2026; METR horizon ~50 min (Mar 2025) → ~40 h (Nov 2026, CI 13–2,645 h); AIxCC 54/63 found; Mythos Preview reports are lab self-reports | Lab system cards not opened; METR post read only partly |
| `systems_hardware.md` | Accelerators, parallelism, low precision, kernels, fault tolerance, inference serving | Hardware explains model properties: memory → MoE, KV cache → context cost, bandwidth → output price ~3× input; Llama 3 at 16K H100s, DeepSeek-V3 FP8; argued as its own branch | No source argued "just engineering"; closed labs missing; FP4 production use unconfirmed |
| `interpretability_alignment_eval.md` | Mechanistic interpretability, alignment and safety, evaluation science | Three fields separated by evidence type; Anthropic "Biology of an LLM" (2025) circuits; sparse autoencoders contested; alignment faking and anti-scheming rates are elicited-scenario rates; benchmarks withdrawn inside the window | Lab safety frameworks and capability elicitation unsourced |
| `theory_curricula.md` | Information theory, generalisation, in-context learning theory, expressivity, emergence; how 10 courses/books divide the field | LLM curricula use a pipeline split (data/tokens, architecture, pretraining, systems, scaling, post-training, inference/reasoning, evaluation, agents); pure math is always a prerequisite, never top-level; theory is a thin, partly contested slice | Optimisation theory (NTK, implicit bias) not covered; some TOCs unconfirmed |

## Sources kept locally

- `sources/llama3_herd_of_models_2024.txt` — text extracted from the Llama 3 paper PDF ("The Llama 3 Herd of Models", Meta, 2024), used by the systems researcher.

## How this run came about

1. The first level 1 (iteration 1 of the graph) came from one Fable run answering from memory, tied to the book *Data Science do Zero*.
2. The learner asked to drop the book and redo level 1 for frontier models with more effort. Four Fable runs answering from memory (two perspectives, then two reworded briefs) were all stopped by a safeguard flag (`reasoning_extraction`); request IDs are in the feedback the learner sent (receipt 3f5a6997-4991-4167-be9f-395183f53c3e). The cause was not determined.
3. The learner proposed deep research from sources instead. That run, these notes, completed without flags.
