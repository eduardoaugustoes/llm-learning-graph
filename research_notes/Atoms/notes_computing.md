# Notes: area "computing"

Expands `cs.programming.python`, `cs.algorithms-complexity`, `cs.data-structures.hashing`, `cs.text.unicode-utf8`,
`math.numerics.floating-point` down to elementary nodes. Output: `subgraph_computing.json` (96 nodes: 76 atoms,
20 elementary; 263 edges; 136 atom-hours). This file is also the write-up of the decisions, in the order they were made.

## The question

BRIEF.md: expand the five leaves recursively, no depth limit, until every path ends in an idea a curious
10-year-old can use; one idea per atom, 1-3 hours, one check, a necessity tied to a parent's competence check,
a sourced frontier use for atoms within two levels of the leaves, a specific learning unit with URL.

## Decisions, in order

1. **Read what each leaf is actually asked to do.** The five leaves appear in up to 11 branch subgraphs with
   different competence checks (e.g. Python has nine: n-gram counter with a class and a unit test, JSONL scoring
   script, subprocess with timeout, log-log plot, streaming a compressed JSONL, explaining run-time function
   replacement...). I decomposed against the *union* of those checks, not against a textbook table of contents.
   Evidence: dump of every branch's definition and check for the five ids from
   `research_notes/Recursive expansion/subgraph_B*.json` (run with aliases applied).
   Note: `graph.json` on disk is the older level-1 graph; the merged graph only exists as `merge.py` output
   (279 nodes, 32 foundations).

