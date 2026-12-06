import json, collections, glob
OUT = "~/llm-learning-graph/research_notes/Atoms/subgraph_calculus.json"
OS = "https://openstax.org/books/"; PA = OS + "prealgebra-2e/pages/"; CA = OS + "college-algebra-2e/pages/"
C1 = OS + "calculus-volume-1/pages/"; C3 = OS + "calculus-volume-3/pages/"
LAM = "https://tutorial.math.lamar.edu/Classes/"; B3 = "https://www.3blue1brown.com/lessons/"
PT = "https://docs.pytorch.org/docs/stable/generated/"

SRC = {
 "chin": ("Training Compute-Optimal Large Language Models (Hoffmann et al., Chinchilla)", 2022, "https://arxiv.org/abs/2203.15556"),
 "kap": ("Scaling Laws for Neural Language Models (Kaplan et al.)", 2020, "https://arxiv.org/abs/2001.08361"),
 "ce": ("PyTorch documentation: torch.nn.CrossEntropyLoss", 2026, PT + "torch.nn.CrossEntropyLoss.html"),
 "adamw": ("PyTorch documentation: torch.optim.AdamW", 2026, PT + "torch.optim.AdamW.html"),
 "silu": ("PyTorch documentation: torch.nn.SiLU", 2026, PT + "torch.nn.SiLU.html"),
 "gradcheck": ("PyTorch documentation: torch.autograd.gradcheck", 2026, PT + "torch.autograd.gradcheck.gradcheck.html"),
 "autograd": ("PyTorch tutorial: A Gentle Introduction to torch.autograd", 2026, "https://docs.pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html"),
 "micro": ("karpathy/micrograd README", 2020, "https://github.com/karpathy/micrograd"),
 "colah": ("Calculus on Computational Graphs: Backpropagation (Olah)", 2015, "https://colah.github.io/posts/2015-08-Backprop/"),
 "cs231n": ("Stanford CS231n notes: Backpropagation, Intuitions", 2025, "https://cs231n.github.io/optimization-2/"),
 "llama3": ("The Llama 3 Herd of Models (Meta)", 2024, "https://arxiv.org/abs/2407.21783"),
}
def u(key, claim, tag="fetched"):
    t, y, url = SRC[key]; return {"claim": claim, "title": t, "year": y, "url": url, "tag": tag}
def chain(claim): return {"claim": claim, "title": "", "year": None, "url": "", "tag": "chain"}
def L(title, url): return {"title": title, "url": url}

nodes, edges = [], []
def node(id, name, kind, definition, necessity, used_in, check, learn, hours, prereqs, status="stable-foundation", note=""):
    nodes.append({"id": id, "name": name, "kind": kind, "definition": definition, "necessity": necessity,
                  "used_in": used_in, "competence_check": check, "learn_from": learn, "hours": hours,
                  "status": status, "status_note": note})
    for p, why in prereqs: edges.append([p, id, why])

LE = "math.calculus.exponentials-logarithms"; LD = "math.calculus.derivatives"
LC = "math.calculus.chain-rule"; LL = "math.opt.constrained-optimisation-lagrange"
MC = "math.calculus."; MO = "math.opt."

# ---------------- exponentials, logarithms, power laws ----------------
node(MC+"exponent-laws", "Laws of exponents (whole, negative and fractional powers)",
 "atom", "Rules for combining powers of the same base: a^m·a^n = a^(m+n), (a^m)^n = a^(mn), a^(-n) = 1/a^n, a^(1/n) = the n-th root; and undoing a power: x^p = c gives x = c^(1/p).",
 "Parent 'Power functions and scaling' cannot evaluate 10^(-0.3) or rewrite A/N^0.34 as A·N^(-0.34) without negative and fractional exponents; parent 'Laws of logarithms' is these rules read backwards; parent 'Power rule' needs 1/x^n written as x^(-n) before it can be differentiated.",
 [u("chin", "The closed form N_opt = G·(C/6)^a with G = (αA/βB)^(1/(α+β)) and a = β/(α+β) is obtained by collecting powers of N and taking the (α+β)-th root.")],
 "You can simplify x^3·x^(-5), (x^2)^(1/2) and 8^(2/3) without a calculator, and solve N^0.62 = 50 for N as N = 50^(1/0.62).",
 [L("OpenStax College Algebra 2e, 1.2 Exponents and Scientific Notation", CA+"1-2-exponents-and-scientific-notation"),
  L("OpenStax College Algebra 2e, 1.3 Radicals and Rational Exponents", CA+"1-3-radicals-and-rational-exponents")], 2,
 [("elem.powers-and-roots", "The laws generalise 'a power is repeated multiplication' and 'a root undoes a power'."),
  ("elem.multiplication-division", "Multiplying powers means counting how many factors are multiplied in total."),
  ("elem.negative-numbers", "Negative exponents require adding and subtracting negative numbers."),
  ("elem.fractions-ratios-percentages", "Fractional exponents and a^(-n) = 1/a^n are fractions.")])

node(MC+"exponential-functions", "Exponential functions: growth and decay by a constant factor",
 "atom", "A function b^x multiplies its output by the same factor b for every +1 step in x; b > 1 grows, 0 < b < 1 decays towards zero.",
 "Parent 'Logarithm as the inverse of an exponential' has nothing to invert without it; parent 'The number e and the natural logarithm' is the special base of this family.",
 [u("adamw", "AdamW divides the moment estimates by (1 − β1^t) and (1 − β2^t); β^t is an exponential decay in the step count t, which is why the correction fades after the first steps.")],
 "You can fill a table for 2^x and 0.9^x, say how many steps 0.9^t needs to fall below 0.5, and tell from a table whether a quantity grows by adding or by multiplying.",
 [L("OpenStax College Algebra 2e, 6.1 Exponential Functions", CA+"6-1-exponential-functions"),
  L("Paul's Online Notes, Algebra: Exponential Functions", LAM+"Alg/ExpFunctions.aspx")], 2,
 [(MC+"exponent-laws", "b^(x+1) = b·b^x is the product law; non-integer x needs fractional powers."),
  ("elem.functions-as-rules", "b^x is a rule that turns an input x into an output."),
  ("elem.patterns-and-sequences", "Constant-factor growth is the 'multiply by the same number' pattern."),
  ("elem.reading-graphs-and-tables", "Growth and decay are recognised from tables and curves.")])

