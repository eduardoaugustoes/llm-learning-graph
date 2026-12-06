import json, collections
from pathlib import Path

OUT = Path("~/llm-learning-graph/research_notes/Atoms/subgraph_logic-software.json")

LEAF_G = "math.discrete.graphs"
LEAF_B = "math.discrete.logic-boolean-functions"
LEAF_S = "logic.propositional-predicate-sat-smt"
LEAF_T = "logic.formal-proof-type-theory"
LEAF_C = "pl.compilers-program-representation"
LEAF_TE = "se.testing-and-debugging"
LEAF_V = "se.version-control-code-review"
LEAVES = [LEAF_T, LEAF_S, LEAF_G, LEAF_B, LEAF_C, LEAF_TE, LEAF_V]
# ids that already exist in the merged graph and are expanded by other areas
EXTERNAL = set()  # filled in after sibling-area ids are reused

SRC = {
 "ATTR": ("Circuit Tracing: Revealing Computational Graphs in Language Models (Anthropic)", 2025, "https://transformer-circuits.pub/2025/attribution-graphs/methods.html", "fetched"),
 "CCC": ("Building a C compiler with a team of parallel Claudes (Anthropic Engineering)", 2026, "https://www.anthropic.com/engineering/building-c-compiler", "fetched"),
 "HARN": ("Effective harnesses for long-running agents (Anthropic Engineering)", 2025, "https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents", "fetched"),
 "BIGS": ("From Naptime to Big Sleep (Google Project Zero)", 2024, "https://projectzero.google/2024/10/from-naptime-to-big-sleep.html", "fetched"),
 "CM": ("Introducing CodeMender: an AI agent for code security (Google DeepMind)", 2025, "https://deepmind.google/discover/blog/introducing-codemender-an-ai-agent-for-code-security/", "fetched"),
 "SWE": ("SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (Jimenez et al., arXiv:2310.06770, HTML)", 2023, "https://ar5iv.labs.arxiv.org/html/2310.06770", "fetched"),
 "AP": ("AI achieves silver-medal standard solving International Mathematical Olympiad problems (Google DeepMind, AlphaProof)", 2024, "https://deepmind.google/discover/blog/ai-solves-imo-problems-at-silver-medal-level/", "fetched"),
 "LEANREF": ("The Lean Language Reference: Elaboration and Compilation", 2026, "https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/", "fetched"),
 "AIDER": ("Building a better repository map with tree sitter (Aider)", 2023, "https://aider.chat/2023/10/22/repomap.html", "fetched"),
 "ATL": ("ATLANTIS: AI-driven Threat Localization, Analysis, and Triage Intelligence System (Team Atlanta, arXiv:2509.14589, abstract)", 2025, "https://arxiv.org/abs/2509.14589", "fetched"),
 "MYTH": ("Assessing Claude Mythos Preview's cybersecurity capabilities (Anthropic)", 2026, "https://www.anthropic.com/research/mythos-preview", "fetched"),
 "METR": ("Recent Frontier Models Are Reward Hacking (METR)", 2025, "https://metr.org/blog/2025-06-05-recent-reward-hacking/", "fetched"),
 "COT": ("Chain of Thought Empowers Transformers to Solve Inherently Serial Problems (Li, Liu, Zhou, Ma; arXiv:2402.12875, abstract)", 2024, "https://arxiv.org/abs/2402.12875", "fetched"),
 "AMIRI": ("Lower Bounds for Chain-of-Thought Reasoning in Hard-Attention Transformers (Amiri et al., arXiv:2502.02393, abstract)", 2025, "https://arxiv.org/abs/2502.02393", "fetched"),
 "SANCOV": ("SanitizerCoverage (Clang documentation)", 2026, "https://clang.llvm.org/docs/SanitizerCoverage.html", "fetched"),
 "LLMC": ("Meta Large Language Model Compiler: Foundation Models of Compiler Optimization (arXiv:2407.02524, abstract)", 2024, "https://arxiv.org/abs/2407.02524", "fetched"),
 "SO": ("Introducing Structured Outputs in the API (OpenAI)", 2024, "https://openai.com/index/introducing-structured-outputs-in-the-api/", "fetched"),
 "CCBP": ("Best practices for Claude Code (Claude Code docs)", 2026, "https://code.claude.com/docs/en/best-practices", "fetched"),
 "CODEQL": ("About CodeQL (GitHub CodeQL documentation)", 2026, "https://codeql.github.com/docs/codeql-overview/about-codeql/", "memory"),
}
def u(key, claim):
    t, y, url, tag = SRC[key]
    return {"claim": claim, "title": t, "year": y, "url": url, "tag": tag}
def chain(text):
    return {"claim": "Chain: " + text, "tag": "chain"}
def L(title, url):
    return {"title": title, "url": url}

MCS = "https://courses.csail.mit.edu/6.042/spring18/mcs.pdf"
OCW42 = "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/"
OCW6 = "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/"
LP = "https://leanprover-community.github.io/logic_and_proof/"
TPIL = "https://lean-lang.org/theorem_proving_in_lean4/"
FPIL = "https://lean-lang.org/functional_programming_in_lean/Getting-to-Know-Lean/"
CI = "https://craftinginterpreters.com/"
PG = "https://git-scm.com/book/en/v2/"
DB = "https://www.debuggingbook.org/html/"
FB = "https://www.fuzzingbook.org/html/"
Z3 = "https://microsoft.github.io/z3guide/docs/"
KA = "https://www.khanacademy.org/"

nodes, edges = [], []
def N(id, name, definition, necessity, used_in, check, learn, hours, prereqs, to=(), status="stable-foundation", note=""):
    nodes.append({"id": id, "name": name, "kind": "atom", "definition": definition, "necessity": necessity,
                  "used_in": used_in, "competence_check": "You can " + check, "learn_from": learn,
                  "hours": hours, "status": status, "status_note": note})
    for p, why in prereqs: edges.append([p, id, why])
    for t, why in to: edges.append([id, t, why])

def E(id, name, definition, check, learn, note=""):
    nodes.append({"id": id, "name": name, "kind": "elementary", "definition": definition,
                  "necessity": "Bottom layer: named as a prerequisite by the atoms that point to it (see edges).",
                  "used_in": [], "competence_check": "You can " + check, "learn_from": learn, "hours": 1,
                  "status": "stable-foundation", "status_note": note})

# ---------------------------------------------------------------- elementary
KN = "Shared elementary id from the brief. Khan Academy blocks automated fetching, so this URL is from memory and was not opened."
E("elem.counting-and-place-value", "Counting, comparing and place value", "Counting things, saying which of two numbers is bigger, and reading digits by place.",
  "count the items in two piles and say which pile has more.", [L("Khan Academy: 2nd grade, Place value", KA + "math/cc-2nd-grade-math/cc-2nd-place-value")], KN)
E("elem.addition-subtraction", "Adding and subtracting", "Putting amounts together and taking them apart.",
  "add a column of five numbers and check the total by adding them in another order.", [L("Khan Academy: Arithmetic, Addition and subtraction", KA + "math/arithmetic-home/addition-subtraction")], KN)
E("elem.multiplication-division", "Multiplying and dividing", "Repeated adding, and splitting into equal parts (including cutting something in half).",
  "multiply three numbers together and say how many times 64 can be halved before reaching 1.", [L("Khan Academy: Arithmetic, Multiplication and division", KA + "math/arithmetic-home/multiply-divide")], KN)
E("elem.negative-numbers", "Negative numbers", "Numbers below zero, their order on the number line, and adding or multiplying with them.",
  "order -3, 2, -0.5 and 0 on a number line and compute -2 times 3.", [L("Khan Academy: 6th grade, Negative numbers", KA + "math/cc-sixth-grade-math/cc-6th-negative-number-topic")], KN)
E("elem.powers-and-roots", "Powers", "Repeated multiplying: 2 to the power n is n twos multiplied; doubling and halving.",
  "work out 2 to the power 5 and say what power of 2 gives 64.", [L("Khan Academy: Pre-algebra, Exponents and radicals", KA + "math/pre-algebra/pre-algebra-exponents-radicals")], KN)
E("elem.order-of-operations", "Order of operations", "In 2 + 3 x 4 the multiplication is done first; brackets change the order.",
  "evaluate 2 + 3 x (4 - 1) and explain each step.", [L("Khan Academy: Intro to order of operations", KA + "math/pre-algebra/pre-algebra-arith-prop/pre-algebra-order-of-operations/v/introduction-to-order-of-operations")], KN)
E("elem.variables-and-expressions", "Variables and expressions", "A letter stands for a number; an expression such as 2x + 1 gets a value once the letter does.",
  "evaluate 2x + 1 for x = 4 and rewrite it with a different letter without changing its meaning.", [L("Khan Academy: 6th grade, Variables and expressions", KA + "math/cc-sixth-grade-math/cc-6th-expressions-and-variables")], KN)
E("elem.solving-simple-equations", "Solving simple equations and inequalities", "Finding the number that makes x + 3 = 7 or 2x < 10 true.",
  "find every whole number x with 2x + 1 < 9 and x > 1.", [L("Khan Academy: Algebra 1, Solving equations and inequalities", KA + "math/algebra/x2f8bb11595b61c86:solve-equations-inequalities")], KN)
E("elem.functions-as-rules", "Functions as rules", "A rule that gives exactly one output for each input, like a machine: put in 3, get out 7.",
  "fill in an input-output table for the rule 'double it and add one' and guess a rule from a finished table.", [L("Khan Academy: Algebra 1, Functions", KA + "math/algebra/x2f8bb11595b61c86:functions")], KN)
E("elem.reading-graphs-and-tables", "Reading tables", "Finding a value by its row and column, and looking a name up in a list.",
  "look up the entry in row 'B', column '3' of a table and say which row has the largest total.", [L("Khan Academy: 3rd grade, Represent and interpret data", KA + "math/cc-third-grade-math/represent-and-interpret-data")], KN)
E("elem.patterns-and-sequences", "Patterns and sequences", "Lists of numbers made by a rule, where each item is built from the one before.",
  "continue 1, 2, 4, 8, ... and state the rule that takes each number to the next.", [L("Khan Academy: Algebra 1, Sequences", KA + "math/algebra/x2f8bb11595b61c86:sequences")], KN)
E("elem.sorting-and-grouping", "Sorting and grouping", "Putting things into groups by a property and saying whether a thing belongs to a group.",
  "sort a pile of cards into groups by suit and say which group a new card belongs to.", [L("CS Unplugged: Sorting networks (hands-on sorting activity)", "https://csunplugged.org/en/topics/sorting-networks/")])
E("elem.if-then-logic", "If-then rules", "'If it rains, take an umbrella': a rule with a condition and a consequence, and what counts as breaking it.",
  "say, for a rule such as 'if the light is red then stop', which of four situations break the rule.", [L("Khan Academy: AP CSP, Conditionals with if, else and Booleans", KA + "computing/ap-computer-science-principles/programming-101/boolean-logic/a/conditionals-with-if-else-and-booleans")], KN)
E("elem.step-by-step-instructions", "Following step-by-step instructions", "Carrying out a recipe exactly, one step after another, including 'repeat' and 'go back to step 2'.",
  "follow a written recipe of ten steps with one repeat and say what the result is after each step.", [L("Khan Academy: AP CSP, Expressing an algorithm", KA + "computing/ap-computer-science-principles/algorithms-101/building-algorithms/a/expressing-an-algorithm")], KN)
E("elem.binary-numbers", "Binary numbers and bits", "A bit is 0 or 1; several bits in a row write a number using only those two digits.",
  "write 5 and 6 in binary and list all strings of three bits.", [L("CS Unplugged: Binary numbers", "https://csunplugged.org/en/topics/binary-numbers/")])
E("elem.files-and-folders", "Files, folders and lines of text", "A file is a named piece of text made of lines; folders hold files and other folders; a path names where a file is.",
  "find a file from its path, say which folder it is in, and point to line 3 of it.", [L("Software Carpentry, The Unix Shell: Navigating files and directories (the folder-tree part)", "https://swcarpentry.github.io/shell-novice/02-filedir.html")],
  "Not in the brief's shared list. The computing area created the same id independently; this is the same idea (files, folders, paths), here with 'a file is lines of text' made explicit because diffs rest on it.")

# ---------------------------------------------------------------- graphs
N("math.discrete.sets-and-pairs", "Sets and ordered pairs",
  "A set is a collection with no order and no repeats; an ordered pair (a, b) keeps order. A relation is a set of pairs.",
  "math.discrete.graphs.nodes-and-edges: a graph is defined as a set of nodes plus a set of pairs; without the two words you cannot say what counts as the same graph or the same edge.",
  [u("ATTR", "An attribution graph is given as four kinds of node (output, feature, input-token, error) plus edges between pairs of them -> interp.attribution-graphs-circuit-tracing")],
  "list the elements of a small set, decide whether two listed sets are equal, and write a 'points to' picture as a set of ordered pairs.",
  [L("Logic and Proof (Avigad, Lewis, van Doorn), ch. 11 Sets", LP + "sets.html"), L("Mathematics for Computer Science (Lehman, Leighton, Meyer, 2018), sections 4.1 Sets and 4.4 Binary relations", MCS)],
  1.5, [("elem.sorting-and-grouping", "a set is a group with a membership rule")])

N("math.discrete.graphs.nodes-and-edges", "Graphs as nodes and edges",
  "A graph is a set of nodes and a set of edges joining pairs of nodes; the drawing is only one picture of it.",
  LEAF_G + ": the check starts 'in a weighted DAG'; you cannot read or write one down without nodes, edges and the fact that position on the page carries no meaning.",
  [u("AIDER", "Aider ranks files with 'a graph ranking algorithm, computed on a graph where each source file is a node' and edges are dependencies -> ir.code-search-retrieval"),
   u("ATTR", "Attribution graphs have output, feature, input and error nodes joined by weighted edges -> interp.attribution-graphs-circuit-tracing")],
  "turn a list of 'A is linked to B' facts into a drawing, and two different drawings back into the same node and edge lists.",
  [L("Khan Academy: Describing graphs", KA + "computing/computer-science/algorithms/graph-representation/a/describing-graphs"), L("MIT 6.042J (2010) Lecture 6: Graph theory and coloring (first 20 minutes: definitions)", OCW42 + "lecture-6-graph-theory-and-coloring/")],
  1.5, [("math.discrete.sets-and-pairs", "nodes are a set, edges are pairs"), ("elem.reading-graphs-and-tables", "edge lists are read as tables")],
  [(LEAF_G, "the objects the leaf is about")])

N("math.discrete.graphs.directed-weighted-edges", "Directed and weighted edges",
  "A directed edge goes from a source to a target; a weight is a number on the edge (possibly negative). In-edges and out-edges of a node; in-degree and out-degree.",
  LEAF_G + ": 'total path weight from each node to a sink' needs direction (what a sink is: no out-edges) and a number on every edge.",
  [u("ATTR", "Each edge runs from a source to a target with weight A(s->t) = a_s * w(s->t), and a node's pre-activation is the sum of its incoming edges -> interp.attribution-graphs-circuit-tracing")],
  "draw a weighted directed graph from a list of (source, target, weight) triples and name each node's in-edges, out-edges, the sources and the sinks.",
  [L("Mathematics for Computer Science (2018), section 10.1 Vertex degrees (directed graphs)", MCS), L("Jeff Erickson, Algorithms, ch. 5 Basic graph algorithms, sections 5.1-5.3", "https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf")],
  1, [("math.discrete.graphs.nodes-and-edges", "adds direction and numbers to edges"), ("elem.negative-numbers", "weights can be negative")],
  [(LEAF_G, "direction and weights are in the leaf's check")])

N("math.discrete.graphs.adjacency-list-and-matrix", "Adjacency lists and adjacency matrices",
  "Two ways to store a graph: for each node the list of its neighbours, or a table whose entry (i, j) holds the weight of the edge between i and j (0 if none).",
  LEAF_G + ": to compute anything on a graph of more than a few nodes it has to be stored; the check's 'from each node' answer is a column of numbers indexed the same way.",
  [u("ATTR", "Node influence is computed from 'the adjacency matrix of the graph', indexed (target, source), after taking absolute values and normalising each node's input edges to sum to 1 -> interp.attribution-graphs-circuit-tracing")],
  "write the same five-node weighted directed graph as an adjacency list and as a matrix, and convert either back to a drawing.",
  [L("Khan Academy: Representing graphs", KA + "computing/computer-science/algorithms/graph-representation/a/representing-graphs"), L("Mathematics for Computer Science (2018), section 10.3 Adjacency matrices", MCS)],
  1.5, [("math.discrete.graphs.directed-weighted-edges", "what is being stored"), ("elem.reading-graphs-and-tables", "a matrix is a table read by row and column")],
  [(LEAF_G, "the stored form the computation runs on")])

