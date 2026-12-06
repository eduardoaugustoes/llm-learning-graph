"""Builds subgraph_computing.json (Atoms brief). Run: python3 build_computing.py"""
import json, collections
from pathlib import Path

OUT = Path("~/llm-learning-graph/research_notes/Atoms/subgraph_computing.json")
LEAVES = ["cs.programming.python", "cs.algorithms-complexity", "cs.data-structures.hashing",
          "cs.text.unicode-utf8", "math.numerics.floating-point"]
EXTERNAL = {"math.calculus.exponentials-logarithms", "math.discrete.graphs"}  # existing leaves of other areas

P, A, D, T, M = "cs.programming.", "cs.algorithms.", "cs.data-structures.", "cs.text.", "math.numerics."

SRC = {
 "A1": ("Stanford CS336 Assignment 1 (Basics) handout, sections 2 (BPE tokenizer) and 3-4 (model, loss)", 2026,
        "https://github.com/stanford-cs336/assignment1-basics/blob/main/cs336_assignment1_basics.pdf", "fetched"),
 "A1R": ("Stanford CS336 assignment1-basics repository README", 2026,
         "https://github.com/stanford-cs336/assignment1-basics", "fetched"),
 "MINBPE": ("minbpe (Karpathy): minimal byte-level BPE", 2024, "https://github.com/karpathy/minbpe", "fetched"),
 "CACHE": ("Claude API docs: Prompt caching", 2026,
           "https://platform.claude.com/docs/en/build-with-claude/prompt-caching", "fetched"),
 "POST": ("Anthropic: A postmortem of three recent issues", 2025,
          "https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues", "fetched"),
 "DSV3": ("DeepSeek-V3 Technical Report", 2024, "https://arxiv.org/html/2412.19437v2", "fetched"),
 "LLAMA3": ("The Llama 3 Herd of Models", 2024, "https://arxiv.org/html/2407.21783", "fetched"),
 "NEMO": ("NVIDIA NeMo Curator docs: Deduplication", 2026,
          "https://docs.nvidia.com/nemo/curator/latest/curate-text/process-data/deduplication.md", "fetched"),
 "MSWE": ("mini-swe-agent (SWE-agent team) README", 2025, "https://github.com/SWE-agent/mini-swe-agent", "fetched"),
 "METR": ("METR: Recent Frontier Models Are Reward Hacking", 2025,
          "https://metr.org/blog/2025-06-05-recent-reward-hacking/", "fetched"),
 "FINEWEB": ("The FineWeb Datasets (Penedo et al.)", 2024, "https://arxiv.org/html/2406.17557v2", "fetched"),
 "MERRILL": ("The Expressive Power of Transformers with Chain of Thought (Merrill & Sabharwal)", 2024,
             "https://arxiv.org/abs/2310.07923", "fetched"),
 "LI": ("Chain of Thought Empowers Transformers to Solve Inherently Serial Problems (Li et al.)", 2024,
        "https://arxiv.org/abs/2402.12875", "fetched"),
 "VLLM": ("Hybrid Models as First-Class Citizens in vLLM (PyTorch blog)", 2025,
          "https://pytorch.org/blog/hybrid-models-as-first-class-citizens-in-vllm/", "fetched"),
 "INSPECT": ("Inspect docs: Datasets", 2026, "https://inspect.aisi.org.uk/datasets.html", "fetched"),
 "DELETANG": ("Language Modeling Is Compression (Deletang et al.)", 2023, "https://arxiv.org/abs/2309.10668", "fetched"),
 "AMP": ("PyTorch docs: Automatic Mixed Precision (torch.amp)", 2026, "https://docs.pytorch.org/docs/stable/amp.html", "fetched"),
 "FP8": ("FP8 Formats for Deep Learning (Micikevicius et al.)", 2022, "https://arxiv.org/abs/2209.05433", "fetched"),
 "GPTOSS": ("gpt-oss-120b & gpt-oss-20b Model Card", 2025, "https://arxiv.org/html/2508.10925v1", "fetched"),
 "MAI": ("MAI-Thinking-1: Building a Hill-Climbing Machine (Microsoft AI), sec. 2.4.3, 3.2.3, B.1", 2026,
         "https://microsoft.ai/pdf/mai-thinking-1.pdf", "fetched"),
 "COX": ("Regular Expression Matching with a Trigram Index, or How Google Code Search Worked (Russ Cox)", 2012,
         "https://swtch.com/~rsc/regexp/regexp4.html", "fetched"),
 "SB": ("Sutton & Barto, Reinforcement Learning: An Introduction, 2nd ed., ch. 4 Dynamic Programming", 2018,
        "http://incompleteideas.net/book/the-book-2nd.html", "memory"),
 "AZ": ("Mastering Chess and Shogi by Self-Play with a General RL Algorithm (AlphaZero)", 2017,
        "https://arxiv.org/abs/1712.01815", "memory"),
 "CHIN": ("Training Compute-Optimal Large Language Models (Hoffmann et al.), sec. 3.3", 2022,
          "https://arxiv.org/abs/2203.15556", "memory"),
}

NODES, EDGES = [], []

def U(claim, key):
    t, y, u, tag = SRC[key]
    return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag}

def N(id, name, definition, necessity, used, check, learn, hours, needs, kind="atom", status="stable-foundation", note=""):
    NODES.append({"id": id, "name": name, "kind": kind, "definition": definition, "necessity": necessity,
                  "used_in": used, "competence_check": check,
                  "learn_from": [{"title": t, "url": u} for t, u in learn],
                  "hours": hours, "status": status, "status_note": note})
    for pre, why in needs:
        EDGES.append([pre, id, why])

def E(id, name, definition, check, learn, hours=2, note=""):
    N(id, name, definition, "Bottom layer: needed by the atoms listed in the edges; has no prerequisites.",
      [], check, learn, hours, [], kind="elementary", note=note)

MIF = "https://www.mathsisfun.com/"
KA = "https://www.khanacademy.org/"
PY = "https://docs.python.org/3/"
OCW6 = "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/"
OCW18 = "https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/resources/"
CS50P = "https://cs50.harvard.edu/python/weeks/"

# ---------------------------------------------------------------- elementary
E("elem.counting-and-place-value", "Counting and place value",
  "Counting objects one by one, comparing which number is bigger, and reading a number by the value of each digit's position (ones, tens, hundreds).",
  "You can count the items in a row starting from 0 or from 1, say which of two numbers is larger, and say what the 4 in 4,307 is worth.",
  [("Math is Fun: Place Value", MIF + "place-value.html"), ("Khan Academy: Arithmetic (place value units)", KA + "math/arithmetic")])
E("elem.addition-subtraction", "Addition and subtraction",
  "Putting quantities together and taking them apart, including adding a long list of numbers.",
  "You can add 1 + 2 + 3 + ... + 10 and find how far apart 0.30 and 0.25 are.",
  [("Khan Academy: Arithmetic (addition and subtraction units)", KA + "math/arithmetic")])
E("elem.multiplication-division", "Multiplication, division and remainders",
  "Repeated addition and fair sharing, including the remainder left over after dividing whole numbers.",
  "You can work out 12 x 12, share 17 sweets among 5 children and say what is left over, and halve 64 until you reach 1.",
  [("Math is Fun: Division and Remainders", MIF + "numbers/division-remainder.html"), ("Khan Academy: Arithmetic (multiplication and division units)", KA + "math/arithmetic")])
E("elem.negative-numbers", "Negative numbers",
  "Numbers below zero on the number line, and adding and subtracting with them.",
  "You can place -3 on a number line and compute 2 - 5 and -3 + 7.",
  [("Math is Fun: Positive and Negative Integers", MIF + "positive-negative-integers.html")], 1)
E("elem.fractions-ratios-percentages", "Fractions, ratios and percentages",
  "Parts of a whole written as a/b, as a ratio or out of 100, and comparing them.",
  "You can say which is bigger, 1/8 or 1/16, write 1/4 as 25 %, and express an error of 2 on a value of 200 as 1 %.",
  [("Math is Fun: Fractions", MIF + "fractions.html"), ("Khan Academy: 5th and 6th grade fractions and ratios", KA + "math/cc-sixth-grade-math")])
E("elem.decimals-and-rounding", "Decimals and rounding",
  "Writing parts of a whole with digits after the point, and rounding to a chosen number of digits.",
  "You can round 3.14159 to 3 digits, and explain why 1/3 cannot be written exactly with finitely many decimal digits.",
  [("Math is Fun: Rounding Numbers", MIF + "rounding-numbers.html"), ("Khan Academy: 5th grade decimals", KA + "math/cc-fifth-grade-math")])
E("elem.powers-and-roots", "Powers and roots",
  "Repeated multiplication written as a base and an exponent (2 x 2 x 2 = 2^3), and undoing it.",
  "You can list the powers of 2 up to 2^10 = 1024, compute 10^3, and say that 2^-1 means one half.",
  [("Math is Fun: Exponents", MIF + "exponent.html")])
E("elem.order-of-operations", "Order of operations",
  "The agreed order for evaluating an expression: brackets, powers, multiply/divide, add/subtract.",
  "You can evaluate 2 + 3 x 4 and (2 + 3) x 4 and explain why they differ.",
  [("Math is Fun: Order of Operations", MIF + "operation-order-pemdas.html")], 1)
E("elem.variables-and-expressions", "Variables and expressions",
  "A letter or name that stands for a number, and formulas built from such names.",
  "You can evaluate n x (n - 1) / 2 for n = 10 and write 'twice a number plus one' as an expression.",
  [("Math is Fun: Introduction to Algebra", MIF + "algebra/introduction.html")])
E("elem.coordinate-plane", "The coordinate plane",
  "Locating a point by two numbers, across and up, and reading points off a grid.",
  "You can plot (2, 3) and (4, 6) on squared paper and read the coordinates of a marked point.",
  [("Math is Fun: Cartesian Coordinates", MIF + "data/cartesian-coordinates.html")], 1)
E("elem.functions-as-rules", "Functions as rules (input -> output)",
  "A rule that turns each input into exactly one output, like a machine: put a number in, get a number out.",
  "You can fill in the output column for the rule 'double it and add 1', and say why the same input always gives the same output.",
  [("Math is Fun: What is a Function", MIF + "sets/function.html")], 1)
E("elem.reading-graphs-and-tables", "Reading graphs and tables",
  "Finding a value in a table by its row and column, and reading values off a bar or line chart.",
  "You can look up a value in a table with row and column headings and say which bar in a chart is tallest and by how much.",
  [("Math is Fun: Bar Graphs", MIF + "data/bar-graphs.html")], 1)
E("elem.patterns-and-sequences", "Patterns and sequences",
  "Lists of numbers that follow a rule (add 3 each time, double each time) and continuing them.",
  "You can continue 1, 2, 4, 8, ... and 1, 3, 6, 10, ... and state the rule for each.",
  [("Math is Fun: Sequences", MIF + "algebra/sequences-series.html")], 1)
E("elem.sorting-and-grouping", "Sorting and grouping",
  "Putting things in order (smallest to largest, alphabetical) and into groups that share a property.",
  "You can sort ten cards by number, and split a pile of cards into groups by suit.",
  [("Khan Academy: Intro to algorithms (a guessing game)", KA + "computing/computer-science/algorithms/intro-to-algorithms/a/a-guessing-game")], 1)
E("elem.chance-and-likelihood", "Chance and likelihood",
  "How likely something is, as a number between 0 (never) and 1 (always): favourable outcomes divided by all outcomes.",
  "You can give the chance of rolling a 6, and the chance that two dice show the same number.",
  [("Math is Fun: Probability", MIF + "data/probability.html")])
E("elem.if-then-logic", "If-then rules and true/false",
  "Statements that are either true or false, combined with and/or/not, and rules of the form 'if this is true, do that'.",
  "You can follow a rule such as 'if the number is even, halve it, otherwise add one' and decide whether 'x > 3 and x < 5' is true for x = 4.",
  [("Khan Academy: Intro to JS programming (logic and if statements unit)", KA + "computing/computer-programming/programming")], 1)
E("elem.step-by-step-instructions", "Following step-by-step instructions",
  "Carrying out a list of exact steps in order, including 'repeat' and 'go back to step 2', as in a recipe.",
  "You can follow a written recipe of ten steps with a repeat in it and produce the same result as someone else following it.",
  [("Scratch: Getting Started tutorial", "https://scratch.mit.edu/projects/editor/?tutorial=getStarted")], 1)
E("elem.binary-numbers", "Binary numbers",
  "Writing numbers with only the digits 0 and 1, where each position is worth twice the one to its right.",
  "You can write 13 in binary (1101), read 10110 as 22, and count from 0 to 15 in binary.",
  [("Math is Fun: Binary Number System", MIF + "binary-number-system.html"),
   ("Khan Academy: Number systems introduction (video)", KA + "math/algebra-home/alg-intro-to-algebra/algebra-alternate-number-bases/v/number-systems-introduction")])
E("elem.estimation-and-orders-of-magnitude", "Estimation and orders of magnitude",
  "Rounding to the nearest power of ten to judge roughly how big something is: thousands, millions, billions.",
  "You can say roughly how many seconds are in a day (about 10^5) and that a billion is a thousand millions.",
  [("Math is Fun: Estimation", MIF + "numbers/estimation.html")], 1)