node(MC+"logarithm-as-inverse", "Logarithm as the inverse of an exponential",
 "atom", "log_b(y) is the exponent x that makes b^x = y; it turns 'how many times do I multiply' into a number.",
 "Parent 'Laws of logarithms' and parent 'Logarithmic scales' are statements about this exponent; without the definition 'take logs of both sides' in the power-law leaf is a meaningless ritual.",
 [u("ce", "The cross-entropy loss is l_n = −log( exp(x_y) / Σ_c exp(x_c) ): the log of the softmax probability of the correct class.")],
 "You can evaluate log_2(8), log_10(0.001) and log_10(1,000,000) by asking 'which exponent?', and solve 2^x = 50 to two decimals with a calculator.",
 [L("OpenStax College Algebra 2e, 6.3 Logarithmic Functions", CA+"6-3-logarithmic-functions"),
  L("Paul's Online Notes, Algebra: Logarithm Functions", LAM+"Alg/LogFunctions.aspx")], 2,
 [(MC+"exponential-functions", "The logarithm is defined as the inverse of b^x."),
  ("elem.solving-simple-equations", "Finding a logarithm is solving b^x = y for the unknown x.")])

node(MC+"log-laws", "Laws of logarithms (product, power, change of base)",
 "atom", "log(xy) = log x + log y, log(x/y) = log x − log y, log(x^b) = b·log x, and log_b x = log x / log b.",
 "The power-law leaf's check turns y = a·x^b into log y = log a + b·log x, which is the product law followed by the power law. The derivatives leaf's check needs a log-likelihood, where a product of probabilities becomes a sum of logs.",
 [u("ce", "The docs state the loss is equivalent to LogSoftmax followed by NLLLoss: log(exp(x_y)/Σexp(x_c)) = x_y − log Σ exp(x_c) by the quotient law."),
  u("chin", "The efficient frontier is described as 'a line in log-log space', which follows from taking logs of a power law.")],
 "You can expand log(a·x^b) into log a + b·log x, rewrite log(p1·p2·p3) as a sum, and convert 3 nats to bits by dividing by ln 2.",
 [L("OpenStax College Algebra 2e, 6.5 Logarithmic Properties", CA+"6-5-logarithmic-properties")], 2,
 [(MC+"logarithm-as-inverse", "Each law is a statement about the exponents that logarithms return."),
  (MC+"exponent-laws", "The product and power laws of logs are the exponent laws read backwards.")])

node(MC+"number-e-natural-log", "The number e and the natural logarithm",
 "atom", "e ≈ 2.718 is the base whose exponential grows at a rate equal to its own value; exp(x) = e^x and ln is its inverse.",
 "Parent 'Derivatives of e^x and ln x' is about exactly these two functions; with any other base the derivative carries an extra constant.",
 [u("ce", "Softmax and cross-entropy are written with exp and log, base e, so losses come out in nats.")],
 "You can compute (1 + 1/n)^n for n = 1, 10, 100, 1000 and see it settle near 2.718, evaluate e^0, ln 1 and ln e, and rewrite 2^x as e^(x·ln 2).",
 [L("3Blue1Brown, What's so special about Euler's number e?", B3+"eulers-number"),
  L("OpenStax College Algebra 2e, 6.1 Exponential Functions (section on the number e)", CA+"6-1-exponential-functions")], 2,
 [(MC+"exponential-functions", "e^x is one member of the exponential family."),
  (MC+"logarithm-as-inverse", "ln is the logarithm with base e."),
  ("elem.decimals-and-rounding", "e is met as a decimal that a table of (1+1/n)^n settles towards.")])

node(MC+"slope-of-a-line", "Straight lines: slope and intercept",
 "atom", "A line y = m·x + c rises m for each +1 in x; the slope from two points is (y2 − y1)/(x2 − x1) and c is the value at x = 0.",
 "The power-law leaf's check reads the exponent b as a slope and the constant a from the intercept, from two points. Parent 'Average rate of change' is the slope between two points on a curve.",
 [u("kap", "L(N) = (N_c/N)^α_N with α_N ≈ 0.076: the reported exponent is the slope of the 'straight power-law' line on logarithmic axes.")],
 "You can find the slope and intercept of the line through (1, 5) and (3, 1), write its equation, and predict y at x = 10.",
 [L("OpenStax Prealgebra 2e, 11.4 Understand Slope of a Line", PA+"11-4-understand-slope-of-a-line"),
  L("OpenStax College Algebra 2e, 4.1 Linear Functions", CA+"4-1-linear-functions")], 2,
 [("elem.coordinate-plane", "A line is drawn through points given by (x, y) pairs."),
  ("elem.variables-and-expressions", "y = m·x + c is an expression in the variable x."),
  ("elem.fractions-ratios-percentages", "Slope is the ratio rise over run."),
  ("elem.negative-numbers", "Falling lines have negative slope; differences can be negative."),
  ("elem.solving-simple-equations", "The intercept is found by solving y1 = m·x1 + c for c.")])

node(MC+"log-scales", "Logarithmic scales and log-log plots",
 "atom", "On a log axis equal distances mean equal ratios (each tick is ×10), so data spanning many orders of magnitude fit on one picture.",
 "The power-law leaf's check works on log-log axes: without reading a log axis you cannot take the two points from a published scaling plot or say what one unit along the axis means.",
 [u("kap", "Loss follows power laws 'with some trends spanning more than seven orders of magnitude'; such trends are only visible on logarithmic axes.")],
 "You can place 3, 30, 300 and 2,000,000 on a log axis, read a value halfway between 10^2 and 10^3 as about 316 (not 550), and say how many factors of 10 separate two points.",
 [L("Wikipedia, Logarithmic scale", "https://en.wikipedia.org/wiki/Logarithmic_scale"),
  L("Wikipedia, Log-log plot", "https://en.wikipedia.org/wiki/Log%E2%80%93log_plot")], 1.5,
 [(MC+"logarithm-as-inverse", "A log axis places each value at the position of its logarithm."),
  ("elem.reading-graphs-and-tables", "It is a way of reading axes."),
  ("elem.estimation-and-orders-of-magnitude", "Each major tick is one order of magnitude.")])

