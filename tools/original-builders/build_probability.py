"""Build subgraph_probability.json for the Atoms pass (area: probability)."""
import json
from pathlib import Path

OUT = Path("~/llm-learning-graph/research_notes/Atoms/subgraph_probability.json")
P = "https://chrispiech.github.io/probabilityForComputerScientists/en/"
MF = "https://www.mathsisfun.com/"
KP = "https://homes.cs.washington.edu/~karlin/GameTheoryBook.pdf"

def L(title, url):
    return {"title": title, "url": url}

def piech(section, path):
    return L(f"Piech, Probability for Computer Scientists (Stanford CS109 reader), '{section}'", P + path)

def KPch(sec):
    return L(f"Karlin & Peres, Game Theory, Alive (AMS 2017), Ch. 2 'Two-person zero-sum games', {sec}", KP)

# ---- sources (tag = how evidence was obtained; via = who fetched it if not this pass)
def S(claim, title, year, url, tag, via=None):
    d = {"claim": claim, "title": title, "year": year, "url": url, "tag": tag}
    if via: d["via"] = via
    return d

MILLER = ("Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (Miller, Anthropic)", 2024, "https://arxiv.org/html/2411.00640v1")
HF = ("How to generate text: using different decoding methods (Hugging Face blog)", 2020, "https://huggingface.co/blog/how-to-generate")
LEV = ("Fast Inference from Transformers via Speculative Decoding (Leviathan, Kalman, Matias, ICML 2023)", 2023, "https://arxiv.org/abs/2211.17192")
KUT = ("Evaluating Control Protocols for Untrusted AI Agents (Kutasov et al.)", 2025, "https://arxiv.org/abs/2511.02997")
SHUM = ("AI models collapse when trained on recursively generated data (Shumailov et al., Nature 631)", 2024, "https://www.pure.ed.ac.uk/ws/portalfiles/portal/460496122/ShumailovEtalNature2024AIModelsCollapseWhen.pdf")
DSV3 = ("DeepSeek-V3 Technical Report", 2024, "https://arxiv.org/html/2412.19437v2")
DELETANG = ("Language Modeling Is Compression (Deletang et al., ICLR 2024)", 2024, "https://arxiv.org/abs/2309.10668")
XIE = ("An Explanation of In-context Learning as Implicit Bayesian Inference (Xie et al., ICLR 2022)", 2022, "https://arxiv.org/abs/2111.02080")
APOLLO = ("Detecting Strategic Deception Using Linear Probes (Goldowsky-Dill et al., Apollo)", 2025, "https://arxiv.org/abs/2502.03407")
GEMPROBE = ("Building Production-Ready Probes For Gemini (Kramar et al., Google DeepMind)", 2026, "https://arxiv.org/abs/2601.11516")
STRUCT = ("Introducing Structured Outputs in the API (OpenAI)", 2024, "https://openai.com/index/introducing-structured-outputs-in-the-api/")
LLAMA3 = ("The Llama 3 Herd of Models (Meta)", 2024, "https://arxiv.org/abs/2407.21783")
ERDIL = ("Inference Economics of Language Models (Erdil, Epoch AI)", 2025, "https://arxiv.org/html/2506.04645v1")
TRINITY = ("Arcee Trinity Large Technical Report", 2026, "https://arxiv.org/html/2602.17004v1")
NVFP4 = ("Pretraining Large Language Models with NVFP4 (NVIDIA, v2)", 2026, "https://arxiv.org/html/2509.25149v2")
FINEWEB = ("The FineWeb Datasets (Hugging Face)", 2024, "https://arxiv.org/html/2406.17557v2")
METRHACK = ("Recent Frontier Models Are Reward Hacking (METR)", 2025, "https://metr.org/blog/2025-06-05-recent-reward-hacking")
EPOCH = ("Updating the ECI methodology to use a Bayesian model (Epoch AI)", 2026, "https://epoch.ai/publications/eci-bayesian-methodology")
CODEX = ("Evaluating Large Language Models Trained on Code (Chen et al.), unbiased pass@k estimator", 2021, "https://arxiv.org/abs/2107.03374")
R1 = ("DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning", 2025, "https://arxiv.org/html/2501.12948v1")
MAI = ("MAI-Thinking-1: Building a Hill-Climbing Machine (Microsoft AI)", 2026, "https://microsoft.ai/pdf/mai-thinking-1.pdf")
GPTOSS = ("gpt-oss-120b & gpt-oss-20b Model Card", 2025, "https://arxiv.org/html/2508.10925v1")
KHAN = ("Debating with More Persuasive LLMs Leads to More Truthful Answers (Khan et al.)", 2024, "https://arxiv.org/abs/2402.06782")
GREEN = ("AI Control: Improving Safety Despite Intentional Subversion (Greenblatt et al.)", 2023, "https://arxiv.org/abs/2312.06942")
PFN = ("Transformers Can Do Bayesian Inference (Muller et al., rev. 2024)", 2024, "https://arxiv.org/abs/2112.10510")
CS336 = ("Stanford CS336 Language Modeling from Scratch, Spring 2026 (course page)", 2026, "https://cs336.stanford.edu/")

def s(src, claim, tag="fetched", via=None):
    return S(claim, src[0], src[1], src[2], tag, via)

THIS = None  # fetched in this pass
def g(branch):
    return f"graph evidence (branch {branch}, fetched there; not re-fetched in this pass)"

nodes, edges = [], []

def atom(id, name, definition, necessity, check, learn, hours, used_in, prereqs, status="stable-foundation", note="Standard school/undergraduate material, unchanged for decades."):
    nodes.append({"id": id, "name": name, "kind": "atom", "definition": definition, "necessity": necessity,
                  "used_in": used_in, "competence_check": check, "learn_from": learn, "hours": hours,
                  "status": status, "status_note": note})
    for p, why in prereqs:
        edges.append([p, id, why])

def feeds(child, parent, why):
    edges.append([child, parent, why])