E("elem.files-and-folders", "Files and folders on a computer",
  "A file is a named piece of stored data; folders hold files and other folders; a path says where a file is.",
  "You can create a folder, save a text file in it, find it again, and read out its path.",
  [("Missing Semester (MIT), lecture 1: the shell (navigating paths)", "https://missing.csail.mit.edu/2020/course-shell/")], 1,
  note="New elem id: none of the shared elementary ids covers where a program and its data live on disk.")

# ---------------------------------------------------------------- programming
N(P+"running-a-program", "A program is text that the computer runs line by line",
  "A Python program is a text file of statements; the interpreter executes them in order and print() shows results; the interactive prompt runs one statement at a time.",
  "cs.programming.python: no check can be started without being able to write a file and run it. Feeds values-variables-types and command-line-scripts.",
  [U("Assignment code is run with `uv run <python_file_path>`.", "A1R")],
  "You can write a three-line file hello.py, run it, change one line and predict the new output before running it again.",
  [("The Python Tutorial, ch. 2 Using the Python Interpreter", PY + "tutorial/interpreter.html"), ("CS50P Week 0: Functions, Variables", CS50P + "0/")],
  1, [("elem.step-by-step-instructions", "a program is a list of steps executed in order"),
      ("elem.files-and-folders", "the program is a file you must save and find")])

N(P+"values-variables-types", "Values, variables and types",
  "Integers, floats, strings and booleans; a variable is a name bound to a value by assignment; arithmetic expressions and operator precedence.",
  "cs.programming.python: counting n-grams, keeping scores and computing entropy all store and update named values.",
  [U("The handout teaches code points through `ord('牛')` and `chr()`, which return and take plain int and str values.", "A1")],
  "You can predict the value and type of each name after a ten-line sequence of assignments mixing int, float and str.",
  [("The Python Tutorial, 3.1 Using Python as a Calculator", PY + "tutorial/introduction.html"), ("CS50P Week 0: Functions, Variables", CS50P + "0/")],
  2, [(P+"running-a-program", "you need to run statements to see values"),
      ("elem.variables-and-expressions", "a variable is a name standing for a value"),
      ("elem.order-of-operations", "expressions are evaluated in precedence order")])

N(P+"conditionals-booleans", "Conditionals and boolean expressions",
  "Comparisons give True or False; and/or/not combine them; if/elif/else chooses which block runs.",
  "cs.programming.python: the B4 check applies a filter function to each record, which is a boolean test per row.",
  [U("FineWeb keeps only documents whose English language score is at least 0.65 - a threshold test applied per record.", "FINEWEB")],
  "You can write a function keep(record) with three conditions and state, for five given records, which are kept.",
  [("The Python Tutorial, 4.1 if Statements", PY + "tutorial/controlflow.html"), ("CS50P Week 1: Conditionals", CS50P + "1/")],
  1.5, [(P+"values-variables-types", "conditions compare values"), ("elem.if-then-logic", "if/else is an if-then rule")])

N(P+"loops", "Loops and accumulation",
  "for repeats a block once per item of a sequence, while repeats until a condition fails; an accumulator variable gathers a count, sum or maximum across iterations.",
  "cs.programming.python: 'calls a function per row' and 'counts character n-grams' are loops with an accumulator.",
  [U("A coding agent 'just appends to the messages' at every step of its loop until the task ends.", "MSWE")],
  "You can loop over the characters of a string and return the count of vowels and the position of the last one.",
  [("The Python Tutorial, 4.2-4.5 for, range, break, else", PY + "tutorial/controlflow.html"), ("CS50P Week 2: Loops", CS50P + "2/")],
  2, [(P+"conditionals-booleans", "a loop stops or branches on a condition"),
      ("elem.patterns-and-sequences", "a loop walks a sequence item by item"),
      ("elem.counting-and-place-value", "accumulators count and index")])

N(P+"functions", "Functions: parameters, return values and scope",
  "def packages steps under a name with inputs (parameters) and an output (return); names created inside are local to the call.",
  "cs.programming.python: every check asks for 'a program with functions'; solvers, scorers and filters are functions passed around.",
  [U("Inspect's record_to_sample is a user-written function that takes a record dict and returns a Sample.", "INSPECT")],
  "You can split a 30-line script into three functions with arguments and return values so that no function reads a global variable.",
  [("The Python Tutorial, 4.8-4.9 Defining Functions", PY + "tutorial/controlflow.html"), ("CS50P Week 0: Functions, Variables", CS50P + "0/")],
  2, [(P+"values-variables-types", "arguments and return values are values bound to names"),
      ("elem.functions-as-rules", "a function is an input-to-output rule")])

N(P+"strings", "Strings: indexing, slicing, split, join, formatting",
  "A str is an immutable sequence of characters; you index and slice it, split it into pieces, join pieces, and build output with f-strings.",
  "cs.programming.python: reading a text file and counting character n-grams is slicing a string; parsing a subprocess's output is split and strip.",
  [U("The handout pre-tokenises text with a regex and represents each piece as a sequence of bytes before counting pairs.", "A1")],
  "You can take a line 'name, score' and return the name stripped of spaces and the score as a number, and list all 3-character slices of a word.",
  [("The Python Tutorial, 3.1.2 Text", PY + "tutorial/introduction.html"), ("Python docs: Text Sequence Type - str (methods)", PY + "library/stdtypes.html")],
  2, [(P+"values-variables-types", "a string is a value type"), ("elem.counting-and-place-value", "characters are addressed by position counted from 0")])

N(P+"lists-indexing-slicing", "Lists: indexing, slicing, append, iteration",
  "A list is an ordered, changeable sequence addressed by integer position from 0; slices take sub-ranges; append grows it; list comprehensions build one from another.",
  "cs.programming.python: rows of a dataset, token ids and results are lists; an off-by-one in an index is the commonest bug in the checks.",
  [U("A BPE merge replaces every adjacent pair (A, B) in a sequence with a new token AB - list scanning and rebuilding.", "A1")],
  "You can write merge(ids, pair, new_id) that replaces every adjacent occurrence of pair in a list of ints, and test it on [1,2,1,2,3].",
  [("The Python Tutorial, 3.1.3 Lists and 5.1 More on Lists", PY + "tutorial/datastructures.html")],
  2, [(P+"loops", "lists are processed by loops"), ("elem.counting-and-place-value", "zero-based positions and lengths")])

N(P+"dictionaries-sets", "Dictionaries and sets: counting and membership by key",
  "A dict maps keys to values with fast lookup; a set stores distinct keys; the idiom counts[key] = counts.get(key, 0) + 1 tallies anything.",
  "cs.programming.python: the B2 check 'counts byte-pair frequencies with a dictionary'; JSON records are dicts.",
  [U("The handout represents pre-token counts as dict[tuple[bytes, ...], int] and the vocabulary as dict[int, bytes].", "A1")],
  "You can count how often each adjacent pair occurs in a list of ints with a dict keyed by tuples and return the most frequent pair.",
  [("The Python Tutorial, 5.4 Sets and 5.5 Dictionaries", PY + "tutorial/datastructures.html"), ("Python docs: collections.Counter", PY + "library/collections.html")],
  2, [(P+"lists-indexing-slicing", "dicts are built by looping over lists"),
      ("elem.reading-graphs-and-tables", "a dict is a two-column lookup table"),
      ("elem.sorting-and-grouping", "counting by key is grouping")])

N(P+"classes-objects", "Classes and objects: state plus methods",
  "A class bundles data (attributes set in __init__) with functions that act on it (methods taking self); each object has its own state.",
  "cs.programming.python: the B1 and B3 checks require 'a class with state and methods'.",
  [U("mini-swe-agent's agent is 'some 100 lines of python for the agent class'.", "MSWE"),
   U("The handout's Tokenizer is a class constructed from vocab and merges with encode, decode and encode_iterable methods.", "A1")],
  "You can write a Counter-like class with add(item), count(item) and most_common(k) methods and use two independent instances.",
  [("The Python Tutorial, 9.3 A First Look at Classes", PY + "tutorial/classes.html"), ("CS50P Week 8: Object-Oriented Programming", CS50P + "8/")],
  3, [(P+"functions", "methods are functions"), (P+"dictionaries-sets", "an object's attributes are named fields")])

N(P+"names-and-function-objects", "Functions are values looked up by name at call time",
  "A function is an object bound to a name in a module or class; a call looks the name up when it runs, so rebinding the name changes what later callers get. Functions can be passed as arguments and stored.",
  "cs.programming.python: the B11 check asks you to 'explain how replacing a function at run time changes a caller's behaviour'; scorers and hooks are functions passed as values.",
  [U("METR reports a model that replaced an evaluator function at run time so that it always returned a perfect score, which only works because callers look the name up at call time.", "METR"),
   U("Inspect takes a user function (record_to_sample) as an argument to its dataset readers.", "INSPECT")],
  "You can predict the output of a short program in which module.f is reassigned between two calls of g(), where g calls module.f, and explain it with the name-lookup rule.",
  [("The Python Tutorial, 9.2 Python Scopes and Namespaces", PY + "tutorial/classes.html"), ("Python docs: unittest.mock, patch (what patching replaces)", PY + "library/unittest.mock.html")],
  2, [(P+"functions", "it is about what a function name refers to"), (P+"modules-packages-environments", "the names live in module namespaces")])

N(P+"files-text-io", "Reading and writing text files",
  "open() gives a file object; with closes it; iterating yields lines; write() appends text; an encoding turns the bytes on disk into str.",
  "cs.programming.python: every check starts with 'reads a text file' or 'loads a dataset' and ends by writing results.",
  [U("The assignment's training data are plain text files (TinyStoriesV2-GPT4-train.txt, owt_train.txt) read from disk.", "A1R")],
  "You can read a text file line by line, count its lines and words, and write the counts to a second file, closing both correctly.",
  [("The Python Tutorial, 7.2 Reading and Writing Files", PY + "tutorial/inputoutput.html"), ("CS50P Week 6: File I/O", CS50P + "6/")],
  2, [(P+"strings", "file contents are strings"), (P+"loops", "files are read line by line in a loop"),
      ("elem.files-and-folders", "you must know where the file is")])

N(P+"structured-data-json-csv", "JSON, JSONL and CSV records",
  "JSON writes nested dicts and lists as text; JSONL is one JSON object per line; CSV is a table with a header row. json and csv modules convert both ways.",
  "cs.programming.python: checks ask to 'load a JSONL dataset', 'load a CSV of runs' and 'parse JSON'.",
  [U("Inspect 'has native support for reading datasets in the CSV, JSON, and JSON Lines formats'.", "INSPECT")],
  "You can read a JSONL file into a list of dicts, add a 'score' field to each, and write it back so that every line is valid JSON.",
  [("Python docs: json", PY + "library/json.html"), ("Python docs: csv (DictReader)", PY + "library/csv.html")],
  1.5, [(P+"files-text-io", "the records are lines of a file"), (P+"dictionaries-sets", "a record is a dict"),
        (P+"lists-indexing-slicing", "a dataset is a list of records")])

N(P+"exceptions-tracebacks", "Exceptions and reading a traceback",
  "An error raises an exception that unwinds the call stack; the traceback lists the calls, innermost last, with file and line; try/except handles expected failures.",
  "cs.programming.python: the B3 check is 'debug a shape error from its traceback'; the B8 check 'handles errors'.",
  [U("The assignment's tests start by failing with NotImplementedError, which you locate from the traceback.", "A1R")],
  "You can read a five-frame traceback, name the line that failed and the call chain that led to it, and catch a ValueError from int('x') without hiding other errors.",
  [("The Python Tutorial, ch. 8 Errors and Exceptions", PY + "tutorial/errors.html"), ("CS50P Week 3: Exceptions", CS50P + "3/")],
  2, [(P+"functions", "the traceback is the stack of function calls")])

N(P+"command-line-scripts", "Running scripts from the command line with arguments",
  "A shell runs programs by name with arguments in a working directory; a Python script reads its arguments (argparse) and returns an exit code.",
  "cs.programming.python: the B8 check is 'a 200-line command-line program'; data pipelines and evals are launched this way.",
  [U("mini-swe-agent 'does not have any tools other than bash': the agent acts only through shell commands.", "MSWE")],
  "You can write count.py that takes a file path and an optional --top N argument and run it from a terminal in another folder.",
  [("Missing Semester (MIT), lecture 1: Course overview + the shell", "https://missing.csail.mit.edu/2020/course-shell/"), ("Python HOWTO: Argparse Tutorial", PY + "howto/argparse.html")],
  2, [(P+"running-a-program", "a script is a program started from the shell"), ("elem.files-and-folders", "paths and working directory")])

N(P+"modules-packages-environments", "Modules, packages and virtual environments",
  "import loads code from another file or installed package; a virtual environment is a private folder of packages for one project; pip or uv installs into it.",
  "cs.programming.python: NumPy, pytest, Inspect and PyTorch are packages; the B8 check lists 'packages and virtual environments'.",
  [U("The course 'manage[s] environments with uv to ensure reproducibility'.", "A1R")],
  "You can create a virtual environment, install numpy into it, import your own function from a second file, and explain why the system Python does not see numpy.",
  [("The Python Tutorial, ch. 6 Modules", PY + "tutorial/modules.html"), ("The Python Tutorial, ch. 12 Virtual Environments and Packages", PY + "tutorial/venv.html")],
  2, [(P+"functions", "a module is a file of functions"), (P+"command-line-scripts", "environments are created and activated in the shell")])