node(MC+"power-functions-scaling", "Power functions and scaling (y proportional to x^b)",
 "atom", "y = a·x^b: multiplying x by k multiplies y by k^b whatever x is; 'y ∝ x^b' states this while ignoring the constant a.",
 "The power-law leaf's check asks what a slope of −0.3 means for a 10× increase in x (y is multiplied by 10^(−0.3) ≈ 0.5). The Lagrange leaf's check has an objective made of power functions and an answer stated as N_opt ∝ C^(β/(α+β)).",
 [u("chin", "The fitted loss is L(N, D) = E + A/N^0.34 + B/D^0.28: two power functions plus a constant.")],
 "You can say by what factor y = 5·x^(-0.3) changes when x doubles and when x grows 10×, and explain why y ∝ x^0.5 means 4× the input gives 2× the output.",
 [L("OpenStax College Algebra 2e, 5.2 Power Functions and Polynomial Functions", CA+"5-2-power-functions-and-polynomial-functions"),
  L("OpenStax College Algebra 2e, 5.8 Modeling Using Variation", CA+"5-8-modeling-using-variation")], 2,
 [(MC+"exponent-laws", "(k·x)^b = k^b·x^b is the exponent law behind every scaling statement."),
  ("elem.functions-as-rules", "A power function is a rule from x to y."),
  ("elem.fractions-ratios-percentages", "Scaling statements are ratios: 'k times the input gives k^b times the output'."),
  ("elem.decimals-and-rounding", "Factors such as 10^(-0.3) ≈ 0.50 are decimals to be rounded and interpreted.")])

edges += [[MC+"log-laws", LE, "Taking logs of y = a·x^b gives log y = log a + b·log x by the product and power laws."],
          [MC+"slope-of-a-line", LE, "The exponent b is read as the slope between two points and a from the intercept."],
          [MC+"log-scales", LE, "The line lives on log-log axes; the two points are read from them."],
          [MC+"power-functions-scaling", LE, "Interpreting slope −0.3 as 'y halves for every 10× in x' is the scaling property of x^b."]]

# ---------------- derivatives ----------------
node(MC+"algebraic-manipulation", "Rearranging algebra: expand, collect, factor, isolate",
 "atom", "Rewriting an expression without changing its value: expanding brackets, collecting like terms, cancelling a common factor, and isolating one variable in a formula.",
 "Parent 'Derivative as limit' cannot simplify ((x+h)^2 − x^2)/h to 2x + h without expanding and cancelling; parent 'Stationary points' cannot solve f'(x) = 0 for x; parent 'Elimination by substitution' rewrites 6ND = C as D = C/(6N).",
 [u("chin", "The constraint FLOPs(N, D) ≈ 6ND = C is rearranged to express D through N and C before minimising.")],
 "You can expand (x + h)^2 and (x + h)^3, simplify ((x+h)^2 − x^2)/h, and rearrange 6·N·D = C to give D.",
 [L("OpenStax Prealgebra 2e, 10.3 Multiply Polynomials", PA+"10-3-multiply-polynomials"),
  L("OpenStax College Algebra 2e, 1.4 Polynomials", CA+"1-4-polynomials"),
  L("OpenStax College Algebra 2e, 2.3 Models and Applications (solving a formula for a variable)", CA+"2-3-models-and-applications")], 3,
 [("elem.variables-and-expressions", "Manipulation acts on expressions with letters."),
  ("elem.order-of-operations", "Brackets and precedence decide what may be expanded or cancelled."),
  ("elem.multiplication-division", "Expanding is the distributive property of multiplication."),
  ("elem.addition-subtraction", "Collecting like terms is adding and subtracting their counts."),
  ("elem.negative-numbers", "Signs must be carried through every expansion.")])

node(MC+"average-rate-of-change", "Average rate of change (slope between two points of a curve)",
 "atom", "(f(b) − f(a)) / (b − a): how much the output changes per unit of input over an interval; the slope of the straight line joining two points of the graph.",
 "Parent 'Derivative as limit' is defined as the value this ratio approaches as the interval shrinks; there is nothing to take the limit of without it.",
 [u("gradcheck", "gradcheck compares analytical gradients against 'small finite differences': average rates of change over a tiny step eps.")],
 "You can compute the average rate of change of f(x) = x^2 between x = 1 and x = 3, and between x = 1 and x = 1.1, and say what each number means.",
 [L("OpenStax College Algebra 2e, 3.3 Rates of Change and Behavior of Graphs", CA+"3-3-rates-of-change-and-behavior-of-graphs"),
  L("Paul's Online Notes, Calculus I: Tangent Lines and Rates of Change", LAM+"CalcI/Tangents_Rates.aspx")], 1.5,
 [(MC+"slope-of-a-line", "It is the slope formula applied to two points of a curve."),
  ("elem.functions-as-rules", "The two outputs come from evaluating the function."),
  ("elem.reading-graphs-and-tables", "The two points are read off a graph or a table of values.")])

node(MC+"limits-intuition", "Limits: the value a quantity approaches",
 "atom", "The limit of an expression as h → 0 is the single number its values get arbitrarily close to as h gets small, even if h = 0 itself is not allowed.",
 "Parent 'Derivative as limit' divides by h, which cannot be zero; the limit is the only way to say what the slope 'at a point' is.",
 [u("cs231n", "The CS231n backprop notes define the derivative with lim h→0 and stress that a derivative describes the function's behaviour in an infinitesimally small region around the point.")],
 "You can tabulate (2+h)^2 − 4 over h for h = 0.1, 0.01, 0.001, state the value it approaches, and explain why plugging in h = 0 directly fails.",
 [L("OpenStax Calculus Volume 1, 2.2 The Limit of a Function", C1+"2-2-the-limit-of-a-function"),
  L("Paul's Online Notes, Calculus I: The Limit", LAM+"CalcI/TheLimit.aspx")], 2,
 [("elem.functions-as-rules", "A limit is about the outputs of a rule as the input moves."),
  ("elem.decimals-and-rounding", "The approach is seen in a table of ever smaller decimals."),
  ("elem.patterns-and-sequences", "Spotting the value a sequence of numbers settles on."),
  ("elem.reading-graphs-and-tables", "Limits are first estimated from tables and graphs.")])