# ------------------------------------------------------------------ elementary layer
ELEM = {
 "elem.counting-and-place-value": ("Counting and place value", "Counting objects one by one and reading/comparing whole numbers by their digits.", "You can count a collection of 37 objects and say which of two numbers is larger.", L("Math is Fun, Place Value", MF + "place-value.html")),
 "elem.addition-subtraction": ("Addition and subtraction", "Putting together and taking apart quantities.", "You can add a column of five numbers and subtract to find a difference.", L("Math is Fun, Addition", MF + "numbers/addition.html")),
 "elem.multiplication-division": ("Multiplication and division", "Repeated addition and fair sharing.", "You can compute 12 x 7 and share 84 sweets among 7 children.", L("Math is Fun, Multiplication", MF + "numbers/multiplication.html")),
 "elem.negative-numbers": ("Negative numbers", "Numbers below zero; gains and losses; distance from zero.", "You can compute 3 - 8 and say that a loss of 5 is the same as a gain of -5.", L("Math is Fun, Adding and Subtracting Positive and Negative Numbers", MF + "positive-negative-integers.html")),
 "elem.fractions-ratios-percentages": ("Fractions, ratios and percentages", "Parts of a whole written as a fraction, a ratio or a percentage.", "You can say that 3 out of 12 is 1/4, 25% and a ratio of 1:3.", L("Math is Fun, Fractions", MF + "fractions.html")),
 "elem.decimals-and-rounding": ("Decimals and rounding", "Numbers between whole numbers written with a decimal point; rounding to a given place.", "You can write 3/8 as 0.375 and round it to 0.38.", L("Math is Fun, Decimals", MF + "decimals.html")),
 "elem.powers-and-roots": ("Powers and roots", "Repeated multiplication (squares, cubes, x^n) and undoing it with roots.", "You can compute 0.9^3 and the square root of 49.", L("Math is Fun, Exponents", MF + "exponent.html")),
 "elem.variables-and-expressions": ("Variables and expressions", "Letters standing for numbers in a recipe-like formula.", "You can evaluate 3a + 2b when a = 4 and b = 5.", L("Math is Fun, Introduction to Algebra", MF + "algebra/introduction.html")),
 "elem.solving-simple-equations": ("Solving simple equations", "Finding the unknown that makes both sides equal.", "You can solve 3p + 1 = 2 - p for p.", L("Math is Fun, Solving Equations", MF + "algebra/equations-solving.html")),
 "elem.coordinate-plane": ("The coordinate plane", "Points located by an (x, y) pair on two perpendicular number lines.", "You can plot (2, 3) and read the coordinates of a marked point.", L("Math is Fun, Cartesian Coordinates", MF + "data/cartesian-coordinates.html")),
 "elem.functions-as-rules": ("Functions as rules", "A rule that turns each input into exactly one output.", "You can fill in a table for the rule 'double it and add one'.", L("Math is Fun, What is a Function?", MF + "sets/function.html")),
 "elem.reading-graphs-and-tables": ("Reading graphs and tables", "Reading values off rows, columns, bar charts and line graphs.", "You can read a two-way table and add up one of its rows.", L("Math is Fun, Data Graphs (Bar, Line and Pie)", MF + "data/data-graph.html")),
 "elem.patterns-and-sequences": ("Patterns and sequences", "Ordered lists that follow a rule.", "You can continue 1, 2, 4, 8, ... and state its rule.", L("Math is Fun, Sequences", MF + "algebra/sequences-series.html")),
 "elem.sorting-and-grouping": ("Sorting and grouping", "Putting things into groups by a property, and ordering them.", "You can sort 10 cards into groups and order each group from largest to smallest.", L("Math is Fun, Sets (introduction)", MF + "sets/sets-introduction.html")),
 "elem.chance-and-likelihood": ("Chance and likelihood", "Describing how likely something is, from impossible to certain, and comparing chances.", "You can say whether rolling a 6 or rolling an even number is more likely, and why.", L("Math is Fun, Probability", MF + "data/probability.html")),
 "elem.averages": ("Averages", "The mean as 'add them up and divide by how many'.", "You can find the mean of 4, 7 and 10.", L("Math is Fun, How to Calculate the Mean", MF + "mean.html")),
 "elem.shapes-angles-area": ("Shapes, angles and area", "Area of rectangles and triangles as counted unit squares.", "You can find the area of a 3 x 0.5 rectangle and of a triangle.", L("Math is Fun, Area", MF + "area.html")),
 "elem.if-then-logic": ("If-then logic", "Rules of the form 'if this, then that'; and, or, not.", "You can follow 'if the number is below 0.3, say yes, otherwise say no' for five numbers.", L("Math is Fun, Introduction to Logic (and, or, not)", MF + "sets/logic.html")),
 "elem.step-by-step-instructions": ("Following step-by-step instructions", "Carrying out a recipe of steps in order.", "You can follow a 6-step recipe exactly and repeat it.", L("Code.org, CS Fundamentals: algorithms unplugged", "https://code.org/curriculum/unplugged")),
}
for eid, (name, d, cc, lf) in ELEM.items():
    nodes.append({"id": eid, "name": name, "kind": "elementary", "definition": d,
                  "necessity": "Bottom layer: needed by the probability atoms that list it as a prerequisite.",
                  "used_in": [], "competence_check": cc, "learn_from": [lf], "hours": 1,
                  "status": "stable-foundation", "status_note": "Primary-school mathematics."})

# ------------------------------------------------------------------ core probability (events)
atom("math.prob.outcomes-events", "Outcomes, sample space and events",
     "A random experiment has a set of possible outcomes (the sample space); an event is a group of outcomes; 'and', 'or', 'not' combine events (Venn diagrams).",
     "Every probability statement in the three probability leaves is about events; without naming outcomes and events you cannot write P(A | B) or a pmf.",
     "You can list the sample space of two coin flips, write the event 'at least one head' as a set, and draw A and B, A or B, not A on a Venn diagram.",
     [piech("Definition of Probability", "part1/probability/"), L("Math is Fun, Sets and Venn Diagrams", MF + "sets/venn-diagrams.html")], 1.5,
     [s(DSV3, "Chain to parent: a next-token prediction is a random experiment whose sample space is the ~100K-200K-token vocabulary -> math.prob.distributions.", "fetched", g("B1"))],
     [("elem.chance-and-likelihood", "Starts from the informal idea of chance."), ("elem.sorting-and-grouping", "An event is a group of outcomes."), ("elem.if-then-logic", "And/or/not combine events.")])

atom("math.prob.probability-axioms-complement", "Probability rules: 0 to 1, total 1, complement and 'or'",
     "Probabilities lie in [0,1], the whole sample space has probability 1, P(not A) = 1 - P(A), P(A or B) = P(A) + P(B) - P(A and B) (just the sum when disjoint).",
     "Needed by conditional-bayes (normalising, total probability) and distributions ('at least one of k succeeds' and 'zero hacks in 100 runs' are complements).",
     "You can compute P(not A) and P(A or B) for two overlapping events from a Venn diagram with probabilities.",
     [piech("Probability of or", "part1/prob_or/"), L("Math is Fun, Mutually Exclusive Events", MF + "data/probability-events-mutually-exclusive.html")], 1.5,
     [s(R1, "Chain to parent: pass@k = 1 - P(all k samples fail), a complement -> eval.pass-at-k-statistics via math.prob.distributions.", "fetched", g("B11"))],
     [("math.prob.outcomes-events", "The rules are about events."), ("elem.fractions-ratios-percentages", "Probabilities are fractions of the whole."), ("elem.addition-subtraction", "Complement and 'or' are additions and subtractions."), ("elem.decimals-and-rounding", "Probabilities are usually written as decimals.")])

atom("math.prob.equally-likely-outcomes", "Equally likely outcomes and relative frequency",
     "When outcomes are equally likely, P(A) = (outcomes in A)/(all outcomes); a probability can also be read as the long-run fraction of times an event happens.",
     "The combinations atom's check (chance that k random picks avoid the solved items, i.e. pass@k) is a ratio of equally likely counts.",
     "You can compute the probability of a sum of 7 with two dice by counting, and estimate it from 100 simulated rolls.",
     [piech("Equally Likely Outcomes", "part1/equally_likely/"), L("Math is Fun, Relative Frequency", MF + "data/relative-frequency.html")], 1,
     [s(METRHACK, "Chain to parent: a hack rate such as 8 of 1,087 runs is a relative frequency estimating a probability -> math.prob.distributions.", "fetched", g("B11"))],
     [("math.prob.outcomes-events", "Counts outcomes in an event."), ("elem.fractions-ratios-percentages", "The answer is a fraction."), ("elem.counting-and-place-value", "Requires counting outcomes.")])

atom("math.prob.counting-product-rule-factorial", "Counting: the product rule and factorials",
     "If a task is a sequence of choices with m and n options, there are m x n ways; arranging n distinct items gives n! orders.",
     "The binomial coefficient (and so the binomial distribution and pass@k) is built from this counting.",
     "You can count the 4-character strings over a 26-letter alphabet and the orderings of 5 books.",
     [piech("Counting", "part1/counting/"), L("Math is Fun, Factorial Function", MF + "numbers/factorial.html")], 2,
     [s(CODEX, "Chain to parent: the unbiased pass@k estimator 1 - C(n-c,k)/C(n,k) is a ratio of counts -> eval.pass-at-k-statistics via the binomial.", "memory")],
     [("elem.multiplication-division", "The product rule multiplies option counts."), ("elem.counting-and-place-value", "It is organised counting."), ("elem.patterns-and-sequences", "n! = n x (n-1) x ... is a pattern.")])

atom("math.prob.combinations-binomial-coefficient", "Combinations: n choose k",
     "The number of ways to choose k items from n when order does not matter: C(n,k) = n!/(k!(n-k)!).",
     "The binomial pmf has C(n,k) in front of p^k(1-p)^(n-k); pass@k is a ratio of binomial coefficients.",
     "You can compute C(10,3), explain why it divides by 3!, and compute the chance that 3 random picks from 10 problems avoid the 4 solved ones.",
     [piech("Combinatorics", "part1/combinatorics/"), L("Math is Fun, Combinations and Permutations", MF + "combinatorics/combinations-permutations.html")], 2,
     [s(CODEX, "The unbiased pass@k estimator is 1 - C(n-c,k)/C(n,k) over n samples with c correct -> eval.pass-at-k-statistics.", "memory")],
     [("math.prob.counting-product-rule-factorial", "Built from ordered counts divided by orderings."), ("math.prob.equally-likely-outcomes", "Probabilities from counts of equally likely subsets (pass@k as C(n-c,k)/C(n,k))."), ("elem.multiplication-division", "Divides out the k! orderings.")])