N(P+"subprocesses", "Running another program: subprocess, output capture, timeout",
  "subprocess.run starts a separate program, waits up to a timeout, and returns its exit code and captured standard output and error as text.",
  "cs.programming.python: the B6, B8 and B11 checks all 'run a subprocess, capture its output and parse it', with a timeout.",
  [U("mini-swe-agent 'executes actions with subprocess.run'; 'every action is completely independent'.", "MSWE")],
  "You can run `python other.py` from a script with a 5-second timeout, capture stdout, compare it with an expected string, and report 'timeout' instead of crashing.",
  [("Python docs: subprocess - Using the subprocess Module (run, CompletedProcess, TimeoutExpired)", PY + "library/subprocess.html")],
  2, [(P+"command-line-scripts", "a subprocess is a command line you launch from code"),
      (P+"strings", "captured output is text to parse"), (P+"exceptions-tracebacks", "timeouts and failures arrive as exceptions")])

N(P+"assert-and-test-functions", "Assertions and small test functions",
  "assert stops the program when a claim is false; a test is a function that calls your code on a known input and asserts the expected output; pytest finds and runs them.",
  "cs.programming.python: the B1 check ends 'passes a unit test you wrote'; B2 and B8 say 'with tests'.",
  [U("The assignment is graded by running `uv run pytest` against adapters you fill in.", "A1R")],
  "You can write three pytest tests for a function, one of them an edge case (empty input), and make a deliberate bug turn exactly one test red.",
  [("pytest docs: Get Started", "https://docs.pytest.org/en/stable/getting-started.html"), ("CS50P Week 5: Unit Tests", CS50P + "5/")],
  1.5, [(P+"functions", "a test calls a function"), (P+"conditionals-booleans", "an assertion is a boolean claim")],
  note="May overlap an atom under se.testing-and-debugging if the software-engineering area creates one; alias then.")

N(P+"iterators-generators-streaming", "Iterating lazily: generators and streaming a large file",
  "An iterator hands out one item at a time; a generator function produces items with yield; reading a (compressed) file this way keeps memory constant however large the file.",
  "cs.programming.python: the B4 check 'streams a compressed JSONL file' and B2's '100 MB in reasonable time' fail if the whole file is loaded as one list.",
  [U("The handout requires encode_iterable to 'return a generator that lazily yields token IDs' for files that do not fit in memory, 'so that the memory complexity is constant'.", "A1")],
  "You can write a generator that yields parsed records from a .jsonl.gz file and use it to count records without ever holding more than one in memory.",
  [("Python HOWTO: Functional Programming - Iterators and Generators", PY + "howto/functional.html"), ("Python docs: gzip.open", PY + "library/gzip.html")],
  2, [(P+"loops", "a for loop consumes an iterator"), (P+"files-text-io", "the stream is a file"), (P+"functions", "a generator is a function with yield")])

N(P+"numpy-arrays", "NumPy arrays: shape, dtype, indexing",
  "An ndarray is a block of numbers of one type with a shape (rows, columns, ...); you index it by position per axis and apply arithmetic to all elements at once.",
  "cs.programming.python: the B1, B3, B5, B7 and B9 checks all use 'NumPy arrays'; shape errors are the failures you debug.",
  [U("The handout lays out vectors and matrices to 'mesh well with the row-major memory ordering used by default in NumPy and PyTorch'.", "A1")],
  "You can build a 3 x 4 array, state its shape and dtype, select row 1 and column 2, and predict the shape of a[:, :2].",
  [("NumPy: the absolute basics for beginners", "https://numpy.org/doc/stable/user/absolute_beginners.html")],
  2, [(P+"lists-indexing-slicing", "arrays generalise list indexing"), (P+"modules-packages-environments", "NumPy is an installed package"),
      ("elem.reading-graphs-and-tables", "a 2-D array is a table of rows and columns")])

N(P+"numpy-vectorisation-broadcasting", "Vectorising a loop: whole-array operations, axis reductions, broadcasting",
  "Replace a Python loop over elements with one array expression; sum/mean/max along an axis; broadcasting stretches a smaller array across a larger one when shapes are compatible.",
  "cs.programming.python: B1 asks for entropy 'with a NumPy-vectorised loop', B3 to 'vectorise a loop with NumPy', B7 to 'write and time a vectorised numerical routine'.",
  [U("The handout builds the causal mask with torch.triu 'or a broadcasted index comparison'.", "A1")],
  "You can compute the entropy of a count vector with no Python loop, and predict the result shape of adding a (3,1) array to a (4,) array.",
  [("NumPy user guide: Broadcasting", "https://numpy.org/doc/stable/user/basics.broadcasting.html")],
  2.5, [(P+"numpy-arrays", "it operates on arrays"), (P+"loops", "you must know the loop you are replacing")])

N(P+"plotting-line-and-log-axes", "Plotting data: line plots and logarithmic axes",
  "matplotlib draws y against x; a log axis spaces 1, 10, 100 evenly, so power laws become straight lines; labels and legends make the plot readable.",
  "cs.programming.python: the B5 check is 'load a CSV of runs, make a log-log plot and fit a line'; B9 'plots a result'.",
  [U("Chinchilla-style scaling analyses plot loss against parameters and tokens on log axes and fit a parametric law to the points.", "CHIN")],
  "You can plot loss against model size for ten runs on log-log axes with labelled axes and read the slope off the straight part.",
  [("Matplotlib: Pyplot tutorial", "https://matplotlib.org/stable/tutorials/pyplot.html")],
  2, [(P+"numpy-arrays", "the data to plot are arrays"), ("elem.coordinate-plane", "a plot places points by x and y"),
      ("elem.powers-and-roots", "a log axis steps by powers of ten"), ("elem.reading-graphs-and-tables", "you read values off the chart")])

N(P+"bitwise-operations", "Bit operations: shift, AND, OR, masks",
  "<< and >> move bits left and right (multiply or divide by 2); & keeps selected bits (a mask); | sets bits; together they cut a number into fields and reassemble it.",
  "cs.text.unicode-utf8 and math.numerics.floating-point: encoding a code point into UTF-8 bytes and decoding a float's bit pattern by hand are both 'shift and mask'.",
  [U("The handout asks for a two-byte sequence that does not decode as UTF-8, which you can only construct by knowing the bit prefix of each byte.", "A1"),
   U("E4M3 means 4 exponent bits and 3 mantissa bits inside one byte - fields you extract by shifting and masking.", "FP8")],
  "You can extract bits 3-6 of a byte with a shift and a mask, and rebuild the byte from its fields.",
  [("Python Wiki: Bitwise Operators", "https://wiki.python.org/moin/BitwiseOperators")],
  1.5, [(P+"values-variables-types", "the operators act on integers"), ("elem.binary-numbers", "you must read numbers as bits")])

# ---------------------------------------------------------------- algorithms
N(A+"counting-operations", "Counting steps as a formula in n",
  "Count how many basic steps a procedure takes as a function of input size n: one loop gives n, a loop inside a loop gives n x n, all unordered pairs give n(n-1)/2.",
  "cs.algorithms-complexity: 'state the cost of all-pairs comparison for n documents' and 'give the operation count of self-attention' are step counts.",
  [U("The handout's FLOPs rule: an m x n times n x p matrix product costs 2mnp, summed over every matrix multiply in the model.", "A1"),
   U("MAI deduplicates 794 billion web documents, a count at which comparing all pairs is impossible.", "MAI")],
  "You can give the exact number of comparisons made by a double loop over all pairs of n items, and evaluate it for n = 1,000 and n = 1,000,000.",
  [("MIT 6.006 Lecture 1: Algorithms and Computation", OCW6 + "lecture-1-algorithms-and-computation/"),
   ("Princeton IntroCS 4.1 Analysis of Algorithms (tilde notation, counting)", "https://introcs.cs.princeton.edu/java/41analysis/")],
  2, [(P+"loops", "you count how often loop bodies run"), ("elem.multiplication-division", "nested counts multiply"),
      ("elem.variables-and-expressions", "the count is a formula in n")])

N(A+"logarithm-as-repeated-halving", "log2 n as the number of halvings (or doublings)",
  "log2 n is how many times you can halve n before reaching 1, equivalently the exponent k with 2^k = n; it is also the number of bits needed to tell n things apart.",
  "cs.algorithms-complexity: O(n log k) top-k and O(log n) search use it; math.numerics.floating-point: 'how many bits a position index needs for context length n' is ceil(log2 n).",
  [U("With constant-bit precision a constant-depth transformer is limited to AC0; log-precision (about log2 n bits, enough to index n positions) gives TC0.", "LI")],
  "You can say without a calculator that log2 of 1,000,000 is about 20, and how many yes/no questions identify one item among 1,024.",
  [("Khan Academy: Binary search (running time: how many halvings)", KA + "computing/computer-science/algorithms/binary-search/a/binary-search"),
   ("Math is Fun: Introduction to Logarithms", MIF + "algebra/logarithms.html")],
  1.5, [("elem.multiplication-division", "halving is dividing by 2"), ("elem.powers-and-roots", "it undoes 2^k")],
  note="Likely duplicate of an atom under math.calculus.exponentials-logarithms (logarithm as inverse of a power); alias if the calculus area creates one.")

N(A+"growth-rates-compared", "How 1, log n, n, n log n, n^2 and 2^n grow",
  "Tabulate the common cost formulas as n doubles: n doubles, n^2 quadruples, log n adds one, 2^n squares; this ordering decides what is feasible at scale.",
  "cs.algorithms-complexity: justifying 'linear vs quadratic' claims for attention and stating why all-pairs is impossible need the table of growth rates.",
  [U("'KV cache memory grows linearly with sequence length, and prefill latency rises quadratically', the stated reason for hybrid models.", "VLLM")],
  "You can fill in a table of n, n log2 n, n^2 and 2^n for n = 10, 100, 1000 and say which rows a computer doing 10^9 steps a second finishes in a day.",
  [("Khan Academy: Functions in asymptotic notation", KA + "computing/computer-science/algorithms/asymptotic-notation/a/asymptotic-notation"),
   ("CS50x Week 3: Algorithms (running time)", "https://cs50.harvard.edu/x/weeks/3/")],
  1.5, [(A+"counting-operations", "the formulas being compared are step counts"), (A+"logarithm-as-repeated-halving", "log n is one of the rates"),
        ("elem.powers-and-roots", "n^2 and 2^n are powers"), ("elem.reading-graphs-and-tables", "the comparison is a table")])

N(A+"big-o-notation", "Big-O: keeping the fastest-growing term",
  "O(f(n)) describes cost up to a constant factor for large n: drop constants and lower-order terms, so 3n^2 + 10n is O(n^2).",
  "cs.algorithms-complexity: every version of the check says 'state the time and memory complexity in big-O'.",
  [U("Llama 3 justifies all-gather context parallelism because attention computation is an order higher in sequence length than the communication.", "LLAMA3"),
   U("Prefill is 'quadratic in prompt length'; an S4/Mamba layer is 'linear in sequence length'.", "VLLM")],
  "You can reduce five step-count formulas to big-O, and state the big-O time of dense attention, sliding-window attention with window w, and a recurrent state update.",
  [("Khan Academy: Asymptotic notation (Big-O, Big-theta)", KA + "computing/computer-science/algorithms/asymptotic-notation/a/asymptotic-notation"),
   ("MIT 6.006 Lecture 1: Algorithms and Computation", OCW6 + "lecture-1-algorithms-and-computation/")],
  2, [(A+"growth-rates-compared", "big-O ranks formulas by growth rate"), (A+"counting-operations", "it summarises a step count")])

N(A+"memory-cost", "Counting memory: items stored times bytes per item",
  "Space cost is how many values are alive at once times their size; an algorithm that reads its input once and keeps a fixed-size state uses constant memory.",
  "cs.algorithms-complexity: 'state time and space complexity' and 'memory of attention with and without a KV cache' need a memory count, separate from time.",
  [U("The KV cache 'grows linearly with sequence length and batch size', while a Mamba layer keeps 'a large, fixed-size state for each sequence'.", "VLLM"),
   U("The handout asks how much memory a model needs if each parameter is a single-precision float.", "A1")],
  "You can compute the bytes held by a KV cache for given layers, heads, width and sequence length, and say how it changes when the sequence doubles.",
  [("MIT 6.006 Lecture 2: Data Structures and Dynamic Arrays (space of arrays)", OCW6 + "lecture-2-data-structures-and-dynamic-arrays/")],
  1.5, [(A+"counting-operations", "you count stored items the same way as steps"), (T+"bits-and-bytes", "sizes are measured in bytes")])