node(MC+"derivative-as-limit", "The derivative: instantaneous rate of change and tangent slope",
 "atom", "f'(x) is the limit of (f(x+h) − f(x))/h as h → 0: the slope of the graph at x, and the factor by which a tiny nudge to x is multiplied in the output. A small h gives a numerical estimate.",
 "Parent 'Power, constant-multiple and sum rules' and parent 'Derivatives of e^x and ln x' are shortcuts for this limit; without it a derivative has no meaning, cannot be checked numerically and the rules cannot be derived.",
 [u("gradcheck", "torch.autograd.gradcheck checks gradients 'computed via small finite differences against analytical gradients', with eps the perturbation: the difference quotient before the limit.")],
 "You can derive f'(x) = 2x for f(x) = x^2 from the difference quotient, estimate the derivative of any function at a point with h = 0.001, and say what f'(3) = 6 means in words.",
 [L("3Blue1Brown, The paradox of the derivative", B3+"derivatives"),
  L("OpenStax Calculus Volume 1, 3.1 Defining the Derivative", C1+"3-1-defining-the-derivative")], 3,
 [(MC+"average-rate-of-change", "The derivative is the limit of average rates of change."),
  (MC+"limits-intuition", "'As h → 0' is a limit."),
  (MC+"algebraic-manipulation", "The difference quotient has to be expanded and simplified before h can go to zero.")])

node(MC+"power-sum-rules", "Power, constant-multiple and sum rules (differentiating polynomials)",
 "atom", "d/dx x^n = n·x^(n−1) for any real n; constants factor out; the derivative of a sum is the sum of derivatives.",
 "The derivatives leaf's check differentiates polynomial expressions; the product rule, chain rule, stationary points and partial derivatives all assume these rules as the base case.",
 [u("chin", "Minimising L = E + A/N^α + B/D^β under the compute constraint requires the derivative of A·N^(−α), which is the power rule with a negative non-integer exponent.")],
 "You can differentiate 3x^4 − 2x + 7, 1/x^2 and A·x^(−0.34) in one line each and confirm one of them with a finite difference.",
 [L("3Blue1Brown, Derivative formulas through geometry", B3+"derivatives-power-rule"),
  L("OpenStax Calculus Volume 1, 3.3 Differentiation Rules", C1+"3-3-differentiation-rules")], 2,
 [(MC+"derivative-as-limit", "The rules are derived from, and checked against, the limit definition."),
  (MC+"exponent-laws", "1/x^n and roots must be rewritten as powers before the power rule applies.")])

node(MC+"product-quotient-rules", "Product and quotient rules",
 "atom", "(f·g)' = f'·g + f·g'; a quotient f/g is handled as f·g^(−1) or by (f'g − fg')/g^2.",
 "The derivatives leaf's check covers expressions that multiply or divide polynomial, exp and log pieces (x·e^x, x·sigmoid(x), ln(x)/x); the sum and power rules cannot differentiate a product of two changing factors.",
 [u("silu", "SiLU/swish is silu(x) = x·σ(x), a product; its derivative σ(x) + x·σ(x)(1 − σ(x)) comes from the product rule (the derivative itself is my computation, not quoted from the docs).")],
 "You can differentiate x^2·e^x and x·sigmoid(x) by hand and match a finite-difference estimate at x = 1.",
 [L("3Blue1Brown, Visualizing the chain rule and product rule", B3+"chain-rule-and-product-rule"),
  L("Paul's Online Notes, Calculus I: Product and Quotient Rule", LAM+"CalcI/ProductQuotientRule.aspx")], 2,
 [(MC+"power-sum-rules", "The rule combines derivatives of factors that are found with the basic rules.")])

node(MC+"derivative-of-exp-and-log", "Derivatives of e^x and ln x",
 "atom", "d/dx e^x = e^x and d/dx ln x = 1/x.",
 "The derivatives leaf's check explicitly differentiates log and exp expressions; these two facts cannot be obtained from the power rule.",
 [u("ce", "The loss −log(exp(x_y)/Σ exp(x_c)) is built only from exp and log, so its gradient with respect to the logits needs exactly these two derivatives.")],
 "You can differentiate 3e^x − 2·ln x, check d/dx e^x = e^x numerically at x = 1, and explain why ln x has slope 1 at x = 1.",
 [L("3Blue1Brown, What's so special about Euler's number e?", B3+"eulers-number"),
  L("OpenStax Calculus Volume 1, 3.9 Derivatives of Exponential and Logarithmic Functions", C1+"3-9-derivatives-of-exponential-and-logarithmic-functions")], 2,
 [(MC+"number-e-natural-log", "The statement is about e^x and ln x; e is defined by this property."),
  (MC+"derivative-as-limit", "The result is derived from, and checked with, the difference quotient.")])

node(MC+"function-composition", "Composition of functions (inside and outside)",
 "atom", "f(g(x)) feeds the output of g into f; any formula can be split into a sequence of simple steps, each taking the previous result as input.",
 "Parent 'Chain rule for two functions' needs the inner and outer function identified before it can be applied; parent 'Computation graphs' is this decomposition drawn as a diagram.",
 [u("autograd", "autograd keeps 'a record of data (tensors) and all executed operations' in a directed acyclic graph: the program is treated as a composition of elementary operations.")],
 "You can write ln(1 + e^(−x^2)) as four named steps u1…u4, evaluate them in order at x = 1, and name the inner and outer function of (3x + 1)^5.",
 [L("OpenStax College Algebra 2e, 3.4 Composition of Functions", CA+"3-4-composition-of-functions")], 1.5,
 [("elem.functions-as-rules", "Composition chains rules: the output of one is the input of the next."),
  ("elem.order-of-operations", "The order of operations fixes which step is inside which."),
  ("elem.step-by-step-instructions", "A composition is evaluated as an ordered list of steps.")])

node(MC+"chain-rule-two-functions", "Chain rule for two functions",
 "atom", "d/dx f(g(x)) = f'(g(x))·g'(x): the outer derivative evaluated at the inner value, times the inner derivative.",
 "The chain-rule leaf's three-deep check is this rule applied twice. The derivatives leaf's check needs it for the log-likelihood term ln(1 − p) and for e^(−x).",
 [u("cs231n", "'The chain rule tells us that the correct way to chain these gradient expressions together is through multiplication.'")],
 "You can differentiate (3x + 1)^5, e^(−2x) and ln(1 − p) by naming the inner and outer function, and confirm one with a finite difference.",
 [L("3Blue1Brown, Visualizing the chain rule and product rule", B3+"chain-rule-and-product-rule"),
  L("OpenStax Calculus Volume 1, 3.6 The Chain Rule", C1+"3-6-the-chain-rule")], 2,
 [(MC+"function-composition", "The rule is stated for an inner and an outer function."),
  (MC+"power-sum-rules", "The inner and outer derivatives are found with the basic rules.")])