2. **Edges into each leaf quote the phrase of the check they serve.** Every leaf edge's reason is the wording of the
   parent check or definition (e.g. `cs.algorithms.heaps-top-k -> cs.algorithms-complexity`: "implement top-k
   selection in O(n log k)"). This is how the "if someone could do the check without it, do not add it" rule was applied.

3. **One layer of atoms under each leaf, then shared lower atoms, then elementary.** The longest chain is
   leaf <- atom <- atom <- atom <- atom <- elementary (e.g. floating-point <- log-sum-exp <- overflow-and-underflow <-
   float-formats-compared <- sign-exponent-mantissa <- binary-fractions <- elem.binary-numbers). Shortest distance
   from any node to a leaf is at most 3, so nearly every atom falls under the "within two levels" sourcing rule;
   I gave every atom a sourced `used_in` rather than use the chain-only allowance. Elementary nodes carry a
   generated chain statement (which atoms they feed).

4. **Cross-leaf atoms were placed once and shared.** `cs.programming.bitwise-operations` serves both UTF-8 encoding
   and float decoding; `cs.text.bits-and-bytes` serves text, hashing, memory cost and integer widths;
   `cs.text.str-and-bytes` is a prerequisite of `cs.data-structures.hash-functions` (a string must become bytes
   before it is hashed); `cs.algorithms.measuring-running-time` feeds both the Python and the algorithms leaf;
   `cs.data-structures.hash-tables` feeds both the hashing and the algorithms leaf.

5. **External prerequisites reuse existing ids, not new atoms.** `math.calculus.exponentials-logarithms` (for
   overflow of exp and for log-sum-exp) and `math.discrete.graphs` (for graph traversal) are existing leaves owned by
   other areas; I point edges from them and did not expand them.

6. **Theory half of algorithms-complexity kept, but minimal.** B1's check ("define P and NP, explain why the halting
   problem is undecidable") needs finite-state machines -> Turing machines -> decision problems -> programs-as-data ->
   halting, P, NP, reductions. Decomposition confirmed against the lecture order of MIT 18.404J (lectures 1, 5-6, 8, 9,
   12, 14) and 6.006 lecture 19.

7. **Sources: fetched in this session unless tagged otherwise.** 91 `used_in` entries are tagged `fetched`, 7 `memory`
   (Sutton & Barto ch. 4, AlphaZero, Chinchilla sec. 3.3). The CS336 handout and the MAI report are PDFs that WebFetch
   could not read; I downloaded them and read the text with `pdftotext` (still tagged `fetched`). All 139 distinct
   URLs in the file (learn_from and used_in) returned HTTP 200 to `curl -L` on 2026-12-05.

## Claims tested, and what was overturned

- **Assumed: binary search is a necessary atom.** Overturned by the brief's own rule. No parent check fails without
  it: the "choose an index structure for substring search" check is met by an inverted (trigram) index, and the
  O(log n) idea is carried by `logarithm-as-repeated-halving` and the heap. The atom was drafted, then removed and
  listed under `excluded`. The draft had also cited mini-swe-agent for it, which the source does not support.
- **Assumed: the softmax stability trick is in handout section 3.5.** Wrong: it is in 3.4.4 (Scaled Dot-Product
  Attention) and 4.1 (Cross-entropy loss). Checked in the extracted PDF text (heading lines 1200 and 1455; the text
  "subtract the largest entry of v" at line 1213). Likewise "Optimizing the merging step" is an unnumbered heading in
  section 2, not "2.5".
- **Assumed: NeMo Curator documents normalisation before hashing.** It does not (fetched page says only MD5 of the
  text). The normalisation claim is sourced to MAI instead: "We normalize documents by lowercasing and trimming
  whitespace, then remove exact duplicates using MD5 hashes" (MAI report, appendix B.1).
- **Assumed: the abstracts of the expressivity papers mention TC0 / arithmetic coding.** Merrill & Sabharwal's
  abstract does not name TC0; Deletang et al.'s abstract does not name arithmetic coding. Claims were rewritten to
  what the abstracts say (regular languages with linear steps, exactly P with polynomial steps; predictors can be
  turned into lossless compressors).
- **Confirmed:** the prior branches' claims that MAI goes from 794 billion to 423 billion documents with MD5, that
  it "infer[s] document encodings rather than assuming UTF-8", that DeepSeek-V3 promotes FP8 partial sums to FP32
  every 128 elements (about 14 bits retained), and that the Claude prompt cache stores "a hash of the prefix" and
  looks back at most 20 blocks.

Where a `used_in` claim goes beyond its source, the node's `status_note` says which part is my gloss
(reductions, np-and-verification, halting-problem, catastrophic-cancellation, unicode-normalisation,
collision-probability-birthday-bound, sorting-merge-sort).

## Hot spots (atoms needed by many others)

Fan-out = number of direct dependents inside this subgraph.

| Atom | Dependents | Why it matters |
|---|---|---|
| `cs.programming.functions` | 13 | everything executable, plus decision problems, reductions, hashing |
| `cs.programming.lists-indexing-slicing` | 11 | arrays, tables, heaps, bytes, hash buckets |
| `cs.programming.strings` | 9 | files, subprocess output, code points, normalisation, programs-as-data |
| `cs.programming.dictionaries-sets` | 9 | counting, memoisation, caches, indexes, graphs, hash tables |
| `elem.reading-graphs-and-tables` | 9 | dicts, arrays, state tables, DP tables, plots |
| `elem.powers-and-roots` | 8 | bits, growth rates, trees, collision bounds, scientific notation |
| `cs.programming.loops` | 8 | step counting starts from loops |
| `cs.text.bits-and-bytes` | 6 | shared by text, hashing, memory cost, integer widths |
| `cs.text.str-and-bytes` | 6 | the bridge from text to hashing and tokenisation |
| `cs.algorithms.counting-operations` | 6 | big-O, memory, sums, caching, collision pairs |
| `cs.algorithms.logarithm-as-repeated-halving` | 4 | heaps, trees, merge sort, bits needed for an index |

Outside this subgraph, `cs.text.bits-and-bytes`, `cs.programming.bitwise-operations` and
`math.numerics.sign-exponent-mantissa` are likely prerequisites for the systems area (computer organisation,
quantisation) and should be reused there rather than recreated.

## Size by leaf

| Leaf | Direct prerequisites | Atoms in its prefix |
|---|---|---|
| `cs.programming.python` | 18 | 22 (`cs.programming.*`) |
| `cs.algorithms-complexity` | 19 | 24 (`cs.algorithms.*`) |
| `cs.data-structures.hashing` | 6 | 8 (`cs.data-structures.*`, incl. binary-trees and inverted-index which serve algorithms) |
| `cs.text.unicode-utf8` | 7 | 9 (`cs.text.*`) |
| `math.numerics.floating-point` | 10 | 13 (`math.numerics.*`) |

## Sources used for the decomposition

- Python: The Python Tutorial chapters 3-9, 12, 15; CS50P weeks 0-8; Missing Semester lectures 1 and 7.
- Algorithms: MIT 6.006 Spring 2020 lectures 1-4, 6, 8-10, 15, 19 (lecture list fetched); Erickson, Algorithms,
  ch. 1-4, 12; Khan Academy algorithms unit; MIT 18.404J Fall 2020 lectures 1, 5, 6, 8, 9, 12, 14 (list fetched).
- Text: CS336 Assignment 1 handout sections 2.1-2.2 (read in full); Python Unicode HOWTO; UAX #15; ftfy's
  explanation of mojibake; minbpe README and lecture notes.
- Hashing: MIT 6.006 lecture 4; MAI report sec. 2.4.3, 3.2.3, B.1; NeMo Curator deduplication page; FineWeb sec. 3.4
  and appendix E.1; Cox on trigram indexes.
- Floating point: Goldberg; Higham's "What Is ..." notes (floating-point arithmetic, IEEE arithmetic, bfloat16,
  log-sum-exp); FP8 Formats for Deep Learning; PyTorch AMP documentation; Python Tutorial ch. 15.

