# The Next-Word Machine

A free book that a grown-up and a child of about 8 to 10 read together, one weekend at a time. It starts with a tally
table of a short story and climbs, one small idea at a time, to how a chatbot picks its next word.

**Read it or print it:** https://eduardoaugustoes.github.io/llm-learning-graph/ (the PDF has the sheets at the back).

## What is in this folder

| Path | What it is |
|---|---|
| `book/src/NN-weekendN.html` | The text, one file per weekend. Blocks are separated by `<!-- ¶ -->`. |
| `book/index.html`, `book/next-word-machine.pdf` | The book on screen, and on paper with the sheets. Both are built. |
| `book/build.py`, `book/claims.py`, `book/render_pdf.sh` | The build. `claims.py` computes every count the text states, so no number is typed by hand. |
| `kit/build.py` | The story and the sheets (P1, P2, ...). Sheets already printed are frozen by hash. |
| `stamps.json` | Which graph nodes each weekend teaches, and at which line. A weekend is stamped when it passed every check. |
| `design/` | The design spec of each weekend, and the roadmap of routes ranked before it was written. |

## How a weekend is made

The graph (`graph.json` at the repo root) is the goal, and the book is a snapshot of one path through it. Each weekend
goes through two workflows, described in [`docs/workflows/README.md`](../../docs/workflows/README.md):

1. `lesson-explore` proposes routes for the next weekends, breaks each into child-sized ideas, and ranks them.
2. `lesson` takes the chosen route. If an idea is too big for one sitting, it runs a research round that splits it,
   and the new ideas are merged into the graph. Then it designs the hands-on project, writes the weekend, and audits
   it: against the graph, and with fresh readers who see only the pages so far. It stamps the weekend when all checks
   pass.

`python3 tools/lesson_path.py status` says what the book teaches; `next` says what could come next.

## Make your own

Point `stamps.json` `target` at another node of the graph, start a new folder under `lessons/`, and run the same
workflows with `course` set to it. The age is set in the workflow prompts (a child of 8 to 10) and in the child-atom
rule (one idea, one sitting of 45 minutes or less, placed at ages 5 to 9 by a school curriculum).

Progress, meaning which weekends a learner has done, is kept in a private `progress.json` that is never published.

## Licence

The book, sheets and specs are CC BY-SA 4.0; the code is MIT (see `LICENSE` at the repo root). The story's characters
come from Rudyard Kipling's *The Jungle Book* (1894).