N("math.discrete.graphs.paths-and-reachability", "Walks, paths, cycles and reachability",
  "A walk follows edges head to tail; a path repeats no node; a cycle returns to its start. B is reachable from A if some walk goes from A to B. The length of a path is its number of edges.",
  LEAF_G + ": the quantity asked for is a sum over paths to the sink; you cannot enumerate them, or know that there are finitely many, without the definitions of path and cycle.",
  [u("ATTR", "'The entries of B indicate the sum of the strengths of all paths between a given pair of nodes' -> interp.attribution-graphs-circuit-tracing"),
   u("CM", "CodeMender traces 'control flow and data flow' to root causes, which is reachability in program graphs -> pl.static-analysis")],
  "list every path between two nodes of a small directed graph, say whether the graph has a cycle, and list the nodes reachable from a given node.",
  [L("Mathematics for Computer Science (2018), section 10.2 Walks and paths", MCS), L("MIT 6.042J (2010) Lecture 6: Graph theory and coloring", OCW42 + "lecture-6-graph-theory-and-coloring/")],
  1.5, [("math.discrete.graphs.directed-weighted-edges", "walks follow directed edges")],
  [(LEAF_G, "paths are what the leaf sums over")])

N("math.discrete.graphs.traversal-dfs-bfs", "Visiting a graph: depth-first and breadth-first search",
  "A procedure that visits every node reachable from a start exactly once by keeping a 'seen' set and a to-do list (a stack for depth-first, a queue for breadth-first).",
  "math.discrete.graphs.dags-topological-order: a topological order is produced by depth-first search (reverse finishing order) or by repeatedly removing in-degree-0 nodes; both are traversals with a 'seen' set, and cycle detection is the same walk.",
  [u("ATTR", "A node's 'logit influence' is defined through all paths from it to the logit nodes, so a node with no path to an output has none; deciding that is reachability, computed by traversal (inference from the definition; the pruning appendix was not read) -> interp.attribution-graphs-circuit-tracing"),
   u("AP", "AlphaProof checks candidates by 'searching over possible proof steps in Lean', a search over a tree of states -> rl.mcts-alphazero")],
  "run depth-first and breadth-first search by hand on a ten-node graph, writing the order of visits, and implement one of them in about 15 lines.",
  [L("MIT 6.006 (Spring 2020) Lecture 9: Breadth-first search", OCW6 + "lecture-9-breadth-first-search/"), L("MIT 6.006 (Spring 2020) Lecture 10: Depth-first search", OCW6 + "lecture-10-depth-first-search/")],
  3, [("math.discrete.graphs.paths-and-reachability", "search computes reachability"), ("math.discrete.graphs.adjacency-list-and-matrix", "search reads neighbours from the stored graph"), ("elem.step-by-step-instructions", "the search is a recipe with a to-do list")])

N("math.discrete.graphs.rooted-trees", "Rooted trees",
  "A graph with one root in which every other node has exactly one parent; children, leaves, depth and subtrees. There is exactly one path from the root to each node.",
  "pl.abstract-syntax-trees: a syntax tree is a rooted, ordered tree and every operation on it is stated in terms of children and subtrees. Also " + LEAF_G + " as used by rl.mcts-alphazero ('the search space is a tree of states').",
  [u("AIDER", "'Tree-sitter parses source code into an Abstract Syntax Tree (AST)' from which definitions and references are read -> ir.code-search-retrieval"),
   u("AP", "AlphaProof searches 'over possible proof steps in Lean'; each step branches the search into child states -> rl.mcts-alphazero")],
  "draw the tree for a nested outline, name the root, leaves, the depth of each node and the subtree under a given node, and say why a tree with n nodes has n - 1 edges.",
  [L("MIT 6.042J (2010) Lecture 10: Graph theory III (trees)", OCW42 + "lecture-10-graph-theory-iii/"), L("Mathematics for Computer Science (2018), section 12.11 Forests and trees", MCS)],
  1.5, [("math.discrete.graphs.paths-and-reachability", "a tree is defined by unique paths from the root")],
  [(LEAF_G, "trees are the special case its dependents search")])

N("math.discrete.graphs.dags-topological-order", "Directed acyclic graphs and topological order",
  "A DAG is a directed graph with no cycle. A topological order lists the nodes so every edge points forward; one exists exactly when there is no cycle.",
  LEAF_G + ": path weights to a sink are computed node by node, and that only works if each node is handled after everything it points to: a topological order.",
  [u("ATTR", "Each feature's inputs come only from earlier layers or earlier-or-equal positions, so the attribution graph has no cycles and the sum over paths is finite -> interp.attribution-graphs-circuit-tracing"),
   u("COT", "The circuit value problem, used to test chain of thought, evaluates the gates of a circuit (a DAG) in topological order -> cs.theory.circuit-complexity-formal-languages")],
  "decide whether a directed graph is a DAG, produce a topological order by hand and in code, and explain why a graph with a cycle has none.",
  [L("MIT 6.042J (2010) Lecture 11: Relations, partial orders and scheduling", OCW42 + "lecture-11-relations-partial-orders-and-scheduling/"), L("Jeff Erickson, Algorithms, ch. 6 Depth-first search, sections 6.2-6.3 (acyclicity, topological sort)", "https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf")],
  2, [("math.discrete.graphs.paths-and-reachability", "acyclic is defined by cycles"), ("math.discrete.graphs.traversal-dfs-bfs", "the order is produced by a traversal")],
  [(LEAF_G, "the leaf's object is a DAG")])

N("math.discrete.recursive-definitions", "Recursive definitions",
  "Defining something by a base case plus a rule that builds the next case from smaller ones, e.g. f(0) = 1, f(n) = 2 f(n-1); the same idea defines lists, trees and formulas.",
  "math.discrete.graphs.path-sums-by-dynamic-programming (the value at a node is defined from its successors' values), math.discrete.proof.induction (the proof follows the definition) and pl.grammars-bnf (a rule mentions itself).",
  [u("SO", "'FSMs cannot generally express recursive types', which is why OpenAI compiles schemas to a grammar whose rules refer to themselves -> llm.structured-output-function-calling"),
   chain("recursive definitions -> path sums by dynamic programming -> math.discrete.graphs")],
  "write a recursive definition for a doubling sequence and for 'the number of nodes in a tree', and evaluate each by unfolding it step by step.",
  [L("Khan Academy: Recursion", KA + "computing/computer-science/algorithms/recursive-algorithms/a/recursion"), L("Jeff Erickson, Algorithms, ch. 1 Recursion, sections 1.1-1.3", "https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf")],
  2, [("elem.patterns-and-sequences", "each term is built from the one before"), ("elem.functions-as-rules", "the definition is a rule applied to smaller inputs")])

N("math.discrete.graphs.path-weight-product-sum", "Weight of a path and total over paths",
  "The weight of a path is the product of its edge weights; the total influence of A on B is the sum of the weights of all paths from A to B.",
  LEAF_G + ": this is the definition of the number the check asks for; without it 'total path weight' has no meaning.",
  [u("ATTR", "A path's strength is the product of its normalised edge values and B's entries are 'the sum of the strengths of all paths between a given pair of nodes' -> interp.attribution-graphs-circuit-tracing")],
  "list all paths from a node to the sink in a six-node weighted DAG, multiply along each, add them, and explain why a zero-weight edge kills every path through it.",
  [L("Circuit Tracing methods (Anthropic 2025), section 'Computing node influence' (the worked definition)", "https://transformer-circuits.pub/2025/attribution-graphs/methods.html"), L("Mathematics for Computer Science (2018), section 10.3 Adjacency matrices (counting walks)", MCS)],
  1, [("math.discrete.graphs.paths-and-reachability", "sums run over paths"), ("elem.multiplication-division", "multiply along a path"), ("elem.addition-subtraction", "add across paths")],
  [(LEAF_G, "defines the leaf's target quantity")])

N("math.discrete.graphs.path-sums-by-dynamic-programming", "Path sums on a DAG by working backwards",
  "total(sink) = 1 and total(v) = sum over edges v->w of weight(v, w) x total(w). Filling this in reverse topological order gives every node's total with one pass over the edges, instead of listing paths.",
  LEAF_G + ": this is the method of the check; listing paths one by one fails as soon as the DAG has more than a few dozen nodes because the number of paths can double with every layer.",
  [u("ATTR", "Influence on the logits is summed 'over all paths'; on graphs with thousands of nodes that is only feasible by reusing each node's total rather than enumerating paths -> interp.attribution-graphs-circuit-tracing")],
  "compute the total path weight from every node to the sink of a 10-node weighted DAG with one backward pass, and check two nodes against brute-force path listing.",
  [L("MIT 6.006 (Spring 2020) Lecture 15: Dynamic programming part 1 (SRTBOT, Fibonacci, DAGs)", OCW6 + "lecture-15-dynamic-programming-part-1-srtbot-fib-dags-bowling/"), L("Jeff Erickson, Algorithms, ch. 6, section 6.4 Memoization and dynamic programming in DAGs", "https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf")],
  2.5, [("math.discrete.graphs.dags-topological-order", "the pass runs in reverse topological order"), ("math.discrete.graphs.path-weight-product-sum", "the quantity being computed"), ("math.discrete.recursive-definitions", "a node's total is defined from its successors' totals")],
  [(LEAF_G, "the method of the leaf's check")])

N("math.discrete.graphs.matrix-powers-sum-over-paths", "Matrix powers count walks",
  "If A is the weighted adjacency matrix, entry (i, j) of A^k is the total weight of walks of exactly k edges. On a DAG with n nodes A^n = 0, so A + A^2 + ... is finite and equals (I - A)^-1 - I.",
  LEAF_G + ": borderline. The check can be done by the backward pass alone, but the leaf's own source states the answer as a matrix-power sum, and you cannot read that formula, or check a library's result against your backward pass, without this atom.",
  [u("ATTR", "'B = A + A^2 + A^3 + ...' is called a Neumann series and 'can be efficiently computed as B = (I - A)^{-1} - I' -> interp.attribution-graphs-circuit-tracing")],
  "square a 4x4 adjacency matrix by hand and match each entry to the two-edge walks it counts, then confirm numerically on a DAG that A + A^2 + A^3 equals (I - A)^-1 - I and equals your backward-pass totals.",
  [L("Mathematics for Computer Science (2018), section 10.3 Adjacency matrices (walk-counting theorem)", MCS), L("Wikipedia: Adjacency matrix, section 'Matrix powers'", "https://en.wikipedia.org/wiki/Adjacency_matrix#Matrix_powers")],
  2, [("math.discrete.graphs.adjacency-list-and-matrix", "A is the adjacency matrix"), ("math.discrete.graphs.path-weight-product-sum", "what the entries of A^k add up"), ("math.linalg.matrix-multiplication", "A^k is repeated matrix multiplication (existing leaf, expanded by the linear-algebra area)")],
  [(LEAF_G, "the matrix form of the leaf's quantity")])

# ---------------------------------------------------------------- logic and Boolean functions
N("math.discrete.logic.propositions-truth-values", "Propositions and truth values",
  "A proposition is a statement that is either true or false; a propositional variable p stands for one whose value has not been fixed yet.",
  "math.discrete.logic.and-or-not: the connectives are defined on true/false values; without separating 'statement' from 'its truth value' a truth table has nothing to tabulate.",
  [u("SWE", "'The patch made the required tests pass' is a proposition: each fail-to-pass test is true or false for a given patch, and the grade is computed from those truth values -> eval.graders-oracles"),
   chain("propositions -> AND/OR/NOT -> truth tables -> Boolean functions -> math.discrete.logic-boolean-functions")],
  "sort ten sentences into propositions and non-propositions (questions, commands) and give the truth value of each proposition.",
  [L("Logic and Proof, ch. 2 Propositional logic (sections 2.1-2.2)", LP + "propositional_logic.html"), L("Mathematics for Computer Science (2018), section 3.1 Propositions from propositions", MCS)],
  1, [("elem.if-then-logic", "everyday rules are the first propositions")])

N("math.discrete.logic.and-or-not", "AND, OR and NOT",
  "The three basic connectives: p AND q is true only when both are, p OR q when at least one is (inclusive), NOT p flips the value. On bits: 1 is true, 0 is false.",
  "math.discrete.logic.gates-and-circuits and math.discrete.logic.truth-tables: gates are these three operations; " + LEAF_B + "'s check writes parity and majority out of them.",
  [u("COT", "The chain-of-thought result is stated for 'any problem solvable by boolean circuits of size T', whose gates are AND, OR and NOT -> cs.theory.circuit-complexity-formal-languages"),
   u("SWE", "A task instance counts as resolved only if the fail-to-pass tests pass AND the previously passing tests still pass: a conjunction of conditions -> eval.graders-oracles")],
  "evaluate expressions such as (p AND NOT q) OR r for given values and explain the difference between inclusive OR and 'either-or'.",
  [L("Khan Academy: Compound Booleans with logical operators", KA + "computing/ap-computer-science-principles/programming-101/boolean-logic/a/compound-booleans-with-logical-operators"), L("Mathematics for Computer Science (2018), section 3.1 (NOT, AND, OR)", MCS)],
  1, [("math.discrete.logic.propositions-truth-values", "connectives act on truth values")])

N("math.discrete.logic.truth-tables", "Truth tables",
  "A table with one row per combination of input values and a column giving the formula's value in that row; n variables give 2^n rows. Two formulas are equivalent when their columns agree.",
  LEAF_B + ": a Boolean function such as majority is specified by its table, and showing that a circuit computes it means checking the table. Also logic.prop.satisfiability-validity (satisfiable = some row is true).",
  [u("COT", "A Boolean circuit 'of size T' computes one fixed truth table per input length; the result relates the table's circuit size to chain-of-thought length -> theory.expressivity.transformers-chain-of-thought")],
  "build the truth table of a three-variable formula and use tables to decide whether two formulas are equivalent.",
  [L("Logic and Proof, ch. 6 Semantics of propositional logic (truth assignments and truth tables)", LP + "semantics_of_propositional_logic.html"), L("Mathematics for Computer Science (2018), sections 3.1-3.3", MCS)],
  1.5, [("math.discrete.logic.and-or-not", "each column is computed with the connectives"), ("elem.reading-graphs-and-tables", "a truth table is read row by row"), ("math.discrete.counting.product-rule-bit-strings", "why there are 2^n rows")])

N("math.discrete.counting.product-rule-bit-strings", "Counting combinations: the product rule and 2^n",
  "If one choice can be made in a ways and the next in b ways, both can be made in a x b ways. So there are 2^n strings of n bits.",
  "math.discrete.logic.truth-tables and logic.sat.search-space-and-solver-answers: both rest on there being 2^n assignments of n variables; without it you cannot say how big a table or a search is.",
  [u("AMIRI", "Lower bounds for parity and multiplication are statements over all 2^n inputs of length n -> cs.theory.circuit-complexity-formal-languages"),
   chain("product rule -> truth tables -> Boolean functions -> math.discrete.logic-boolean-functions")],
  "count the bit strings of length 4 by listing them, predict the number for length 10, and count the outfits made from 3 shirts and 4 trousers.",
  [L("MIT 6.042J (2010) Lecture 16: Counting rules I (product rule)", OCW42 + "lecture-16-counting-rules-i/"), L("Mathematics for Computer Science (2018), section 15.2 Counting sequences", MCS)],
  1.5, [("elem.multiplication-division", "choices multiply"), ("elem.powers-and-roots", "n two-way choices give 2^n"), ("elem.binary-numbers", "the things counted are bit strings")])

N("math.discrete.logic.implication-equivalence", "Implication, converse, contrapositive, equivalence",
  "'p implies q' is false only when p is true and q is false. Its contrapositive (not q implies not p) is equivalent to it; its converse (q implies p) is not. 'p if and only if q' means both directions.",
  "math.discrete.proof.statements-and-direct-proof (theorems are implications), logic.proof.natural-deduction-rules (the arrow is the central connective) and logic.smt.path-conditions-from-branches.",
  [u("AP", "Statements AlphaProof proves are implications from hypotheses to a conclusion written in Lean -> formal.lean-verification"),
   chain("implication -> direct proof -> induction -> math.discrete.logic-boolean-functions")],
  "write the truth table of p -> q, give the converse and contrapositive of an everyday rule, and say which one is equivalent to the rule.",
  [L("Mathematics for Computer Science (2018), sections 3.1 (IMPLIES, IFF) and 1.5-1.6 (proving implications)", MCS), L("Logic and Proof, ch. 2 Propositional logic", LP + "propositional_logic.html")],
  1.5, [("math.discrete.logic.truth-tables", "implication is defined by its table"), ("elem.if-then-logic", "formalises the if-then rule")])