node(MC+"computation-graphs", "Computation graphs with local derivatives",
 "atom", "An expression drawn as boxes (intermediate values) joined by arrows (one elementary operation each); each arrow carries the local derivative of its output with respect to its input, and the derivative of the end with respect to the start is the product of the arrows along the path.",
 "The chain-rule leaf's check asks to 'draw the computation graph with local derivatives on its edges'; this is that skill.",
 [u("autograd", "autograd records operations in a DAG whose leaves are the inputs and roots the outputs; 'by tracing this graph from roots to leaves, you can automatically compute the gradients using the chain rule'."),
  u("micro", "micrograd 'implements backpropagation (reverse-mode autodiff) over a dynamically built DAG'."),
  u("colah", "'Sum over all possible paths from one node to the other, multiplying the derivatives on each edge of the path together.'")],
 "You can draw the graph of ln(1 + e^(−x)) with one node per step, write the local derivative on every arrow at x = 0, and multiply them to get the derivative.",
 [L("Olah, Calculus on Computational Graphs: Backpropagation", "https://colah.github.io/posts/2015-08-Backprop/"),
  L("Karpathy, The spelled-out intro to neural networks and backpropagation: building micrograd (first hour)", "https://www.youtube.com/watch?v=VMj-3S1tku0")], 2,
 [(MC+"function-composition", "The nodes are the steps of the decomposition."),
  (MC+"chain-rule-two-functions", "Multiplying the local derivatives along the path is the chain rule."),
  ("elem.step-by-step-instructions", "The forward pass fills in the node values in order before any derivative is written.")])

node(MC+"stationary-points", "Finding a maximum or minimum: set the derivative to zero",
 "atom", "At an interior maximum or minimum of a smooth function the slope is zero; solve f'(x) = 0, then use the sign of f' on each side (or of f'') to tell a maximum from a minimum.",
 "The derivatives leaf's check ends with 'find the maximiser'; parent 'Maximising through the logarithm' and parent 'Elimination by substitution' both finish by solving f' = 0.",
 [u("chin", "N_opt and D_opt are obtained 'by minimizing the parametric loss' under the compute constraint: a stationary point of a smooth function.")],
 "You can minimise f(t) = c/t + t/(2M) for t > 0, show the result is t = sqrt(2·M·c), and check with the second derivative that it is a minimum.",
 [L("OpenStax Calculus Volume 1, 4.3 Maxima and Minima", C1+"4-3-maxima-and-minima"),
  L("OpenStax Calculus Volume 1, 4.5 Derivatives and the Shape of a Graph (first and second derivative tests)", C1+"4-5-derivatives-and-the-shape-of-a-graph")], 3,
 [(MC+"power-sum-rules", "You need f' before you can set it to zero."),
  (MC+"algebraic-manipulation", "f'(x) = 0 has to be rearranged to isolate x."),
  ("elem.solving-simple-equations", "Setting the derivative to zero produces an equation to solve."),
  ("elem.reading-graphs-and-tables", "A peak or a valley is recognised on the graph as the place where the curve is flat.")])

node(MO+"maximising-through-log", "Maximising through the logarithm (likelihood to log-likelihood)",
 "atom", "Because log is increasing, f and log f peak at the same place; taking the log turns a product of probabilities into a sum that can be differentiated term by term.",
 "The derivatives leaf's check maximises a one-parameter log-likelihood: without this step the learner faces p^k·(1−p)^(n−k) and has no reason to believe that its log has the same maximiser.",
 [u("ce", "Training minimises a negative log-likelihood (the docs equate the loss to LogSoftmax followed by NLLLoss), summed over examples, instead of maximising a product of probabilities.")],
 "You can write the likelihood of 7 heads in 10 flips as p^7·(1−p)^3, take its log, set the derivative to zero and obtain p = 0.7.",
 [L("Paul's Online Notes, Calculus I: Logarithmic Differentiation", LAM+"CalcI/LogDiff.aspx"),
  L("OpenStax Calculus Volume 1, 4.7 Applied Optimization Problems", C1+"4-7-applied-optimization-problems")], 1,
 [(MC+"log-laws", "The log of a product is a sum; the log of a power brings the exponent down."),
  (MC+"stationary-points", "The log-likelihood is then maximised by setting its derivative to zero."),
  ("elem.chance-and-likelihood", "The likelihood is a product of chances of independent outcomes.")])

edges += [[MC+"power-sum-rules", LD, "Polynomial expressions are differentiated with the power, constant-multiple and sum rules."],
          [MC+"product-quotient-rules", LD, "Products and quotients of polynomial, exp and log pieces need the product rule."],
          [MC+"derivative-of-exp-and-log", LD, "The check differentiates log and exp expressions."],
          [MC+"chain-rule-two-functions", LD, "A log-likelihood contains ln(1 − p); its derivative needs the one-step chain rule."],
          [MC+"stationary-points", LD, "The maximiser is found by setting the derivative to zero and testing the sign."],
          [MO+"maximising-through-log", LD, "The object maximised in the check is a log-likelihood."],
          [MC+"chain-rule-two-functions", LC, "A three-deep composition is the two-function rule applied twice."],
          [MC+"computation-graphs", LC, "The check asks for the computation graph with local derivatives on its edges."]]

# ---------------- constrained optimisation ----------------
node(MC+"two-variable-functions-contours", "Functions of two variables and contour maps",
 "atom", "f(x, y) gives one number for each point of the plane; a contour line joins the points where f has the same value, like height lines on a map.",
 "Parent 'Partial derivatives' needs a function with more than one input to hold fixed; parent 'Lagrange stationarity conditions' is justified by a contour of f touching the constraint curve.",
 [u("chin", "Figure 4 shows 'contours of the fitted function' L(N, D) with the efficient frontier passing 'through each iso-loss contour at the point with the fewest FLOPs'.")],
 "You can evaluate f(x, y) = x^2 + y^2 on a 3×3 grid, sketch its contours for values 1, 4 and 9, and tell from a contour map which direction is uphill.",
 [L("OpenStax Calculus Volume 3, 4.1 Functions of Several Variables", C3+"4-1-functions-of-several-variables"),
  L("Paul's Online Notes, Calculus III: Functions of Several Variables", LAM+"CalcIII/MultiVrbleFcns.aspx")], 1.5,
 [("elem.functions-as-rules", "A two-input rule still gives exactly one output."),
  ("elem.coordinate-plane", "The inputs (x, y) are a point of the plane."),
  ("elem.reading-graphs-and-tables", "A contour map and a two-way table are the ways such a function is read.")])