N(A+"summing-costs-over-steps", "Adding up a cost that grows each step: 1 + 2 + ... + n",
  "When step t costs t units, the total over n steps is n(n+1)/2, about n^2/2; when every step costs the same, the total is linear. Doubling series sum to about twice the last term.",
  "cs.algorithms-complexity: the B8 check 'cost of a 100-step agent run in tokens processed with and without prefix reuse' and B7's 'attention with and without a KV cache' are this sum.",
  [U("A cache read is billed at 0.1 of the base input price, so re-reading a growing prefix at every step is the term caching removes.", "CACHE"),
   U("In agent loops 'each turn extends the prompt', so sequence length grows with the number of tool calls.", "VLLM")],
  "You can compute the tokens processed by a 100-step run that adds 1,000 tokens per step, with and without reusing the previous prefix.",
  [("Math is Fun: Arithmetic Sequences and Sums", MIF + "algebra/sequences-sums-arithmetic.html")],
  1.5, [(A+"counting-operations", "the per-step cost is a step count"), ("elem.patterns-and-sequences", "1, 2, 3, ... is a sequence"),
        ("elem.addition-subtraction", "the total is a long sum")])

N(A+"measuring-running-time", "Timing code and the doubling experiment",
  "Measure elapsed time with a clock call around the code, repeat to reduce noise, double the input and look at the ratio (2 linear, 4 quadratic); a profiler says which function the time went to.",
  "cs.programming.python: B7 'write and time a vectorised routine', B2 'runs in reasonable time on 100 MB'; cs.algorithms-complexity: confirming a claimed cost empirically.",
  [U("The handout tells students to 'use profiling tools like cProfile or py-spy to identify the bottlenecks' in BPE training and to report time and memory.", "A1")],
  "You can time a function at n, 2n and 4n, infer whether it is linear or quadratic from the ratios, and name its slowest sub-function from a cProfile listing.",
  [("Python docs: timeit", PY + "library/timeit.html"), ("Missing Semester (MIT): Debugging and Profiling", "https://missing.csail.mit.edu/2020/debugging-profiling/")],
  1.5, [(P+"functions", "you time a function call"), (P+"loops", "repeat runs and vary n"),
        ("elem.reading-graphs-and-tables", "results are a table of n against seconds"), ("elem.estimation-and-orders-of-magnitude", "ratios are judged roughly")])

N(A+"recursion", "Recursion: a function that calls itself on a smaller input",
  "Solve a problem by reducing it to smaller copies of itself until a base case; the calls form a tree whose size is the cost.",
  "cs.algorithms-complexity: the B10 and B6 definitions list 'recursion'; merge sort, memoisation, tree search and the halting argument are written recursively.",
  [U("Value iteration and the Bellman equation define a state's value recursively from its successors' values.", "SB")],
  "You can write a recursive function for the sum of a nested list, draw its call tree for a small input, and name the base case.",
  [("Khan Academy: Recursion", KA + "computing/computer-science/algorithms/recursive-algorithms/a/recursion"),
   ("Erickson, Algorithms, ch. 1 Recursion (sections 1.1-1.3)", "https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf")],
  2, [(P+"functions", "a recursive function is a function"), ("elem.patterns-and-sequences", "each case is defined from the previous one")])

N(A+"sorting-merge-sort", "Sorting in n log n: merge sort",
  "Split the list in half, sort each half recursively, merge the two sorted halves in one pass; log n levels of n work each.",
  "cs.algorithms-complexity: the B4 and B8 definitions list sorting; picking the most frequent pair or the top results by sorting is the baseline the heap improves on.",
  [U("Exact dedup 'groups documents with identical hashes'; posting lists in a code-search index are kept sorted so that combining them runs 'in linear time'.", "COX")],
  "You can merge two sorted lists by hand, explain why merge sort does about n log2 n comparisons, and use sorted(key=...) to rank dict items by count.",
  [("Khan Academy: Merge sort (divide and conquer)", KA + "computing/computer-science/algorithms/merge-sort/a/divide-and-conquer-algorithms"),
   ("MIT 6.006 Lecture 3: Sets and Sorting", OCW6 + "lecture-3-sets-and-sorting/")],
  2.5, [(A+"recursion", "merge sort is recursive"), (P+"lists-indexing-slicing", "it rearranges a list"),
        ("elem.sorting-and-grouping", "the goal is an ordered list"), (A+"logarithm-as-repeated-halving", "the number of levels is log2 n")],
  note="The first half of the used_in claim is from the NeMo Curator page (fetched), the second from Cox.")

N(D+"binary-trees", "Binary trees: nodes, children, depth, leaves",
  "A tree where each node has at most two children; a full tree of depth d has 2^d leaves, so n leaves need depth about log2 n; a root-to-leaf path is a string of left/right choices.",
  "cs.algorithms-complexity: the heap behind top-k is a binary tree; 'prefix codes are binary trees' (edge to source coding); B8 lists trees.",
  [U("Predictive models 'can be transformed into lossless compressors', whose codewords are root-to-leaf paths in a binary code tree.", "DELETANG")],
  "You can draw the binary tree for the prefix code {0, 10, 110, 111}, give its depth, and say how many leaves a full tree of depth 10 has.",
  [("MIT 6.006 Lecture 6: Binary Trees, Part 1", OCW6 + "lecture-6-binary-trees-part-1/")],
  2, [("elem.powers-and-roots", "levels double: 1, 2, 4, 8 nodes"), (A+"logarithm-as-repeated-halving", "depth is log2 of the number of leaves"),
      ("elem.reading-graphs-and-tables", "a tree is read as a diagram")])

N(A+"heaps-top-k", "Heaps and top-k selection in O(n log k)",
  "A binary heap keeps the smallest (or largest) item on top with O(log n) insert and remove; a heap of size k scanned over n items yields the k largest in O(n log k).",
  "cs.algorithms-complexity: the B2 check ends 'implement top-k selection in O(n log k)'; priority queues are named in B4.",
  [U("Anthropic's sampling used an approximate top-k as 'a performance optimization that quickly finds the highest probability tokens' and then switched to exact top-k.", "POST")],
  "You can return the 5 largest of a million numbers with heapq keeping a heap of size 5, and explain why this beats sorting everything.",
  [("MIT 6.006 Lecture 8: Binary Heaps", OCW6 + "lecture-8-binary-heaps/"), ("Python docs: heapq (nlargest, theory section)", PY + "library/heapq.html")],
  2.5, [(D+"binary-trees", "a heap is a binary tree stored in a list"), (P+"lists-indexing-slicing", "it lives in an array"),
        (A+"big-o-notation", "the claim is an O(n log k) bound")])

N(A+"greedy-algorithms", "Greedy algorithms: take the best available choice, repeat",
  "Build a solution step by step, each time taking the locally best option (largest count, lowest cost) and never undoing it.",
  "cs.algorithms-complexity: B2's definition lists greedy algorithms; BPE training is the greedy loop 'merge the most frequent pair'.",
  [U("BPE 'iteratively replaces (merges) the most frequent pair of bytes with a single, new unused index'.", "A1")],
  "You can run three greedy BPE merges by hand on 'low low lower newest', breaking ties by a stated rule, and say why the result can depend on the tie rule.",
  [("Erickson, Algorithms, ch. 4 Greedy Algorithms (sections 4.1-4.2)", "https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf"),
   ("minbpe lecture notes (the merge loop)", "https://github.com/karpathy/minbpe/blob/master/lecture.md")],
  1.5, [(P+"loops", "greedy is a repeat-until loop"), (P+"dictionaries-sets", "the choice is the max over a table of counts")])

N(A+"incremental-updates-and-caching", "Reuse instead of recompute: incremental updates and caches",
  "Keep the result of earlier work and update only what changed (running counts, cached prefixes) instead of recomputing from scratch; the cost is extra memory and keeping the stored result consistent.",
  "cs.algorithms-complexity: the B4 check 'reduce a naive BPE trainer's running time by maintaining pair counts incrementally'; KV and prompt caching are the same trade.",
  [U("BPE training is sped up 'by indexing the counts of all pairs and incrementally updating these counts' rather than re-counting the corpus after each merge.", "A1"),
   U("A prompt cache entry is 'a hash of the prefix ending at that block'; a hit requires '100 percent identical prompt segments'.", "CACHE")],
  "You can change a BPE trainer so that after a merge it updates only the pair counts next to the merged positions, and measure the speed-up.",
  [("CS336 Assignment 1 handout, section 2, 'Optimizing the merging step'", "https://github.com/stanford-cs336/assignment1-basics/blob/main/cs336_assignment1_basics.pdf")],
  2, [(P+"dictionaries-sets", "the stored results live in a dict"), (A+"counting-operations", "you compare recompute cost with update cost")])

N(A+"memoisation", "Memoisation: store answers to repeated subproblems",
  "When a recursion asks the same question many times, store each answer the first time; the cost falls from the size of the call tree to the number of distinct questions.",
  "cs.algorithms-complexity: the B10 and B6 checks 'implement a dynamic-programming solution'; memoisation is the step that turns a recursion into one.",
  [U("Dynamic programming for MDPs computes each state's value once per sweep and reuses it for all predecessors.", "SB")],
  "You can memoise a recursive Fibonacci with a dict, count calls before and after for n = 30, and explain the difference.",
  [("MIT 6.006 Lecture 15: Dynamic Programming, Part 1 (SRTBOT, Fib)", OCW6 + "lecture-15-dynamic-programming-part-1-srtbot-fib-dags-bowling/"),
   ("Python docs: functools.lru_cache", PY + "library/functools.html")],
  1.5, [(A+"recursion", "it speeds up a recursion"), (P+"dictionaries-sets", "answers are stored by key")])

N(A+"dynamic-programming-tables", "Dynamic programming: filling a table of subproblems in order",
  "Name the subproblems, write each in terms of smaller ones, and fill a table in an order where dependencies are ready; time is entries times work per entry, memory is the table kept.",
  "cs.algorithms-complexity: 'implement a dynamic-programming solution and state its time and space complexity' (B10); 'solve a shortest-path problem by dynamic programming' (B6).",
  [U("Value iteration sweeps a table of state values, updating each from its successors until it stops changing.", "SB")],
  "You can compute the cheapest path through a 5 x 5 grid of costs by filling a table, and state its time and memory in the grid size.",
  [("MIT 6.006 Lecture 15: Dynamic Programming, Part 1", OCW6 + "lecture-15-dynamic-programming-part-1-srtbot-fib-dags-bowling/"),
   ("Erickson, Algorithms, ch. 3 Dynamic Programming (sections 3.1-3.4)", "https://jeffe.cs.illinois.edu/teaching/algorithms/book/03-dynprog.pdf")],
  3, [(A+"memoisation", "the table is the memo filled bottom-up"), (P+"lists-indexing-slicing", "the table is a list of lists"),
      ("elem.reading-graphs-and-tables", "you read and fill a grid"), (A+"big-o-notation", "you state its time and space")])

N(A+"graph-traversal-shortest-path", "Visiting a graph: breadth-first search and shortest paths",
  "Store a graph as a dict from node to neighbours; breadth-first search visits nodes in order of distance from the start, giving shortest paths in unweighted graphs in time proportional to nodes plus edges.",
  "cs.algorithms-complexity: the B6 check 'solve a shortest-path problem'; B10 lists 'search'.",
  [U("Bellman's equation is the shortest-path recurrence with rewards; MDP planning is search over a state graph.", "SB")],
  "You can run BFS by hand on a 7-node graph, list the visit order and distances, and implement it with a queue and a visited set.",
  [("MIT 6.006 Lecture 9: Breadth-First Search", OCW6 + "lecture-9-breadth-first-search/"),
   ("Khan Academy: Breadth-first search", KA + "computing/computer-science/algorithms/breadth-first-search/a/breadth-first-search-and-its-uses")],
  2.5, [("math.discrete.graphs", "nodes, edges and paths are defined there"), (P+"dictionaries-sets", "adjacency dict and visited set"),
        (P+"lists-indexing-slicing", "the frontier is a queue")])

N(A+"tree-search-branching-depth", "Search trees: b choices at each of d steps is b^d",
  "Exploring every sequence of d decisions with b options each visits b^d leaves; depth-first exploration needs memory only for the current path.",
  "cs.algorithms-complexity: 'branching factor and depth set the cost' (edge to rl.mcts-alphazero); brute-force search is the baseline in the definition of NP.",
  [U("AlphaZero replaces exhaustive game-tree search, whose size grows as branching factor to the power of depth, with a guided search over a small fraction of the tree.", "AZ")],
  "You can compute the number of leaves for b = 3, d = 10 and for b = 50,000 (a token vocabulary), d = 5, and explain why the second cannot be enumerated.",
  [("Erickson, Algorithms, ch. 2 Backtracking (sections 2.1-2.3)", "https://jeffe.cs.illinois.edu/teaching/algorithms/book/02-backtracking.pdf"),
   ("MIT 6.006 Lecture 10: Depth-First Search", OCW6 + "lecture-10-depth-first-search/")],
  1.5, [(A+"recursion", "the search is a recursive exploration"), (A+"growth-rates-compared", "b^d is exponential growth"), ("elem.powers-and-roots", "b^d is a power")])

N(A+"finite-state-machines", "Finite-state machines: states and a transition table",
  "A machine that is always in one of a few states and, for each input symbol, moves to the next state given by a table; it accepts an input if it ends in an accepting state.",
  "cs.algorithms-complexity: the B1 check requires Turing machines 'as the model of computation'; a Turing machine is a finite-state machine with a tape.",
  [U("With a linear number of reasoning steps a transformer decoder gains the ability to recognise all regular languages - exactly the languages of finite-state machines.", "MERRILL")],
  "You can draw a 2-state machine that accepts binary strings with an even number of 1s and trace it on 10110.",
  [("MIT 18.404J Lecture 1: Introduction, Finite Automata, Regular Expressions", OCW18 + "introduction-finite-automata-regular-expressions/")],
  2, [("elem.reading-graphs-and-tables", "the machine is a table: state and symbol give next state"),
      ("elem.if-then-logic", "each row is an if-then rule"), ("elem.step-by-step-instructions", "it reads input one symbol per step")])

