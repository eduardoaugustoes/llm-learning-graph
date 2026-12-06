# Atoms, area "logic-software": notes

Compiled 2026-12-05. Companion to `subgraph_logic-software.json`.
This file is also the technical write-up for the task; it sits beside the JSON because the brief asks for it here.

## The question

`BRIEF.md` in this folder: expand seven current leaves of the merged graph "recursively, with NO depth limit, until every path ends in an ELEMENTARY node", each new node an atom of 1–3 hours with one check, a necessity statement, a sourced frontier use for atoms within two levels of the leaves, and a specific place to learn it. Area `logic-software`, id prefixes `logic.*`, `math.discrete.*`, `pl.*`, `se.*`. Leaves:

`logic.formal-proof-type-theory`, `logic.propositional-predicate-sat-smt`, `math.discrete.graphs`, `math.discrete.logic-boolean-functions`, `pl.compilers-program-representation`, `se.testing-and-debugging`, `se.version-control-code-review`.

## Result

| | |
|---|---|
| Nodes | 99: 83 atoms, 16 elementary |
| Edges | 255 (prerequisite → dependent) |
| Atom hours | 156.5 in total; none above 3 |
| Longest distance from an atom up to its nearest leaf | 3 |
| Excluded items with reasons | 21 |
| `used_in` entries | 131 tagged `fetched`, 1 `memory`, 17 `chain` |
| Validation problems | 0 (checks listed under "Evidence") |

Direct prerequisites per leaf: graphs 10, Boolean functions 9, SAT/SMT 10, type theory 6, compilers 7, testing and debugging 10, version control and review 9.

## How each leaf decomposes

Each leaf was read through its own `competence_check` and through the reasons on its outgoing edges in the merged graph. An atom was added only if a clause of a check cannot be done without it.

**`math.discrete.graphs`** (check: total path weight from each node to a sink in a weighted DAG).
Sets and pairs → nodes and edges → directed, weighted edges → adjacency list and matrix; paths and reachability → traversal → DAGs and topological order; weight of a path (product) and total over paths (sum) → the backward pass that computes it for every node; matrix powers as the same quantity in matrix form. Rooted trees are a side branch, kept because the syntax-tree atom needs them.

**`math.discrete.logic-boolean-functions`** (check: parity and majority as circuits, count gates and depth, prove a statement by induction).
Propositions → AND/OR/NOT → truth tables (with the product rule for 2^n rows) → Boolean functions → XOR/parity and majority/threshold; gates and circuits (a circuit is a DAG, so this reuses the graph atoms) → size and depth. Proof side: implication → direct proof → contradiction; quantifiers plus recursive definitions → induction.

**`logic.propositional-predicate-sat-smt`** (check: encode a puzzle or an arithmetic path condition and solve it with Z3).
Formula syntax → satisfiable/valid → encoding a puzzle as constraints; the 2^n search space and the three solver answers; predicates and terms → arithmetic constraints → satisfiability modulo theories → path conditions from branches → Z3 from Python. It reuses five atoms from the Boolean-functions leaf.

**`logic.formal-proof-type-theory`** (check: prove a propositional tautology in a proof assistant and explain the kernel).
Natural-deduction rules; terms have types → function types and lambda → substitution and reduction; pair and either types; these meet in propositions-as-types → False/negation/classical axiom, dependent function types, and "checking a proof is type checking" → tactic proofs and goal state → the kernel and the trusted base.

**`pl.compilers-program-representation`** (check: parser plus tree-walking interpreter for a small language, plus a pass counting executed branches).
Tokens → grammars → precedence → syntax trees → recursive-descent parser; recursive functions over trees → expression evaluation → environments → statements and control flow; three-address IR and basic blocks → control-flow graph → passes and instrumentation.

**`se.testing-and-debugging`** (check: failing test that reproduces a reported bug, find the cause with a debugger or bisect, fix without breaking other tests).
Test runner → isolation and determinism → integration and end-to-end tests; choosing inputs; defect/infection/failure → reproduce and minimise → failing test first; observing state → hypothesis-experiment loop; reading a failure report; breakpoints and stepping; search by halving → git bisect.