atom("math.prob.joint-marginal-tables", "Joint and marginal probabilities in a two-way table",
     "The joint probability P(A and B) for every pair of values arranged in a table; a marginal P(A) is a row (or column) sum.",
     "Conditional probability is defined from the joint and a marginal; Bayes problems are easiest as a 2x2 table.",
     "You can fill a 2x2 table of P(attack, flagged) and read off P(flagged) as a column sum.",
     [piech("Joint Probability", "part3/joint/"), piech("Marginalization", "part3/marginalization/")], 1.5,
     [s(APOLLO, "A probe's '95-99% caught at 1% false-positive rate' fills two cells per row of a joint table of (deceptive?, flagged?) -> ml.classifier-metrics-roc.", "fetched", g("B11"))],
     [("math.prob.probability-axioms-complement", "Cells add to 1; disjoint cells add."), ("elem.reading-graphs-and-tables", "It is a table."), ("elem.addition-subtraction", "Marginals are sums.")])

atom("math.prob.renormalisation", "Renormalising weights into probabilities",
     "Turning non-negative weights into probabilities by dividing each by their total; after removing options, re-dividing by the new total.",
     "Needed by conditional probability (restrict then renormalise), by categorical distributions built from scores, and by top-k/top-p and constrained decoding (B8 check: 'remove one option and renormalise').",
     "You can turn the scores (2, 5, 3) into probabilities, then drop the second option and renormalise the rest.",
     [piech("Categorical Distributions", "part2/categorical/"), L("Math is Fun, Fractions", MF + "fractions.html")], 1,
     [s(STRUCT, "Constrained decoding renormalises the next-token distribution over the tokens the grammar allows -> lm.sampling-decoding.", "fetched", g("B8")),
      s(HF, "Top-k and top-p 'redistribute' the probability mass among the kept tokens, i.e. renormalise -> lm.sampling-decoding.", "fetched")],
     [("elem.fractions-ratios-percentages", "Each weight becomes a fraction of the total."), ("elem.addition-subtraction", "The total is a sum."), ("elem.multiplication-division", "Divide each weight by the total.")])

atom("math.prob.conditional-probability", "Conditional probability P(A | B)",
     "The probability of A once B is known to have happened: P(A | B) = P(A and B)/P(B), i.e. keep only the B part of the world and renormalise.",
     "The core of math.prob.conditional-bayes; each next-token probability is a conditional.",
     "You can compute P(attack | flagged) and P(flagged | attack) from a joint table and explain why they differ.",
     [piech("Conditional Probability", "part1/cond_prob/"), L("Math is Fun, Conditional Probability", MF + "data/probability-events-conditional.html")], 2,
     [s(DELETANG, "LLM compression codes each symbol with its conditional probability given the preceding context -> theory.info.source-coding-arithmetic-coding.", "fetched", g("B1"))],
     [("math.prob.joint-marginal-tables", "Defined as joint over marginal."), ("math.prob.renormalisation", "Conditioning is restriction plus renormalisation."), ("math.prob.probability-axioms-complement", "Uses the basic rules.")])

atom("math.prob.product-rule-chain-rule", "Product rule and the chain rule of probability",
     "P(A and B) = P(A) P(B | A); repeated, P(x1,...,xn) = P(x1) P(x2 | x1) ... P(xn | x1..xn-1); drawn as a probability tree.",
     "The B1/B2/B4 checks ('factor a joint over four variables', 'compute a sequence probability from a table of next-token probabilities') are exactly this.",
     "You can factor P(x1,x2,x3,x4) left to right and compute the probability of a 4-token sequence from a table of next-token probabilities.",
     [piech("Probability of and", "part1/prob_and/"), L("Math is Fun, Probability Tree Diagrams", MF + "data/probability-tree-diagrams.html")], 2,
     [s(DELETANG, "Sequence probability under an LLM is the product of next-token conditionals; arithmetic coding narrows its interval by each factor -> arch.objective.autoregressive-next-token.", "fetched", g("B1")),
      s(R1, "GRPO's policy ratio is a ratio of sequence probabilities, each a product of next-token conditionals -> rl.policy-gradient.", "fetched", g("B11"))],
     [("math.prob.conditional-probability", "Rearranges its definition."), ("elem.multiplication-division", "Multiplies conditionals."), ("elem.step-by-step-instructions", "Applied one token at a time.")])

atom("math.prob.independence", "Independent events",
     "A and B are independent when P(A | B) = P(A), equivalently P(A and B) = P(A) P(B); for k independent tries, P(at least one success) = 1 - (1 - p)^k.",
     "The leaves' checks use it directly: 'at least one of k Bernoulli(p) trials succeeds' (B6), 'zero hacks in 100 runs at 1%' (B11).",
     "You can compute 0.99^100 as the chance of zero hacks in 100 runs and the chance at least one of 8 independent samples is correct at p = 0.2.",
     [piech("Independence", "part1/independence/"), L("Math is Fun, Independent Events", MF + "data/probability-events-independent.html")], 2,
     [s(ERDIL, "The expected fraction of MoE parameters read by a batch of b tokens at sparsity s is 1 - (1 - 1/s)^b, an 'at least one' under independence -> arch.moe.routing-load-balancing.", "fetched", g("B7"))],
     [("math.prob.product-rule-chain-rule", "Independence makes the conditional factor equal to the unconditional one."), ("math.prob.conditional-probability", "Defined via conditionals."), ("math.prob.probability-axioms-complement", "'At least one' is a complement."), ("elem.powers-and-roots", "(1-p)^k is a power.")])

atom("math.prob.law-of-total-probability", "Law of total probability",
     "If cases B1..Bk split the world, P(A) = sum of P(A | Bi) P(Bi): add up the branches of a probability tree.",
     "It supplies the denominator of Bayes' rule (P(flagged) from recall, false-positive rate and base rate).",
     "You can compute the overall flag rate of a monitor from its recall, false-positive rate and the attack base rate.",
     [piech("Law of Total Probability", "part1/law_total/")], 1.5,
     [s(GEMPROBE, "A production probe's flag volume is dominated by false positives on benign traffic, a total-probability sum over attack/benign -> ml.classifier-metrics-roc.", "fetched", g("B9"))],
     [("math.prob.product-rule-chain-rule", "Each branch is P(A | Bi) P(Bi)."), ("math.prob.probability-axioms-complement", "Disjoint branches add.")])

atom("math.prob.bayes-rule-base-rates", "Bayes' rule and base rates",
     "P(H | E) = P(E | H) P(H) / P(E): invert a conditional; with a small base rate even an accurate detector yields mostly false alarms. Natural-frequency trees make it concrete.",
     "The leaf checks: 'precision of a detector from its error rates and base rate', 'posterior from prior and likelihood', 'share of true attacks among flagged transcripts'.",
     "You can compute the share of true attacks among flagged transcripts for recall 0.95, false-positive rate 0.01, base rate 0.001, and compute a posterior over two hypotheses.",
     [piech("Bayes' Theorem", "part1/bayes_theorem/"), L("3Blue1Brown, The medical test paradox, and redesigning Bayes' rule", "https://www.youtube.com/watch?v=lG4VkPoG3ko")], 2.5,
     [s(APOLLO, "'95-99% of deceptive responses caught at 1% FPR': how many flags are real depends on the base rate, by Bayes' rule -> ml.classifier-metrics-roc.", "fetched", g("B11")),
      s(XIE, "In-context learning modelled as a posterior over a latent concept given the prompt -> theory.icl.bayesian-inference-account.", "fetched", g("B1"))],
     [("math.prob.law-of-total-probability", "Gives the denominator P(E)."), ("math.prob.conditional-probability", "Inverts a conditional."), ("math.prob.product-rule-chain-rule", "Joint written both ways.")])

# ------------------------------------------------------------------ random variables
atom("math.prob.random-variable-pmf", "Random variables and the probability mass function",
     "A random variable is a rule that gives a number to each outcome; its pmf lists P(X = x) for every value, the values sum to 1, drawn as a bar chart.",
     "math.prob.random-variables-expectation and every named distribution start here.",
     "You can write the pmf of 'number of heads in 3 flips' as a table and bar chart and check it sums to 1.",
     [piech("Random Variables", "part2/rvs/"), piech("Probability Mass Functions", "part2/pmf/")], 2,
     [s(MILLER, "Each eval question's score is treated as a random draw from a super-population of questions -> eval.statistics.", "fetched")],
     [("math.prob.outcomes-events", "Assigns numbers to outcomes."), ("math.prob.probability-axioms-complement", "The pmf sums to 1."), ("elem.functions-as-rules", "A random variable is a function."), ("elem.reading-graphs-and-tables", "pmfs are tables and bar charts.")])