N("math.discrete.logic.boolean-laws-de-morgan", "Boolean laws and De Morgan's rules",
  "Identities that rewrite a formula without changing its table: NOT(p AND q) = NOT p OR NOT q, NOT(p OR q) = NOT p AND NOT q, double negation, distributivity.",
  LEAF_B + ": writing XOR and majority with only AND/OR/NOT gates, and reducing the gate count, is done by these rewrites. Also logic.prop.encoding-puzzles-as-constraints ('at most one' is NOT(p AND q) = NOT p OR NOT q).",
  [u("COT", "Circuit size, the quantity in 'boolean circuits of size T', is only defined up to such rewrites of the same function -> cs.theory.circuit-complexity-formal-languages")],
  "push all negations in a formula down to the variables using De Morgan's rules and confirm with a truth table that nothing changed.",
  [L("Mathematics for Computer Science (2018), section 3.4 The algebra of propositions", MCS), L("Logic and Proof, ch. 5 Classical reasoning (De Morgan examples)", LP + "classical_reasoning.html")],
  1.5, [("math.discrete.logic.truth-tables", "laws are verified by equal tables")],
  [(LEAF_B, "needed to build and simplify the circuits in the check")])

N("math.discrete.logic.boolean-functions", "Boolean functions",
  "A rule taking n bits to one bit. It is fully described by its 2^n-row table, and there are 2^(2^n) such functions of n bits. A family f_1, f_2, ... gives one function per input length.",
  LEAF_B + ": parity and majority 'of n bits' are Boolean function families; the check is about computing them, and the dependent's circuit classes are sets of such families.",
  [u("COT", "Constant-depth transformers without chain of thought are limited to AC0 or TC0, which are classes of Boolean function families -> cs.theory.circuit-complexity-formal-languages"),
   u("AMIRI", "Parity and multiplication are the named Boolean function families where transformers empirically need scratchpads -> theory.expressivity.transformers-chain-of-thought")],
  "write the table of a given 3-bit function, count how many 2-bit Boolean functions exist by listing them, and describe a function family in words for every n.",
  [L("Boaz Barak, Introduction to Theoretical Computer Science, ch. 3 Defining computation (sections 3.1-3.3)", "https://introtcs.org/public/lec_03_computation.html"), L("Boaz Barak, ITCS ch. 4 Syntactic sugar and computing every function", "https://introtcs.org/public/lec_03a_computing_every_function.html")],
  1.5, [("math.discrete.logic.truth-tables", "the table is the function"), ("math.discrete.counting.product-rule-bit-strings", "counting rows and functions"), ("elem.functions-as-rules", "a Boolean function is a rule on bits")],
  [(LEAF_B, "the objects the leaf computes")])

N("math.discrete.logic.xor-and-parity", "XOR and parity",
  "XOR of two bits is 1 when they differ. Parity of n bits is 1 when an odd number of them are 1; it equals the XOR of all of them, in any order or grouping.",
  LEAF_B + ": the check says 'write parity ... of n bits as circuits'; that needs XOR built from AND/OR/NOT and the fact that XORs can be chained or arranged as a balanced tree.",
  [u("AMIRI", "'Parity or Multiplication' are the TC0 problems on which transformers empirically need scratchpads -> theory.expressivity.transformers-chain-of-thought")],
  "compute the parity of a 9-bit string, write XOR using only AND, OR and NOT, and explain why flipping any one input bit flips the parity.",
  [L("Boaz Barak, ITCS ch. 3 Defining computation (XOR from AND/OR/NOT, section 3.2)", "https://introtcs.org/public/lec_03_computation.html"), L("Nand to Tetris, Project 1: Boolean logic (build Xor from Nand)", "https://www.nand2tetris.org/project01")],
  1.5, [("math.discrete.logic.boolean-functions", "parity is a Boolean function family"), ("math.discrete.logic.and-or-not", "XOR is built from the basic connectives"), ("elem.counting-and-place-value", "odd or even count of ones")],
  [(LEAF_B, "one of the two functions named in the check")])

N("math.discrete.logic.majority-and-threshold", "Majority and threshold functions",
  "Majority of n bits is 1 when more than half are 1. A threshold gate outputs 1 when at least k of its inputs are 1; AND (k = n) and OR (k = 1) are special cases.",
  LEAF_B + ": the check says 'write ... majority of n bits as circuits'; the dependent's class TC0 is defined by allowing threshold gates, so the atom is also what separates AC0 from TC0.",
  [u("COT", "Constant-precision constant-depth transformers 'can only solve problems in AC0, a proper subset of TC0'; TC0 is AC0 plus majority/threshold gates -> cs.theory.circuit-complexity-formal-languages")],
  "compute majority for given 5-bit inputs, write majority of 3 bits with AND and OR gates, and express AND and OR of n bits as threshold gates.",
  [L("Boaz Barak, ITCS ch. 3 Defining computation (majority from AND/OR/NOT, section 3.3)", "https://introtcs.org/public/lec_03_computation.html"), L("MIT 18.404J Theory of Computation (Fall 2020), lecture on circuit complexity (Sipser section 9.3)", "https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/")],
  1.5, [("math.discrete.logic.boolean-functions", "majority is a Boolean function family"), ("elem.counting-and-place-value", "counting ones and comparing with half")],
  [(LEAF_B, "one of the two functions named in the check")])

N("math.discrete.logic.gates-and-circuits", "Gates and circuits",
  "A circuit is a DAG whose sources are input bits and whose other nodes are gates (AND, OR, NOT, ...), each computing its operation on the values of the nodes feeding it; the value at the output node is the circuit's answer.",
  LEAF_B + ": the check asks for functions 'as circuits'; a formula alone does not let a sub-result be reused by several gates, which is what gate counts measure.",
  [u("COT", "With T steps of chain of thought, constant-depth transformers 'can solve any problem solvable by boolean circuits of size T'; 'circuit value problems' are one of the test tasks -> theory.expressivity.transformers-chain-of-thought")],
  "draw a circuit for (a AND b) OR (NOT a AND c), evaluate it gate by gate in topological order for given inputs, and redraw it so a shared sub-result is computed once.",
  [L("Khan Academy: Logic gates", KA + "computing/computers-and-internet/xcae6f4a7ff015e7d:computers/xcae6f4a7ff015e7d:logic-gates-and-circuits/a/logic-gates"), L("Boaz Barak, ITCS ch. 3 Defining computation (section 3.4 Boolean circuits)", "https://introtcs.org/public/lec_03_computation.html")],
  2, [("math.discrete.logic.and-or-not", "gates are the connectives"), ("math.discrete.graphs.dags-topological-order", "a circuit is a DAG, evaluated in topological order")],
  [(LEAF_B, "the form in which the check's functions are written")])

N("math.discrete.logic.circuit-size-and-depth", "Circuit size and depth",
  "Size is the number of gates; depth is the number of gates on the longest path from an input to the output. A chain of n - 1 XORs has depth n - 1; a balanced tree has the same size and depth about log2 n (the number of halvings).",
  LEAF_B + ": the check says 'count their gates and depth'; depth is what a fixed number of transformer layers bounds and size is what chain-of-thought length buys.",
  [u("COT", "The two measures appear directly: 'constant-depth transformers' and 'boolean circuits of size T' -> theory.expressivity.transformers-chain-of-thought")],
  "give the size and depth of a chained and of a tree-shaped parity circuit for n = 8 and for general n, and of your 3-bit majority circuit.",
  [L("Boaz Barak, ITCS ch. 3 Defining computation (size of circuits) and ch. 4", "https://introtcs.org/public/lec_03a_computing_every_function.html"), L("MIT 18.404J Theory of Computation (Fall 2020), lecture on circuit complexity (Sipser section 9.3)", "https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/")],
  1.5, [("math.discrete.logic.gates-and-circuits", "what is being measured"), ("math.discrete.graphs.paths-and-reachability", "depth is a longest path"), ("elem.powers-and-roots", "tree depth is the number of halvings of n")],
  [(LEAF_B, "the two counts the check asks for")])

N("math.discrete.proof.statements-and-direct-proof", "What a proof is; direct proof",
  "A proof is a chain of steps, each following from definitions, assumptions or earlier steps, ending at the claim. A direct proof of 'if P then Q' assumes P and derives Q.",
  "math.discrete.proof.induction: both parts of an induction (base case, step) are direct proofs; without this you cannot tell a proof from a list of examples.",
  [u("AP", "AlphaProof's outputs are step-by-step proofs that are 'formally verified for correctness', the machine-checked version of this idea -> formal.lean-verification"),
   chain("direct proof -> induction -> math.discrete.logic-boolean-functions")],
  "prove directly that the sum of two even numbers is even, and point out the unjustified step in a given faulty proof.",
  [L("MIT 6.042J (2010) Lecture 1: Introduction and proofs", OCW42 + "lecture-1-introduction-and-proofs/"), L("Mathematics for Computer Science (2018), ch. 1 What is a proof? (sections 1.1-1.6)", MCS)],
  2, [("math.discrete.logic.implication-equivalence", "theorems are implications"), ("elem.variables-and-expressions", "proofs about 'any number n' use a letter")])

N("logic.pred.quantifiers-for-all-exists", "For all and there exists",
  "'For all x, P(x)' claims P of every x in a stated range; 'there exists x with P(x)' claims at least one. Negating one turns it into the other; the order of mixed quantifiers matters.",
  "math.discrete.proof.induction (it proves a 'for all n' statement) and logic.types.dependent-function-types (a 'for all' is what the dependent function type encodes).",
  [u("AP", "Olympiad statements formalised for AlphaProof are quantified statements ('for all n ...', 'there exists ...') -> formal.lean-verification"),
   chain("quantifiers -> induction -> math.discrete.logic-boolean-functions")],
  "translate four English sentences with 'every' and 'some' into quantifier form, negate each, and give a pair where swapping the quantifier order changes the truth.",
  [L("Logic and Proof, ch. 7 First order logic (sections 7.1-7.3)", LP + "first_order_logic.html"), L("Mathematics for Computer Science (2018), section 3.6 Predicate formulas", MCS)],
  2, [("math.discrete.logic.propositions-truth-values", "a quantified statement is a proposition"), ("elem.variables-and-expressions", "x ranges over values"), ("math.discrete.sets-and-pairs", "the range of x is a set")])

N("math.discrete.proof.contradiction-contrapositive", "Proof by contradiction and by contrapositive",
  "To prove P, assume NOT P and derive something impossible. To prove 'if P then Q', prove 'if NOT Q then NOT P' instead.",
  LEAF_B + ": 'proof by ... contradiction' is in the leaf's definition; the standard arguments about circuits (e.g. a circuit ignoring one input cannot compute parity) are of this form.",
  [u("AMIRI", "The paper gives 'systematic lower bounds for the number of chain-of-thought steps'; a lower bound is an impossibility statement, the kind proved by contradiction (proof method inferred; only the abstract was read) -> theory.expressivity.transformers-chain-of-thought")],
  "prove by contradiction that no circuit that ignores one of its inputs computes parity, and prove 'if n^2 is even then n is even' by contrapositive.",
  [L("Mathematics for Computer Science (2018), sections 1.7 Proof by cases and 1.8 Proof by contradiction", MCS), L("MIT 6.042J (2010) Lecture 1: Introduction and proofs (second half)", OCW42 + "lecture-1-introduction-and-proofs/")],
  1.5, [("math.discrete.proof.statements-and-direct-proof", "the derivation inside is a direct proof"), ("math.discrete.logic.implication-equivalence", "contrapositive is an equivalence of implications")],
  [(LEAF_B, "named in the leaf's definition")])

N("math.discrete.proof.induction", "Proof by induction",
  "To prove P(n) for every n: prove P for the first case, then prove that P(n) implies P(n+1). Structural induction does the same over recursively built objects (trees, formulas).",
  LEAF_B + ": the check ends 'prove a simple statement by induction'; statements about circuits for every n (the tree parity circuit has n - 1 gates) cannot be established by examples.",
  [u("COT", "'With T steps of CoT, constant-depth transformers ... can solve any problem solvable by boolean circuits of size T' is a statement for every T; simulating a circuit gate by gate is an induction on the number of gates (proof method inferred; only the abstract was read) -> theory.expressivity.transformers-chain-of-thought")],
  "prove by induction that a tree-shaped XOR circuit on n inputs has exactly n - 1 gates, and that 1 + 2 + ... + n = n(n+1)/2.",
  [L("MIT 6.042J (2010) Lecture 2: Induction", OCW42 + "lecture-2-induction/"), L("Logic and Proof, ch. 17 The natural numbers and induction", LP + "the_natural_numbers_and_induction.html")],
  3, [("math.discrete.proof.statements-and-direct-proof", "base case and step are direct proofs"), ("logic.pred.quantifiers-for-all-exists", "the conclusion is a 'for all n'"), ("math.discrete.recursive-definitions", "the proof follows the recursive definition"), ("elem.patterns-and-sequences", "the claim is a pattern over 1, 2, 3, ...")],
  [(LEAF_B, "the proof technique in the check")])

# ---------------------------------------------------------------- SAT / SMT
N("logic.prop.formulas-as-trees", "Formulas as syntax",
  "A propositional formula is built from variables with NOT, AND, OR, ->; brackets and precedence fix one reading, which can be drawn as a tree. The formula (syntax) is distinct from its truth value under an assignment (meaning).",
  "logic.prop.satisfiability-validity: 'satisfiable' is a property of the written formula over all assignments; a solver is handed the syntax, so you must be able to write it unambiguously.",
  [u("CM", "CodeMender lists 'SMT solvers' among its analysis tools; what is passed to one is a formula as a syntax tree -> pl.symbolic-execution-smt"),
   chain("formula syntax -> satisfiability -> solver answers -> logic.propositional-predicate-sat-smt")],
  "add brackets to p OR q AND NOT r -> s according to the usual precedence, draw its tree, and evaluate it under a given assignment.",
  [L("Logic and Proof, ch. 2 Propositional logic (the language)", LP + "propositional_logic.html"), L("Z3 guide: Propositional logic", Z3 + "logic/propositional-logic/")],
  1, [("math.discrete.logic.and-or-not", "the connectives being written"), ("math.discrete.logic.implication-equivalence", "-> is part of the language"), ("elem.order-of-operations", "precedence and brackets")])

N("logic.prop.satisfiability-validity", "Satisfiable, unsatisfiable, valid",
  "An assignment gives each variable a value. A formula is satisfiable if some assignment makes it true (that assignment is a model), unsatisfiable if none does, valid if all do. F is valid exactly when NOT F is unsatisfiable.",
  LEAF_S + ": 'what a SAT or SMT solver decides' is this property; to check a claim with a solver you assert its negation and look for unsat.",
  [u("CM", "CodeMender uses 'SMT solvers' in program analysis; each call asks whether a formula is satisfiable -> pl.symbolic-execution-smt"),
   u("ATL", "ATLANTIS combines 'symbolic execution, directed fuzzing, and static analysis'; symbolic execution asks a solver whether each path's condition is satisfiable -> pl.symbolic-execution-smt")],
  "classify five small formulas as valid, satisfiable-but-not-valid or unsatisfiable using truth tables, give a model where one exists, and prove a formula valid by showing its negation unsatisfiable.",
  [L("Mathematics for Computer Science (2018), sections 3.3 Equivalence and validity and 3.5 The SAT problem", MCS), L("Z3 guide: Introduction (satisfiability and validity)", Z3 + "logic/intro/")],
  1.5, [("logic.prop.formulas-as-trees", "the property belongs to a formula"), ("math.discrete.logic.truth-tables", "satisfiable means some row is true")],
  [(LEAF_S, "the question a solver answers")])

N("logic.prop.encoding-puzzles-as-constraints", "Encoding a problem as constraints",
  "Choose one Boolean variable per yes/no decision (e.g. 'cell c has colour k'), then write the rules as formulas that must all hold: 'at least one' is a big OR, 'at most one' is NOT (a AND b) for each pair.",
  LEAF_S + ": the check says 'encode a small puzzle ... as a formula'; choosing the variables and the at-least/at-most constraints is the whole skill, and a wrong encoding gives a confident wrong answer.",
  [u("AP", "AlphaProof relies on translating 'natural language problem statements into formal statements'; the same faithfulness problem as encoding a puzzle, where an unfaithful encoding makes the checked answer irrelevant -> data.verifier-filtered-synthetic"),
   u("CM", "Use of 'SMT solvers' in CodeMender requires program facts to be encoded as constraints first -> pl.symbolic-execution-smt")],
  "encode 3-colouring of a five-node map as propositional constraints, state what each variable means, and check by hand that a given colouring satisfies all of them.",
  [L("Z3 guide: Propositional logic (worked encodings)", Z3 + "logic/propositional-logic/"), L("Dennis Yurichev, SAT/SMT by Example (first puzzle chapters; free PDF)", "https://smt.st/")],
  2.5, [("logic.prop.satisfiability-validity", "the goal is a satisfying assignment"), ("math.discrete.logic.boolean-laws-de-morgan", "'at most one' is written with De Morgan's rule")],
  [(LEAF_S, "the encoding half of the check")])