**`se.version-control-code-review`** (check: branch, commit, rebase, bisect, revert; review a pull-request diff).
Diffs and patches → commits → stage/commit cycle; history as a commit graph (a DAG, reusing the graph atoms) → branches → merge and conflicts → rebase; revert/reset/restore; git bisect; remotes → pull-request workflow → reviewing a diff.

## Decisions, in order, and why

1. **Read the leaves from the sub-branch files, not `graph.json`.** `graph.json` holds only ROOT and B1–B11; the leaves and their edges are in `Recursive expansion/subgraph_B*.json` with `aliases.json` applied. None of my seven leaves or their prefixes is aliased.
2. **Necessity is judged against the leaf's check, and the leaf's definition breaks ties.** Three places where the check alone is narrower than what the leaf's dependents use:
   - IR, basic blocks and control-flow graph were kept under compilers. The check's "counts executed branches" needs a definition of branch, which is an edge of the control-flow graph, whose nodes are basic blocks of an IR. So the chain is justified by the check itself, not only by the dependents.
   - `math.discrete.graphs.matrix-powers-sum-over-paths` is marked "borderline" in its own `necessity`: the check can be done with the backward pass alone. It was kept because the leaf's cited frontier use is literally `B = A + A² + … = (I − A)⁻¹ − I`. The merger can drop it without disconnecting anything.
   - Cuts and bisection width (needed by `sys.interconnect-topology`) and bit-vectors (needed by `pl.symbolic-execution-smt` for C programs) were **excluded**, because the leaf checks do not need them. They are listed in `excluded` with a suggested id each. This is a known gap, see "Open".
3. **Solver internals excluded.** The SAT/SMT leaf is defined as "what a SAT or SMT solver decides". DPLL, clause learning and CNF conversion are not needed to encode a problem and read the answer; one atom covers the size of the search space and the meaning of sat / unsat / unknown instead.
4. **Dependent function types kept under type theory.** First draft had them excluded as "beyond propositional". Writing the check out in Lean overturned that: `theorem t (p q : Prop) : p ∧ q → q ∧ p` already quantifies over propositions, which is a dependent function type.
5. **Cross-leaf reuse instead of copies.** Circuits and commit history both take `math.discrete.graphs.dags-topological-order` as prerequisite; syntax trees take `rooted-trees`; control-flow graphs take the directed-graph and path atoms; SAT/SMT and type theory take truth tables, implication, quantifiers and direct proof from the Boolean-functions leaf; `git bisect` is one atom feeding both software-engineering leaves.
6. **Sibling areas checked after the first build, and three atoms dropped.** `subgraph_computing.json` and `subgraph_systems.json` appeared in this folder while I was building. Three of my first-draft atoms duplicated computing-area atoms and were removed, with their ids reused as prerequisites:
   - `se.tools.command-line-basics` → `cs.programming.command-line-scripts`
   - `se.testing.assertions-expected-vs-actual` → `cs.programming.assert-and-test-functions`
   - `se.debugging.call-stack` → `cs.programming.exceptions-tracebacks`

   All eight uses of the coarse leaf `cs.programming.python` were replaced by the specific computing atom needed (`strings`, `loops`, `functions`, `conditionals-booleans`, `dictionaries-sets`, `modules-packages-environments`, `cs.algorithms.recursion`), and `cs.data-structures.hashing` by `cs.data-structures.hash-functions`. Count went from 102 nodes to 99.
7. **Elementary layer.** 15 of the brief's shared `elem.*` ids are used. One id outside the list, `elem.files-and-folders`, was needed for diffs and commits; the computing area had created the same id independently, so it is shared, not new.

## Hot spots

Atoms that feed the most leaves (counting all paths upward):