atom("math.prob.sigma-notation", "Sigma (summation) notation",
     "Writing 'add up f(i) for i from 1 to n' as a capital sigma; pulling constants out of sums.",
     "Expectation, variance and the law of total probability are written as sums over values.",
     "You can expand and evaluate sum_{i=1}^{4} i^2 and rewrite sum 3 x_i as 3 sum x_i.",
     [L("Math is Fun, Sigma Notation", MF + "algebra/sigma-notation.html")], 1,
     [{"claim": "Chain: E[X] = sum x p(x) -> math.prob.expected-value -> math.prob.random-variables-expectation.", "title": "(chain)", "year": 2026, "url": P + "part2/expectation/", "tag": "fetched"}],
     [("elem.addition-subtraction", "Notation for repeated addition."), ("elem.variables-and-expressions", "The index and terms are variables."), ("elem.patterns-and-sequences", "Terms follow a rule in i.")],
     note="School algebra. Likely alias candidate if another area defines a summation-notation atom.")

atom("math.prob.expected-value", "Expected value",
     "E[X] = sum of x P(X = x): the probability-weighted average, the long-run average of many draws; E[g(X)] = sum g(x) P(x).",
     "Mean of a distribution and every 'expected loss/reward/score' in the parents; the leaf check asks for means of sums.",
     "You can compute the expected value of a die, of a 0/1 pass indicator with p = 0.7, and of a bet that pays 10 with probability 0.1 and costs 1 otherwise.",
     [piech("Expectation", "part2/expectation/"), L("Math is Fun, Random Variables: Mean, Variance, Standard Deviation", MF + "data/random-variables-mean-variance.html")], 2,
     [s(R1, "RL objectives and reported pass@1 are expected rewards over sampled answers -> rl.policy-gradient, eval.statistics.", "fetched", g("B11"))],
     [("math.prob.random-variable-pmf", "Averages over the pmf."), ("math.prob.sigma-notation", "Written as a sum."), ("elem.averages", "Generalises the ordinary mean."), ("elem.multiplication-division", "Weights each value."), ("elem.fractions-ratios-percentages", "Weights are probabilities.")])

atom("math.prob.linearity-of-expectation", "Linearity of expectation",
     "E[aX + bY + c] = a E[X] + b E[Y] + c, always, even for dependent X and Y.",
     "The mean of a sum (leaf check) and the mean of a binomial (np) follow from it; unbiasedness of a mini-batch gradient is linearity.",
     "You can find the expected number of passes in 50 tasks with different pass probabilities without knowing whether they are independent.",
     [piech("Expectation (properties)", "part2/expectation/"), piech("Expectation of Sum Proof", "examples/expectation_of_sums/")], 1.5,
     [s(NVFP4, "Stochastic rounding is unbiased: E[round(x)] = x, so summed rounding errors cancel in expectation -> math.numerics.rounding-error-accumulation.", "fetched", g("B7"))],
     [("math.prob.expected-value", "A property of expectation."), ("elem.variables-and-expressions", "Manipulates aX + bY + c.")])

atom("math.prob.indicator-variables", "Indicator variables: counting with 0/1",
     "An indicator is 1 if an event happens and 0 otherwise; its mean is the event's probability, and a count is a sum of indicators, so E[count] = sum of probabilities.",
     "A pass rate is the mean of Bernoulli indicators (B11 check); it gives the binomial mean np and the expected number of experts hit.",
     "You can compute the expected number of distinct MoE experts used by 8 tokens routed uniformly over 64 experts, by summing indicators.",
     [piech("Bernoulli and Binomial (indicator random variables)", "part2/bernoulli/")], 1.5,
     [s(FINEWEB, "MinHash estimates Jaccard similarity as the average of 112 match indicators per pair -> data.minhash-lsh.", "fetched", g("B4"))],
     [("math.prob.linearity-of-expectation", "Sums indicator means."), ("math.prob.random-variable-pmf", "An indicator is a two-valued random variable.")])

atom("math.prob.variance-standard-deviation", "Variance and standard deviation",
     "Var(X) = E[(X - mu)^2] = E[X^2] - mu^2; SD = sqrt(Var); Var(aX + b) = a^2 Var(X).",
     "Needed for every 'variance of', 'standard error' and 'init std' in the leaf checks.",
     "You can compute the variance of a die, of a 0/1 variable with p = 0.3, and say what happens to the SD when X is multiplied by 0.5.",
     [piech("Variance", "part2/variance/"), L("Math is Fun, Standard Deviation and Variance", MF + "data/standard-deviation.html")], 2.5,
     [s(R1, "GRPO normalises each reward by the group mean and standard deviation -> rl.policy-gradient.", "fetched", g("B11")),
      s(DSV3, "DeepSeek-V3 initialises all learnable parameters at standard deviation 0.006 -> opt.signal-propagation-init.", "fetched", g("B2"))],
     [("math.prob.expected-value", "Variance is an expectation."), ("elem.powers-and-roots", "Squares and square roots."), ("elem.negative-numbers", "Deviations below the mean are negative.")])

atom("math.prob.independent-random-variables", "Independent random variables",
     "X and Y are independent when every joint probability factorises: P(X=x, Y=y) = P(X=x) P(Y=y); then E[XY] = E[X] E[Y].",
     "Variance adds only for independent (uncorrelated) terms; i.i.d. samples are the setting of the sample-mean result.",
     "You can check from a joint table whether two variables are independent and use it to compute E[XY].",
     [piech("Independence in Variables", "part3/independent_vars/")], 1.5,
     [s(MILLER, "Clustered questions are not independent, so the naive SE is too small (clustered SEs 3.05x on DROP in the paper) -> eval.statistics.", "fetched", g("B10"))],
     [("math.prob.independence", "Extends event independence to variables."), ("math.prob.joint-marginal-tables", "Joint pmf as a table."), ("math.prob.expected-value", "E[XY] = E[X]E[Y].")])

atom("math.prob.variance-of-sums", "Variance of a sum of independent variables",
     "For independent X and Y, Var(X + Y) = Var X + Var Y; a sum of n i.i.d. terms has variance n sigma^2; standard deviations do not add, variances do.",
     "Direct content of the leaf checks ('mean and variance of a sum of independent variables', 'variance of a linear layer's output given init std and fan-in').",
     "You can compute the variance of a sum of 512 independent N(0, 0.02^2) products and the init std that keeps a layer's output variance at 1.",
     [piech("Adding Random Variables", "part4/summation_vars/")], 2,
     [s(TRINITY, "Trinity initialises weights with sigma = 0.5/sqrt(d): the 1/sqrt(d) cancels the d-fold growth of a sum's variance -> opt.signal-propagation-init.", "fetched", g("B2"))],
     [("math.prob.variance-standard-deviation", "Variances of each term."), ("math.prob.independent-random-variables", "Cross terms vanish under independence."), ("math.prob.linearity-of-expectation", "Mean of the sum.")])

atom("math.prob.sample-mean-standard-error", "The sample mean and its standard error",
     "The average of n i.i.d. draws has mean mu and variance sigma^2/n, so its SD (the standard error) is sigma/sqrt(n): 4x the samples halves the error. For 0/1 scores, SE = sqrt(p(1-p)/n).",
     "Leaf checks: 'why averaging n samples shrinks the SD by sqrt(n)', 'standard error of a pass rate over n tasks', 'quadrupling the batch halves the noise'.",
     "You can compute the standard error of an 80% pass rate over 400 tasks and how many tasks halve it.",
     [piech("Sampling", "part4/samples/"), L("Seeing Theory, Frequentist Inference", "https://seeing-theory.brown.edu/frequentist-inference/index.html")], 2,
     [s(MILLER, "SE of a binary eval score = sqrt(s(1-s)/n); resampling K answers per question cuts the conditional variance by K -> eval.statistics.", "fetched"),
      s(LLAMA3, "Llama 3 reports benchmark scores with 95% confidence intervals from sampling variance -> eval.statistics.", "fetched", g("B4"))],
     [("math.prob.variance-of-sums", "The sum of n draws has variance n sigma^2."), ("math.prob.variance-standard-deviation", "Dividing by n scales the variance by 1/n^2."), ("elem.powers-and-roots", "sqrt(n).")])