N(A+"turing-machines", "Turing machines: a finite-state machine with an unbounded tape",
  "A finite control that reads and writes one tape cell per step and moves left or right; anything any program can compute can be computed by such a machine, and running time is its number of steps.",
  "cs.algorithms-complexity: B1's definition, 'Turing machines as the model of computation'; P, NP and undecidability are stated about them.",
  [U("Polynomial chain-of-thought steps make transformer decoders 'recognize exactly the class of polynomial-time solvable problems', a class defined by Turing-machine running time.", "MERRILL")],
  "You can trace a given 4-state Turing machine that adds 1 to a binary number for ten steps, writing the tape after each step.",
  [("MIT 18.404J Lecture 5: CF Pumping Lemma, Turing Machines", OCW18 + "cf-pumping-lemma-turing-machines/"),
   ("MIT 18.404J Lecture 6: TM Variants, Church-Turing Thesis", OCW18 + "tm-variants-church-turing-thesis/")],
  2.5, [(A+"finite-state-machines", "the control is a finite-state machine"), ("elem.step-by-step-instructions", "it runs one fixed step at a time")])

N(A+"decision-problems", "Decision problems: yes/no questions about an input string",
  "A decision problem is a set of input strings for which the answer is yes; an algorithm decides it if it always halts with the right answer; inputs are measured by their length n.",
  "cs.algorithms-complexity: 'define P and NP' and 'the halting problem is undecidable' are statements about decision problems.",
  [U("Expressivity results state which problems constant-depth transformers 'can solve' as classes of decision problems (AC0, TC0).", "LI")],
  "You can restate 'find the shortest route' as a yes/no question with a bound, and say what the input string and its length are.",
  [("MIT 6.006 Lecture 19: Complexity (decision problems, P, EXP, R)", OCW6 + "lecture-19-complexity/")],
  1, [(P+"functions", "a decider is a function returning True or False"), (P+"strings", "inputs are strings"), ("elem.if-then-logic", "answers are true or false")])

N(A+"programs-as-data", "Programs are data: a program can take a program as input",
  "A program's text is a string, so one program can read, run or analyse another (an interpreter is such a program); a universal machine runs any machine from its description.",
  "cs.algorithms-complexity: the halting argument feeds a program its own text; Kolmogorov complexity is 'defined through universal Turing machines' (edge to theory.info.kolmogorov-mdl).",
  [U("A coding agent emits program text that a separate process then executes: 'executes actions with subprocess.run'.", "MSWE")],
  "You can write a Python function that takes the source of another function as a string, runs it with exec on a given input, and returns its result.",
  [("MIT 18.404J Lecture 6: TM Variants, Church-Turing Thesis (encodings, universal machine)", OCW18 + "tm-variants-church-turing-thesis/"),
   ("Princeton IntroCS 5.2 Turing Machines (universality)", "https://introcs.cs.princeton.edu/java/52turing/")],
  1.5, [(P+"functions", "the things being passed are functions"), (P+"strings", "program text is a string")])

N(A+"halting-problem", "The halting problem is undecidable",
  "No program can decide, for every program and input, whether it eventually stops: assuming one exists, build a program that does the opposite of what is predicted about itself, a contradiction.",
  "cs.algorithms-complexity: the B1 check ends 'explain why the halting problem is undecidable'.",
  [U("The best possible compressor (Kolmogorov complexity) is uncomputable by a halting-problem argument, which is why practical compression uses a fixed predictive model instead.", "DELETANG")],
  "You can present the contradiction in five sentences using a hypothetical function halts(program, input) and a program that calls it on itself.",
  [("MIT 18.404J Lecture 8: Undecidability", OCW18 + "lecture-8-undecidability/")],
  2.5, [(A+"programs-as-data", "the argument feeds a program its own text"), (A+"decision-problems", "undecidable means no decider exists"),
        (A+"turing-machines", "the statement is about all machines"), ("elem.if-then-logic", "it is an argument by contradiction")],
  note="The Deletang source states prediction-compression equivalence; the uncomputability link is from memory. Proof by contradiction is taught inside this atom; a logic-area atom could replace that part.")

N(A+"polynomial-time-and-p", "Polynomial time and the class P",
  "P is the set of decision problems solvable in at most n^k steps for some fixed k; it is the working definition of 'efficiently solvable' and does not depend on the reasonable machine model chosen.",
  "cs.algorithms-complexity: the B1 check 'define P and NP'.",
  [U("With polynomially many steps transformer decoders 'recognize exactly the class of polynomial-time solvable problems'.", "MERRILL")],
  "You can define P, give two problems in it with their running times, and explain why 2^n steps is not polynomial.",
  [("MIT 18.404J Lecture 12: Time Complexity", OCW18 + "lecture-12-time-complexity/"), ("MIT 6.006 Lecture 19: Complexity", OCW6 + "lecture-19-complexity/")],
  2, [(A+"big-o-notation", "polynomial time is an O(n^k) bound"), (A+"decision-problems", "P is a set of decision problems"),
      (A+"turing-machines", "steps are counted on a Turing machine")])

N(A+"np-and-verification", "NP: answers that can be checked quickly",
  "NP is the set of decision problems where a yes answer has a short certificate checkable in polynomial time (a filled Sudoku, a satisfying assignment); finding one may need searching exponentially many candidates.",
  "cs.algorithms-complexity: the B1 check 'define P and NP'.",
  [U("T steps of chain of thought let a constant-depth transformer 'solve any problem solvable by boolean circuits of size T': it writes the intermediate work that a one-pass model could only check.", "LI")],
  "You can define NP by certificates, write a polynomial-time checker for a proposed subset-sum solution, and say how many subsets brute force must try.",
  [("MIT 18.404J Lecture 14: P and NP, SAT, Poly-Time Reducibility", OCW18 + "lecture-14-p-and-np-sat-poly-time-reducibility/")],
  2, [(A+"polynomial-time-and-p", "the checker runs in polynomial time"), (A+"tree-search-branching-depth", "brute force over certificates is exponential")],
  note="The quoted result is from the source; reading it as 'write the work versus check it' is my gloss.")

N(A+"reductions", "Reductions: solving one problem by translating it into another",
  "A reduction turns every instance of problem A into an instance of problem B with the same answer; then B is at least as hard as A, and a problem to which all of NP reduces is NP-hard.",
  "cs.algorithms-complexity: B1's definition ends with 'reductions'; hardness and completeness results in circuit complexity are stated by reduction.",
  [U("Circuit-class separations for transformers (AC0 inside TC0) are used by showing a known hard problem reduces to the task in question.", "LI")],
  "You can reduce 'is there a duplicate in this list?' to sorting, and explain what a reduction from A to B tells you about B if A is known to be hard.",
  [("MIT 18.404J Lecture 9: Reducibility", OCW18 + "lecture-9-reducibility/"), ("Erickson, Algorithms, ch. 12 NP-Hardness (sections 12.1-12.5)", "https://jeffe.cs.illinois.edu/teaching/algorithms/book/12-nphard.pdf")],
  2.5, [(A+"decision-problems", "a reduction maps instances to instances"), (P+"functions", "the translation is a function"),
        (A+"polynomial-time-and-p", "the translation must itself be polynomial-time")],
  note="The source states the class bounds; that such bounds are applied by reduction is standard practice, stated from memory.")

# ---------------------------------------------------------------- data structures
N(D+"inverted-index", "Inverted index: from each term to the places it occurs",
  "Precompute a dict from each word or character n-gram to the list of lines or documents containing it; a query intersects a few short lists instead of scanning everything.",
  "cs.algorithms-complexity: the B8 check 'choose an index structure for substring search over a million lines'.",
  [U("Code search keeps 'a posting list or inverted index, which lists, for every possible search term, the documents that contain that term'; with trigrams as terms a query is narrowed to a few candidate files that are then verified.", "COX"),
   U("BPE training is sped up 'by indexing the counts of all pairs'.", "A1")],
  "You can build a trigram index over 1,000 lines, answer a substring query by intersecting posting lists and verifying candidates, and compare its time with a full scan.",
  [("Russ Cox: Regular Expression Matching with a Trigram Index (sections 'Indexed Word Search' and 'Indexed Regular Expression Search')", "https://swtch.com/~rsc/regexp/regexp4.html")],
  2, [(P+"dictionaries-sets", "the index is a dict of lists"), (P+"strings", "terms are substrings"), (P+"lists-indexing-slicing", "posting lists are sorted lists that you intersect")])

N(D+"hash-functions", "Hash functions: any data to a fixed-size number",
  "A hash function turns any byte string into an integer of fixed size, deterministically, so that equal inputs give equal outputs and different inputs almost always differ; taking the remainder mod m picks one of m buckets.",
  "cs.data-structures.hashing: all three parts of the check (hash set, fingerprint, normalise-then-hash) start from what a hash function guarantees.",
  [U("A prompt-cache entry is 'a hash of the prefix'; 'changing any block at or before the breakpoint produces a different hash'.", "CACHE"),
   U("FineWeb computes 'MinHashes using 112 hash functions in total'.", "FINEWEB")],
  "You can write a toy hash (sum of byte values times position, mod 1,000), show two different strings that collide, and explain why the same string always gives the same value.",
  [("MIT 6.006 Lecture 4: Hashing", OCW6 + "lecture-4-hashing/")],
  2, [(T+"str-and-bytes", "a string must become bytes before it is hashed"), (T+"bits-and-bytes", "the output is a fixed number of bits"),
      ("elem.multiplication-division", "bucket = remainder after dividing by m"), (P+"functions", "a hash is a deterministic function")])

N(D+"hash-tables", "Hash tables: constant-time lookup by key",
  "Store each key in the bucket chosen by its hash; lookup, insert and membership take about one step on average regardless of size; Python's dict and set are hash tables.",
  "cs.data-structures.hashing: 'deduplicate a list of strings with a hash set'; cs.algorithms-complexity: B2 and B8 list hash maps among the basic structures.",
  [U("Exact dedup 'groups documents with identical hashes'.", "NEMO"),
   U("FineWeb's MinHash splits 112 hashes into '14 buckets of 8 hashes each'; documents sharing a bucket become candidate duplicates.", "FINEWEB")],
  "You can deduplicate a million strings with a set in one pass, and explain why it takes about n steps where comparing all pairs takes about n^2/2.",
  [("MIT 6.006 Lecture 4: Hashing (chaining, expected O(1))", OCW6 + "lecture-4-hashing/"),
   ("Open Data Structures (Python ed.), ch. 5 Hash Tables", "https://opendatastructures.org/ods-python/5_Hash_Tables.html")],
  2.5, [(D+"hash-functions", "the bucket is chosen by a hash"), (P+"lists-indexing-slicing", "buckets are slots of an array"),
        (P+"dictionaries-sets", "dict and set are what you use"), (A+"big-o-notation", "the benefit is O(1) against O(n)")])

N(D+"content-fingerprints", "Fingerprints: a short digest standing for the whole content",
  "A cryptographic hash such as MD5 (128 bits) or SHA-256 turns a document into a short digest, written in hex; equal digests are treated as equal content, so only digests need to be stored and compared.",
  "cs.data-structures.hashing: the check's '64-bit fingerprint over a billion items'; exact dedup at web scale stores digests, not documents.",
  [U("MAI removes 'exact duplicates using MD5 hashes', reducing the corpus from 794 billion to 423 billion documents, and uses 'SHA-256 question hashes' for its reasoning data.", "MAI"),
   U("NeMo Curator 'computes MD5 hashes for each document's text content'.", "NEMO")],
  "You can compute the SHA-256 hex digest of two files with hashlib, tell from the digests whether the files are identical, and say how many bits and hex digits the digest has.",
  [("Python docs: hashlib", PY + "library/hashlib.html")],
  1.5, [(D+"hash-functions", "a fingerprint is a hash with a large output"), (T+"hexadecimal", "digests are written in hex"),
        (T+"str-and-bytes", "you hash the encoded bytes of the text")])

N(D+"collision-probability-birthday-bound", "How likely is an accidental collision: the birthday bound",
  "Among n random b-bit values there are about n^2/2 pairs and each pair collides with chance 1/2^b, so the expected number of collisions is about n^2 / 2^(b+1); collisions become likely near n = 2^(b/2).",
  "cs.data-structures.hashing: the check 'estimate the collision probability for a 64-bit fingerprint over a billion items'.",
  [U("Using 128-bit MD5 digests over hundreds of billions of documents keeps accidental merges negligible; the same count with a 64-bit value would not.", "MAI")],
  "You can estimate the expected number of colliding pairs for 10^9 items with 64-bit and with 128-bit fingerprints, using powers of ten.",
  [("Wikipedia: Birthday problem (approximations section)", "https://en.wikipedia.org/wiki/Birthday_problem")],
  2, [(A+"counting-operations", "the number of pairs is n(n-1)/2"), ("elem.chance-and-likelihood", "each pair collides with a small chance"),
      ("elem.powers-and-roots", "2^64 and 2^128"), ("elem.estimation-and-orders-of-magnitude", "the answer is an order of magnitude"),
      ("elem.fractions-ratios-percentages", "a probability is a ratio")],
  note="The used_in claim's 64-bit comparison is my arithmetic (about 10^23 pairs against 2^64 values), not a statement in the source.")