## Gaps and open points (whose call)

- **Possible duplicates with sibling areas (graph owner, at alias time).**
  `cs.algorithms.logarithm-as-repeated-halving` overlaps `math.calculus.logarithm-as-inverse` (present in
  `subgraph_calculus.json` when I checked); I kept mine because the "number of halvings = number of bits" framing is
  what the dependents use, but one could alias it or add an edge between them.
  `cs.programming.plotting-line-and-log-axes` overlaps `math.calculus.log-scales`.
  `cs.programming.assert-and-test-functions` may overlap an atom under `se.testing-and-debugging`.
- **New elementary id.** `elem.files-and-folders` is not in the shared list; none of the shared ids covers where a
  program and its data live. Other areas (systems, software) may want it or may have named it differently.
- **Fitting a line** (B5's Python check: "fit a line with NumPy") is excluded here as a statistics idea. If no other
  area provides a least-squares atom, that check has an uncovered prerequisite.
- **Proof by contradiction** is taught inside `cs.algorithms.halting-problem` rather than as its own atom; a
  logic-area atom could replace that part.
- **Not expanded:** `math.calculus.exponentials-logarithms` and `math.discrete.graphs` are used as prerequisites
  but belong to other areas; three of my atoms (`overflow-and-underflow`, `log-sum-exp`, `graph-traversal-shortest-path`)
  therefore bottom out through them, not through this file alone.
- **Unverified:** Khan Academy pages return HTTP 200 for any path under a valid course, so their link check proves
  less than the others; the unit names match the course as described by Khan's own announcement. The 7 `memory`
  tags (Sutton & Barto, AlphaZero, Chinchilla) were not re-fetched.
- **Hours** are estimates for a learner who has the prerequisites; none was measured.
- **Status:** every atom is `stable-foundation` except `math.numerics.float-formats-compared` (`current`: FP8 and
  FP4 formats date from 2022-2025 and still differ across hardware).

## How the file was built

A builder script (`<scratchpad>/atoms-computing/build_computing.py`, scratch
only) writes the JSON and asserts: unique ids; every edge endpoint known; no duplicate edges; no cycles; every atom
has a prerequisite and a dependent; every path from a leaf ends in an elementary node or one of the two external
leaves; every node is reachable from a leaf; hours <= 3; every non-elementary node within two levels of a leaf has a
`used_in` entry with a URL. `python3 merge.py` still reports "Problems: 0" with this file present. The JSON is the
source of truth; the script lives in the session scratchpad and may not survive.