atom("math.prob.uniform-random-numbers-simulation", "Simulating chance with uniform random numbers",
     "A uniform random number in [0, 1) lands below p with probability p; repeating this simulates coin flips and dice, and the observed fractions approach the probabilities.",
     "Sampling from any distribution (categorical, normal) and checking the law of large numbers by simulation start from this primitive.",
     "You can simulate 20 flips of a coin with P(heads) = 0.3 from a list of random decimals and compare the observed fraction with 0.3.",
     [piech("Uniform Distribution", "part2/uniform/"), L("Seeing Theory, Basic Probability (chance events)", "https://seeing-theory.brown.edu/basic-probability/index.html")], 1,
     [s(LEV, "Speculative decoding accepts a drafted token when a uniform draw falls below p(x)/q(x) -> sys.speculative-decoding.", "fetched")],
     [("elem.chance-and-likelihood", "Chance as a quantity."), ("elem.decimals-and-rounding", "Random numbers are decimals in [0,1)."), ("elem.if-then-logic", "'If r < p then success'."), ("elem.step-by-step-instructions", "Repeat the recipe many times.")])

atom("math.prob.law-of-large-numbers", "The law of large numbers",
     "The average of many independent draws settles near the expected value; the fraction of successes settles near p.",
     "Named in the leaf definitions; it justifies reading a pass rate or a long-run frequency as a probability.",
     "You can simulate 10, 100 and 10,000 coin flips and show the running average approaching 0.5, at the rate the standard error predicts.",
     [L("Seeing Theory, Basic Probability (expectation and the law of large numbers)", "https://seeing-theory.brown.edu/basic-probability/index.html"), piech("Sampling", "part4/samples/")], 1,
     [s(MILLER, "Eval scores are sample means taken to estimate the expected score over the question super-population -> eval.statistics.", "fetched")],
     [("math.prob.sample-mean-standard-error", "The spread of the mean shrinks like 1/sqrt(n)."), ("math.prob.expected-value", "The target of the average."), ("math.prob.uniform-random-numbers-simulation", "Demonstrated by simulation.")])

# ------------------------------------------------------------------ discrete distributions
atom("math.prob.bernoulli", "Bernoulli distribution",
     "A 0/1 variable that is 1 with probability p: mean p, variance p(1-p).",
     "Leaf checks ask for the mean and variance of a Bernoulli outcome and a Bernoulli average; stochastic rounding is a two-point (Bernoulli-shaped) variable.",
     "You can give the mean and variance of a pass/fail outcome with p = 0.8 and of a stochastically rounded value between two grid points.",
     [piech("Bernoulli and Binomial", "part2/bernoulli/")], 1,
     [s(MILLER, "Binary eval scores are Bernoulli; the SE formula sqrt(s(1-s)/n) is its variance over n -> eval.statistics.", "fetched"),
      s(NVFP4, "Stochastic rounding picks the upper or lower grid value with probabilities that make the result unbiased -> math.numerics.rounding-error-accumulation.", "fetched", g("B7"))],
     [("math.prob.random-variable-pmf", "A two-valued pmf."), ("math.prob.expected-value", "Mean p."), ("math.prob.variance-standard-deviation", "Variance p(1-p).")])

atom("math.prob.binomial", "Binomial distribution",
     "Number of successes in n independent Bernoulli(p) trials: P(k) = C(n,k) p^k (1-p)^(n-k), mean np, variance np(1-p).",
     "Leaf checks: 'which distribution models k hacks in n runs', per-item pass counts, normal approximation to a binomial.",
     "You can compute P(0 hacks in 100 runs at 1%), P(exactly 2), and the mean and SD of the hack count.",
     [piech("Binomial", "part2/binomial/"), L("3Blue1Brown, Binomial distributions | Probabilities of probabilities, part 1", "https://www.youtube.com/watch?v=8idr1WZ1A7Q")], 2.5,
     [s(METRHACK, "Hack counts such as 8 of 1,087 runs are binomial outcomes -> eval.statistics, align.reward-hacking evaluations.", "fetched", g("B11")),
      s(CODEX, "pass@k is computed from n samples with c correct by binomial/hypergeometric counting -> eval.pass-at-k-statistics.", "memory")],
     [("math.prob.bernoulli", "Sum of Bernoulli trials."), ("math.prob.combinations-binomial-coefficient", "Counts the orderings of k successes."), ("math.prob.independence", "Trials multiply."), ("math.prob.indicator-variables", "Mean np by summing indicators."), ("math.prob.variance-of-sums", "Variance np(1-p).")])

atom("math.prob.geometric-series", "Geometric series",
     "1 + r + r^2 + ... + r^(n-1) = (1 - r^n)/(1 - r), and the infinite sum is 1/(1 - r) for |r| < 1.",
     "The mean of a (truncated) geometric count, such as tokens accepted per speculative-decoding step, is a geometric series.",
     "You can sum 1 + 0.8 + 0.8^2 + 0.8^3 + 0.8^4 by the formula and check it by adding.",
     [L("Math is Fun, Geometric Sequences and Sums", MF + "algebra/sequences-sums-geometric.html")], 1.5,
     [s(LEV, "Expected tokens per speculative step is (1 - a^(gamma+1))/(1 - a), a finite geometric series -> sys.speculative-decoding.", "fetched")],
     [("elem.powers-and-roots", "Terms are powers of r."), ("elem.patterns-and-sequences", "A sequence with a constant ratio."), ("math.prob.sigma-notation", "Written as a sum."), ("elem.solving-simple-equations", "The formula comes from solving S - rS = 1 - r^n.")],
     note="School algebra. Likely alias candidate if a calculus/series area defines it.")

atom("math.prob.geometric-distribution", "Geometric distribution (waiting for the first success), including capped counts",
     "Number of trials until the first success: P(k) = (1-p)^(k-1) p, mean 1/p; a count capped at gamma+1 is a truncated geometric.",
     "B7 check: 'mean and variance of a truncated geometric count'; speculative decoding's accepted tokens are exactly this.",
     "You can compute the expected number of tokens per speculative-decoding step for acceptance rate 0.8 and draft length 4.",
     [piech("More Discrete Distributions (geometric)", "part2/more_discrete/")], 2,
     [s(LEV, "The number of generated tokens per run is a capped geometric variable with success probability 1 - alpha and cap gamma + 1 -> sys.speculative-decoding.", "fetched")],
     [("math.prob.bernoulli", "Repeated Bernoulli trials."), ("math.prob.independence", "Failures multiply."), ("math.prob.geometric-series", "The mean is a geometric sum."), ("math.prob.expected-value", "Mean of the count.")])

atom("math.prob.poisson", "Poisson distribution for counts of rare events",
     "Count of events in a window when they occur independently at rate lambda: P(k) = e^(-lambda) lambda^k / k!, mean = variance = lambda; the limit of a binomial with large n and small p.",
     "B7 'failure statistics' parent models interruption counts as Poisson; the leaf definition lists it.",
     "You can compute the probability of zero failures in a 3-hour window when failures arrive at one per 3.1 hours.",
     [piech("Poisson Distribution", "part2/poisson/")], 2,
     [s(LLAMA3, "419 unexpected interruptions in 54 days, about one every 3 hours, modelled in this graph as a Poisson process -> sys.failure-statistics-mttf.", "fetched", g("B7"))],
     [("math.prob.binomial", "Limit of the binomial."), ("math.prob.expected-value", "Mean lambda."), ("math.calculus.exponentials-logarithms", "The pmf contains e^(-lambda).")])

atom("math.prob.categorical-distribution", "Categorical distribution",
     "One draw from K labelled outcomes with probabilities p1..pK summing to 1 (a Bernoulli with more than two sides); a one-hot vector per draw.",
     "The model's output is a categorical distribution over the vocabulary; leaf checks ask to normalise scores into one and sample from it.",
     "You can write the categorical distribution for a 5-token vocabulary from weights, and give the mean of its one-hot indicator for token 3.",
     [piech("Categorical Distributions", "part2/categorical/")], 1,
     [s(DSV3, "Each forward pass outputs a categorical distribution over a vocabulary of roughly 100K-200K tokens -> ml.softmax-classification, lm.sampling-decoding.", "fetched", g("B1")),
      s(MAI, "A data mixture assigns each source family a sampling percentage (code 54.6%, STEM 15.8%, ...) -> data.mixtures-and-curricula.", "fetched", g("B4"))],
     [("math.prob.random-variable-pmf", "A pmf over labels."), ("math.prob.renormalisation", "Weights become probabilities."), ("math.prob.bernoulli", "Generalises the two-outcome case.")])