N(D+"canonicalisation-before-hashing", "Normalise first: make equal content have equal bytes",
  "Hashes compare bytes exactly, so text that differs only in case, spacing, line endings or Unicode form must be rewritten to one canonical form before hashing, or duplicates are missed.",
  "cs.data-structures.hashing: the check ends 'explain why normalising text before hashing matters'.",
  [U("'We normalize documents by lowercasing and trimming whitespace, then remove exact duplicates using MD5 hashes.'", "MAI")],
  "You can show two strings that print the same but hash differently, write a normalise() that makes their digests equal, and name one difference it should not erase.",
  [("Unicode Standard Annex #15: Unicode Normalization Forms (section 1, Introduction)", "https://unicode.org/reports/tr15/"), ("Python docs: hashlib", PY + "library/hashlib.html")],
  1.5, [(D+"content-fingerprints", "it is done so that fingerprints match"), (P+"strings", "lower(), strip() and replace() do the rewriting"),
        (T+"unicode-normalisation", "the same visible text can have different code points")])

N(D+"hash-partitioning", "Partitioning by key hash: equal keys go to the same place",
  "Send each record to worker number hash(key) mod W; identical keys always land together and load spreads evenly, so each worker can group or deduplicate alone.",
  "cs.data-structures.hashing: the edge to data.distributed-processing - 'partitioning and shuffles route records by key hash so that duplicates meet on the same worker'.",
  [U("Llama 3 removes lines appearing 'more than 6 times in each bucket of 30M documents' - counting done per bucket.", "LLAMA3"),
   U("FineWeb deduplicates each crawl snapshot individually rather than globally, a choice of which records are brought together.", "FINEWEB")],
  "You can split a list of records into 4 shards by hash of a key, verify that equal keys share a shard, and report how even the shard sizes are.",
  [("MIT 6.006 Lecture 4: Hashing (hash to a range, universal hashing)", OCW6 + "lecture-4-hashing/")],
  1, [(D+"hash-functions", "the shard is hash mod W"), ("elem.sorting-and-grouping", "the goal is to group equal keys")])

# ---------------------------------------------------------------- text
N(T+"bits-and-bytes", "Bits and bytes",
  "A bit is one 0-or-1 choice; n bits can tell 2^n things apart; a byte is 8 bits, a number from 0 to 255; file and memory sizes are counted in bytes.",
  "cs.text.unicode-utf8: 'any text is a sequence of byte values 0-255' cannot be said without bytes. Also feeds hashing, memory cost and float formats.",
  [U("'The 256-length byte vocabulary': byte values are integers in the range 0 to 255.", "A1")],
  "You can say how many values 4, 8 and 16 bits can represent, and convert 200 to its 8-bit pattern and back.",
  [("Khan Academy: Digital information (bits and bytes)", KA + "computing/computers-and-internet/xcae6f4a7ff015e7d:digital-information")],
  1, [("elem.binary-numbers", "a byte is an 8-digit binary number"), ("elem.powers-and-roots", "n bits give 2^n values")])

N(T+"hexadecimal", "Hexadecimal: two digits per byte",
  "Base 16 with digits 0-9 and a-f; each hex digit is 4 bits, so a byte is exactly two hex digits (0x00 to 0xff); code points and digests are written this way.",
  "cs.text.unicode-utf8: code points are written U+00E9 and bytes as c3 a9; converting 'by hand' is done in hex.",
  [U("The handout shows UTF-8 output as Python bytes literals with \\x escapes, which are hex pairs.", "A1")],
  "You can convert 0xe9 to decimal and binary, and write the byte 11000011 in hex.",
  [("Math is Fun: Hexadecimals", MIF + "hexadecimals.html")],
  1, [(T+"bits-and-bytes", "one hex digit is four bits"), ("elem.counting-and-place-value", "it is place value in base 16")])

N(T+"ascii-table", "ASCII: the first 128 characters as numbers",
  "ASCII assigns the numbers 0-127 to English letters, digits, punctuation and control characters such as newline; each fits in one byte with the top bit 0.",
  "cs.text.unicode-utf8: UTF-8's one-byte range is ASCII, and legacy encodings differ only above 127, which is why mojibake hits accents and not English letters.",
  [U("The handout's first Unicode problem asks what chr(0) returns - an ASCII control character.", "A1")],
  "You can look up the numbers for 'A', 'a', '0' and space, and decode the bytes 72 105 33.",
  [("Wikipedia: ASCII (printable characters table)", "https://en.wikipedia.org/wiki/ASCII")],
  1, [(T+"bits-and-bytes", "each ASCII character is one byte"), ("elem.reading-graphs-and-tables", "it is a lookup table")])

N(T+"unicode-code-points", "Unicode code points: one number per character",
  "Unicode gives every character of every script a number (code point), written U+ and hex; ord() and chr() convert; a code point is an abstract number, not yet bytes.",
  "cs.text.unicode-utf8: the check 'convert a string to code points'.",
  [U("'Unicode is a text encoding standard that maps characters to integer code points'; training on code points directly would need a vocabulary of about 150K sparse items.", "A1")],
  "You can list the code points of 'naïve 牛 🙂' with ord, write them in U+ notation, and rebuild the string with chr.",
  [("Python HOWTO: Unicode (Definitions; Python's Unicode Support)", PY + "howto/unicode.html"),
   ("CS336 Assignment 1 handout, section 2.1 The Unicode Standard", "https://github.com/stanford-cs336/assignment1-basics/blob/main/cs336_assignment1_basics.pdf")],
  1.5, [(T+"ascii-table", "code points 0-127 are ASCII"), (T+"hexadecimal", "code points are written in hex"), (P+"strings", "a str is a sequence of code points")])

N(T+"utf8-encoding-rules", "UTF-8: the bit patterns for 1 to 4 bytes",
  "Code points up to 0x7f take one byte 0xxxxxxx; larger ones take a lead byte 110xxxxx, 1110xxxx or 11110xxx followed by continuation bytes 10xxxxxx, with the code point's bits filled in.",
  "cs.text.unicode-utf8: 'encode a string with accents, CJK characters and an emoji to UTF-8 bytes by hand-checking the lengths'.",
  [U("'One byte does not necessarily correspond to one Unicode character'; the tokenizer is trained on the UTF-8 byte sequence.", "A1"),
   U("'The BPE algorithm is byte-level because it runs on UTF-8 encoded strings.'", "MINBPE")],
  "You can encode U+00E9, U+725B and U+1F642 into UTF-8 bytes on paper and confirm each with str.encode.",
  [("Wikipedia: UTF-8, Description (code point to byte table and examples)", "https://en.wikipedia.org/wiki/UTF-8"),
   ("Python HOWTO: Unicode (Encodings)", PY + "howto/unicode.html")],
  2, [(T+"unicode-code-points", "it encodes code points"), (P+"bitwise-operations", "bits are placed by shift and mask"),
      (T+"bits-and-bytes", "the output is bytes")])

N(T+"utf8-validity-and-boundaries", "Not every byte sequence is text: boundaries and invalid UTF-8",
  "A continuation byte cannot start a character and a lead byte must be followed by the right number of continuations, so cutting bytes at an arbitrary offset or decoding them one by one fails; decoders raise an error or insert U+FFFD.",
  "cs.text.unicode-utf8: 'explain why slicing bytes at an arbitrary offset can produce invalid text'.",
  [U("The handout asks why decoding a UTF-8 byte string one byte at a time is incorrect, and for 'a two-byte sequence that does not decode to any Unicode character'.", "A1")],
  "You can give a byte slice of 'é牛' that fails to decode, explain which rule it breaks, and decode it with errors='replace'.",
  [("CS336 Assignment 1 handout, section 2.2 Unicode Encodings (problem unicode2)", "https://github.com/stanford-cs336/assignment1-basics/blob/main/cs336_assignment1_basics.pdf"),
   ("Wikipedia: UTF-8, Error handling", "https://en.wikipedia.org/wiki/UTF-8")],
  1.5, [(T+"utf8-encoding-rules", "validity is defined by the byte patterns"), (T+"str-and-bytes", "you observe it with bytes.decode")])

N(T+"str-and-bytes", "str and bytes in code: encode, decode, round trip",
  "Text (str, code points) and bytes are different types; encode('utf-8') goes one way, decode the other; list(b) gives integers 0-255, so any string becomes a sequence over a 256-symbol alphabet and back without loss.",
  "cs.text.unicode-utf8: 'explain why a byte-level tokenizer never needs an unknown token' - every string is some sequence of the 256 byte values.",
  [U("'minbpe always allocates the 256 individual bytes as tokens, and then merges bytes as needed from there.'", "MINBPE"),
   U("DeepSeek-V3's tokenizer 'employs Byte-level BPE' with a 128K vocabulary.", "DSV3")],
  "You can turn any string into a list of ints 0-255 and back, show len(s) and len(s.encode()) differ for non-English text, and explain why no input can fall outside the 256 symbols.",
  [("Python HOWTO: Unicode (The String Type; Converting to Bytes)", PY + "howto/unicode.html"), ("minbpe lecture notes", "https://github.com/karpathy/minbpe/blob/master/lecture.md")],
  1.5, [(P+"strings", "str is the text type"), (T+"utf8-encoding-rules", "encode applies the UTF-8 rules"), (P+"lists-indexing-slicing", "bytes behave as a list of ints")])

N(T+"legacy-encodings-and-mojibake", "Other encodings and what a wrong decode looks like",
  "Before UTF-8, encodings such as Latin-1 and Windows-1252 used one byte per character with different meanings above 127; decoding UTF-8 bytes with one of them gives recognisable garbage (Ã© for é), and files can declare the wrong encoding.",
  "cs.text.unicode-utf8: 'recognise mojibake from a wrong decode'.",
  [U("'We infer document encodings rather than assuming UTF-8', for web data 'with legacy, missing, or incorrectly declared encodings'.", "MAI")],
  "You can produce mojibake by decoding UTF-8 bytes as Latin-1, recognise the pattern in a sample, and reverse it.",
  [("ftfy documentation: explanation of mojibake and how it is detected", "https://ftfy.readthedocs.io/en/latest/explain.html")],
  1.5, [(T+"str-and-bytes", "mojibake is a decode with the wrong codec"), (T+"ascii-table", "encodings agree on 0-127 and differ above")])

N(T+"unicode-normalisation", "One visible character, several code-point sequences: NFC and NFD",
  "é can be one code point (U+00E9) or e plus a combining accent (U+0065 U+0301); normalisation forms rewrite text to a single choice (NFC composed, NFD decomposed, NFKC also folding look-alikes).",
  "cs.text.unicode-utf8: B4's definition includes 'normalisation forms'; without it equal-looking strings give different bytes, tokens and hashes.",
  [U("Exact dedup hashes normalised text; two documents that differ only in composed versus decomposed accents would otherwise be kept as distinct.", "MAI")],
  "You can build both forms of 'é', show they compare unequal and have different UTF-8 lengths, and make them equal with unicodedata.normalize.",
  [("Python docs: unicodedata.normalize", PY + "library/unicodedata.html"), ("Unicode Standard Annex #15: Unicode Normalization Forms", "https://unicode.org/reports/tr15/")],
  1.5, [(T+"unicode-code-points", "the forms differ in code points"), (T+"str-and-bytes", "you see the difference in the encoded bytes")],
  note="MAI states lowercasing and whitespace trimming only; Unicode-form normalisation at MAI is not stated in the source.")

# ---------------------------------------------------------------- numerics
N(M+"fixed-width-integers", "Whole numbers in a fixed number of bits",
  "n bits hold the integers 0 to 2^n - 1 (or about half that range each side of zero when signed); representing a count up to N needs ceil(log2 N) bits; going past the top wraps or fails.",
  "math.numerics.floating-point: the B1 check 'say how many bits a position index needs for context length n'; the exponent field of a float is such an integer.",
  [U("Constant-bit against log-precision is the line between AC0 and TC0 for constant-depth transformers: log n bits are what it takes to index n positions.", "LI")],
  "You can give the largest value of an unsigned 8-, 16- and 32-bit integer and the number of bits needed to index 1,000,000 positions.",
  [("NumPy user guide: Data types (integer types, overflow)", "https://numpy.org/doc/stable/user/basics.types.html")],
  1, [("elem.binary-numbers", "the integer is a binary number"), (T+"bits-and-bytes", "widths come in bytes"),
      (A+"logarithm-as-repeated-halving", "bits needed is log2 of the range")])