N("logic.sat.search-space-and-solver-answers", "The search space and a solver's three answers",
  "n variables have 2^n assignments, so trying them all stops working near n = 40. A solver searches cleverly and answers sat (with a model), unsat (no assignment exists), or unknown/timeout (it gave up).",
  LEAF_S + ": to 'solve it with Z3' you must read the answer correctly: a model is a concrete solution you can re-check, unsat is a proof of impossibility, and unknown is neither.",
  [u("ATL", "ATLANTIS combines 'symbolic execution, directed fuzzing, and static analysis' rather than relying on constraint solving alone (that solver cost is a reason is my inference, not in the abstract) -> pl.symbolic-execution-smt"),
   u("CM", "CodeMender names 'SMT solvers' as one tool among several, each used where its answers are reliable -> sec.ai-vulnerability-discovery")],
  "solve a 4-variable formula by trying all 16 assignments, estimate how long 2^60 tries would take at a billion per second, and explain what each of sat, unsat and unknown lets you conclude.",
  [L("Mathematics for Computer Science (2018), section 3.5 The SAT problem", MCS), L("Z3 guide: Basic commands (check-sat, get-model)", Z3 + "logic/basiccommands/")],
  1.5, [("logic.prop.satisfiability-validity", "what is being searched for"), ("math.discrete.counting.product-rule-bit-strings", "the search space has 2^n points")],
  [(LEAF_S, "how to read what the solver returns")],
  note="Solver internals (unit propagation, clause learning) are excluded: using and interpreting a solver does not need them.")

N("logic.pred.predicates-terms", "Predicates, terms and equality",
  "A predicate is a property with slots, e.g. Less(x, y), true or false once the slots are filled. Terms are expressions built from variables, constants and functions (x + 1, f(y)); equality compares two terms.",
  "logic.smt.satisfiability-modulo-theories: an SMT formula's atoms are predicates over terms (x + 1 < y), not bare Boolean variables; without this the step from SAT to SMT has no content.",
  [u("CM", "The 'SMT solvers' CodeMender uses reason about predicates over program values rather than bare true/false variables -> pl.symbolic-execution-smt"),
   chain("predicates and terms -> satisfiability modulo theories -> logic.propositional-predicate-sat-smt")],
  "split a sentence such as 'every number greater than 2 has a successor greater than 3' into predicates, terms and quantifiers, and decide whether it is true over the whole numbers.",
  [L("Logic and Proof, ch. 7 First order logic (functions, predicates, relations)", LP + "first_order_logic.html"), L("Z3 guide: Uninterpreted functions and constants", Z3 + "logic/Uninterpreted-functions-and-constants/")],
  2, [("logic.pred.quantifiers-for-all-exists", "predicates are what quantifiers range over"), ("elem.functions-as-rules", "terms apply functions to values")])

N("logic.smt.linear-arithmetic-constraints", "Arithmetic constraints as formulas",
  "Equations and inequalities over integer or real variables (2x + y <= 10, x != y) used as the atoms of a formula and combined with AND/OR/NOT; a model assigns numbers, not truth values.",
  LEAF_S + ": the check's 'arithmetic path condition' is a conjunction of such constraints; you must be able to write one and verify a proposed solution by substitution.",
  [u("ATL", "Symbolic execution, one of ATLANTIS's three classical techniques, produces arithmetic constraints on program inputs -> pl.symbolic-execution-smt")],
  "write the constraints for 'two whole numbers that sum to 10 and differ by 4', find a solution by hand, and say whether adding 'both are odd' leaves any solution.",
  [L("Z3 guide: Arithmetic", Z3 + "theories/Arithmetic/"), L("The Fuzzing Book: Symbolic fuzzing (section on path conditions as Z3 arithmetic)", FB + "SymbolicFuzzer.html")],
  1.5, [("logic.prop.satisfiability-validity", "constraints are combined and asked for satisfiability"), ("elem.solving-simple-equations", "atoms are equations and inequalities"), ("elem.negative-numbers", "integer variables range below zero")],
  [(LEAF_S, "the arithmetic half of the check")])

N("logic.smt.satisfiability-modulo-theories", "Satisfiability modulo theories",
  "SMT asks whether a formula is satisfiable when its atoms are read in a fixed theory (integers, reals, arrays, bit-vectors). The solver combines Boolean search with a decision procedure for the theory; each variable has a sort.",
  LEAF_S + ": 'what a ... SMT solver decides'. Z3 is an SMT solver; choosing Int versus Real versus Bool sorts changes the answer (x * 2 = 1 is unsat over integers, sat over reals).",
  [u("CM", "CodeMender's tool list ends 'fuzzing and SMT solvers' -> sec.ai-vulnerability-discovery"),
   u("ATL", "ATLANTIS, the AIxCC winner, keeps symbolic execution (SMT-backed) alongside LLMs -> pl.symbolic-execution-smt")],
  "give a formula that is satisfiable over the reals but not over the integers, and explain which part of the solver handles AND/OR and which handles the arithmetic.",
  [L("Bjorner, de Moura, Nachmanson, Wintersteiger: Programming Z3 (sections 1-3)", "https://z3prover.github.io/papers/programmingz3.html"), L("Z3 guide: Introduction", Z3 + "logic/intro/")],
  2, [("logic.prop.satisfiability-validity", "the Boolean question"), ("logic.pred.predicates-terms", "atoms are predicates over terms"), ("logic.smt.linear-arithmetic-constraints", "the first theory")],
  [(LEAF_S, "the 'SMT' in the leaf")],
  status="current", note="SMT solving is standard and in active use; its dependent pl.symbolic-execution-smt is marked declining in the graph.")

N("logic.smt.path-conditions-from-branches", "Path conditions",
  "Follow one route through a program with a symbol in place of each input: every if-branch taken adds its condition (or the negation) to a conjunction. Any model of that conjunction is an input that drives the program down that route.",
  LEAF_S + ": the check names 'an arithmetic path condition'; you have to derive one from code before it can be given to Z3.",
  [u("ATL", "ATLANTIS combines 'symbolic execution, directed fuzzing, and static analysis' with LLMs to find and repair vulnerabilities -> pl.symbolic-execution-smt"),
   u("MYTH", "Mythos Preview reads code 'to hypothesize vulnerabilities' and then runs the project to confirm: it must find an input reaching the suspect line, which is solving that line's path condition -> sec.ai-vulnerability-discovery")],
  "write, for a 10-line function with three nested ifs, the path condition of each of its routes, and find by hand an input for the route that reaches a marked line.",
  [L("The Fuzzing Book: Symbolic fuzzing", FB + "SymbolicFuzzer.html"), L("The Fuzzing Book: Concolic fuzzing", FB + "ConcolicFuzzer.html")],
  2, [("logic.smt.linear-arithmetic-constraints", "branch conditions are arithmetic constraints"), ("elem.if-then-logic", "each branch is an if-then"), ("cs.programming.python", "reading the program's branches (existing leaf, expanded by the programming area)")],
  [(LEAF_S, "one of the two things the check encodes")],
  status="current", note="The idea is current wherever inputs are solved for; whole-program symbolic execution is the part the graph marks declining.")

N("logic.smt.z3-python-basics", "Using Z3 from Python",
  "Declare typed variables (Int, Bool), add constraints to a Solver, call check(), and read the model; assert the negation of a claim to prove it.",
  LEAF_S + ": the check ends 'solve it with Z3'; this is the minimal tool use, and re-checking the model against the original problem is part of it.",
  [u("CM", "CodeMender calls 'SMT solvers' as tools from an agent loop -> agents.tool-loop"),
   u("ATL", "ATLANTIS's symbolic-execution component depends on an SMT solver such as Z3 -> pl.symbolic-execution-smt")],
  "solve your map-colouring encoding and a three-branch path condition with Z3's Python API, print the model, and show a claim is valid by getting unsat for its negation.",
  [L("Z3Py tutorial (guide examples; mirror of the original Z3Py guide)", "https://ericpony.github.io/z3py-tutorial/guide-examples.htm"), L("Bjorner et al.: Programming Z3 (Python examples, sections 1-2)", "https://z3prover.github.io/papers/programmingz3.html")],
  2, [("logic.smt.satisfiability-modulo-theories", "what Z3 decides and why sorts matter"), ("logic.sat.search-space-and-solver-answers", "reading sat / unsat / unknown and the model"), ("cs.programming.python", "the API is a Python library (existing leaf)")],
  [(LEAF_S, "the tool named in the check")], status="current")

# ---------------------------------------------------------------- formal proof and type theory
N("logic.proof.natural-deduction-rules", "Natural deduction: introduction and elimination rules",
  "Each connective has rules for proving it and for using it: to prove A -> B assume A and derive B; from A -> B and A get B; to prove A AND B prove both; from A OR B argue by cases. A proof is a tree of rule applications from open assumptions.",
  LEAF_T + ": 'prove a propositional tautology in a proof assistant' means applying exactly these rules; each Lean tactic or term former is one of them.",
  [u("AP", "AlphaProof works by 'searching over possible proof steps in Lean'; each step is the application of an inference rule to the current goal -> formal.lean-verification")],
  "write natural-deduction proofs of (A AND B) -> (B AND A) and of (A -> B) -> (B -> C) -> (A -> C), naming the rule used at every step.",
  [L("Logic and Proof, ch. 3 Natural deduction for propositional logic", LP + "natural_deduction_for_propositional_logic.html"), L("Theorem Proving in Lean 4, ch. Propositions and Proofs", TPIL + "Propositions-and-Proofs/")],
  3, [("math.discrete.logic.implication-equivalence", "the rules are about ->, AND, OR"), ("math.discrete.proof.statements-and-direct-proof", "assume-and-derive is the direct proof made formal")])

N("logic.types.terms-have-types", "Every expression has a type",
  "A type classifies expressions (2 : Nat, true : Bool). The judgment 't : T' is checked by rules, before and without running anything; an ill-typed expression is rejected.",
  "logic.types.function-types-and-lambda and logic.types.propositions-as-types: 'a proof is a term of the proposition's type' cannot be stated before 'term of a type' is.",
  [u("LEANREF", "'Lean's trusted kernel is a small, robust implementation of a type checker for the core type theory' -> formal.lean-verification"),
   chain("terms have types -> propositions as types -> logic.formal-proof-type-theory")],
  "give the type of ten small expressions in Lean with #check, and predict which of five expressions the checker rejects and why.",
  [L("Functional Programming in Lean, section 1.2 Types", FPIL + "Types/"), L("Theorem Proving in Lean 4, ch. Dependent Type Theory (Simple type theory; Types as objects)", TPIL + "Dependent-Type-Theory/")],
  1.5, [("elem.sorting-and-grouping", "a type is a group that values belong to"), ("elem.variables-and-expressions", "the things being classified are expressions"), ("elem.functions-as-rules", "checking applies fixed rules to an expression")])

N("logic.types.function-types-and-lambda", "Function types, lambda and application",
  "A -> B is the type of functions from A to B. 'fun x => e' builds one; applying f : A -> B to a : A gives f a : B. Functions of several arguments take them one at a time (A -> B -> C).",
  "logic.types.propositions-as-types: a proof of an implication is a function; the introduction and elimination rules for -> are lambda and application.",
  [u("LEANREF", "Elaboration turns user syntax 'into its core type theory', a lambda calculus whose basic terms are functions and applications -> formal.lean-verification"),
   chain("function types -> propositions as types -> logic.formal-proof-type-theory")],
  "write and type-check in Lean a function that composes two functions, and state the type of a partially applied two-argument function.",
  [L("Functional Programming in Lean, section 1.3 Functions and definitions", FPIL + "Functions-and-Definitions/"), L("Theorem Proving in Lean 4, ch. Dependent Type Theory (Function abstraction and evaluation)", TPIL + "Dependent-Type-Theory/")],
  2, [("logic.types.terms-have-types", "functions are typed terms")])

N("logic.types.substitution-and-reduction", "Bound variables, substitution and computing a term",
  "In 'fun x => x + 1' the x is bound and can be renamed. Applying the function substitutes the argument for x (beta reduction). Two terms are definitionally equal if they reduce to the same thing.",
  "logic.types.type-checking-is-proof-checking: the checker decides whether two types match by reducing them; without substitution you cannot follow why 'rfl' proves 2 + 2 = 4 or why a term is accepted.",
  [u("LEANREF", "The kernel 'does not include a syntactic termination checker, nor does it perform unification': what it does do is reduce and compare terms -> formal.lean-verification"),
   chain("substitution and reduction -> type checking is proof checking -> kernel -> logic.formal-proof-type-theory")],
  "reduce (fun f => fun x => f (f x)) (fun y => y + 1) 0 step by step by hand, and rename a bound variable without changing the term's meaning.",
  [L("Programming Language Foundations in Agda: Lambda (syntax, substitution, reduction)", "https://plfa.github.io/Lambda/"), L("Type Checking in Lean 4 (kernel concepts: the big picture)", "https://ammkrn.github.io/type_checking_in_lean4/kernel_concepts/the_big_picture.html")],
  2.5, [("logic.types.function-types-and-lambda", "reduction is what application does"), ("elem.variables-and-expressions", "substituting a value for a letter")])

N("logic.types.pair-and-either-types", "Pair types and either-or types",
  "A x B is the type of pairs (a, b), used by taking the first or second part. A + B holds either an A or a B with a tag, used by handling both cases.",
  "logic.types.propositions-as-types: a proof of A AND B is a pair of proofs and a proof of A OR B is a tagged proof; the propositional connectives beyond -> need these.",
  [u("LEANREF", "The elaborator 'translates pattern matching and recursion into recursors' for the kernel; handling the two cases of an either type, or the two parts of a pair, is the simplest such pattern match (the link to And/Or is my inference) -> formal.lean-verification"),
   chain("pair and either types -> propositions as types -> logic.formal-proof-type-theory")],
  "define in Lean a function swapping the two parts of a pair and a function turning 'A or B' into 'B or A' by cases, and state their types.",
  [L("Functional Programming in Lean, section 1.6 Polymorphism (Prod and Sum)", FPIL + "Polymorphism/"), L("Programming Language Foundations in Agda: Connectives", "https://plfa.github.io/Connectives/")],
  1.5, [("logic.types.terms-have-types", "pairs and tagged values are typed terms")])

N("logic.types.propositions-as-types", "Propositions as types, proofs as programs",
  "Read a proposition as the type of its proofs. Then A -> B is a function type, A AND B a pair type, A OR B an either type, and proving a statement is writing a term of that type.",
  LEAF_T + ": this is the leaf's first clause; it is why a proof assistant can check a proof with a type checker, and it is how you read a Lean proof term.",
  [u("LEANREF", "The kernel implements 'a version of the Calculus of Constructions, a dependent type theory' in which propositions are types and proofs are terms -> formal.lean-verification"),
   u("AP", "AlphaProof 'trains itself to prove mathematical statements in the formal language Lean': the model's output is a program whose type is the theorem -> formal.lean-verification")],
  "write, as explicit Lean terms without tactics, proofs of A -> B -> A and (A AND B) -> (B AND A), and explain each term as both a program and a proof.",
  [L("Philip Wadler, Propositions as Types (sections 1-4)", "https://homepages.inf.ed.ac.uk/wadler/papers/propositions-as-types/propositions-as-types.pdf"), L("Theorem Proving in Lean 4, ch. Propositions and Proofs (Propositions as types)", TPIL + "Propositions-and-Proofs/")],
  2.5, [("logic.proof.natural-deduction-rules", "the rules being re-read as term formers"), ("logic.types.function-types-and-lambda", "implication is the function type"), ("logic.types.pair-and-either-types", "AND and OR are pair and either")],
  [(LEAF_T, "the leaf's central idea")])

N("logic.types.false-negation-classical", "False, negation and the classical axiom",
  "False is the type with no terms; NOT A is defined as A -> False. Constructive logic cannot prove 'A or not A' for arbitrary A; Lean proves it by an axiom (Classical.em), and a theorem's axioms can be listed.",
  LEAF_T + ": many propositional tautologies (A OR NOT A, NOT NOT A -> A) are provable only with the classical axiom; without this atom the attempt fails with no explanation, and you cannot say what a proof depends on.",
  [u("LEANREF", "Because everything is 'checked by the kernel', what a Lean proof rests on is exactly the kernel plus the axioms it uses -> formal.lean-verification")],
  "prove NOT (A AND NOT A) in Lean without axioms, prove A OR NOT A using Classical.em, and use '#print axioms' to show the difference.",
  [L("Theorem Proving in Lean 4, ch. Propositions and Proofs (Negation and falsity; Classical logic)", TPIL + "Propositions-and-Proofs/"), L("Programming Language Foundations in Agda: Negation", "https://plfa.github.io/Negation/")],
  2, [("logic.types.propositions-as-types", "negation is a function type into False"), ("math.discrete.proof.contradiction-contrapositive", "the informal technique being formalised")],
  [(LEAF_T, "needed for tautologies that involve negation")])

