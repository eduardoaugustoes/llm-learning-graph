# Pacing debate: OpenAI and Anthropic loss curves (07/12/2026)

**Question:** "Does any of these could be used to enhance our llm learning graph?" The question was about the thread
in which Sam Altman thanked Anthropic for publishing its pretraining loss curve in reply to OpenAI. The answer was
"yes, go ahead".

## Sources (both read in full)

- Pachocki, "Perplexity and Intelligence", OpenAI, 22 Nov 2026: https://openai.com/index/perplexity-and-intelligence/
- Kaplan, "Measuring model capabilities for pacing the frontier", Anthropic, 4 Dec 2026:
  https://www.anthropic.com/research/measuring-capabilities-pacing-frontier

The verifier saved copies of the pages it compared against (`oai.txt`, `ant.txt`) in the session scratchpad.

## Decisions, in order

1. **7 node fits were proposed in conversation:**
   - `scaling.loss-to-capability`
   - the emergence debate
   - prediction-as-compression
   - `eval.cross-benchmark-scales`
   - compute accounting
   - safety cases
   - CoT monitorability
2. **3 of the 7 were already in the graph**, which overturned the conversation's claim that they were missing. The
   check was `grep` over the audit files, plus `merge.py` loaded through `runpy`.
   - anthropic#18 had applied Kaplan's Sonnet and GPT-4.5 figures.
   - anthropic#19 had applied ECI as a pacing measure.
   - openai proposals had covered no-CoT capability against perplexity, from "An Alien Mind", Sep 2026.
   - That check also settled an open point: AECI is Anthropic's internal index, not Epoch's ECI.
3. **5 proposals were written** (`proposals_pacing-debate.json`). One unsourced claim of mine was removed before
   verification: "1e26 FLOPs is the figure compute-threshold rules use".
4. **An independent verifier re-fetched both pages** and wrote `verdicts_pacing-debate.json`. Result: 1 accept and
   4 accept-modified. One proposal moved from `sys.resource-accounting` to `sys.accelerators-compute-budget`,
   because that node owns training budgets and contested cost figures.
5. **The verifier found an ordering bug.** `merge.py` applies verdict files in alphabetical order, so the older
   note from anthropic#18 (in `verdicts_training.json`) overwrote the newer one.
   - Fix: anthropic#18's `status_note` was removed, and `status_note_superseded_by` records why.
   - The new note keeps every claim of the old one, checked by an assert at edit time.
6. **One paraphrase in verdict #1 was tightened** to the essay's wording. "Fluent conversation" is GPT-3.5 at about
   0.99, and "hard-to-predict" is verbatim. Checked with a regex over `oai.txt`.

## What was overturned (found by the verifier)

- "Smaller gains on perplexity → larger leaps" is about approaching the unknown loss floor. It is not a general law.
- GPT-4 is not called the *first* model to use chain of thought. Only GPT-2 is "arguably the first", and that is for
  coherent paragraphs.
- "Capability gains at constant loss" is not the metric-artefact argument made by Schaeffer et al. It is a separate
  objection.
- The common limits are Pachocki's own proposal, written in the first person. They are not stated OpenAI policy.
- Kaplan adds his measures "in addition to" loss, not "instead of" it.
- "Training compute overestimated" refers to Anthropic's own models, citing McCandlish. It is not a claim about
  training compute in general.

## Result

`python3 merge.py` reports Problems: 0, and fetched sources went from 1220 to 1228. All 5 nodes carry the new notes.
The viewer log has a new entry, and `viewer/payload.py bundle` was re-run.

## Open

- **Amodei's delay proposal:** cited by Kaplan, but his essay was not read, so it is left out of the safety node.
- **"Measuring AI R&D acceleration" as a new node:** held back until a measurement paper exists. The closest node
  today is `eval.human-uplift-studies`.
- **Every loss and AECI figure is internal to a lab** and cannot be checked independently. Each note says so.
- **Not committed:** that is the user's call.