node(MC+"partial-derivatives", "Partial derivatives",
 "atom", "∂f/∂x is the ordinary derivative of f with respect to x while every other variable is treated as a constant.",
 "Parent 'Lagrange stationarity conditions' sets the partial derivatives with respect to N, D and λ to zero; they cannot be written down without this operation.",
 [u("autograd", "The tutorial writes the gradient as the vector of partials (∂l/∂y_1 … ∂l/∂y_m) that backward() propagates."),
  u("chin", "Minimising L(N, D) over two variables requires ∂L/∂N and ∂L/∂D.")],
 "You can compute ∂/∂N and ∂/∂D of A/N^α + B/D^β + λ(6ND − C) and check one of them with a finite difference.",
 [L("OpenStax Calculus Volume 3, 4.3 Partial Derivatives", C3+"4-3-partial-derivatives"),
  L("Paul's Online Notes, Calculus III: Partial Derivatives", LAM+"CalcIII/PartialDerivatives.aspx")], 2,
 [(MC+"power-sum-rules", "A partial derivative is an ordinary derivative in one variable, found with the same rules."),
  (MC+"two-variable-functions-contours", "It is defined for functions of several inputs.")])

node(MO+"optimisation-problem-anatomy", "Anatomy of an optimisation problem (objective, variables, constraint)",
 "atom", "An optimisation problem names what may be chosen (decision variables), what is to be made as small or as large as possible (objective) and what must hold (constraint); points satisfying the constraint are feasible.",
 "Parent 'Elimination by substitution' and parent 'Lagrange stationarity conditions' both start from a problem stated as 'minimise f subject to g = 0'; without it the learner cannot tell the constraint from the objective or see why the unconstrained minimum is not the answer.",
 [u("chin", "The paper states the allocation problem as N_opt(C), D_opt(C) = argmin over N, D of L(N, D) subject to FLOPs(N, D) = C.")],
 "You can read 'minimise A/N^α + B/D^β subject to 6ND = C', name the objective, the variables and the constraint, and say whether a given pair (N, D) is feasible.",
 [L("Paul's Online Notes, Calculus I: Optimization (problem set-up)", LAM+"CalcI/Optimization.aspx"),
  L("OpenStax Calculus Volume 1, 4.7 Applied Optimization Problems", C1+"4-7-applied-optimization-problems")], 1,
 [("elem.variables-and-expressions", "Objective and constraint are expressions in the decision variables."),
  ("elem.functions-as-rules", "The objective is a rule that scores each choice."),
  ("elem.if-then-logic", "Feasibility is a yes/no test: if the constraint holds, the choice is allowed.")])

node(MO+"elimination-by-substitution", "Elimination by substitution (systems of equations and constrained problems)",
 "atom", "Solve one equation for one unknown and substitute it into the others; applied to an equality constraint it turns a two-variable constrained problem into a one-variable unconstrained one.",
 "The Lagrange leaf's check cannot be finished without it: the stationarity equations are solved by eliminating λ and then substituting D = C/(6N); it is also the 'substitution' method named in the leaf.",
 [u("chin", "With FLOPs(N, D) ≈ 6ND = C, substituting D = C/(6N) into the fitted loss leaves a function of N alone, whose minimum is the paper's N_opt = G·(C/6)^a (the substitution route is my derivation; the constraint and the closed form are from the paper).")],
 "You can solve x + y = 10, x·y = 21 by substitution, and minimise x^2 + y^2 subject to x + y = 10 by eliminating y.",
 [L("OpenStax Elementary Algebra 2e, 5.2 Solving Systems of Equations by Substitution", OS+"elementary-algebra-2e/pages/5-2-solving-systems-of-equations-by-substitution"),
  L("Paul's Online Notes, Calculus I: Optimization (constraint substituted into the objective)", LAM+"CalcI/Optimization.aspx")], 2,
 [(MC+"algebraic-manipulation", "One equation is rearranged to isolate a variable before it is substituted."),
  ("elem.solving-simple-equations", "After substitution a one-unknown equation remains."),
  (MO+"optimisation-problem-anatomy", "You must know which equation is the constraint and which expression is the objective."),
  (MC+"stationary-points", "The reduced one-variable objective is minimised by setting its derivative to zero.")])

node(MO+"lagrange-stationarity-conditions", "Lagrange multiplier: stationarity conditions for one equality constraint",
 "atom", "For 'optimise f subject to g = 0', form f + λ·g and set its partial derivatives with respect to every variable and λ to zero; geometrically, at the optimum a contour of f just touches the constraint curve.",
 "The Lagrange leaf's check says 'with a Lagrange multiplier': this is the recipe and the reason it works.",
 [u("chin", "Compute-optimal allocation is posed as minimising L(N, D) under the constraint FLOPs(N, D) = C; the closed form a = β/(α+β), b = α/(α+β) is the solution of the stationarity conditions (the multiplier derivation is mine; the problem statement and the result are from the paper)."),
  u("llama3", "Meta reports that its scaling laws suggest the 405B flagship is 'an approximately compute-optimal size' for the 3.8×10^25 FLOP budget: a constrained optimum.")],
 "You can minimise x^2 + y^2 subject to x + y = 10 with a multiplier, get the same answer as by substitution, and sketch the circle that touches the line.",
 [L("OpenStax Calculus Volume 3, 4.8 Lagrange Multipliers", C3+"4-8-lagrange-multipliers"),
  L("Paul's Online Notes, Calculus III: Lagrange Multipliers", LAM+"CalcIII/LagrangeMultipliers.aspx")], 3,
 [(MC+"partial-derivatives", "The conditions are partial derivatives set to zero."),
  (MO+"optimisation-problem-anatomy", "The recipe takes an objective and a constraint as its inputs."),
  (MC+"two-variable-functions-contours", "The tangency picture that justifies the recipe is drawn with contours.")])

edges += [[MO+"lagrange-stationarity-conditions", LL, "The check asks for a solution with a Lagrange multiplier."],
          [MO+"elimination-by-substitution", LL, "The stationarity system is solved by eliminating λ and substituting the constraint; substitution is also the leaf's other named method."],
          [MC+"power-functions-scaling", LL, "The objective A/N^α + B/D^β is made of power functions and the answer is a proportionality N_opt ∝ C^(β/(α+β))."],
          [MC+"exponent-laws", LL, "Reaching N^(α+β) = (αA/βB)·(C/6)^β and taking the (α+β)-th root uses the exponent laws with symbolic exponents."],
          [MC+"partial-derivatives", "math.calculus.multivariable-gradients", "A gradient is the vector of partial derivatives (existing node; edge offered so the atom is shared)."]]