atom("math.prob.sampling-discrete-cumulative", "Sampling from a discrete distribution with cumulative sums",
     "Lay the probabilities end to end on [0, 1] (cumulative sums), draw a uniform number, and return the segment it lands in.",
     "Leaf checks: 'sample from a categorical', 'sample from it given weights'.",
     "You can sample by hand from probabilities (0.5, 0.3, 0.2) given the random numbers 0.62 and 0.91, and write the 6-line program.",
     [piech("Categorical Distributions (sampling)", "part2/categorical/"), L("Seeing Theory, Probability Distributions", "https://seeing-theory.brown.edu/probability-distributions/index.html")], 1.5,
     [s(DSV3, "The next token is sampled from the output categorical distribution -> sys.prefill-decode, lm.sampling-decoding.", "fetched", g("B1"))],
     [("math.prob.categorical-distribution", "What is being sampled."), ("math.prob.uniform-random-numbers-simulation", "The source of randomness."), ("elem.addition-subtraction", "Running totals."), ("elem.if-then-logic", "Find the first total above r.")])

atom("math.prob.temperature-top-k-top-p", "Softmax with temperature, top-k and top-p truncation",
     "Turn logits into probabilities with exp-and-normalise (softmax); dividing logits by T < 1 sharpens and T > 1 flattens; top-k / top-p keep the most likely tokens and renormalise.",
     "Leaf checks: 'sample from a categorical with temperature', 'sample with temperature and top-k', 'sample from a categorical given logits'.",
     "You can compute the softmax of logits (2, 1, 0) at T = 1 and T = 0.5, apply top-2, renormalise, and sample.",
     [L("Hugging Face blog, How to generate text: using different decoding methods (sampling, top-k, top-p sections)", HF[2]), piech("Categorical Distributions", "part2/categorical/")], 2.5,
     [s(HF, "Lowering the softmax temperature sharpens the distribution; top-k and top-p redistribute the mass over the kept tokens -> lm.sampling-decoding.", "fetched"),
      s(("A postmortem of three recent issues (Anthropic)", 2025, "https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues"), "A top-k sampling bug sometimes dropped the most probable token from the candidate set -> lm.sampling-decoding.", "fetched", g("B7"))],
     [("math.prob.categorical-distribution", "Produces a categorical."), ("math.prob.renormalisation", "Normalise after exp and after truncation."), ("math.prob.sampling-discrete-cumulative", "Then sample."), ("math.calculus.exponentials-logarithms", "exp of logits."), ("elem.sorting-and-grouping", "Top-k sorts tokens by probability.")],
     status="current", note="The mechanics are settled; which truncation scheme labs use varies (min-p, top-p, none for RL rollouts).")

atom("math.prob.empirical-distribution-histogram-distance", "Empirical distributions and distance from a target",
     "Turn sample counts into frequencies (a histogram that sums to 1) and measure how far it is from a target, e.g. total variation = half the sum of absolute differences, or max/mean load.",
     "B2 check: 'compute how far an empirical expert-load histogram is from uniform'.",
     "You can turn expert counts (30, 10, 40, 20) into frequencies and compute their total-variation distance from uniform and the max-to-mean load ratio.",
     [piech("Distance Between Distributions", "part4/divergence/"), L("Math is Fun, Frequency Distribution", MF + "data/frequency-distribution.html")], 1.5,
     [s(DSV3, "Auxiliary-loss-free balancing lowers a per-expert bias when an expert is overloaded relative to the batch average -> arch.moe.routing-load-balancing.", "fetched", g("B2"))],
     [("math.prob.renormalisation", "Counts become frequencies."), ("math.prob.categorical-distribution", "The target is a categorical."), ("elem.reading-graphs-and-tables", "Histograms."), ("elem.negative-numbers", "Absolute differences.")])

atom("math.prob.likelihood-of-iid-data", "Probability of observed i.i.d. data (the likelihood)",
     "The probability of a whole dataset of independent draws is the product of each draw's probability; with counts n_i it is prod p_i^(n_i).",
     "B5 check: 'write the likelihood of observed counts'; it is also the bridge to math.stats.estimation-mle.",
     "You can write the probability of seeing counts (5, 3, 2) of three tokens under probabilities (0.5, 0.3, 0.2), and compare it with another candidate p.",
     [piech("Probability Mass Functions (likelihood functions)", "part2/pmf/")], 1.5,
     [s(MAI, "Data decisions are driven by negative log-likelihood of held-out text, the sum of log next-token probabilities -> math.stats.estimation-mle.", "fetched", g("B4"))],
     [("math.prob.independent-random-variables", "Independent draws multiply."), ("math.prob.categorical-distribution", "Each draw's probability."), ("elem.powers-and-roots", "Repeated factors become powers.")])

# ------------------------------------------------------------------ continuous distributions
atom("math.prob.area-under-curve", "Area under a curve by thin rectangles",
     "The area between a curve and the x-axis over an interval, approximated by adding up the areas of thin rectangles; exact areas for rectangles and triangles.",
     "For continuous variables, probability is area under the density curve.",
     "You can estimate the area under y = x^2 from 0 to 1 with 5 rectangles and the area under a triangular density exactly.",
     [L("Math is Fun, Introduction to Integration", MF + "calculus/integration-introduction.html")], 1.5,
     [{"claim": "Chain: P(a < X < b) = area under the pdf -> math.prob.continuous-density-cdf -> math.prob.distributions.", "title": "(chain)", "year": 2026, "url": P + "part2/continuous/", "tag": "fetched"}],
     [("elem.shapes-angles-area", "Rectangle and triangle areas."), ("elem.coordinate-plane", "The curve is drawn on axes."), ("elem.multiplication-division", "Width x height."), ("elem.addition-subtraction", "Add the strips.")],
     note="Intuitive integration only. Likely alias candidate with a calculus integrals atom.")

atom("math.prob.continuous-density-cdf", "Continuous random variables: density and CDF",
     "A continuous variable has a density f(x) >= 0 with total area 1; P(a < X < b) is the area under f; the CDF F(x) = P(X <= x); any single value has probability 0; the uniform on [a,b] is the flat density.",
     "Leaf checks distinguish pmf from pdf and ask for normal, exponential and beta facts, all stated through densities and CDFs.",
     "You can compute P(0.2 < U < 0.5) for a uniform on [0,1], sketch its CDF, and explain why a density can exceed 1.",
     [piech("Continuous Distribution", "part2/continuous/"), piech("Uniform Distribution", "part2/uniform/")], 2.5,
     [s(TRINITY, "Weights are drawn from a zero-mean truncated normal density, truncated at 3 sigma -> opt.signal-propagation-init.", "fetched", g("B4"))],
     [("math.prob.area-under-curve", "Probability is area."), ("math.prob.random-variable-pmf", "Continuous analogue of the pmf."), ("elem.reading-graphs-and-tables", "Reading density and CDF plots.")])

atom("math.prob.normal-distribution", "Normal (Gaussian) distribution",
     "The bell curve with mean mu and SD sigma; z = (x - mu)/sigma; about 68/95/99.7% within 1/2/3 SD; sample as mu + sigma Z; a sum of independent normals is normal with means and variances adding.",
     "Leaf checks: 'sample from a normal', 'variance of a sum of n independent N(0, sigma^2) terms', 'pdf, mean and variance' of the Gaussian.",
     "You can compute P(X > mu + 2 sigma), turn a standard-normal draw into a N(0, 0.02^2) draw, and give the distribution of a sum of 4 independent N(0,1).",
     [piech("Normal Distribution", "part2/normal/"), L("3Blue1Brown, A pretty reason why Gaussian + Gaussian = Gaussian", "https://www.youtube.com/watch?v=d_qvLDhkg00")], 3,
     [s(TRINITY, "Init from a truncated normal with sigma = 0.5/sqrt(d) -> opt.signal-propagation-init.", "fetched", g("B4")),
      s(PFN, "Prior-data fitted networks are trained on tasks from Gaussian-process priors -> theory.icl.bayesian-inference-account.", "fetched", g("B1"))],
     [("math.prob.continuous-density-cdf", "Defined by a density."), ("math.prob.variance-standard-deviation", "Parameterised by mean and SD."), ("math.prob.variance-of-sums", "Variances of sums add."), ("math.calculus.exponentials-logarithms", "The density is exp(-z^2/2).")])