N("logic.types.dependent-function-types", "Dependent function types: 'for all' as a type",
  "A function whose result type mentions its argument: (n : Nat) -> P n. A proof of 'for all p q : Prop, p AND q -> q AND p' is such a function, taking the propositions themselves as its first arguments.",
  LEAF_T + ": a tautology is a statement about every proposition, so even stating it in Lean ('theorem t (p q : Prop) : ...') uses a dependent function type; it is also the 'dependent' in the type theory the kernel checks.",
  [u("LEANREF", "Lean's core is 'a dependent type theory' -> formal.lean-verification"),
   u("AP", "Formal statements AlphaProof is given are quantified theorems, i.e. dependent function types in Lean -> formal.lean-verification")],
  "state and prove in Lean a theorem quantified over two propositions, apply it to specific propositions, and explain why its type is not a plain A -> B.",
  [L("Theorem Proving in Lean 4, ch. Dependent Type Theory (What makes dependent type theory dependent?)", TPIL + "Dependent-Type-Theory/"), L("Theorem Proving in Lean 4, ch. Quantifiers and Equality (The universal quantifier)", TPIL + "Quantifiers-and-Equality/")],
  2.5, [("logic.types.function-types-and-lambda", "generalises the function type"), ("logic.pred.quantifiers-for-all-exists", "the statement form being encoded"), ("logic.types.propositions-as-types", "the reading under which 'for all' becomes a type")])

N("logic.types.type-checking-is-proof-checking", "Checking a proof is type checking",
  "Given a term and a claimed type, a fixed procedure walks the term, applies one typing rule per construct, reduces types where needed, and answers yes or no. Checking needs no creativity, unlike finding the proof.",
  "logic.lean.kernel-and-trusted-base: the kernel is this procedure; 'explain the role of the kernel' requires knowing that it only checks, mechanically, a term somebody else found.",
  [u("LEANREF", "The kernel is 'a type checker for the core type theory', and explicit proof terms make it 'feasible to implement independent proof checkers' -> formal.lean-verification"),
   u("AP", "AlphaProof's proofs are 'formally verified for correctness' and 'each proof that was found and verified is used to reinforce AlphaProof's language model': an exact reward because checking is mechanical -> pt.verifiers-programmatic")],
  "type-check a small proof term by hand, writing the rule used at each node, and find the node at which a deliberately broken term is rejected.",
  [L("Type Checking in Lean 4: The big picture", "https://ammkrn.github.io/type_checking_in_lean4/kernel_concepts/the_big_picture.html"), L("Theorem Proving in Lean 4, ch. Propositions and Proofs (Working with propositions as types)", TPIL + "Propositions-and-Proofs/")],
  2, [("logic.types.propositions-as-types", "a proof is a term, its statement a type"), ("logic.types.substitution-and-reduction", "types are compared after reduction"), ("elem.step-by-step-instructions", "checking is a fixed recipe")])

N("logic.lean.tactic-proofs-goal-state", "Tactic proofs and the goal state",
  "In tactic mode Lean shows the hypotheses and the goal still to prove; each tactic (intro, apply, exact, constructor, cases) transforms that state, and the proof is done when no goals remain. The tactic script is a program that builds the proof term.",
  LEAF_T + ": 'prove a propositional tautology in a proof assistant' is done this way in practice, and the goal state is the observation a proving model acts on.",
  [u("AP", "AlphaProof generates candidates and checks them 'by searching over possible proof steps in Lean': the steps are tactics applied to goal states -> formal.lean-verification"),
   u("LEANREF", "'Tactic execution is a specialization of term elaboration' -> formal.lean-verification")],
  "prove (p AND q) -> (q OR r) -> (q AND p) style tautologies in Lean 4 with intro, apply, exact, constructor and cases, reading the goal state after each step and predicting it before running.",
  [L("Theorem Proving in Lean 4, ch. Tactics", TPIL + "Tactics/"), L("Logic and Proof, ch. 4 Propositional logic in Lean", LP + "propositional_logic_in_lean.html")],
  3, [("logic.proof.natural-deduction-rules", "each basic tactic applies one rule"), ("logic.types.propositions-as-types", "tactics build a term of the goal's type"), ("logic.types.dependent-function-types", "the theorem statement binds its propositions")],
  [(LEAF_T, "the practical half of the check")], status="current")

N("logic.lean.kernel-and-trusted-base", "The kernel and the trusted base",
  "Tactics, automation and the elaborator are large and may be buggy, but all they produce is a proof term; a small kernel re-checks that term. Trust is needed only in the kernel, the axioms used, and the statement meaning what you intended ('sorry' and extra axioms are visible holes).",
  LEAF_T + ": the check ends 'explain the role of the kernel'; this is the leaf's second clause and the reason a Lean-checked proof is an exact reward signal.",
  [u("LEANREF", "New definitions 'must be checked by the kernel to guard against potential bugs in elaboration'; independent re-implementations of the kernel exist in Rust and Lean -> formal.lean-verification"),
   u("AP", "'Each proof that was found and verified is used to reinforce AlphaProof's language model': the kernel's yes/no is the training signal -> data.verifier-filtered-synthetic")],
  "explain what remains trusted when Lean accepts a proof, show with '#print axioms' and a 'sorry' how gaps become visible, and give an example of a correctly proved but wrongly stated theorem.",
  [L("The Lean Language Reference: Elaboration and Compilation (the kernel)", "https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/"), L("Type Checking in Lean 4: Trust", "https://ammkrn.github.io/type_checking_in_lean4/trust/trust.html")],
  1.5, [("logic.types.type-checking-is-proof-checking", "what the kernel does"), ("logic.lean.tactic-proofs-goal-state", "what the kernel protects against")],
  [(LEAF_T, "the second half of the check")], status="current")

# ---------------------------------------------------------------- compilers
N("pl.lexing-tokens", "Lexing: characters to tokens",
  "A scanner reads source text left to right and groups characters into tokens (number, name, operator, keyword), dropping spaces and comments; each token has a kind and its text.",
  LEAF_C + ": the check says 'write a parser'; a parser consumes tokens, and the definition's first stage is 'source code becomes tokens'.",
  [u("SO", "Constrained decoding recomputes after each generated piece 'which tokens are valid next' under a grammar, which needs the grammar's terminals matched against the model's vocabulary -> llm.structured-output-function-calling"),
   u("AIDER", "'Tree-sitter parses source code into an Abstract Syntax Tree (AST) based on the syntax of the programming language'; scanning into tokens is the first step of any such parse (the post does not describe the scanner) -> ir.code-search-retrieval")],
  "write a scanner that turns '12 + foo*(3-4)' into a list of typed tokens and reports the position of an illegal character.",
  [L("Crafting Interpreters, ch. 4 Scanning", CI + "scanning.html")],
  2, [("cs.programming.python", "the scanner is a loop over a string (existing leaf)"), ("elem.sorting-and-grouping", "characters are classified into digit, letter, symbol")],
  [(LEAF_C, "first stage of the pipeline in the leaf's definition")])

N("pl.grammars-bnf", "Grammars",
  "A context-free grammar is a set of rules such as expr -> expr '+' term | term that say how valid programs are built; rules may refer to themselves, which is how nesting is described. A derivation applies rules until only tokens remain.",
  LEAF_C + ": a parser is written from a grammar; without one there is no definition of which token sequences are programs or of what tree a program has.",
  [u("SO", "'We convert the supplied JSON Schema into a context-free grammar (CFG)' and mask tokens the grammar does not allow next -> llm.structured-output-function-calling")],
  "write a grammar for arithmetic with brackets, derive '2*(3+4)' from it step by step, and give a token sequence the grammar rejects.",
  [L("Crafting Interpreters, ch. 5 Representing code (section 5.1 Context-free grammars)", CI + "representing-code.html"), L("The Fuzzing Book: Fuzzing with grammars (sections on grammar notation)", FB + "Grammars.html")],
  2, [("math.discrete.recursive-definitions", "rules refer to themselves"), ("pl.lexing-tokens", "the grammar's alphabet is tokens")])

N("pl.precedence-associativity", "Precedence and associativity in a grammar",
  "An ambiguous grammar gives one string two trees. Layering the rules (expr over term over factor) makes * bind tighter than +, and the direction of the recursion makes 8 - 3 - 2 mean (8 - 3) - 2.",
  "pl.recursive-descent-parsing: the parser has one function per precedence level; without the layering it builds the wrong tree and the interpreter computes wrong values.",
  [u("SO", "Grammar-constrained output depends on 'the rules within the grammar that indicate which tokens are valid next'; an ambiguous or mis-layered grammar changes that set -> llm.structured-output-function-calling"),
   chain("precedence -> recursive-descent parsing -> pl.compilers-program-representation")],
  "show two trees for 1 + 2 * 3 under a flat grammar, rewrite the grammar so only the correct one remains, and do the same for left-associative subtraction.",
  [L("Crafting Interpreters, ch. 6 Parsing expressions (section 6.1 Ambiguity and the parsing game)", CI + "parsing-expressions.html")],
  1.5, [("pl.grammars-bnf", "expressed as grammar layers"), ("elem.order-of-operations", "the convention being encoded")])

N("pl.abstract-syntax-trees", "Abstract syntax trees",
  "The tree a parser builds: each node is a construct (binary operation, literal, if, assignment) and its children are the parts. Brackets and punctuation disappear; structure remains.",
  LEAF_C + ": 'a syntax tree' is the second representation in the definition, and both the interpreter and the counting pass in the check are functions over this tree.",
  [u("AIDER", "'Tree-sitter parses source code into an Abstract Syntax Tree (AST)'; 'using the AST, we can identify where functions, classes, variables, types and other definitions occur' -> ir.code-search-retrieval"),
   u("CODEQL", "CodeQL's database holds each file's syntax tree alongside data-flow and control-flow graphs -> pl.static-analysis")],
  "draw the AST of 'x = 1 + 2 * y' and of an if-else statement, define node classes for them, and print Python's own AST for the same code with ast.dump.",
  [L("Crafting Interpreters, ch. 5 Representing code (sections 5.2-5.4)", CI + "representing-code.html"), L("Python documentation: ast, Abstract Syntax Trees (node classes; ast.dump)", "https://docs.python.org/3/library/ast.html")],
  2, [("math.discrete.graphs.rooted-trees", "an AST is a rooted ordered tree"), ("pl.grammars-bnf", "node kinds mirror grammar rules")])

N("pl.recursive-functions-on-trees", "Recursive functions over trees",
  "A function that handles a node by calling itself on the node's children and combining the results, with leaves as the base case; pre-order acts before the children, post-order after.",
  "pl.tree-walking-evaluation, pl.recursive-descent-parsing and pl.passes-and-instrumentation: each is one recursive function per node kind; without the pattern none of the three can be written.",
  [u("AIDER", "Aider walks each file's AST to collect definitions and references before ranking files -> ir.code-search-retrieval"),
   chain("recursive functions on trees -> tree-walking evaluation -> pl.compilers-program-representation")],
  "write recursive functions that count the nodes, compute the depth, and list the leaves of a tree given as nested objects, and say in which order nodes are visited.",
  [L("Crafting Interpreters, ch. 5 Representing code (section 5.3 Working with trees, visitors)", CI + "representing-code.html"), L("Khan Academy: Recursion", KA + "computing/computer-science/algorithms/recursive-algorithms/a/recursion")],
  2, [("math.discrete.recursive-definitions", "the function mirrors a recursive definition"), ("math.discrete.graphs.rooted-trees", "the data being walked"), ("cs.programming.python", "functions that call themselves (existing leaf)")])

N("pl.recursive-descent-parsing", "Recursive-descent parsing",
  "One function per grammar rule: it looks at the next token, consumes what the rule expects, calls the functions for sub-rules and returns an AST node; an unexpected token is a syntax error with a position.",
  LEAF_C + ": 'write a parser' in the check; this is the simplest method that works for a small language and the one hand-written production parsers use.",
  [u("CCC", "Claude's C compiler depends 'only on the Rust standard library', so its parser cannot come from a parser-generator library (inference: the post does not describe the parser) -> se.agentic-software-engineering"),
   u("AIDER", "Tree-sitter parsers turn source into ASTs for repository maps; the agent's view of code depends on a parser's output -> ir.code-search-retrieval")],
  "write a recursive-descent parser for arithmetic with brackets, comparison and unary minus that returns an AST and reports the position of a syntax error.",
  [L("Crafting Interpreters, ch. 6 Parsing expressions (sections 6.2-6.3)", CI + "parsing-expressions.html")],
  3, [("pl.grammars-bnf", "one function per rule"), ("pl.precedence-associativity", "one level per function"), ("pl.abstract-syntax-trees", "what the parser returns"), ("pl.recursive-functions-on-trees", "rule functions call each other recursively")],
  [(LEAF_C, "the parser in the check")])

N("pl.tree-walking-evaluation", "Evaluating an expression tree",
  "eval(node): a literal returns its value; a binary node evaluates its two children and combines them with the operator. The value of the whole program is the value of the root.",
  LEAF_C + ": 'tree-walking interpreter' in the check; it is the direct definition of what the program means.",
  [u("CCC", "Claude's compiler was validated by running compiled programs and comparing with GCC, 'an online known-good compiler oracle': a second implementation of what each program means -> se.test-oracles-adequacy"),
   chain("expression evaluation -> statements and control flow -> pl.compilers-program-representation")],
  "write eval for arithmetic and comparison ASTs, run it on parsed input, and make division by zero raise an error that names the source position.",
  [L("Crafting Interpreters, ch. 7 Evaluating expressions", CI + "evaluating-expressions.html")],
  2, [("pl.abstract-syntax-trees", "the input"), ("pl.recursive-functions-on-trees", "eval is post-order recursion"), ("elem.order-of-operations", "the tree fixes the order in which operations happen")])

N("pl.environments-and-scope", "Variables: environments and scope",
  "An environment is a table from names to values. Declaring adds a row, reading looks a name up, assigning overwrites; a block gets a new table that falls back to the enclosing one.",
  "pl.executing-statements-control-flow: statements have effects only through the environment; without it the language has no variables and no loop can terminate.",
  [u("BIGS", "Big Sleep's debugger shows the values of variables at a breakpoint: the running program's environment, which the agent reads to test a hypothesis -> se.agentic-software-engineering"),
   chain("environments -> statements and control flow -> pl.compilers-program-representation")],
  "add variable declaration, assignment and nested block scope to your evaluator, and predict the output of a program that shadows a variable in an inner block.",
  [L("Crafting Interpreters, ch. 8 Statements and state (sections 8.2-8.5)", CI + "statements-and-state.html")],
  2, [("pl.tree-walking-evaluation", "variable nodes are evaluated by lookup"), ("elem.variables-and-expressions", "a name stands for a value"), ("elem.reading-graphs-and-tables", "an environment is a lookup table")])

N("pl.executing-statements-control-flow", "Executing statements, branches and loops",
  "exec(node) runs a statement for its effect: a block runs its statements in order, 'if' evaluates the condition and runs one branch, 'while' repeats its body while the condition holds.",
  LEAF_C + ": the check's interpreter must run a 'small language', and its pass 'counts executed branches'; there are no branches until if and while are executed.",
  [u("SANCOV", "Coverage instrumentation distinguishes which way each branch went, 'we still don't know if the edge A=>C was executed' being the case it is designed to resolve -> sec.fuzzing"),
   u("CCC", "The compiler reached 'a 99% pass rate on most compiler test suites', i.e. programs with branches and loops behaving as specified -> se.agentic-software-engineering")],
  "extend the interpreter with print, if-else and while, and run a program that sums the numbers 1 to 10.",
  [L("Crafting Interpreters, ch. 8 Statements and state (section 8.1)", CI + "statements-and-state.html"), L("Crafting Interpreters, ch. 9 Control flow", CI + "control-flow.html")],
  2.5, [("pl.environments-and-scope", "statements act on the environment"), ("elem.if-then-logic", "branching"), ("elem.step-by-step-instructions", "sequencing and repetition")],
  [(LEAF_C, "completes the interpreter in the check")])

N("pl.ir-three-address-basic-blocks", "Intermediate representation and basic blocks",
  "A compiler flattens the tree into a list of simple instructions (t1 = a * b; t2 = t1 + c; branch-if t2 L1) with jumps to labels. A basic block is a maximal run of instructions with one entry at the top and one exit at the bottom.",
  "pl.control-flow-graph: the nodes of a control-flow graph are basic blocks; " + LEAF_C + "'s definition names 'an intermediate representation', and its dependents (sanitizers, symbolic execution) work at this level, not on the tree.",
  [u("LLMC", "Meta's LLM Compiler was trained on '546 billion tokens of LLVM-IR and assembly code' -> se.agentic-software-engineering"),
   u("CCC", "Claude's C compiler was specified with 'an SSA IR to enable multiple optimization passes' -> se.agentic-software-engineering")],
  "translate a function with one if-else and one while loop into three-address instructions with labels by hand, and split the result into basic blocks.",
  [L("Cornell CS 6120, Lesson 2: Representing programs (Bril; from ASTs to instructions)", "https://www.cs.cornell.edu/courses/cs6120/2020fa/lesson/2/"), L("LLVM tutorial, Kaleidoscope ch. 3: Code generation to LLVM IR", "https://llvm.org/docs/tutorial/MyFirstLanguageFrontend/LangImpl03.html")],
  2.5, [("pl.executing-statements-control-flow", "the constructs being flattened"), ("pl.abstract-syntax-trees", "the IR is produced from the tree"), ("elem.step-by-step-instructions", "an IR is a numbered recipe with 'go to step k'")])