# ---------------- elementary layer ----------------
ELEM = {
 "elem.counting-and-place-value": None,
 "elem.addition-subtraction": ("Addition and subtraction", "Combining and taking away whole numbers, including with carrying and borrowing.",
   "You can add and subtract three-digit numbers and check a subtraction by adding back.", L("OpenStax Prealgebra 2e, 1.2 Add Whole Numbers", PA+"1-2-add-whole-numbers")),
 "elem.multiplication-division": ("Multiplication and division", "Multiplication as repeated addition and equal groups; division as sharing; the distributive idea a·(b + c) = a·b + a·c with numbers.",
   "You can multiply 23 × 14 by splitting it into 23 × 10 + 23 × 4 and divide 96 by 8.", L("OpenStax Prealgebra 2e, 1.4 Multiply Whole Numbers", PA+"1-4-multiply-whole-numbers")),
 "elem.negative-numbers": ("Negative numbers", "Numbers below zero on the number line and how to add, subtract and multiply them.",
   "You can compute 3 − 8, (−2) × (−5) and −4 + 9 and place the results on a number line.", L("OpenStax Prealgebra 2e, 3.1 Introduction to Integers", PA+"3-1-introduction-to-integers")),
 "elem.fractions-ratios-percentages": ("Fractions, ratios and percentages", "A fraction is a part of a whole and a division; a ratio compares two quantities; a percentage is a fraction of 100.",
   "You can simplify 6/8, compute 2/3 of 12, and say that going from 4 to 6 is a ratio of 1.5, or +50%.", L("OpenStax Prealgebra 2e, 5.6 Ratios and Rate", PA+"5-6-ratios-and-rate")),
 "elem.decimals-and-rounding": ("Decimals and rounding", "Writing parts of a whole in tenths, hundredths, thousandths, and rounding to a chosen place.",
   "You can order 0.5, 0.05 and 0.501 and round 2.71828 to two decimal places.", L("OpenStax Prealgebra 2e, 5.1 Decimals", PA+"5-1-decimals")),
 "elem.powers-and-roots": ("Powers and roots", "A power is a repeated multiplication (2^3 = 2·2·2); a root undoes it (the square root of 9 is 3).",
   "You can compute 2^5, 10^3 and the square root of 49, and say which is bigger, 2^10 or 10^2.", L("OpenStax Prealgebra 2e, 10.2 Use Multiplication Properties of Exponents", PA+"10-2-use-multiplication-properties-of-exponents")),
 "elem.order-of-operations": ("Order of operations", "The agreed order for a calculation: brackets, then powers, then multiplication and division, then addition and subtraction.",
   "You can evaluate 2 + 3 × (4 − 1)^2 and explain each step.", L("OpenStax Prealgebra 2e, 2.1 Use the Language of Algebra", PA+"2-1-use-the-language-of-algebra")),
 "elem.variables-and-expressions": ("Variables and expressions", "A letter stands for a number not yet chosen; an expression is a recipe that uses it.",
   "You can evaluate 3x + 2 for x = 4 and write 'five more than twice a number' as an expression.", L("OpenStax Prealgebra 2e, 2.2 Evaluate, Simplify, and Translate Expressions", PA+"2-2-evaluate-simplify-and-translate-expressions")),
 "elem.solving-simple-equations": ("Solving simple equations", "Finding the number that makes an equation true by doing the same thing to both sides.",
   "You can solve 3x + 2 = 14 and check the answer by substituting it back.", L("OpenStax Prealgebra 2e, 2.3 Solving Equations Using the Subtraction and Addition Properties of Equality", PA+"2-3-solving-equations-using-the-subtraction-and-addition-properties-of-equality")),
 "elem.coordinate-plane": ("The coordinate plane", "Two number lines at right angles; every point has an address (x, y).",
   "You can plot (2, 3) and (−1, 4) and read the coordinates of a marked point.", L("OpenStax Prealgebra 2e, 11.1 Use the Rectangular Coordinate System", PA+"11-1-use-the-rectangular-coordinate-system")),
 "elem.functions-as-rules": ("Functions as rules", "A function is a machine: each input goes in and exactly one output comes out, by a fixed rule.",
   "You can fill an input-output table for 'double it and add one' and guess the rule from a finished table.", L("OpenStax College Algebra 2e, 3.1 Functions and Function Notation", CA+"3-1-functions-and-function-notation")),
 "elem.reading-graphs-and-tables": ("Reading graphs and tables", "Finding a value in a table or on a graph, and saying where it is rising, falling, highest or lowest.",
   "You can read a value off a line graph, find the largest entry of a table, and say where a curve goes up or down.", L("OpenStax Prealgebra 2e, 11.2 Graphing Linear Equations", PA+"11-2-graphing-linear-equations")),
 "elem.patterns-and-sequences": ("Patterns and sequences", "A list of numbers that follows a rule, such as 'add 3 each time' or 'double each time'.",
   "You can continue 2, 4, 8, 16, … and 5, 8, 11, … and state each rule.", L("OpenStax College Algebra 2e, 9.1 Sequences and Their Notations", CA+"9-1-sequences-and-their-notations")),
 "elem.chance-and-likelihood": ("Chance and likelihood", "How likely something is, as a number from 0 to 1; for independent events in a row the chances multiply.",
   "You can give the chance of heads, of rolling a six, and of two heads in a row.", L("OpenStax Prealgebra 2e, 5.5 Averages and Probability", PA+"5-5-averages-and-probability")),
 "elem.if-then-logic": ("If-then rules", "A rule of the form 'if this holds, then do or conclude that'.",
   "You can apply the rule 'if the total is over 10, it is not allowed' to a list of cases.", L("OpenStax Contemporary Mathematics, 2.4 Truth Tables for the Conditional and Biconditional", OS+"contemporary-mathematics/pages/2-4-truth-tables-for-the-conditional-and-biconditional")),
 "elem.step-by-step-instructions": ("Following step-by-step instructions", "Carrying out an ordered list of steps exactly, each using the result of the one before.",
   "You can follow a five-step recipe of arithmetic operations and report every intermediate result.", L("CS Unplugged, Kidbots (following exact instructions)", "https://csunplugged.org/en/topics/kidbots/")),
 "elem.estimation-and-orders-of-magnitude": ("Estimation and orders of magnitude", "Judging roughly how big a number is, to the nearest power of ten.",
   "You can say that 4,000,000 is about 10^6 to 10^7 and that it is 1000 times bigger than 4,000.", L("OpenStax Prealgebra 2e, 10.5 Integer Exponents and Scientific Notation", PA+"10-5-integer-exponents-and-scientific-notation")),
}
used_elem = sorted({e[0] for e in edges if e[0].startswith("elem.")})
names = {n["id"]: n["name"] for n in nodes}
for eid in used_elem:
    name, d, check, lf = ELEM[eid]
    deps = [e[1] for e in edges if e[0] == eid]
    nodes.append({"id": eid, "name": name, "kind": "elementary", "definition": d,
      "necessity": "Bottom layer. Used directly by: " + "; ".join(names[x] for x in deps) + ". See the edge reasons for why each needs it.",
      "used_in": [chain("Reaches the leaves through: " + ", ".join(deps))],
      "competence_check": check, "learn_from": [lf], "hours": 2, "status": "stable-foundation", "status_note": ""})