atom("math.prob.tails-and-truncation", "Tails, truncation and what resampling loses",
     "Tail probability P(X > t) measures rare values; truncating a distribution (dropping its tails) shrinks its variance, and refitting to truncated samples generation after generation loses the tails.",
     "B4 check: 'show what happens to a Gaussian's tails when you resample from a truncated fit'.",
     "You can simulate 5 generations of fit-a-normal-then-sample-from-its-central-95% and report how the SD shrinks.",
     [L("Wikipedia, Truncated normal distribution (moments)", "https://en.wikipedia.org/wiki/Truncated_normal_distribution"), piech("Normal Distribution", "part2/normal/")], 2,
     [s(SHUM, "In early model collapse the model loses information about the tails; in late collapse it converges to a distribution with much reduced variance; a recursively refitted Gaussian goes to zero variance -> data.model-collapse.", "fetched")],
     [("math.prob.normal-distribution", "The worked case."), ("math.prob.continuous-density-cdf", "Tail probabilities are CDF values."), ("math.prob.variance-standard-deviation", "Measures the shrinkage."), ("math.prob.uniform-random-numbers-simulation", "Shown by simulation.")],
     status="current", note="The arithmetic is settled; how much tail loss happens in real synthetic-data pipelines is contested (accumulating real data avoids collapse).")

atom("math.prob.exponential-distribution", "Exponential distribution (waiting times)",
     "Waiting time between events at rate lambda: P(T > t) = e^(-lambda t), mean 1/lambda, memoryless; the minimum of N independent exponentials has rate N lambda.",
     "B7 check: 'show the minimum of N exponential lifetimes has rate N times larger'.",
     "You can derive P(min of N lifetimes > t) = e^(-N lambda t) and the cluster MTTF from a per-GPU MTTF.",
     [piech("Exponential Distribution", "part2/exponential/")], 2,
     [s(LLAMA3, "With ~16K GPUs, interruptions arrived about every 3 hours: a cluster fails as the first of many component lifetimes -> sys.failure-statistics-mttf.", "fetched", g("B7"))],
     [("math.prob.continuous-density-cdf", "A continuous density."), ("math.prob.independence", "The minimum survives only if all survive."), ("math.calculus.exponentials-logarithms", "e^(-lambda t).")])

atom("math.prob.log-normal", "Log-normal distribution",
     "X is log-normal when log X is normal: positive, right-skewed, arising from products of many positive factors.",
     "B10 leaf definition lists it; Bayesian eval models use log-normal priors.",
     "You can sample a log-normal by exponentiating normal draws and explain why its mean exceeds its median.",
     [L("Wikipedia, Log-normal distribution", "https://en.wikipedia.org/wiki/Log-normal_distribution")], 1,
     [s(EPOCH, "The 2026 Epoch Capabilities Index model uses a beta likelihood with log-normal and uniform priors -> stats.bayesian-inference-mcmc.", "fetched", g("B10"))],
     [("math.prob.normal-distribution", "Its log is normal."), ("math.calculus.exponentials-logarithms", "exp and log.")])

atom("math.prob.mixture-distributions", "Mixture distributions",
     "Sample by first picking a component from a categorical, then drawing from that component; the mixture's probability is the weighted sum of components' probabilities.",
     "Leaf definition ('mixtures'); data mixtures, ICL task mixtures and the beta-binomial are mixtures.",
     "You can compute P(x) and the mean of a 70/30 mixture of two normals and sample from it in two steps.",
     [piech("Mixture Models", "examples/mixture_models/"), L("Wikipedia, Mixture distribution", "https://en.wikipedia.org/wiki/Mixture_distribution")], 1.5,
     [s(MAI, "A pretraining mixture samples a source family by its percentage, then a document from that source -> data.pretraining-mixtures.", "fetched", g("B4")),
      s(XIE, "Pretraining documents are modelled as a mixture over latent concepts -> theory.icl.bayesian-inference-account.", "fetched", g("B1"))],
     [("math.prob.categorical-distribution", "Picks the component."), ("math.prob.law-of-total-probability", "Weighted sum over components."), ("math.prob.expected-value", "Mixture mean.")])

atom("math.prob.beta-and-beta-binomial", "Beta distribution and the beta-binomial",
     "Beta(a, b) is a density on [0, 1] for an unknown probability (mean a/(a+b)); drawing p from a beta then k ~ Binomial(n, p) gives the beta-binomial, which has more spread than a binomial (overdispersion).",
     "B10 check: model per-item pass counts as Binomial vs Beta-Binomial and show which explains item-to-item difficulty spread.",
     "You can compare the variance of pass counts out of 10 samples per item under Binomial(10, 0.6) and Beta-Binomial with mean 0.6, and say which fits items that are all-or-nothing.",
     [piech("Beta Distribution", "part4/beta/"), L("Wikipedia, Beta-binomial distribution", "https://en.wikipedia.org/wiki/Beta-binomial_distribution")], 3,
     [s(EPOCH, "Epoch's 2026 capabilities index uses a beta likelihood for benchmark scores -> stats.bayesian-inference-mcmc.", "fetched", g("B10")),
      s(MILLER, "Per-question score variance across resamples is separated from variance across questions -> eval.statistics.", "fetched")],
     [("math.prob.continuous-density-cdf", "Beta is a density on [0,1]."), ("math.prob.binomial", "The inner count."), ("math.prob.mixture-distributions", "Beta-binomial is a mixture of binomials."), ("math.prob.variance-standard-deviation", "Overdispersion is extra variance.")],
     status="stable-foundation", note="Standard; overdispersed models for eval items are a current practice choice.")

atom("math.prob.central-limit-theorem", "Central limit theorem and the normal approximation",
     "The sum or mean of many independent finite-variance terms is approximately normal with the mean and variance from the sum rules; a binomial is close to normal when np(1-p) is roughly 10 or more.",
     "Leaf checks: 'state the CLT approximation to a Bernoulli average', 'when a binomial is well approximated by a normal', 'use the CLT to approximate the distribution of a sample mean'.",
     "You can approximate P(pass rate > 0.85) for 400 tasks at p = 0.8 with a normal and say when the approximation would fail.",
     [piech("Central Limit Theorem", "part4/clt/"), piech("Binomial Approximation", "part2/binomial_approx/"), L("3Blue1Brown, But what is the Central Limit Theorem?", "https://www.youtube.com/watch?v=zeJD6dqJ5lo")], 2.5,
     [s(MILLER, "'The Central Limit Theorem is applicable to any evals having scores with finite variance and a large number of questions' -> eval.statistics.", "fetched")],
     [("math.prob.sample-mean-standard-error", "Supplies mean and SD of the average."), ("math.prob.normal-distribution", "The limiting shape."), ("math.prob.law-of-large-numbers", "Sharpens it: the spread around the limit is normal."), ("math.prob.binomial", "Normal approximation to the binomial.")])

# ------------------------------------------------------------------ game theory
atom("math.game-theory.payoff-matrix-zero-sum", "Payoff matrices and zero-sum games",
     "A two-player game in which each picks a strategy at the same time, written as a table: rows are one player's strategies, columns the other's, and each cell is the row player's gain, which is the column player's loss.",
     "Every step of the parent's check (find the minimax strategy of a 2x2 game) works on the payoff matrix.",
     "You can write rock-paper-scissors and a 2x2 'monitor vs attacker' game as payoff matrices and read each player's payoff from a cell.",
     [KPch("2.1 Examples and 2.2 Definitions"), L("Open Yale Courses, ECON 159 Game Theory, Lecture 1", "https://oyc.yale.edu/economics/econ-159/lecture-1")], 1,
     [s(KUT, "A control evaluation pits a blue-team protocol against a red-team attack policy; safety is the blue team's payoff -> align.oversight-control-safety-cases.", "fetched")],
     [("elem.reading-graphs-and-tables", "The game is a table."), ("elem.negative-numbers", "One player's gain is the other's negative."), ("elem.addition-subtraction", "Payoffs sum to zero.")])

atom("math.game-theory.best-response-dominance", "Best responses and dominated strategies",
     "A best response is the strategy that does best against a fixed choice of the opponent; a strategy is dominated if another is at least as good against everything, and can be deleted.",
     "The parent's explanation ('score the defence against the attacker's best response') is this idea; domination shrinks a game to 2x2.",
     "You can mark the column player's best response to each row, and delete a dominated row from a 3x2 game.",
     [KPch("2.4.3 The technique of domination"), L("Open Yale Courses, ECON 159, Lecture 2: Putting yourselves into other people's shoes", "https://oyc.yale.edu/economics/econ-159/lecture-2")], 1.5,
     [s(KUT, "A red team that knew when resampling occurred (a best response to the protocol) cut safety from 96% to 17% -> align.oversight-control-safety-cases.", "fetched")],
     [("math.game-theory.payoff-matrix-zero-sum", "Compares cells of the matrix."), ("elem.if-then-logic", "'If they play X, I play Y'.")])