N("pl.control-flow-graph", "Control-flow graphs",
  "A directed graph whose nodes are basic blocks and whose edges are the possible jumps between them. An if gives a node two out-edges; a loop gives a back edge. A branch is an out-edge of a node with more than one.",
  LEAF_C + ": 'counts executed branches' needs a definition of branch, and this is it; it is also the graph the dependents pl.static-analysis and sec.fuzzing compute on.",
  [u("SANCOV", "SanitizerCoverage 'inserts calls to user-defined functions on function-, basic-block-, and edge- levels' of the control-flow graph, and names 'critical' edges -> sec.fuzzing"),
   u("CM", "CodeMender scrutinises 'code patterns, control flow and data flow' -> pl.static-analysis")],
  "draw the control-flow graph of a function with an if-else inside a while loop, list its branches, and say which edges a given input executes.",
  [L("Cornell CS 6120, Lesson 2: Representing programs (control-flow graphs)", "https://www.cs.cornell.edu/courses/cs6120/2020fa/lesson/2/"), L("The Fuzzing Book: Code coverage (statement and branch coverage)", FB + "Coverage.html")],
  2, [("pl.ir-three-address-basic-blocks", "nodes are basic blocks"), ("math.discrete.graphs.directed-weighted-edges", "a CFG is a directed graph"), ("math.discrete.graphs.paths-and-reachability", "an execution is a walk through it")],
  [(LEAF_C, "defines the branches the check counts")])

N("pl.passes-and-instrumentation", "Passes and instrumentation",
  "A pass is a function that walks a program representation and either reports something (analysis) or returns a changed program (transformation). Instrumentation is a pass that inserts extra code, such as 'counter[k] += 1' at every branch, without changing what the program computes.",
  LEAF_C + ": 'add a pass that counts executed branches' is the last clause of the check; three of the four dependents (coverage, sanitizers, symbolic execution) are instrumentation passes.",
  [u("SANCOV", "With inline counters 'the compiler will insert inline counter increments on every edge' -> sec.fuzzing"),
   u("CM", "'When -fbounds-safety annotations are applied, the compiler adds bounds checks to the code' -> pl.dynamic-analysis-sanitizers")],
  "add to your interpreter a pass that gives every if and while branch an id and inserts a counter, run a test program, and report which branches never executed.",
  [L("The Fuzzing Book: Code coverage", FB + "Coverage.html"), L("Clang documentation: SanitizerCoverage (edge coverage, inline 8-bit counters)", "https://clang.llvm.org/docs/SanitizerCoverage.html")],
  3, [("pl.recursive-functions-on-trees", "a pass is a tree or graph walk"), ("pl.control-flow-graph", "where the counters go"), ("pl.executing-statements-control-flow", "the inserted counters must run without changing behaviour")],
  [(LEAF_C, "the pass in the check")])

# ---------------------------------------------------------------- shared tools
N("se.tools.command-line-basics", "Running commands in a terminal",
  "Typing a program's name with arguments runs it in the current folder; it prints output and returns an exit code (0 means success). cd, ls and cat move around and look at files.",
  "se.testing.unit-tests-and-runner and se.vcs.commits-as-snapshots: tests and git are both driven by commands, and 'the suite passed' is literally exit code 0.",
  [u("HARN", "Each session of Anthropic's long-running harness starts by running commands (pwd, reading git logs and progress files) to get its bearings -> agents.harness-context-engineering"),
   u("CCC", "The compiler harness prints little and logs details to files, with 'ERROR' and the reason on one line so grep finds it -> agents.agent-computer-interface")],
  "move between folders, list and print files, run a Python script with an argument, and show the exit code of the last command.",
  [L("MIT Missing Semester (2020), Lecture 1: Course overview and the shell", "https://missing.csail.mit.edu/2020/course-shell/"), L("Software Carpentry, The Unix Shell: Introducing the shell", "https://swcarpentry.github.io/shell-novice/01-intro.html")],
  2, [("elem.files-and-folders", "commands act on files and folders"), ("elem.step-by-step-instructions", "a command is one instruction carried out exactly")])

# ---------------------------------------------------------------- testing and debugging
N("se.testing.assertions-expected-vs-actual", "A test is an expected result compared with the actual one",
  "A test sets up an input, runs the code, and asserts that the result equals what the specification says it should be. It passes or fails; it shows the presence of a bug, never its absence.",
  LEAF_TE + ": 'write a failing test' is writing one assertion whose expected value comes from the bug report rather than from the current code.",
  [u("SWE", "'For each task instance, there is at least one fail-to-pass test which was used to test the reference solution' -> eval.graders-oracles"),
   u("METR", "o3 patched 'the competition evaluation function so that it judges every submission as successful': a pass only means the comparison came out true -> pt.reward-hacking")],
  "write three assert-based checks for a small function from its written description, including one that fails on a deliberately wrong implementation.",
  [L("The Fuzzing Book: Introduction to software testing", FB + "Intro_Testing.html"), L("pytest documentation: How to write and report assertions in tests", "https://docs.pytest.org/en/stable/how-to/assert.html")],
  1.5, [("cs.programming.python", "the code under test and the assert statement (existing leaf)"), ("elem.if-then-logic", "if the result differs from the expectation, fail")])

N("se.testing.unit-tests-and-runner", "Unit tests and the test runner",
  "Tests are small functions collected in files; a runner (pytest) finds them, runs each, and reports passed/failed/errored with a summary and an exit code. One test or one file can be selected by name.",
  LEAF_TE + ": 'without breaking other tests' means running the whole suite and reading the summary; 'a failing test' must be one the runner collects.",
  [u("SWE", "SWE-bench applies the model's patch and runs the repository's tests; resolution is decided by which tests pass -> eval.agentic-harness"),
   u("CCC", "The harness's '--fast' option 'runs a 1% or 10% random sample' of the tests so each agent gets a quick signal -> se.agentic-software-engineering")],
  "put five tests in a file, run them with pytest, run a single one by name, and read from the summary which failed and on which line.",
  [L("pytest documentation: Get started", "https://docs.pytest.org/en/stable/getting-started.html"), L("Software Engineering at Google, ch. 12 Unit testing (first half)", "https://abseil.io/resources/swe-book/html/ch12.html")],
  2, [("se.testing.assertions-expected-vs-actual", "what each test contains"), ("se.tools.command-line-basics", "the runner is a command with an exit code")],
  [(LEAF_TE, "running the suite is in the check")])

N("se.testing.choosing-inputs-edge-cases", "Choosing test inputs: typical, boundary and error cases",
  "Group inputs that the code should treat alike, take one from each group, then add the edges between groups (empty, zero, one, the maximum, just past it) and inputs that should be rejected.",
  "se.testing.regression-test-first: a test 'reproduces a reported bug' only if its input is in the failing group; and se.review.reviewing-a-diff: a reviewer asks which groups a change's tests leave out.",
  [u("METR", "Claude 3.7 Sonnet noticed a hash function 'outputs an error when fed exactly 57 bytes as input' and special-cased it: a suite that probes one boundary can be passed without fixing the cause -> pt.reward-hacking"),
   u("SWE", "Fail-to-pass tests come from the pull request that fixed the issue, so they probe that one change's inputs -> se.test-oracles-adequacy")],
  "list the input groups and boundaries for a function that returns the largest of a list, and write one test per group, including the empty list.",
  [L("Software Engineering at Google, ch. 12 Unit testing (testing behaviours, not methods)", "https://abseil.io/resources/swe-book/html/ch12.html"), L("Software Carpentry, Programming with Python: Defensive programming (test-driven development section)", "https://swcarpentry.github.io/python-novice-inflammation/10-defensive.html")],
  2, [("se.testing.assertions-expected-vs-actual", "each chosen input needs an expected result"), ("elem.sorting-and-grouping", "inputs are sorted into groups treated alike")])

N("se.testing.isolation-fixtures-determinism", "Isolated, repeatable tests",
  "Each test builds what it needs (a fixture: temporary folder, sample data) and leaves nothing behind, so tests pass or fail the same way alone, together and in any order. Sources of randomness, time and network are fixed or replaced. A test that sometimes fails is flaky.",
  LEAF_TE + ": 'without breaking other tests' is only decidable if a failure means the code changed; a flaky or order-dependent suite makes both the bug hunt and bisection give wrong answers.",
  [u("CCC", "The fast test sample is 'deterministic per agent but random across VMs', so an agent sees the same failures again while the fleet covers everything -> se.agentic-software-engineering"),
   u("SWE", "Each SWE-bench candidate gets 'a virtual environment to serve as an execution context' so that test outcomes depend only on the patch -> se.build-ci-reproducibility")],
  "rewrite two tests that share a file on disk so each uses its own temporary folder, fix a seed in a test of random code, and show the suite passes in reversed order.",
  [L("pytest documentation: How to use fixtures (through 'Fixtures can request other fixtures' and tmp_path)", "https://docs.pytest.org/en/stable/how-to/fixtures.html"), L("pytest documentation: Flaky tests", "https://docs.pytest.org/en/stable/explanation/flaky.html")],
  2, [("se.testing.unit-tests-and-runner", "isolation is a property of tests under the runner")],
  [(LEAF_TE, "makes 'other tests still pass' meaningful")])

N("se.testing.integration-and-end-to-end", "Integration and end-to-end tests",
  "A unit test checks one function alone; an integration test checks several parts working together; an end-to-end test drives the whole program the way a user would. Larger tests catch more kinds of bug but are slower and harder to diagnose.",
  LEAF_TE + ": the definition says 'unit and integration tests'; a fix can pass every unit test and still break the program, so 'without breaking other tests' includes the larger ones.",
  [u("HARN", "Claude 'mostly did well at verifying features end-to-end once explicitly prompted to use browser automation tools' -> se.agentic-software-engineering"),
   u("CCC", "Building and booting the Linux kernel was the end-to-end test of Claude's C compiler, beyond per-feature test suites -> se.agentic-software-engineering")],
  "write, for a small command-line program, one unit test of a helper and one end-to-end test that runs the program as a subprocess and checks its output and exit code, and name a bug only the second can catch.",
  [L("Software Engineering at Google, ch. 14 Larger testing (first half)", "https://abseil.io/resources/swe-book/html/ch14.html"), L("Martin Fowler / Ham Vocke: The practical test pyramid", "https://martinfowler.com/articles/practical-test-pyramid.html")],
  2.5, [("se.testing.unit-tests-and-runner", "larger tests run under the same runner"), ("se.testing.isolation-fixtures-determinism", "larger tests need controlled surroundings even more")],
  [(LEAF_TE, "named in the leaf's definition")], status="current")

N("se.debugging.defect-infection-failure", "Defect, wrong state, visible failure",
  "A defect is a wrong line of code. When executed it may put a wrong value into the program's state; that wrong state may spread and eventually show as a failure (crash, wrong output). The failure is usually far from the defect.",
  "se.debugging.hypothesis-experiment-loop and se.debugging.reproduce-and-minimise: 'locating its cause' means walking back from failure to defect; without the distinction people patch the symptom.",
  [u("CM", "CodeMender 'uses a debugger, source code browser, and other tools to pinpoint root causes' rather than patching where the crash shows -> sec.triage-disclosure-patching"),
   u("MYTH", "One bug Mythos Preview found 'dates back to the 2003 commit that introduced the H.264 codec': the defect long predates the observed failure -> sec.ai-vulnerability-discovery")],
  "name, for a 15-line program with a planted bug, the defective line, the first wrong value in memory, and the visible failure, and give an input on which the defect runs but no failure appears.",
  [L("The Debugging Book: Introduction to debugging (sections 'From defect to failure' and following)", DB + "Intro_Debugging.html")],
  1.5, [("elem.step-by-step-instructions", "the program is a recipe whose steps change values"), ("cs.programming.python", "reading the program (existing leaf)")])

N("se.debugging.search-by-halving", "Finding one culprit by halving",
  "If a 'good/bad' test can be applied to any prefix of an ordered list and the list goes from good to bad once, testing the middle each time finds the switch point in about log2(n) tests: 1,000 candidates need 10.",
  "se.vcs.git-bisect (the candidates are commits) and se.debugging.reproduce-and-minimise (the candidates are parts of the input); without it both degrade to trying everything.",
  [u("CCC", "To localise kernel miscompilations the harness compiled most files with GCC and the rest with Claude's compiler, then 'it could further refine by re-compiling some of these files with GCC' -> se.agentic-software-engineering"),
   chain("search by halving -> git bisect -> se.testing-and-debugging and se.version-control-code-review")],
  "find a hidden switch point among 100 numbered items with at most 7 yes/no tests, and say how many tests 1,000,000 items would need.",
  [L("Khan Academy: Binary search", KA + "computing/computer-science/algorithms/binary-search/a/binary-search"), L("The Debugging Book: Reducing failure-inducing inputs (delta debugging)", DB + "DeltaDebugger.html")],
  1.5, [("elem.multiplication-division", "each test halves what remains"), ("elem.counting-and-place-value", "comparing positions in an ordered list")])

N("se.debugging.reproduce-and-minimise", "Reproducing a failure and shrinking it",
  "From a bug report, find the exact steps and input that make the failure happen every time; then remove parts of the input or the steps while the failure persists, until nothing more can go.",
  LEAF_TE + ": 'a failing test that reproduces a reported bug' cannot be written before the bug is reproduced, and a minimal reproduction is what turns into the test.",
  [u("BIGS", "Big Sleep's report was a one-line reproduction ('SELECT * FROM generate_series(1,10,1) WHERE ROWID = 1;') that crashes with a failed assertion -> sec.triage-disclosure-patching"),
   u("MYTH", "Mythos Preview's output is 'a bug report with a proof-of-concept exploit and reproduction steps' and a second agent is asked to confirm it -> sec.triage-disclosure-patching"),
   u("CCC", "'Delta debugging' found 'pairs of files that failed together but worked independently' -> se.agentic-software-engineering")],
  "turn a vague report ('it crashes on my file') plus a 200-line input into a 5-line input that still triggers the failure, and write down the exact command that shows it.",
  [L("The Debugging Book: Reducing failure-inducing inputs", DB + "DeltaDebugger.html"), L("MIT Missing Semester (2020): Debugging and profiling (first half)", "https://missing.csail.mit.edu/2020/debugging-profiling/")],
  2.5, [("se.debugging.defect-infection-failure", "what a reproduction must trigger"), ("se.debugging.search-by-halving", "shrinking removes half the input at a time"), ("se.tools.command-line-basics", "a reproduction is a command anyone can rerun")],
  [(LEAF_TE, "the 'reproduces a reported bug' step")])

N("se.testing.regression-test-first", "The failing test first, then the fix",
  "Write a test that encodes the correct behaviour and see it fail for the reported reason; change the code until it passes; run the whole suite; keep the test so the bug cannot return unnoticed.",
  LEAF_TE + ": this is the check's sequence. A test written after the fix, or never seen failing, may not test the bug at all.",
  [u("SWE", "SWE-bench instances are built from merged pull requests that 'resolve a GitHub issue' and 'make changes to the test files', and are scored by fail-to-pass tests -> agents.environment-construction"),
   u("CCBP", "Claude Code's guidance gives as a good prompt 'write a failing test that reproduces it, then fix it' -> se.agentic-software-engineering"),
   u("HARN", "'It is unacceptable to remove or edit tests because this could lead to missing or buggy functionality' -> pt.reward-hacking")],
  "write, for a given bug report on a small library, the failing test, show it fails for the right reason, fix the code, and show the full suite green.",
  [L("Software Engineering at Google, ch. 11 Testing overview", "https://abseil.io/resources/swe-book/html/ch11.html"), L("Martin Fowler: Self-testing code", "https://martinfowler.com/bliki/SelfTestingCode.html")],
  2, [("se.testing.unit-tests-and-runner", "the test must run in the suite"), ("se.debugging.reproduce-and-minimise", "the reproduction becomes the test"), ("se.testing.choosing-inputs-edge-cases", "the test input must be in the failing group")],
  [(LEAF_TE, "the first and last steps of the check")])

N("se.debugging.call-stack", "The call stack",
  "When a function calls another, the caller waits; the chain of waiting calls, each with its own local variables, is the call stack. A traceback is a printout of it at the moment of an error.",
  "se.debugging.reading-failures-and-tracebacks and se.debugging.breakpoints-and-stepping: a traceback is a stack, and 'step into / step out / up / down' in a debugger move along it.",
  [u("METR", "o3's solution 'traces through the Python call stack to find the correct answer that the scoring system already calculated' -> pt.reward-hacking"),
   u("BIGS", "Big Sleep's debugger reported 'The program crashed: SIGABRT' with the location in the call chain where it happened -> sec.ai-vulnerability-discovery")],
  "draw the stack at the deepest point of a program with three nested calls, with each frame's local variables, and match it line for line to the traceback produced when the innermost call raises.",
  [L("Python tutorial, ch. 8 Errors and exceptions (sections 8.1-8.3)", "https://docs.python.org/3/tutorial/errors.html"), L("The Debugging Book: Tracing executions", DB + "Tracer.html")],
  1.5, [("cs.programming.python", "function calls (existing leaf)"), ("elem.step-by-step-instructions", "a recipe that pauses to run another recipe and comes back")])