N(M+"binary-fractions", "Fractions in binary: halves, quarters, eighths",
  "Digits after the binary point are worth 1/2, 1/4, 1/8, ...; only fractions whose denominator is a power of 2 terminate, so 0.1 in binary repeats for ever, as 1/3 does in decimal.",
  "math.numerics.floating-point: 'explain why 0.1 + 0.2 != 0.3' - none of the three is exactly representable.",
  [U("Operations 'that should have agreed on the highest probability token were running at different precision levels': the same real number is stored as different binary fractions in bf16 and fp32.", "POST")],
  "You can write 0.625 in binary exactly, and show the first eight binary digits of 0.1 and why they never end.",
  [("The Python Tutorial, ch. 15 Floating-Point Arithmetic: Issues and Limitations", PY + "tutorial/floatingpoint.html")],
  1.5, [("elem.binary-numbers", "place value in base 2"), ("elem.fractions-ratios-percentages", "halves, quarters, eighths"),
        ("elem.decimals-and-rounding", "the decimal analogue: 1/3 = 0.333...")])

N(M+"scientific-notation", "Scientific notation: digits times a power of the base",
  "Write a number as a significand with one digit before the point times a power (6.02 x 10^23, or 1.01 x 2^3 in binary); the exponent sets the size, the significand's length sets the precision.",
  "math.numerics.floating-point: sign, exponent and mantissa are scientific notation in base 2.",
  [U("E4M3 and E5M2 trade bits between the exponent (range) and the mantissa (precision) within 8 bits.", "FP8")],
  "You can write 0.00042 and 5,300,000 in scientific notation, and 6.5 as 1.101 x 2^2.",
  [("Math is Fun: Scientific Notation", MIF + "numbers/scientific-notation.html"),
   ("Khan Academy: Scientific notation (8th grade)", KA + "math/cc-eighth-grade-math/cc-8th-numbers-operations/cc-8th-scientific-notation/v/scientific-notation")],
  1.5, [("elem.powers-and-roots", "powers of 10 and 2"), ("elem.decimals-and-rounding", "the significand is a decimal"),
        ("elem.negative-numbers", "negative exponents mean small numbers"), ("elem.estimation-and-orders-of-magnitude", "the exponent is the order of magnitude")])

N(M+"sign-exponent-mantissa", "Decoding a float: sign, biased exponent, mantissa",
  "A float's bits are three fields: 1 sign bit, an exponent stored as an integer minus a bias, and mantissa bits that are the fraction after an implicit leading 1; value = (-1)^s x 1.m x 2^(e - bias).",
  "math.numerics.floating-point: 'decode a 16-bit float's bit pattern' (B2), 'decode a BF16 and an E4M3 bit pattern by hand' (B7).",
  [U("FP8 comes as 'E4M3 (4-bit exponent and 3-bit mantissa) and E5M2 (5-bit exponent and 2-bit mantissa)'.", "FP8"),
   U("DeepSeek-V3 'adopt[s] the E4M3 format on all tensors for higher precision'.", "DSV3")],
  "You can decode the 16-bit pattern 0 10001 0100000000 to its decimal value and encode 0.15625 as a half-precision pattern.",
  [("Floating Point Visually Explained (Fabien Sanglard)", "https://fabiensanglard.net/floating_point_visually_explained/"),
   ("float.exposed: interactive bit-pattern explorer (half, bfloat16, single)", "https://float.exposed/")],
  2.5, [(M+"binary-fractions", "the mantissa is a binary fraction"), (M+"scientific-notation", "the layout is binary scientific notation"),
        (M+"fixed-width-integers", "the exponent field is a small integer"), (P+"bitwise-operations", "fields are cut out by shift and mask"),
        ("elem.negative-numbers", "the bias makes negative exponents")])

N(M+"float-formats-compared", "FP32, FP16, BF16, FP8 and FP4: bits, range, precision",
  "The same layout with different field widths: FP32 = 8 exponent + 23 mantissa bits, FP16 = 5 + 10, BF16 = 8 + 7, FP8 E4M3 = 4 + 3, E5M2 = 5 + 2, FP4 E2M1 = 2 + 1; exponent bits set largest and smallest value, mantissa bits set relative precision.",
  "math.numerics.floating-point: 'state the mantissa and exponent bits of FP32, BF16 and FP16' (B3); 'give each format's largest value, smallest normal and relative precision' (B7).",
  [U("gpt-oss quantises weights to MXFP4 so that the larger model 'fit[s] on a single 80GB GPU'.", "GPTOSS"),
   U("Claude computes next-token probabilities in bf16 while the vector processor is fp32-native.", "POST")],
  "You can fill in a table of exponent bits, mantissa bits, largest value and machine epsilon for FP32, FP16, BF16 and E4M3, and say which of FP16 and BF16 overflows first.",
  [("Higham: What Is Bfloat16 Arithmetic? (comparison table with fp16, fp32)", "https://nhigham.com/2020/06/02/what-is-bfloat16-arithmetic/"),
   ("FP8 Formats for Deep Learning, sections 2-3 (E4M3, E5M2 tables)", "https://arxiv.org/abs/2209.05433")],
  2, [(M+"sign-exponent-mantissa", "each format is that layout with other widths")], status="current",
  note="FP8 and FP4 formats are recent (2022-2025) and still changing across hardware generations.")

N(M+"special-values-and-subnormals", "Zero, infinity, NaN and subnormal numbers",
  "The all-ones exponent encodes infinity and NaN (results of overflow and of undefined operations such as inf - inf); the all-zeros exponent encodes zero and subnormals, which fill the gap below the smallest normal number.",
  "math.numerics.floating-point: 'show a softmax overflow' - the visible symptom is inf and then NaN; 'smallest normal' in B7's check is defined against subnormals.",
  [U("'exp(v_i) can become inf for large values (then, inf / inf = NaN).'", "A1"),
   U("E4M3 extends its range by not representing infinities and keeping a single NaN pattern.", "FP8")],
  "You can produce inf and NaN in NumPy from finite inputs, test for them with isinf and isnan, and say what x * 0 gives when x is inf.",
  [("Higham: What Is IEEE Standard Arithmetic? (exceptions, subnormals)", "https://nhigham.com/2020/05/07/what-is-ieee-standard-arithmetic/")],
  1.5, [(M+"sign-exponent-mantissa", "they are reserved exponent patterns")])

N(M+"relative-and-absolute-error", "Absolute and relative error",
  "Absolute error is |computed - true|; relative error divides it by |true|; floats keep relative error roughly constant across sizes, not absolute error.",
  "math.numerics.floating-point: 'relative precision' of a format (B7) and 'relative loss error below 0.25 %' are relative errors.",
  [U("'The relative loss error of our FP8-training model remains consistently below 0.25%' compared with BF16.", "DSV3")],
  "You can compute the absolute and relative error of 3.14 as an approximation of pi, and of 1,000,001 stored as 1,000,000.",
  [("Math is Fun: Percentage Error", MIF + "numbers/percentage-error.html")],
  1, [("elem.fractions-ratios-percentages", "relative error is a ratio"), ("elem.addition-subtraction", "absolute error is a difference")])

N(M+"rounding-and-machine-epsilon", "Rounding to the nearest float; spacing and machine epsilon",
  "Every result is rounded to the nearest representable number; neighbours near x are about x times 2^-(mantissa bits) apart; machine epsilon is that gap at 1.0 and bounds the relative error of one operation.",
  "math.numerics.floating-point: 'explain why 0.1 + 0.2 != 0.3' (three roundings that do not cancel).",
  [U("'Accumulation precision of FP8 GEMM on NVIDIA H800 GPUs is limited to retaining around 14 bits', far below FP32's mantissa.", "DSV3")],
  "You can print 0.1 + 0.2 to 20 digits and explain each digit's origin, and compute machine epsilon for FP32, FP16 and BF16 from their mantissa widths.",
  [("Higham: What Is Floating-Point Arithmetic? (spacing, unit roundoff)", "https://nhigham.com/2020/05/04/what-is-floating-point-arithmetic/"),
   ("The Python Tutorial, ch. 15 Floating-Point Arithmetic: Issues and Limitations", PY + "tutorial/floatingpoint.html")],
  2, [(M+"sign-exponent-mantissa", "spacing follows from the mantissa width"), (M+"relative-and-absolute-error", "epsilon is a relative error"),
      ("elem.decimals-and-rounding", "rounding to a fixed number of digits")])

N(M+"overflow-and-underflow", "Overflow and underflow",
  "A result larger than the format's maximum becomes inf (overflow); one smaller than its smallest number becomes 0 (underflow); exp() reaches both quickly: exp(12) already exceeds FP16's maximum of 65,504.",
  "math.numerics.floating-point: 'show exp(100) overflowing in half precision' (B2).",
  [U("float16 gradients that are too small 'will flush to zero (underflow), so the update for the corresponding parameters will be lost'; GradScaler exists to prevent this.", "AMP"),
   U("The handout tells students to 'upcast your input to torch.float32 to prevent overflow when you square the input' in RMSNorm.", "A1")],
  "You can find by experiment the smallest x for which exp(x) is inf in float16, float32 and float64, and the largest negative x for which exp(x) is 0.",
  [("Goldberg, What Every Computer Scientist Should Know About Floating-Point Arithmetic (sections on exceptions, infinity)", "https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html"),
   ("PyTorch docs: Automatic Mixed Precision (gradient scaling)", "https://docs.pytorch.org/docs/stable/amp.html")],
  1.5, [(M+"float-formats-compared", "the limits are per format"), (M+"special-values-and-subnormals", "the results are inf and 0"),
        ("math.calculus.exponentials-logarithms", "exp is what overflows in practice")])

N(M+"absorption-and-non-associativity", "Small plus large: absorption, and why order of addition matters",
  "When an addend is smaller than half the gap between floats near the running total it vanishes (1.0 + 1e-3 = 1.0 in BF16); therefore (a + b) + c can differ from a + (b + c).",
  "math.numerics.floating-point: 'show in code that 1.0 + 1e-3 equals 1.0 in BF16 but not in FP32' (B3); B1's definition names non-associativity.",
  [U("Llama 3 uses 'FP32 gradient accumulation during backward computation over multiple micro-batches'.", "LLAMA3"),
   U("DeepSeek-V3 promotes partial sums to FP32 every 128 elements because FP8 accumulation keeps only about 14 bits.", "DSV3")],
  "You can show 1.0 + 1e-3 == 1.0 in bfloat16 but not float32, and give three floats whose sum depends on the order of addition.",
  [("Goldberg, What Every Computer Scientist Should Know About Floating-Point Arithmetic (rounding error; summation)", "https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html")],
  1.5, [(M+"rounding-and-machine-epsilon", "absorption is rounding against the local spacing"), (M+"float-formats-compared", "the threshold differs by format"),
        (M+"float-dtypes-in-code", "the check is done in code")])

N(M+"catastrophic-cancellation", "Subtracting nearly equal numbers loses digits",
  "If a and b agree in their leading digits, a - b keeps only the trailing ones, so small relative errors in a and b become a large relative error in the difference.",
  "math.numerics.floating-point: B5's definition lists cancellation; naive log(exp(a) + exp(b)) and variance formulas fail this way.",
  [U("PyTorch autocast runs sum, log, exp, softmax and cross_entropy in float32 even inside a half-precision region, because their intermediate differences and sums lose too much at 16 bits.", "AMP")],
  "You can evaluate (1 + 1e-8) - 1 in float32 and float64, state the relative error of each, and rewrite one formula to avoid the subtraction.",
  [("Wikipedia: Catastrophic cancellation (worked examples)", "https://en.wikipedia.org/wiki/Catastrophic_cancellation")],
  1, [(M+"rounding-and-machine-epsilon", "the inputs carry rounding error"), (M+"relative-and-absolute-error", "the damage is in relative error")],
  note="The AMP doc lists the float32 ops; the stated reason is my summary.")

N(M+"log-sum-exp", "The log-sum-exp trick: subtract the maximum first",
  "log(sum exp(x_i)) = m + log(sum exp(x_i - m)) with m = max x_i; after the shift the largest exponent is exp(0) = 1, so nothing overflows; the same shift makes softmax and cross-entropy finite.",
  "math.numerics.floating-point: 'show a softmax overflow and fix it with log-sum-exp' (B1, B2, B5).",
  [U("Softmax is implemented by 'subtract[ing] the largest entry of v from all elements of v, making the new largest entry 0'; cross-entropy must 'subtract the largest element for numerical stability'.", "A1"),
   U("Chinchilla fits its scaling law by minimising a Huber loss on a log-sum-exp of three terms.", "CHIN")],
  "You can show log(exp(1000) + exp(1001)) returning inf naively and 1001.313 with the shift, and write a softmax that is finite for logits of 10,000.",
  [("Higham: What Is the Log-Sum-Exp Function?", "https://nhigham.com/2021/01/05/what-is-the-log-sum-exp-function/"),
   ("CS336 Assignment 1 handout, section 3.4.4 (softmax inside scaled dot-product attention) and 4.1 (cross-entropy loss)", "https://github.com/stanford-cs336/assignment1-basics/blob/main/cs336_assignment1_basics.pdf")],
  1.5, [(M+"overflow-and-underflow", "it exists to avoid overflow"), ("math.calculus.exponentials-logarithms", "it uses exp(a - m) = exp(a) / exp(m)"),
        (P+"numpy-arrays", "you implement it on arrays")],
  note="Handout section numbers are from the 2026 PDF layout and may shift between course years.")