atom("math.game-theory.maximin-saddle-points", "Worst-case (maximin) play and saddle points",
     "The row player's maximin is the best of the row minima (best guaranteed payoff); the column player's minimax is the smallest column maximum; when they are equal the game has a saddle point and that is its value.",
     "The parent check asks for the minimax value and why safety is the worst case over attacker strategies.",
     "You can find the maximin and minimax of a 3x3 matrix, decide whether it has a saddle point, and explain why a defence's reported safety should be its row minimum.",
     [KPch("2.3 The Minimax Theorem and its meaning; 2.4.1 Pure optimal strategies: Saddle points")], 1.5,
     [s(KUT, "Safety reported against the strongest red-team strategy is the number that counts for the protocol -> align.oversight-control-safety-cases.", "fetched"),
      s(GREEN, "AI control evaluates a protocol against the red team's best attack policy -> align.oversight-control-safety-cases.", "fetched", g("B11"))],
     [("math.game-theory.payoff-matrix-zero-sum", "Row minima and column maxima of the matrix."), ("math.game-theory.best-response-dominance", "The worst case is the opponent's best response."), ("elem.sorting-and-grouping", "Picking minima and maxima.")])

atom("math.game-theory.mixed-strategies-expected-payoff", "Mixed strategies and expected payoff",
     "A mixed strategy randomises over pure strategies with chosen probabilities; its payoff against each opponent strategy is an expected value.",
     "2x2 zero-sum games without a saddle point (e.g. random audits vs attack timing) are solved only in mixed strategies.",
     "You can compute the expected payoff of auditing with probability 0.3 against 'attack' and against 'behave' in a 2x2 game.",
     [KPch("2.2 Definitions (mixed strategies)")], 1.5,
     [s(GREEN, "Protocols audit a random fraction of outputs and attackers choose when to insert backdoors: both sides randomise -> align.oversight-control-safety-cases.", "fetched", g("B11"))],
     [("math.game-theory.payoff-matrix-zero-sum", "Payoffs being averaged."), ("math.prob.expected-value", "Payoff of a mixed strategy is an expectation.")])

atom("math.game-theory.solving-2x2-equalizing", "Solving a 2x2 zero-sum game by equalising payoffs",
     "With no saddle point, choose the mixing probability that makes the opponent indifferent between its two strategies (one linear equation per player); the resulting payoff is the game's value, and by von Neumann's minimax theorem maximin = minimax once mixing is allowed.",
     "This is the parent's check verbatim: 'find the minimax strategy of a 2x2 zero-sum game'.",
     "You can solve matching pennies and a 2x2 audit game for both players' optimal mixtures and the value, and verify it by plotting the two payoff lines.",
     [KPch("2.4.2 Equalizing payoffs; 2.5 Nash equilibria, equalizing payoffs, and optimal strategies")], 2.5,
     [s(KHAN, "Debate is run as a game between two models arguing opposite answers before a judge; its safety claim is about equilibrium play -> align.scalable-oversight-debate.", "fetched", g("B11"))],
     [("math.game-theory.mixed-strategies-expected-payoff", "Payoffs of the mixtures."), ("math.game-theory.maximin-saddle-points", "Only needed when there is no saddle point; value generalises maximin."), ("math.game-theory.best-response-dominance", "Indifference means every strategy is a best response."), ("elem.solving-simple-equations", "One linear equation per player."), ("elem.coordinate-plane", "Graphical check with payoff lines.")])

# ------------------------------------------------------------------ edges into the leaves
CB, DI, RV, ZS = "math.prob.conditional-bayes", "math.prob.distributions", "math.prob.random-variables-expectation", "math.game-theory.zero-sum-minimax"
for c, why in [("math.prob.conditional-probability", "Defines P(A | B)."), ("math.prob.product-rule-chain-rule", "Factorising a joint (sequence probability)."),
               ("math.prob.independence", "Independence is part of the leaf."), ("math.prob.law-of-total-probability", "Denominator of Bayes' rule."),
               ("math.prob.bayes-rule-base-rates", "Base-rate and posterior problems.")]:
    feeds(c, CB, why)
for c, why in [("math.prob.bernoulli", "Named distribution."), ("math.prob.binomial", "Named distribution; k hacks in n runs."), ("math.prob.categorical-distribution", "The model's output distribution."),
               ("math.prob.sampling-discrete-cumulative", "Sampling from a categorical."), ("math.prob.temperature-top-k-top-p", "Sampling with temperature/top-k."),
               ("math.prob.continuous-density-cdf", "pmf vs pdf."), ("math.prob.normal-distribution", "Named distribution."), ("math.prob.exponential-distribution", "Min of N lifetimes."),
               ("math.prob.poisson", "Count model."), ("math.prob.geometric-distribution", "Waiting-time and capped counts."), ("math.prob.log-normal", "Named in B10."),
               ("math.prob.beta-and-beta-binomial", "B10 overdispersion check."), ("math.prob.mixture-distributions", "Mixtures in the leaf definition."),
               ("math.prob.tails-and-truncation", "B4 tails check."), ("math.prob.empirical-distribution-histogram-distance", "B2 load-histogram check."),
               ("math.prob.likelihood-of-iid-data", "B5 likelihood-of-counts check."), ("math.prob.central-limit-theorem", "B9/B1 normal approximation.")]:
    feeds(c, DI, why)
for c, why in [("math.prob.random-variable-pmf", "What a random variable is."), ("math.prob.expected-value", "Expectation."), ("math.prob.linearity-of-expectation", "Mean of a sum."),
               ("math.prob.indicator-variables", "Pass rates as means of indicators."), ("math.prob.variance-standard-deviation", "Variance."), ("math.prob.independent-random-variables", "Independence of variables."),
               ("math.prob.variance-of-sums", "Variance of a sum."), ("math.prob.sample-mean-standard-error", "sqrt(n) shrinkage and standard error."),
               ("math.prob.law-of-large-numbers", "Named in the leaf."), ("math.prob.central-limit-theorem", "Named in B10/B11 definitions."),
               ("math.prob.bernoulli", "Bernoulli mean and variance (B4, B5, B11 checks)."), ("math.prob.geometric-distribution", "Truncated geometric count (B7 check).")]:
    feeds(c, RV, why)
for c, why in [("math.game-theory.payoff-matrix-zero-sum", "The game's representation."), ("math.game-theory.best-response-dominance", "Score against the best response."),
               ("math.game-theory.maximin-saddle-points", "Minimax value."), ("math.game-theory.mixed-strategies-expected-payoff", "Mixed strategies."),
               ("math.game-theory.solving-2x2-equalizing", "Solve a 2x2 game.")]:
    feeds(c, ZS, why)

excluded = [
    {"name": "Log probabilities / log-sum-exp as a probability atom", "reason": "Parent checks (4-token sequence probabilities) can be done with products; numerical stability belongs to math.calculus.exponentials-logarithms and math.numerics.floating-point."},
    {"name": "Measure-theoretic probability (sigma-algebras, Lebesgue integration)", "reason": "No parent check needs it; the discrete and density treatment suffices."},
    {"name": "Moment-generating functions and characteristic functions", "reason": "Only used inside proofs of the CLT and concentration bounds; the leaf checks state and apply the CLT, they do not prove it."},
    {"name": "Covariance and correlation as a separate atom", "reason": "Leaf checks only need sums of independent variables; correlation is covered by math.stats.regression, which other branches already own."},
    {"name": "Multinomial distribution", "reason": "Counts over a vocabulary are handled by the likelihood-of-i.i.d.-data atom (product of p_i^n_i); the multinomial coefficient is not needed by any parent check."},
    {"name": "Gamma, chi-squared, Student t, hypergeometric distributions", "reason": "Not in any leaf check; t and chi-squared belong under math.stats.hypothesis-testing-ci; hypergeometric appears only implicitly in pass@k via binomial coefficients."},
    {"name": "Combinatorial game theory, extensive-form games, general-sum Nash equilibria", "reason": "The parent is two-player zero-sum matrix games; debate and control evaluations are modelled at that level."},
    {"name": "Linear-programming solution of n x m zero-sum games and the proof of the minimax theorem", "reason": "The check is 2x2; stating the minimax theorem suffices."},
    {"name": "Classical-statistics 'z-table lookup' drills", "reason": "Outdated method; the 68/95/99.7 rule plus software CDF calls replace it."},
]

out = {"area": "probability", "expands": [CB, DI, RV, ZS], "nodes": nodes, "edges": edges, "excluded": excluded}
OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(len(nodes), "nodes", len(edges), "edges")