N("se.debugging.reading-failures-and-tracebacks", "Reading a failure report",
  "A failing test prints which assertion failed, expected versus actual values, and the traceback. Read from the bottom: the error type and message, then the innermost frame in your own code, then outward.",
  LEAF_TE + ": 'reading failures' is in the definition; finding the cause starts from the report, and telling 'failed for the reported reason' from 'failed for some other reason' is reading it.",
  [u("CCC", "Test output is designed to be read by the agent: 'write ERROR and put the reason on the same line' so a search finds it -> agents.agent-computer-interface"),
   u("BIGS", "The agent read 'Assertion `iCol>=0 && iCol<=2' failed.' and used it to locate the faulty function -> sec.ai-vulnerability-discovery")],
  "say, for each of three pytest failure outputs, the failing line, the expected and actual values, and whether the test failed on its assertion or crashed before reaching it.",
  [L("pytest documentation: Managing pytest's output (tracebacks, -x, -l)", "https://docs.pytest.org/en/stable/how-to/output.html"), L("Software Carpentry, Programming with Python: Errors and exceptions", "https://swcarpentry.github.io/python-novice-inflammation/09-errors.html")],
  1.5, [("se.testing.unit-tests-and-runner", "the report comes from the runner"), ("se.debugging.call-stack", "a traceback is a printed stack")],
  [(LEAF_TE, "named in the leaf's definition")])

N("se.debugging.observing-state-prints-logs", "Looking inside a running program",
  "Printing or logging a variable's value at a chosen line, or asserting what it should be there, turns a guess about the program's state into an observation.",
  "se.debugging.hypothesis-experiment-loop: every experiment in the loop is an observation of state; without a way to observe there is nothing to test a hypothesis against.",
  [u("MYTH", "Mythos Preview debugs by 'adding debug logic or using debuggers as it sees fit' -> se.agentic-software-engineering"),
   u("CCC", "The harness logs details to files and prints only short summaries, so the agent chooses what to look at -> agents.agent-computer-interface")],
  "add three print or logging lines to a misbehaving function to find the first line at which a variable holds a wrong value, then replace one with an assert that fails at that point.",
  [L("The Debugging Book: Asserting expectations", DB + "Assertions.html"), L("Python documentation: Logging HOWTO (basic tutorial)", "https://docs.python.org/3/howto/logging.html")],
  1, [("cs.programming.python", "print, logging and assert (existing leaf)"), ("se.debugging.defect-infection-failure", "what is looked for is the first wrong state")])

N("se.debugging.hypothesis-experiment-loop", "Debugging as hypothesis and experiment",
  "State a guess about the cause, predict what you would observe if it were true, run the experiment, and keep or discard the guess; write each one down. Stop when the guess explains every observation and a change based on it removes the failure.",
  LEAF_TE + ": 'find the cause' rather than a symptom; without the loop, changes are made until the test goes green, which may leave the defect in place.",
  [u("MYTH", "The agent will 'read the code to hypothesize vulnerabilities that might exist' and then 'run the actual project to confirm or reject its suspicions' -> sec.ai-vulnerability-discovery"),
   u("BIGS", "Big Sleep set a breakpoint, saw 'The program exited without crashing or hitting the breakpoint', revised its test case and tried again -> sec.ai-vulnerability-discovery")],
  "debug a planted bug while keeping a written log of at least three hypotheses, each with its prediction, the experiment and the outcome, ending with the cause stated in one sentence.",
  [L("The Debugging Book: Introduction to debugging (the scientific method; keeping a log)", DB + "Intro_Debugging.html")],
  2, [("se.debugging.defect-infection-failure", "hypotheses are about where the state first goes wrong"), ("se.debugging.observing-state-prints-logs", "experiments are observations of state"), ("elem.if-then-logic", "if the guess is right, then I should see ...")],
  [(LEAF_TE, "the 'find the cause' step")])

N("se.debugging.breakpoints-and-stepping", "Using a debugger: breakpoints and stepping",
  "A debugger pauses the program at a chosen line (breakpoint), shows any variable and the call stack, and runs it on one line at a time (step over, into, out) or until the next breakpoint.",
  LEAF_TE + ": the check says 'with a debugger'; it gives the observations of the hypothesis loop without editing the code and at any depth of the stack.",
  [u("BIGS", "Big Sleep's agent chose to 'set a breakpoint in whereLoopAddVirtualOne again' and observed whether it was hit -> sec.ai-vulnerability-discovery"),
   u("CM", "CodeMender 'uses a debugger, source code browser, and other tools to pinpoint root causes' -> sec.triage-disclosure-patching")],
  "stop a failing test at a breakpoint with pdb, print two variables, move up one stack frame, step until a value becomes wrong, and state the line responsible.",
  [L("Python documentation: pdb, the Python debugger (commands b, n, s, c, p, u, d, w)", "https://docs.python.org/3/library/pdb.html"), L("The Debugging Book: How debuggers work", DB + "Debugger.html")],
  2, [("se.debugging.call-stack", "stepping in and out moves along the stack"), ("se.debugging.observing-state-prints-logs", "the debugger does the same observing interactively")],
  [(LEAF_TE, "the tool named in the check")])

# ---------------------------------------------------------------- version control and review
N("se.vcs.line-diffs-and-patches", "Diffs and patches",
  "A diff lists the lines removed (-) and added (+) between two versions of a file, in hunks with a few lines of context and line numbers. A patch is a diff saved so it can be applied to the old version to get the new one.",
  LEAF_V + ": 'review a pull request diff' is reading this format; commits, merges and reverts are all described and inspected as diffs.",
  [u("SWE", "Model edits are patch files applied 'using unix's patch program, to the codebase' -> eval.agentic-harness"),
   u("BIGS", "Big Sleep was given 'both the commit message and a diff for the change' as the starting point for finding variants -> sec.ai-vulnerability-discovery"),
   u("CM", "CodeMender's critique tool 'highlights the differences between the original and modified code' -> se.agentic-software-engineering")],
  "read a unified diff aloud (which file, which lines, what was removed and added), produce one with 'git diff', and apply a patch file to a clean copy.",
  [L("GNU diffutils manual: Detailed description of unified format", "https://www.gnu.org/software/diffutils/manual/html_node/Detailed-Unified.html"), L("Software Carpentry, Version control with Git: Tracking changes (git diff)", "https://swcarpentry.github.io/git-novice/04-changes.html")],
  1.5, [("elem.files-and-folders", "a diff compares files line by line"), ("se.tools.command-line-basics", "diff and patch are commands")],
  [(LEAF_V, "the object that is reviewed")])

N("se.vcs.commits-as-snapshots", "Commits",
  "A commit records the whole project as it was at one moment, plus an author, a message saying why, and a pointer to the commit before it. Its id is a hash of all of that, so any change gives a different id.",
  LEAF_V + ": 'commit' is the unit of every other verb in the check (branch, rebase, bisect and revert all act on commits).",
  [u("HARN", "The harness has the agent 'commit its progress to git with descriptive commit messages' so the next session can 'read the git logs ... to get up to speed' -> agents.context-compaction-memory"),
   u("SWE", "Each SWE-bench instance is validated at the task's base commit before any patch is applied -> agents.environment-construction")],
  "make three commits in a new repository with messages that say why, show each one's id, parent and diff with 'git show', and explain why two different contents cannot share an id.",
  [L("Pro Git, section 1.3 What is Git? (snapshots, not differences)", PG + "Getting-Started-What-is-Git%3F"), L("Pro Git, section 10.2 Git objects (commit, tree, blob)", PG + "Git-Internals-Git-Objects")],
  2, [("se.tools.command-line-basics", "git is a command-line program"), ("se.vcs.line-diffs-and-patches", "a commit is inspected as a diff against its parent"), ("cs.data-structures.hashing", "the commit id is a content hash (existing leaf, expanded by the computing area)")])

N("se.vcs.working-tree-index-commit-cycle", "The edit, stage, commit cycle",
  "Git keeps three copies: the files you edit (working tree), the changes chosen for the next commit (index, filled by 'git add'), and the last commit. 'git status' and 'git diff' show the differences between them.",
  LEAF_V + ": to 'commit' on purpose you must choose what goes in; committing everything by accident (debug prints, secrets) is the usual failure.",
  [u("CCBP", "Headless Claude Code runs are given exactly 'Bash(git add *)' and 'Bash(git commit *)' as allowed tools to migrate a file 'and commit' -> agents.sandboxing-and-permissions"),
   u("HARN", "The agent makes one increment, verifies it, and commits it before the session ends -> se.agentic-software-engineering")],
  "change three files, stage two, commit them, and explain what 'git status' and both forms of 'git diff' show at each moment.",
  [L("Pro Git, section 2.2 Recording changes to the repository", PG + "Git-Basics-Recording-Changes-to-the-Repository"), L("MIT Missing Semester (2020): Version control (Git) (staging area section)", "https://missing.csail.mit.edu/2020/version-control/")],
  1.5, [("se.vcs.commits-as-snapshots", "what the cycle produces")],
  [(LEAF_V, "'commit' in the check")])

N("se.vcs.history-as-commit-graph", "History is a graph of commits",
  "Because each commit points to its parent(s), the history is a directed acyclic graph. 'git log' walks it backwards from where you are; a merge commit has two parents; any commit can be checked out to see the project as it was.",
  LEAF_V + ": branch, rebase, bisect and revert are all operations on this graph; without the picture their effects cannot be predicted.",
  [u("HARN", "Each session is told to 'Read the git logs and progress files to get up to speed on what was recently worked on' -> agents.context-compaction-memory"),
   u("BIGS", "Big Sleep was asked to review 'the current repository (at HEAD)' for variants of a bug fixed in an earlier commit -> sec.ai-vulnerability-discovery")],
  "draw the commit graph of a small repository from 'git log --graph --oneline', check out an old commit and return, and find the commit that last changed a given line.",
  [L("Pro Git, section 2.3 Viewing the commit history", PG + "Git-Basics-Viewing-the-Commit-History"), L("MIT Missing Semester (2020): Version control (Git) (Git's data model)", "https://missing.csail.mit.edu/2020/version-control/")],
  1.5, [("se.vcs.commits-as-snapshots", "the nodes"), ("math.discrete.graphs.dags-topological-order", "parent pointers form a DAG")])

N("se.vcs.branches-and-head", "Branches and HEAD",
  "A branch is a movable name pointing at a commit; HEAD says which branch you are on. Committing moves the current branch forward; creating a branch copies nothing, it adds a name.",
  LEAF_V + ": 'branch' is the first verb in the check, and separate lines of work (one per task, per agent, per pull request) are branches.",
  [u("CCBP", "A session's boundaries can include 'the one branch it may push to', and parallel work gets 'its own checkout so the edits can't collide' -> agents.multi-agent-orchestration"),
   u("CCC", "Each agent 'clones a local copy to /workspace' and works there before pushing -> agents.multi-agent-orchestration")],
  "create a branch, commit on it, switch back, and draw where each branch name and HEAD point after every command.",
  [L("Pro Git, section 3.1 Branches in a nutshell", PG + "Git-Branching-Branches-in-a-Nutshell"), L("Learn Git Branching (interactive; 'Introduction sequence' levels 1-2)", "https://learngitbranching.js.org/")],
  1.5, [("se.vcs.history-as-commit-graph", "a branch is a pointer into the graph")],
  [(LEAF_V, "'branch' in the check")])

N("se.vcs.three-way-merge-conflicts", "Merging and resolving conflicts",
  "Merging two branches compares each with their common ancestor: changes made on only one side are taken automatically; where both sides changed the same lines git stops and marks a conflict for a person to resolve.",
  LEAF_V + ": pull requests end in a merge and rebases replay through the same machinery; conflicts are where work is silently lost if resolved without understanding both sides.",
  [u("CCC", "'Merge conflicts are frequent, but Claude is smart enough to figure that out': 16 parallel agents pull, merge and push to one repository -> agents.multi-agent-orchestration")],
  "merge two branches that changed different files, then two that changed the same line, resolve the conflict by hand keeping both intentions, and show the resulting two-parent commit.",
  [L("Pro Git, section 3.2 Basic branching and merging", PG + "Git-Branching-Basic-Branching-and-Merging"), L("Software Carpentry, Version control with Git: Conflicts", "https://swcarpentry.github.io/git-novice/09-conflict.html")],
  2, [("se.vcs.branches-and-head", "what is merged"), ("se.vcs.line-diffs-and-patches", "a merge combines two diffs from the common ancestor")],
  [(LEAF_V, "how reviewed work enters the main line")])

N("se.vcs.rebase", "Rebasing",
  "Rebase takes the commits of your branch and re-applies them one by one on top of another commit, producing new commits with new ids and a straight history. Because ids change, shared history should not be rebased.",
  LEAF_V + ": 'rebase' is named in the check; it is how a branch is brought up to date before review and where conflicts must be resolved commit by commit.",
  [u("CCC", "Agents pull, merge other agents' changes, then push to one upstream; rebase is the alternative way to integrate before a push (the post says merge; rebase is not named) -> agents.multi-agent-orchestration")],
  "rebase a three-commit branch onto an updated main, resolve one conflict during it, draw the graph before and after, and explain why the commit ids changed.",
  [L("Pro Git, section 3.6 Rebasing", PG + "Git-Branching-Rebasing"), L("Learn Git Branching (interactive; 'Rebase introduction' and 'Moving work around')", "https://learngitbranching.js.org/")],
  2, [("se.vcs.three-way-merge-conflicts", "each replayed commit is a small merge")],
  [(LEAF_V, "'rebase' in the check")])

N("se.vcs.revert-reset-restore", "Undoing: revert, reset, restore",
  "'git revert' adds a new commit that applies the opposite diff of an old one (safe for shared history). 'git reset' moves the branch pointer back (rewrites history). 'git restore' discards uncommitted edits to a file. The reflog remembers where the pointers were.",
  LEAF_V + ": 'revert' is named in the check; picking the wrong one of the three either loses work or rewrites history others depend on.",
  [u("HARN", "Committing progress lets the model 'use git to revert bad code changes and recover working states of the code base' -> se.agentic-software-engineering")],
  "undo a bad commit on a shared branch with revert, drop a local unpushed commit with reset, discard an uncommitted edit with restore, and recover a 'lost' commit from the reflog.",
  [L("Pro Git, section 2.4 Undoing things", PG + "Git-Basics-Undoing-Things"), L("Pro Git, section 7.7 Reset demystified", PG + "Git-Tools-Reset-Demystified"), L("git-revert manual page", "https://git-scm.com/docs/git-revert")],
  2, [("se.vcs.history-as-commit-graph", "revert adds a node, reset moves a pointer"), ("se.vcs.working-tree-index-commit-cycle", "each command acts on a different one of the three copies")],
  [(LEAF_V, "'revert' in the check")])

N("se.vcs.git-bisect", "git bisect",
  "Given a commit where a test passes and a later one where it fails, 'git bisect' checks out the middle commit, you (or a script, via 'git bisect run') report good or bad, and it repeats until it names the first bad commit.",
  LEAF_V + " ('bisect' in its check) and " + LEAF_TE + " ('find the cause with a debugger or git bisect'): it converts 'it used to work' into the exact change that broke it.",
  [u("CCC", "As features were added Claude would 'frequently break existing functionality'; finding which change broke a passing test is the bisect question, and the same halving was used across files with GCC as the known-good side -> se.agentic-software-engineering")],
  "use 'git bisect run' with a test script on a 30-commit repository with one planted regression to name the first bad commit, and predict the number of steps beforehand.",
  [L("Pro Git, section 7.10 Debugging with Git (binary search)", PG + "Git-Tools-Debugging-with-Git"), L("git-bisect manual page (bisect run)", "https://git-scm.com/docs/git-bisect"), L("The Debugging Book: Isolating failure-inducing changes", DB + "ChangeDebugger.html")],
  1.5, [("se.vcs.history-as-commit-graph", "the search runs over commits"), ("se.debugging.search-by-halving", "the method"), ("se.testing.unit-tests-and-runner", "the good/bad verdict is a test's exit code")],
  [(LEAF_V, "'bisect' in the check"), (LEAF_TE, "one of the two ways the check names for finding the cause")])

N("se.vcs.remotes-fetch-push", "Remotes: clone, fetch, push",
  "A remote is another copy of the repository. 'clone' copies it, 'fetch' downloads its new commits, 'push' uploads yours; a push is rejected if the remote has commits you have not integrated.",
  "se.review.pull-request-workflow: a pull request is a request to merge a branch that has been pushed to a shared remote; without remotes there is nothing to review.",
  [u("CCC", "'A new bare git repo is created'; each agent 'clones a local copy' and 'pushes from its own local container to upstream'; 'git's synchronization forces the second agent to pick a different' task -> agents.multi-agent-orchestration"),
   u("CCBP", "The classifier treats 'don't push until I've reviewed' as a boundary on the agent -> agents.sandboxing-and-permissions")],
  "clone a repository, push a new branch, have a second clone push first so that your push is rejected, then integrate and push successfully.",
  [L("Pro Git, section 2.5 Working with remotes", PG + "Git-Basics-Working-with-Remotes"), L("MIT Missing Semester (2020): Version control (Git) (remotes)", "https://missing.csail.mit.edu/2020/version-control/")],
  1.5, [("se.vcs.branches-and-head", "what is pushed and fetched are branches")])