| Atom | Leaves fed | Why |
|---|---|---|
| `math.discrete.sets-and-pairs` | 7 | under graphs and quantifiers, which everything else uses |
| `math.discrete.graphs.nodes-and-edges`, `directed-weighted-edges`, `paths-and-reachability` | 5 each | graphs, circuits, control-flow graphs, syntax trees, commit history |
| `math.discrete.graphs.dags-topological-order`, `traversal-dfs-bfs`, `adjacency-list-and-matrix` | 4 each | circuits are DAGs, history is a DAG |
| `math.discrete.recursive-definitions` | 3 | path sums, induction, grammars, tree functions |
| `math.discrete.logic.truth-tables`, `and-or-not`, `implication-equivalence`, `propositions-truth-values` | 3 each | Boolean functions, SAT/SMT, type theory |
| `logic.pred.quantifiers-for-all-exists` | 3 | induction, SMT, dependent types |

Atoms with the most direct dependents: `se.testing.unit-tests-and-runner` (7), `math.discrete.graphs.paths-and-reachability` (7), `math.discrete.logic.truth-tables` (6), `se.vcs.line-diffs-and-patches` (5), `logic.types.propositions-as-types` (5), `logic.prop.satisfiability-validity` (5).

Elementary ideas carrying the most: `elem.sorting-and-grouping` and `elem.reading-graphs-and-tables` (all 7 leaves), `elem.step-by-step-instructions` and `elem.negative-numbers` (6), `elem.if-then-logic` and `elem.functions-as-rules` (5).

The graph atoms are the main shared substrate of this area: five of the seven leaves rest on "directed graph, path, DAG".

## Claims tested against sources, and what changed

- **"The attribution graph is a DAG."** The methods page, as read (first 100,000 of 207,527 characters), never uses the phrase. It says each feature's inputs come from earlier layers or earlier-or-equal positions, which implies acyclicity. The `used_in` text states it that way. The pruning appendix was in the unread half; the traversal atom's claim is marked as an inference.
- **Influence formula.** Confirmed as quoted: adjacency matrix, absolute values, input edges normalised to sum to 1, `B = A + A² + A³ + ⋯`, "can be efficiently computed as B = (I - A)^{-1} - I", entries are "the sum of the strengths of all paths".
- **Big Sleep and AddressSanitizer.** I expected the crash to be an ASan report. The post describes a debug assertion (`Assertion 'iCol>=0 && iCol<=2' failed.`) and does not mention AddressSanitizer. The claims use the assertion.
- **Aider and tree-sitter.** The current docs page (`aider.chat/docs/repomap.html`) does not mention tree-sitter or ASTs. The 2023 post does ("Tree-sitter parses source code into an Abstract Syntax Tree"), so that is the cited page.
- **SWE-bench.** The arXiv abstract page does not say "patch" or describe testing; the evaluation guide does not mention fail-to-pass. The paper's HTML does: merged PRs that "resolve a GitHub issue" and "make changes to the test files", "at least one fail-to-pass test", edits applied "using unix's patch program". Cited from the HTML (first 100,000 characters read).
- **LeanDojo** was fetched to support the goal-state atom, but its abstract does not mention proof states or tactics, so it is not cited. The DeepMind AlphaProof post ("searching over possible proof steps in Lean") and the Lean reference ("Tactic execution is a specialization of term elaboration") are used instead.
- **Lean reference on tactics.** It does not say in so many words that tactics produce proof terms checked by the kernel; that is an inference from two quoted statements, and the kernel atom's definition is worded as mine, not as a quote.
- **AlphaProof Nature paper** redirected to a login page and was not read. Claims cite the 2024 DeepMind post only.
- **C-compiler post.** Confirms git locks, clone/push, "Merge conflicts are frequent", the GCC "known-good compiler oracle", delta debugging, "an SSA IR to enable multiple optimization passes". It does **not** describe the lexer, parser or AST, and names merge but not rebase; the two claims that lean on it for parsing and rebasing say so in their text.
- **OpenAI structured outputs.** Confirms schema → context-free grammar, "FSMs cannot generally express recursive types", token masking. It does not mention lexers; the lexing atom's claim is limited to what the page says.
- **Abstract-only sources** (Li et al. 2402.12875, Amiri et al. 2502.02393, ATLANTIS, Meta LLM Compiler): quotes are from abstracts. Where an atom's link is to the proof method (induction, contradiction) the claim is marked "proof method inferred".
- **My own decomposition, overturned twice:** dependent types (decision 4) and the three duplicated atoms (decision 6).

## Evidence