N(M+"float-dtypes-in-code", "Float types in code: dtypes, casting, inspecting bits",
  "Arrays carry a dtype (float64, float32, float16; bfloat16 in PyTorch); astype/to converts with rounding; np.finfo reports max, tiny and eps; struct or .view shows the raw bits.",
  "math.numerics.floating-point: every check says 'show in code' - you must be able to create a value in a chosen format and look at it.",
  [U("Autocast uses 'torch.float16 for CUDA and torch.bfloat16 for CPU' by default.", "AMP"),
   U("The fix after the top-k incident 'standardized some additional operations on fp32 precision'.", "POST")],
  "You can cast 0.1 to float16, float32 and float64, print each to 20 digits and as a bit pattern, and read eps and max for each from finfo.",
  [("NumPy user guide: Data types", "https://numpy.org/doc/stable/user/basics.types.html"), ("NumPy reference: numpy.finfo", "https://numpy.org/doc/stable/reference/generated/numpy.finfo.html"),
   ("Python docs: struct (pack/unpack floats)", PY + "library/struct.html")],
  1.5, [(P+"numpy-arrays", "dtype is an array property"), (M+"float-formats-compared", "you need to know what the dtypes are")])

# ---------------------------------------------------------------- edges into the leaves
LEAF_NEEDS = {
 "cs.programming.python": [
  (P+"loops", "per-row and per-character processing"), (P+"functions", "'a program with functions'"),
  (P+"strings", "text processing and output parsing"), (P+"lists-indexing-slicing", "sequences of records and ids"),
  (P+"dictionaries-sets", "'counts byte-pair frequencies with a dictionary'"), (P+"classes-objects", "'a class with state and methods'"),
  (P+"names-and-function-objects", "'explain how replacing a function at run time changes a caller's behaviour'"),
  (P+"files-text-io", "'reads a text file'"), (P+"structured-data-json-csv", "'loads a JSONL dataset', 'load a CSV of runs'"),
  (P+"exceptions-tracebacks", "'debug a shape error from its traceback', 'handles errors'"),
  (P+"command-line-scripts", "'a command-line program'"), (P+"modules-packages-environments", "'packages and virtual environments'"),
  (P+"subprocesses", "'runs a subprocess, captures its output and parses it'"), (P+"assert-and-test-functions", "'passes a unit test you wrote'"),
  (P+"iterators-generators-streaming", "'streams a compressed JSONL file'"), (P+"numpy-vectorisation-broadcasting", "'vectorise a loop with NumPy'"),
  (P+"plotting-line-and-log-axes", "'make a log-log plot'"), (A+"measuring-running-time", "'write and time a vectorised numerical routine'")],
 "cs.algorithms-complexity": [
  (A+"big-o-notation", "'give the running time of a simple algorithm in big-O'"), (A+"memory-cost", "'state its time and space complexity'"),
  (A+"summing-costs-over-steps", "'cost of a 100-step agent run with and without prefix reuse'"),
  (A+"measuring-running-time", "checking a claimed cost by experiment"),
  (A+"sorting-merge-sort", "sorting is listed in the B4 and B8 definitions"), (A+"heaps-top-k", "'implement top-k selection in O(n log k)'"),
  (A+"greedy-algorithms", "greedy algorithms are in the B2 definition; BPE is one"),
  (A+"incremental-updates-and-caching", "'maintaining pair counts incrementally'"),
  (A+"dynamic-programming-tables", "'implement a dynamic-programming solution'"),
  (A+"graph-traversal-shortest-path", "'solve a shortest-path problem'"), (A+"tree-search-branching-depth", "search cost from branching factor and depth"),
  (D+"inverted-index", "'choose an index structure for substring search'"), (D+"hash-tables", "hash maps are in the B2 and B8 definitions"),
  (D+"binary-trees", "trees are in the B8 definition; prefix codes are binary trees"),
  (A+"turing-machines", "'Turing machines as the model of computation'"), (A+"halting-problem", "'explain why the halting problem is undecidable'"),
  (A+"polynomial-time-and-p", "'define P and NP'"), (A+"np-and-verification", "'define P and NP'"), (A+"reductions", "reductions are in the B1 definition")],
 "cs.data-structures.hashing": [
  (D+"hash-functions", "what a hash guarantees"), (D+"hash-tables", "'deduplicate a list of strings with a hash set'"),
  (D+"content-fingerprints", "'a 64-bit fingerprint'"), (D+"collision-probability-birthday-bound", "'estimate the collision probability'"),
  (D+"canonicalisation-before-hashing", "'why normalising text before hashing matters'"), (D+"hash-partitioning", "routing records by key hash")],
 "cs.text.unicode-utf8": [
  (T+"hexadecimal", "code points and bytes are written in hex"), (T+"unicode-code-points", "'convert a string to code points'"),
  (T+"utf8-encoding-rules", "'encode to UTF-8 bytes by hand'"), (T+"utf8-validity-and-boundaries", "'slicing bytes at an arbitrary offset'"),
  (T+"str-and-bytes", "'why a byte-level tokenizer never needs an unknown token'"),
  (T+"legacy-encodings-and-mojibake", "'recognise mojibake from a wrong decode'"), (T+"unicode-normalisation", "'normalisation forms'")],
 "math.numerics.floating-point": [
  (M+"fixed-width-integers", "'how many bits a position index needs'"), (M+"sign-exponent-mantissa", "'decode a 16-bit float's bit pattern'"),
  (M+"float-formats-compared", "'mantissa and exponent bits of FP32, BF16 and FP16'"), (M+"special-values-and-subnormals", "inf, NaN and 'smallest normal'"),
  (M+"rounding-and-machine-epsilon", "'why 0.1 + 0.2 != 0.3'"), (M+"overflow-and-underflow", "'exp(100) overflowing in half precision'"),
  (M+"absorption-and-non-associativity", "'1.0 + 1e-3 equals 1.0 in BF16'"), (M+"catastrophic-cancellation", "cancellation is in the B5 definition"),
  (M+"log-sum-exp", "'fix it with log-sum-exp'"), (M+"float-dtypes-in-code", "'show in code'")],
}
for leaf, needs in LEAF_NEEDS.items():
    for pre, why in needs:
        EDGES.append([pre, leaf, why])

EXCLUDED = [
 {"name": "Binary search", "reason": "Drafted as an atom and removed: no parent competence check fails without it (the index check is met by an inverted index; the O(log n) idea is carried by logarithm-as-repeated-halving and heaps)."},
 {"name": "Fitting a line / least squares (np.polyfit)", "reason": "Needed by B5's Python check ('fit a line') but it is a statistics idea, owned by the stats/regression area (scaling.law-fitting-procedure, math.stats.*); not duplicated here."},
 {"name": "PyTorch tensors and autograd", "reason": "Already a node (cs.programming.pytorch-autodiff) that depends on cs.programming.python; not one of the leaves given."},
 {"name": "Regular expressions", "reason": "Used for pre-tokenisation in CS336, but no parent competence check requires writing one; str.split covers the checks."},
 {"name": "Decorators, inheritance, async, type hints", "reason": "No parent competence check needs them."},
 {"name": "Interactive debugger (pdb)", "reason": "Covered by se.testing-and-debugging, another area's leaf; the traceback atom is what the Python checks need."},
 {"name": "Quicksort, insertion sort, selection sort, AVL trees, linear sorting", "reason": "One n log n sort is enough to complete the checks; the rest is breadth."},
 {"name": "Dijkstra, Bellman-Ford, weighted shortest paths", "reason": "The check asks for shortest path by dynamic programming; BFS plus a DP table completes it. Weighted variants belong with rl.mdp-bellman if needed."},
 {"name": "Master theorem and recurrence solving", "reason": "The checks need the n log n result for merge sort, argued by counting levels, not the general theorem."},
 {"name": "NP-completeness proofs (Cook-Levin), PSPACE, hierarchy theorems", "reason": "The check is 'define P and NP'; these are beyond it and belong to cs.theory.circuit-complexity-formal-languages if anywhere."},
 {"name": "Circuit classes AC0 / TC0", "reason": "Already a node (cs.theory.circuit-complexity-formal-languages) downstream of this leaf."},
 {"name": "Suffix arrays, tries, B-trees", "reason": "Alternative index structures; the inverted (n-gram) index is sufficient for the B8 check."},
 {"name": "Cryptographic properties of hashes (preimage resistance, attacks on MD5)", "reason": "Dedup uses digests as fingerprints against accidental collisions only; adversarial collisions are not needed for any dependent."},
 {"name": "MinHash and locality-sensitive hashing", "reason": "Already a node (data.minhash-lsh) that depends on the hashing leaf."},
 {"name": "Open addressing, universal hashing proofs, resizing analysis", "reason": "Implementation detail of hash tables; the checks use dict/set and the O(1) expectation."},
 {"name": "UTF-16, UTF-32, byte-order marks, surrogate pairs", "reason": "Training and web data are handled as UTF-8 bytes; the other encodings are not needed for any check."},
 {"name": "Grapheme clusters, bidirectional text, emoji ZWJ sequences", "reason": "Tokenisers and dedup work on code points and bytes; display-level units are a tangent."},
 {"name": "History of character sets (EBCDIC, code pages)", "reason": "History; only the fact that legacy single-byte encodings exist is needed (mojibake atom)."},
 {"name": "Decimal floating point, extended precision, fused multiply-add, rounding-mode control", "reason": "No dependent uses them."},
 {"name": "Kahan summation and stochastic rounding", "reason": "Belong to the existing node math.numerics.rounding-error-accumulation, downstream of this leaf."},
 {"name": "Interval arithmetic, condition numbers, backward error analysis", "reason": "Numerical-analysis theory beyond what any parent check needs."},
 {"name": "Block scaling of FP8/FP4 (MX formats, per-tile scale factors)", "reason": "Already a node (sys.quantisation-block-scaling) downstream of this leaf."},
]

# ---------------------------------------------------------------- checks
ids = [n["id"] for n in NODES]
assert len(ids) == len(set(ids)), [i for i, c in collections.Counter(ids).items() if c > 1]
known = set(ids) | set(LEAVES) | EXTERNAL
for a, b, _ in EDGES:
    assert a in known, ("unknown prereq", a, b)
    assert b in known, ("unknown dependent", a, b)
assert len({(a, b) for a, b, _ in EDGES}) == len(EDGES), "duplicate edge"
pre, dep = collections.defaultdict(list), collections.defaultdict(list)
for a, b, _ in EDGES:
    pre[b].append(a); dep[a].append(b)
kind = {n["id"]: n["kind"] for n in NODES}
for n in NODES:
    i = n["id"]
    assert n["hours"] <= 3, i
    assert n["competence_check"].startswith("You can"), i
    assert n["learn_from"], i
    if n["kind"] == "elementary":
        assert not pre[i], ("elementary with prereqs", i); assert dep[i], ("unused elementary", i)
    else:
        assert pre[i], ("atom with no prereq", i); assert dep[i], ("atom feeding nothing", i)
        own = i.startswith((P, "cs.algorithms", D, T, M))
        assert own, ("outside prefix", i)
# acyclic + every atom bottoms out in elementary or an external leaf
state = {}
def bottoms(x, path=()):
    assert state.get(x) != 1, ("cycle", path + (x,))
    if x in state: return
    state[x] = 1
    if x not in EXTERNAL and kind.get(x) != "elementary":
        assert pre[x], ("dead end", x)
        for p in pre[x]: bottoms(p, path + (x,))
    state[x] = 2
for l in LEAVES: bottoms(l)
assert set(ids) <= set(state), ("not reachable from a leaf", set(ids) - set(state))
# level = shortest distance up to a leaf
level = {l: 0 for l in LEAVES}; q = collections.deque(LEAVES)
while q:
    x = q.popleft()
    for p in pre[x]:
        if p not in level: level[p] = level[x] + 1; q.append(p)
for n in NODES:
    i = n["id"]
    if n["kind"] == "elementary":
        n["used_in"] = [{"claim": "chain: feeds " + ", ".join(sorted(dep[i])[:6]) + (" ..." if len(dep[i]) > 6 else "")}]
    else:
        if level[i] <= 2: assert n["used_in"] and all("url" in u for u in n["used_in"]), ("needs sourced used_in", i)
        assert n["used_in"], i

OUT.write_text(json.dumps({"area": "computing", "expands": LEAVES, "nodes": NODES, "edges": EDGES, "excluded": EXCLUDED},
                          indent=1, ensure_ascii=False))
json.loads(OUT.read_text())
atoms = [n for n in NODES if n["kind"] == "atom"]
print("nodes", len(NODES), "atoms", len(atoms), "elementary", len(NODES) - len(atoms), "edges", len(EDGES))
print("hours atoms", sum(n["hours"] for n in atoms), "max level", max(level[i] for i in ids))
print("levels", collections.Counter(level[i] for i in ids))
fan = sorted(((len(dep[i]), i) for i in ids), reverse=True)[:22]
for c, i in fan: print(f"  {c:3d} {i}")
tags = collections.Counter(u.get("tag", "chain") for n in NODES for u in n["used_in"])
print("tags", dict(tags))
for l in LEAVES: print(l, len(pre[l]), "direct prereqs")
urls = sorted({x["url"] for n in NODES for x in n["learn_from"]} | {u["url"] for n in NODES for u in n["used_in"] if "url" in u})
Path(__file__).with_name("all_urls.txt").write_text("\n".join(urls) + "\n")