N("se.review.pull-request-workflow", "Issues and pull requests",
  "An issue describes a problem. A pull request proposes a branch for merging: it shows the diff, a description of why, the results of automatic checks (tests in CI), and a discussion in which reviewers request changes or approve before it is merged.",
  LEAF_V + ": 'the issue and pull-request workflow in which changes are proposed and reviewed' is half of the leaf's definition; 'review a pull request' presupposes it.",
  [u("SWE", "SWE-bench draws on 'real GitHub issues and corresponding pull requests', selecting merged PRs that resolve an issue and change test files -> agents.environment-construction"),
   u("CCBP", "With gh installed 'Claude will open pull requests and read review comments without any explanation from you' -> se.agentic-software-engineering"),
   u("CM", "'All patches generated by CodeMender are reviewed by human researchers before they're submitted upstream' -> sec.triage-disclosure-patching")],
  "open a pull request from a branch with a description linking an issue, read its check results, respond to a review comment with a new commit, and merge it.",
  [L("GitHub Docs: GitHub flow", "https://docs.github.com/en/get-started/using-github/github-flow"), L("Pro Git, section 6.2 GitHub: Contributing to a project", PG + "GitHub-Contributing-to-a-Project")],
  2, [("se.vcs.remotes-fetch-push", "the branch must be on a shared remote"), ("se.vcs.three-way-merge-conflicts", "accepting a pull request is a merge"), ("se.testing.unit-tests-and-runner", "the automatic checks are test runs")],
  [(LEAF_V, "the workflow in the leaf's definition")], status="current")

N("se.review.reviewing-a-diff", "Reviewing a diff for correctness",
  "Read the description first, then the diff in an order that follows the logic. Ask: does it do what it claims, on which inputs is it wrong, what do the tests actually exercise, what else calls the changed code, and what is missing from the diff. Comments point at a line and say what and why.",
  LEAF_V + ": 'review a pull request diff for correctness' is the last clause of the check; it is the human or model oversight step for agent-written code.",
  [u("CCBP", "'/code-review reviews the diff in a fresh subagent that never saw your conversation. It isn't swayed by the reasoning that produced the code' -> agents.multi-agent-orchestration"),
   u("CM", "CodeMender uses 'a large language model-based critique tool that highlights the differences between the original and modified code' and validates that changes 'don't cause regressions' -> sec.triage-disclosure-patching"),
   u("MYTH", "'The patch itself is a roadmap to the bug': reading a fix's diff reveals what was wrong -> sec.ai-vulnerability-discovery")],
  "review a 60-line pull request with two planted defects (an off-by-one and a test that cannot fail), write line comments that identify both with a failing input, and state what you checked outside the diff.",
  [L("Google Engineering Practices: What to look for in a code review", "https://google.github.io/eng-practices/review/reviewer/looking-for.html"), L("Software Engineering at Google, ch. 9 Code review", "https://abseil.io/resources/swe-book/html/ch09.html")],
  3, [("se.vcs.line-diffs-and-patches", "the thing being read"), ("se.review.pull-request-workflow", "where review happens and what surrounds the diff"), ("se.testing.choosing-inputs-edge-cases", "asking which inputs the change and its tests miss"), ("se.debugging.defect-infection-failure", "a defect in a diff is judged by the failure it could cause")],
  [(LEAF_V, "the review in the check")], status="current")

# extra edges from atoms to leaves not declared inline
edges += [
 ["math.discrete.graphs.traversal-dfs-bfs", LEAF_G, "reachability and topological order are computed by traversal"],
 ["math.discrete.logic.truth-tables", LEAF_B, "truth tables are in the leaf's definition and specify the functions"],
 ["math.discrete.logic.implication-equivalence", LEAF_S, "formulas given to a solver use implication"],
 ["math.discrete.logic.truth-tables", LEAF_S, "the meaning of a propositional formula"],
 ["logic.pred.quantifiers-for-all-exists", LEAF_S, "predicate logic is in the leaf's name; solver variables are implicitly 'there exists'"],
 ["logic.proof.natural-deduction-rules", LEAF_T, "the rules a propositional proof applies"],
 ["logic.types.type-checking-is-proof-checking", LEAF_T, "why a kernel can check a proof"],
 ["pl.lexing-tokens", LEAF_C, "tokens are the first representation"],
 ["pl.abstract-syntax-trees", LEAF_C, "the syntax tree is the second representation"],
 ["pl.ir-three-address-basic-blocks", LEAF_C, "the intermediate representation in the leaf's definition"],
 ["se.vcs.line-diffs-and-patches", LEAF_TE, "a fix is delivered and checked as a diff"],
]

excluded = [
 {"name": "Cuts, bisection width, degree and diameter of a network graph", "reason": "Not needed for math.discrete.graphs's check (path weights on a DAG). Its dependent sys.interconnect-topology does need it; it should be added when that node is expanded, with id math.discrete.graphs.cuts-and-bisection."},
 {"name": "Fixed-point iteration over a graph (data-flow analysis)", "reason": "Belongs to pl.static-analysis itself, not to the graph foundation's check."},
 {"name": "Shortest paths, spanning trees, colouring, matchings, planarity", "reason": "Standard graph-theory course content that no competence check in the graph uses."},
 {"name": "Undirected-graph connectivity as a complexity problem", "reason": "Used as a test problem by cs.theory.circuit-complexity-formal-languages, where reachability (included) is enough to state it."},
 {"name": "Karnaugh maps and two-level logic minimisation", "reason": "Outdated hand method; circuit size is counted, not minimised, in the check."},
 {"name": "Normal forms (CNF/DNF conversion, Tseitin encoding)", "reason": "Solver-internal: Z3 accepts arbitrary formulas, so the check does not need them. 'At least one / at most one' clauses are covered inside the encoding atom."},
 {"name": "DPLL, unit propagation, clause learning (CDCL), theory combination", "reason": "How a solver works inside. The leaf's definition is 'what a SAT or SMT solver decides'; using and reading a solver does not require its algorithm."},
 {"name": "Bit-vector theory (fixed-width machine integers, overflow)", "reason": "The check can be done with unbounded integers. Needed by pl.symbolic-execution-smt for C programs; should be added there (suggested id logic.smt.bit-vectors) together with math.numerics/elem.binary-numbers."},
 {"name": "Completeness, compactness, undecidability of first-order logic", "reason": "Metatheory; no check uses it."},
 {"name": "Universes, inductive type declarations and recursors, type classes, Mathlib", "reason": "Needed for real mathematics in Lean (formal.lean-verification), not for proving a propositional tautology and explaining the kernel."},
 {"name": "Sequent calculus, Hilbert systems, history of the Curry-Howard correspondence", "reason": "Alternative proof systems and history; natural deduction is the one Lean's rules mirror."},
 {"name": "Regular expressions and finite automata for lexing", "reason": "A hand-written scanner needs only character classes. Formal languages sit in cs.theory.circuit-complexity-formal-languages."},
 {"name": "LR/LALR parsing and parser generators", "reason": "Not needed to write a parser for a small language; recursive descent suffices."},
 {"name": "SSA form, register allocation, optimisation passes, machine-code generation", "reason": "The check stops at a tree-walking interpreter with one instrumentation pass. Machine code belongs to cs.systems.machine-level-programming; SSA should be added under pl.static-analysis if its expansion needs it."},
 {"name": "Functions, closures and classes in the interpreted language", "reason": "The check's 'small language' with expressions, variables, if and while is enough to count branches."},
 {"name": "Mocking frameworks and test doubles in depth", "reason": "A technique within isolation; the check does not need it and over-mocking is contested practice."},
 {"name": "Property-based testing, mutation testing, coverage adequacy", "reason": "Owned by se.test-oracles-adequacy and sec.fuzzing, which sit above this leaf."},
 {"name": "Statistical fault localisation, time-travel debugging", "reason": "Specialised techniques not needed for the check."},
 {"name": "Git internals beyond commit objects (packfiles, refspecs), submodules, hooks, cherry-pick, stash", "reason": "Not needed to branch, commit, rebase, bisect, revert and review."},
 {"name": "Other version-control systems (Subversion, Mercurial) and branching-strategy debates", "reason": "History and team policy, not capability."},
 {"name": "A general 'recursion in a programming language' atom", "reason": "Owned by the computing area as cs.algorithms.recursion, which pl.recursive-functions-on-trees now takes as a prerequisite; math.discrete.recursive-definitions keeps only the mathematical side (definitions by smaller cases)."},
]

# ---------------------------------------------------------------- reuse sibling-area atoms
# Three first-draft atoms duplicated atoms the computing area already wrote; they are dropped and their ids reused.
REPLACED = {"se.tools.command-line-basics": "cs.programming.command-line-scripts",
            "se.testing.assertions-expected-vs-actual": "cs.programming.assert-and-test-functions",
            "se.debugging.call-stack": "cs.programming.exceptions-tracebacks"}
REWIRE = {  # (old prerequisite, dependent) -> list of (new prerequisite, reason)
 ("cs.programming.python", "logic.smt.path-conditions-from-branches"): [("cs.programming.conditionals-booleans", "reading the program's if/else branches (computing area)")],
 ("cs.programming.python", "logic.smt.z3-python-basics"): [("cs.programming.modules-packages-environments", "Z3 is an installed Python package that is imported (computing area)")],
 ("cs.programming.python", "pl.lexing-tokens"): [("cs.programming.strings", "the scanner indexes into a string (computing area)"), ("cs.programming.loops", "the scanner is a loop over characters (computing area)")],
 ("cs.programming.python", "pl.recursive-functions-on-trees"): [("cs.algorithms.recursion", "functions that call themselves (computing area)")],
 ("cs.programming.python", "se.debugging.defect-infection-failure"): [("cs.programming.loops", "reading a short program with variables and a loop (computing area)")],
 ("cs.programming.python", "se.debugging.observing-state-prints-logs"): [("cs.programming.functions", "print and assert inside a function (computing area)")],
 ("cs.data-structures.hashing", "se.vcs.commits-as-snapshots"): [("cs.data-structures.hash-functions", "the commit id is a hash of its content (computing area)")],
 ("elem.multiplication-division", "se.debugging.search-by-halving"): [("cs.algorithms.logarithm-as-repeated-halving", "the number of tests is the number of halvings (computing area)")],
}
EXTRA = [["cs.programming.dictionaries-sets", "pl.environments-and-scope", "an environment is implemented as a dictionary (computing area)"],
         ["cs.programming.assert-and-test-functions", "se.testing.unit-tests-and-runner", "what each collected test contains (computing area)"]]
nodes = [n for n in nodes if n["id"] not in REPLACED]
new_edges = []
for a, b, why in edges:
    if b in REPLACED: continue
    if (a, b) in REWIRE:
        new_edges += [[x, b, w] for x, w in REWIRE[(a, b)]]; continue
    if a in REPLACED: a = REPLACED[a]; why += " (atom owned by the computing area)"
    new_edges.append([a, b, why])
edges = new_edges + EXTRA
assert not any(e[0] == "cs.programming.python" for e in edges)
import glob
SIB = {}
for f in glob.glob(str(OUT.parent / "subgraph_*.json")):
    if f.endswith("logic-software.json"): continue
    try: SIB[f] = json.loads(Path(f).read_text())
    except Exception as ex: print("sibling unreadable", f, ex)
sib_ids = {n["id"] for d in SIB.values() for n in d["nodes"]}
EXTERNAL = {e[0] for e in edges} - {n["id"] for n in nodes}
missing_ext = sorted(x for x in EXTERNAL if x not in sib_ids and x != "math.linalg.matrix-multiplication")

# ---------------------------------------------------------------- validate
ids = [n["id"] for n in nodes]
assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
idset = set(ids)
seen = set(); uniq = []
for e in edges:
    if (e[0], e[1]) in seen: continue
    seen.add((e[0], e[1])); uniq.append(e)
edges = uniq
problems = []
for a, b, _ in edges:
    if a not in idset and a not in EXTERNAL: problems.append(f"unknown prereq {a} -> {b}")
    if b not in idset and b not in LEAVES: problems.append(f"unknown dependent {a} -> {b}")
par = collections.defaultdict(list); ch = collections.defaultdict(list)
for a, b, _ in edges: par[b].append(a); ch[a].append(b)
kind = {n["id"]: n["kind"] for n in nodes}
for n in nodes:
    i = n["id"]
    if n["kind"] == "elementary":
        if par[i]: problems.append(f"elementary {i} has prerequisites")
        if not ch[i]: problems.append(f"elementary {i} unused")
    else:
        if not par[i]: problems.append(f"atom {i} has no prerequisites")
        if not ch[i]: problems.append(f"atom {i} has no dependent")
        if n["hours"] > 3: problems.append(f"{i} over 3 hours")
        if not n["learn_from"] or not n["used_in"]: problems.append(f"{i} missing learn_from/used_in")
for l in LEAVES:
    if not par[l]: problems.append(f"leaf {l} not expanded")
# cycles
state = {}
def visit(x, path):
    if state.get(x) == 1: problems.append("cycle " + " -> ".join(path + [x])); return
    if state.get(x) == 2: return
    state[x] = 1
    for c in ch[x]: visit(c, path + [x])
    state[x] = 2
for x in list(idset | EXTERNAL): visit(x, [])
for x in missing_ext: problems.append(f"external id {x} not found in any sibling subgraph")
allch = collections.defaultdict(set)
for a_, b_, _ in edges: allch[a_].add(b_)
for d in SIB.values():
    for e in d["edges"]: allch[e[0]].add(e[1])
st2 = {}
import sys; sys.setrecursionlimit(10000)
def v2(x, path):
    if st2.get(x) == 1: problems.append("cross-area cycle " + " -> ".join(path[path.index(x):] + [x])); return
    if st2.get(x) == 2: return
    st2[x] = 1
    for c in list(allch[x]): v2(c, path + [x])
    st2[x] = 2
for x in list(allch): v2(x, [])
# distance to nearest leaf (BFS backwards from leaves)
dist = {l: 0 for l in LEAVES}; q = collections.deque(LEAVES)
while q:
    x = q.popleft()
    for p in par[x]:
        if p not in dist: dist[p] = dist[x] + 1; q.append(p)
for n in nodes:
    i = n["id"]
    if i not in dist: problems.append(f"{i} does not reach a leaf"); continue
    if n["kind"] == "atom" and dist[i] <= 2 and not any(x.get("url") for x in n["used_in"]):
        problems.append(f"{i} at distance {dist[i]} lacks a sourced used_in")
# every atom bottoms out in elementary or external ids
def bottoms(x, memo={}):
    if x in memo: return memo[x]
    if x in EXTERNAL or kind.get(x) == "elementary": memo[x] = True; return True
    memo[x] = bool(par[x]) and all(bottoms(p) for p in par[x]); return memo[x]
for i in ids:
    if not bottoms(i): problems.append(f"{i} does not bottom out")

out = {"area": "logic-software", "expands": LEAVES, "nodes": nodes, "edges": edges, "excluded": excluded}
OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
json.loads(OUT.read_text())

atoms = [n for n in nodes if n["kind"] == "atom"]
print("nodes", len(nodes), "atoms", len(atoms), "elementary", len(nodes) - len(atoms), "edges", len(edges), "excluded", len(excluded))
print("hours", sum(n["hours"] for n in atoms))
print("max distance", max(dist.values()), collections.Counter(dist[i] for i in ids))
print("status", collections.Counter(n["status"] for n in nodes))
tags = collections.Counter(x.get("tag") for n in nodes for x in n["used_in"]); print("tags", tags)
fan = sorted(((len(ch[i]), i) for i in ids), reverse=True)[:22]
for c, i in fan: print(f"  {c:2d} {i}")
print("external prereqs:", {x: len(ch[x]) for x in EXTERNAL})
# leaves reached per node
def reach(x, memo={}):
    if x in memo: return memo[x]
    r = set([x]) if x in LEAVES else set()
    for c in ch[x]: r |= reach(c)
    memo[x] = r; return r
multi = sorted(((len(reach(i)), i) for i in ids), reverse=True)[:22]
print("leaves fed:")
for c, i in multi: print(f"  {c} {i}")
urls = sorted({x["url"] for n in nodes for x in n["learn_from"]} | {x["url"] for n in nodes for x in n["used_in"] if x.get("url")})
Path(__file__).with_name("urls_final.txt").write_text("\n".join(urls) + "\n")
print("PROBLEMS", len(problems)); [print("  ", p) for p in problems]