excluded = [
 {"name": "Epsilon-delta definition of a limit and continuity proofs", "reason": "No competence check in this subgraph needs rigour beyond 'the value the ratio approaches'; the leaves compute and check numerically."},
 {"name": "Integration and the fundamental theorem of calculus", "reason": "None of the four leaves integrates; expectations over continuous distributions belong to the probability area."},
 {"name": "Trigonometric derivatives", "reason": "Not needed by any of the four leaves' checks; sinusoids are owned by math.complex.rotations-sinusoids."},
 {"name": "Implicit differentiation, related rates, L'Hopital's rule", "reason": "Standard course units that no parent check uses."},
 {"name": "Taylor series and second-order approximation", "reason": "Linearisation beyond the tangent slope is not in the leaves' checks; it would belong under math.calculus.multivariable-gradients or the optimisation branch if a parent needed it."},
 {"name": "KKT conditions, inequality constraints, duality", "reason": "The leaf has one equality constraint; inequality constraints would belong to math.opt.convex-basics."},
 {"name": "Second-order (bordered Hessian) test for constrained extrema", "reason": "The leaf's check is settled by comparing with the substitution solution; the test is never used above."},
 {"name": "Quotient rule as a separate atom", "reason": "Folded into the product rule atom: a quotient is a product with a power of −1."},
 {"name": "Least-squares fitting of a line to many points", "reason": "The power-law leaf reads a and b from two points; regression is math.stats.regression, an existing dependent, not a prerequisite."},
 {"name": "Multivariable chain rule and sum over paths for branching graphs", "reason": "The leaf's check is a three-deep chain with a single path; fan-out belongs to math.calculus.jacobians and ml.neural-nets-backprop, which already depend on this leaf."},
 {"name": "elem.counting-and-place-value, elem.averages, elem.sorting-and-grouping, elem.shapes-angles-area, elem.binary-numbers", "reason": "Shared elementary ids not used directly by any atom here; counting sits beneath addition for a learner but elementary nodes carry no prerequisites by the brief."},
 {"name": "History of e, logarithm tables, slide rules", "reason": "History and outdated methods, excluded by the brief."},
]

sg = {"area": "calculus", "expands": [LC, LD, LE, LL], "nodes": nodes, "edges": edges, "excluded": excluded}

# ---------------- checks ----------------
ids = [n["id"] for n in nodes]; assert len(ids) == len(set(ids)), "duplicate ids"
existing = set()
al = json.load(open("~/llm-learning-graph/research_notes/Recursive expansion/aliases.json"))
for f in glob.glob("~/llm-learning-graph/research_notes/Recursive expansion/subgraph_B*.json"):
    for n in json.load(open(f))["nodes"]: existing.add(al.get(n["id"], {}).get("canonical", n["id"]))
assert not (set(ids) & existing), set(ids) & existing
assert not (set(ids) & set(al)), "id is an alias"
known = set(ids) | existing
for a, b, r in edges:
    assert a in known and b in known, (a, b)
    assert a in ids, ("prerequisite must be a new node", a)
    assert r
parents = collections.defaultdict(list); children = collections.defaultdict(list)
for a, b, _ in edges: parents[b].append(a); children[a].append(b)
for n in nodes:
    if n["kind"] == "elementary": assert not parents[n["id"]], n["id"]
    else: assert parents[n["id"]], ("atom without prerequisites", n["id"])
    assert children[n["id"]], ("unused", n["id"])
    assert n["hours"] <= 3 and n["competence_check"].startswith("You can") and n["learn_from"] and n["used_in"] and n["necessity"]
for lf in sg["expands"]: assert parents[lf], lf
# cycles + every path bottoms out in elementary
state = {}
def visit(x):
    assert state.get(x) != 1, "cycle at " + x
    if state.get(x) == 2: return
    state[x] = 1
    for c in children[x]: visit(c)
    state[x] = 2
for x in ids: visit(x)
kind = {n["id"]: n["kind"] for n in nodes}
def bottoms(x):
    ps = parents[x]
    if not ps: return kind.get(x) == "elementary"
    return all(bottoms(p) for p in ps)
for lf in sg["expands"]: assert bottoms(lf), lf
# level (distance below a leaf); sourced used_in within two levels
level = {}
frontier = [(lf, 0) for lf in sg["expands"]]
while frontier:
    x, d = frontier.pop(0)
    for p in parents[x]:
        if p not in level or level[p] > d + 1: level[p] = d + 1; frontier.append((p, d + 1))
for n in nodes:
    if n["kind"] == "atom" and level[n["id"]] <= 2:
        assert any(s["url"] for s in n["used_in"]), ("needs sourced used_in", n["id"])
def depth(x): return 0 if not parents[x] else 1 + max(depth(p) for p in parents[x])
json.dump(sg, open(OUT, "w"), indent=1, ensure_ascii=False)
json.load(open(OUT))
atoms = [n for n in nodes if n["kind"] == "atom"]
print("nodes", len(nodes), "atoms", len(atoms), "elementary", len(nodes) - len(atoms), "edges", len(edges))
print("atom hours", sum(n["hours"] for n in atoms))
for lf in sg["expands"]: print(" depth to bottom", lf, depth(lf))
fan = sorted(((len(children[i]), i) for i in ids), reverse=True)
print("fan-out:"); [print("  ", c, i) for c, i in fan[:14]]
print("levels:", collections.Counter(level[n["id"]] for n in atoms))
urls = sorted({l["url"] for n in nodes for l in n["learn_from"]} | {s["url"] for n in nodes for s in n["used_in"] if s["url"]})
open("all_urls.txt", "w").write("\n".join(urls) + "\n"); print(len(urls), "urls")