- Leaves, their checks and outgoing edges: `research_notes/Recursive expansion/subgraph_B{1,6,8,9}.json`, read with `aliases.json` applied (script output in the session; `python3 merge.py` reports 279 nodes, 32 foundations, 0 problems).
- Frontier sources: 17 pages opened with WebFetch on 2026-12-05; each `used_in` entry carries its URL and tag. The single `memory` entry is CodeQL's database contents, taken from the existing graph's fetched claim and not re-opened.
- Learning resources: 123 distinct non-Khan URLs across `learn_from` and `used_in`, all returned HTTP 200 (`curl -L`, browser user agent). Three first guesses returned 404 and were replaced (old Functional Programming in Lean paths, a Z3 guide Python page, a Software Carpentry episode).
- Build and validation: `<scratchpad>/atoms-logic-software/build.py` writes the JSON and checks: unique ids; every edge endpoint is one of my nodes, a leaf I expand, or an id present in a sibling `subgraph_*.json` (plus the leaf `math.linalg.matrix-multiplication`); no cycle inside the file and none when combined with all sibling files' edges; every atom has a prerequisite and a dependent; every elementary node has no prerequisite and is used; every node reaches a leaf; every atom bottoms out in elementary or sibling-owned ids; hours ≤ 3; every atom within distance 2 of a leaf has a sourced `used_in`. Last run: `PROBLEMS 0`.

## Unverified, stated as such

- **Khan Academy URLs (19).** Khan serves a "Client Challenge" page to both `curl` and WebFetch, for real and for made-up paths alike, so none of these could be opened. They are from memory. Every Khan entry is either paired with a second, verified resource or sits on an elementary node whose `status_note` says so.
- **Section numbers in "Mathematics for Computer Science" (2018 PDF)**, e.g. 3.5, 10.3, 12.11, 15.2: the PDF URL returns 200 but section numbers were written from memory, not checked in the file.
- **Lecture contents** for MIT 6.042J and 6.006 pages: URLs return 200 and titles match the topic; the videos were not watched.
- **The "-> node" at the end of each `used_in` claim** is my mapping from the source to a node already in the graph. The source supports the quoted fact, not the mapping.
- Hours are estimates.

## Gaps and open items

| Item | Whose call |
|---|---|
| `math.discrete.graphs.matrix-powers-sum-over-paths` is borderline under the strict necessity rule. Keep or drop. | Whoever merges |
| Cuts/bisection width and bit-vectors are excluded here but needed by `sys.interconnect-topology` and `pl.symbolic-execution-smt`. Add them when those nodes get atoms, or relax the rule and add them under these leaves. | Whoever merges |
| `cs.algorithms.graph-traversal-shortest-path` (computing area) overlaps `math.discrete.graphs.traversal-dfs-bfs`. They cannot be aliased as they stand: the computing atom has the leaf `math.discrete.graphs` as a prerequisite, and mine sits below that leaf, so merging them would make a cycle. Either the computing atom drops that edge and becomes canonical, or both stay (mine: by hand and DFS for topological order; theirs: BFS shortest paths in code). | Whoever merges |
| `cs.algorithms.dynamic-programming-tables` / `memoisation` (computing) are related to `math.discrete.graphs.path-sums-by-dynamic-programming`. Not wired together because I did not check whether they sit above `math.discrete.graphs`. | Whoever merges |
| `se.testing.unit-tests-and-runner` partly overlaps `cs.programming.assert-and-test-functions` ("pytest finds and runs them"). Mine is about a whole suite: selection, summary, exit code. | Whoever merges |
| Sibling files were still being written during this run (`subgraph_linalg.json` appeared at the end). The reuse check was made against the files present at build time; rerun `build.py` or the merge check once all areas are in. | Whoever merges |
| `merge.py` reads only `Recursive expansion/subgraph_B*.json` and requires `in_the_world`; it does not yet read this folder or the `used_in`/`necessity`/`hours` fields. | Owner of `merge.py` |
| Khan Academy links need a human click-through. | Anyone with a browser |
| The build script lives in the session scratchpad, which is not durable. Copy it beside the JSON if regeneration matters. | Eduardo |
