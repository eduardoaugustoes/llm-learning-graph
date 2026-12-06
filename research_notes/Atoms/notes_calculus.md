# Atoms: calculus (math.calculus.*, math.opt.*)

Expands four foundation leaves down to elementary nodes:
`math.calculus.chain-rule`, `math.calculus.derivatives`, `math.calculus.exponentials-logarithms`,
`math.opt.constrained-optimisation-lagrange`.

Result in `subgraph_calculus.json`: 42 nodes (25 atoms, 17 elementary), 94 edges, 12 exclusions.
Atom hours total 50. Longest prerequisite chain from a leaf to the bottom: 7 steps (chain-rule,
derivatives, Lagrange), 5 steps (exponentials-logarithms).

## The question

BRIEF.md in this folder: expand the given leaves recursively, with no depth limit, until every path ends
in an idea a curious 10-year-old can use; each node one idea of 1-3 hours with one "You can ..." check,
a necessity argument against the parent's check, a frontier use with a source, and a specific place to
learn it.

## How the decomposition was made, in order

1. **Read the leaves as they exist in the merged graph, not as their names suggest.** Each leaf's canonical
   `competence_check` and its outgoing edges were printed from `research_notes/Recursive expansion/subgraph_B*.json`
   through `aliases.json`. Every atom was then justified against those checks:
   - chain-rule: "differentiate a three-deep composition by hand and draw the computation graph with local
     derivatives on its edges" (dependents: ml.neural-nets-backprop, cs.programming.pytorch-autodiff,
     math.calculus.jacobians).
   - derivatives: "differentiate log, exp and polynomial expressions and find the maximiser of a one-parameter
     log-likelihood" (6 dependents, among them math.stats.estimation-mle, ml.softmax-classification,
     arch.ffn.swiglu-mlp, sys.checkpoint-restart).
   - exponentials-logarithms: "turn y = a·x^b into a line by taking logs, read a and b from two points, say what
     a slope of -0.3 means for a 10x increase in x".
   - Lagrange: "solve min A/N^α + B/D^β subject to 6ND = C with a Lagrange multiplier and obtain
     N_opt ∝ C^(β/(α+β))".
2. **Worked each check by hand and listed what was actually used.** For the Lagrange check: the stationarity
   equations give αA·N^(-α) = βB·D^(-β); substituting D = C/(6N) gives N^(α+β) = (αA/βB)·(C/6)^β, so
   N_opt = G·(C/6)^(β/(α+β)) with G = (αA/βB)^(1/(α+β)). This matches equation 4 of the Chinchilla paper (see
   Sources), and it shows the check needs four things besides the multiplier recipe: partial derivatives,
   elimination by substitution, power functions with symbolic exponents, and the exponent laws.
3. **Split one two-function chain rule out of the chain-rule leaf.** The derivatives leaf needs d/dp ln(1 − p)
   for its log-likelihood, which is a chain rule, but the existing graph has no edge between the two leaves.
   Rather than add an edge between existing leaves, `math.calculus.chain-rule-two-functions` is a new atom that
   feeds both. The chain-rule leaf then adds only "apply it twice" and the computation graph.
4. **Kept the limit, but only as an intuition.** `limits-intuition` (2 h) and `average-rate-of-change` (1.5 h)
   exist because `derivative-as-limit` cannot be stated without them; epsilon-delta is excluded.
5. **Put a single algebra atom under the calculus.** `algebraic-manipulation` (expand, collect, cancel, isolate)
   is what the difference quotient, f'(x) = 0 and D = C/(6N) each need. It is 3 h, the upper bound; see Gaps.
6. **Bottom layer.** 17 of the 22 shared `elem.*` ids are used; no new `elem.*` id was needed.

## Assumptions that turned out wrong

- **"The number e is a prerequisite of the exponentials-logarithms leaf."** The leaf's check can be done
  entirely in base 10, so by the brief's necessity rule the edge was not added. `number-e-natural-log` hangs
  only under `derivative-of-exp-and-log`. The leaf's *dependents* (softmax, entropy in nats) do use e; they
  reach it through `math.calculus.derivatives`, which ml.softmax-classification also depends on.
  math.info.entropy-cross-entropy-kl does not: see Gaps.
- **"Substitution is an alternative to the multiplier, so the check does not need it."** Working the check
  showed the opposite: the multiplier system is itself solved by eliminating λ and substituting the constraint.
  `math.opt.elimination-by-substitution` is therefore a required atom, not an optional second method.
- **"Khan Academy units can be cited as verified."** khanacademy.org answers every request, including a
  made-up path, with HTTP 200 and a "Client Challenge" page, so nothing there could be confirmed from this
  machine. All `learn_from` entries use sources whose page titles were confirmed instead (OpenStax sections,
  3Blue1Brown lessons, Paul's Online Notes, Olah, CS Unplugged, Wikipedia for log scales).
- **Two guessed 3Blue1Brown lesson URLs do not exist** (`/lessons/logarithm-fundamentals`, `/lessons/logarithms`,
  both 404), and OpenStax College Algebra's sequences section is 9.1, not 13.1. None of the three is cited.

## Hot spots

Atoms that several parents need (number of outgoing edges inside this subgraph):

| Node | Feeds | Why it is load-bearing |
|---|---|---|
| `math.calculus.power-sum-rules` | 5 | Base case for the product rule, chain rule, stationary points, partial derivatives and the derivatives leaf. |
| `math.calculus.exponent-laws` | 5 | Under exponential functions, log laws, power functions, the power rule and the Lagrange leaf. It is the single atom on the path of all four leaves. |
| `math.calculus.stationary-points` | 3 | Derivatives leaf, log-likelihood maximisation, substitution method. |
| `math.calculus.chain-rule-two-functions` | 3 | Both calculus leaves and computation graphs. |
| `math.calculus.algebraic-manipulation` | 3 | Difference quotient, solving f' = 0, rearranging the constraint. |
| `math.calculus.logarithm-as-inverse` | 3 | Log laws, log scales, e and ln. |
| `math.calculus.power-functions-scaling` | 2 | Shared by the power-law leaf and the Lagrange leaf. |
| `elem.functions-as-rules` | 7 | Most used elementary idea. |
| `elem.reading-graphs-and-tables` | 6 | Second most used. |

Likely shared with other areas (they should reuse these ids rather than mint their own):
`math.calculus.logarithm-as-inverse`, `math.calculus.log-laws`, `math.calculus.number-e-natural-log`
(information theory, softmax, probability), `math.calculus.slope-of-a-line` and
`math.calculus.algebraic-manipulation` (regression, linear algebra), `math.calculus.partial-derivatives`
(gradients), `math.calculus.function-composition` and `math.calculus.computation-graphs` (backprop, autodiff),
`math.opt.optimisation-problem-anatomy` (gradient descent, convex basics).

## Sources

Checked on 2026-12-05 by fetching the page and matching text (`curl`, then `grep` on the stripped text; the
working copies are in the session scratchpad, not in the repo). All 71 URLs cited in the subgraph returned
HTTP 200 with the expected page title.

Frontier uses (`used_in`, all tagged `fetched`):

- Hoffmann et al. 2022, Training Compute-Optimal Large Language Models, https://arxiv.org/abs/2203.15556
  (text read from ar5iv). Confirmed in the text: the problem "argmin over N, D subject to FLOPs(N, D) = C";
  the constraint FLOPs(N, D) ≈ 6ND; the fit L(N, D) = E + A/N^0.34 + B/D^0.28; the closed form
  N_opt = G·(C/6)^a with a = β/(α+β), b = α/(α+β), G = (αA/βB)^(1/(α+β)); "contours of the fitted function";
  the efficient frontier as "a line in log-log space".
- Kaplan et al. 2020, Scaling Laws for Neural Language Models, https://arxiv.org/abs/2001.08361. Confirmed:
  L(N) = (N_c/N)^α_N with α_N ≈ 0.076; "trends spanning more than seven orders of magnitude"; "straight
  power-law trends".
- The Llama 3 Herd of Models, https://arxiv.org/abs/2407.21783. Confirmed: 3.8×10^25 FLOPs and "an
  approximately compute-optimal size".
- PyTorch docs: CrossEntropyLoss (the −log(exp/Σexp) formula; "equivalent to applying LogSoftmax ... followed
  by NLLLoss"), AdamW (bias correction by 1 − β^t), SiLU (x·σ(x), "also known as the swish function"),
  autograd.gradcheck ("small finite differences against analytical gradients"), and the autograd tutorial
  (operations recorded in a DAG; gradients "using the chain rule").
- karpathy/micrograd README ("reverse-mode autodiff over a dynamically built DAG"); Olah 2015 ("sum over all
  possible paths ... multiplying the derivatives on each edge"); CS231n backprop notes (lim h→0; chaining
  "through multiplication").

Three claims contain a step of my own and say so in the claim text: the derivative of SiLU, and the
substitution and multiplier derivations of the Chinchilla closed form (the paper gives the problem and the
result, not the derivation route).

Decomposition order was checked against the section order of OpenStax Calculus Volume 1 (2.2 limits, 3.1
definition, 3.3 rules, 3.6 chain rule, 3.9 exp/log, 4.3 and 4.5 extrema) and Volume 3 (4.1 functions of
several variables, 4.3 partial derivatives, 4.8 Lagrange multipliers), which is the order used here.

## Gaps and open calls

- **Leaf check versus leaf dependents (graph owner's call).** `math.calculus.exponentials-logarithms` is the
  only prerequisite through which `math.info.entropy-cross-entropy-kl` reaches logarithms, and its check never
  uses base e. If nats-versus-bits should be guaranteed on that path, either add the edge
  `math.calculus.number-e-natural-log -> math.calculus.exponentials-logarithms` or widen the leaf's check.
  Not done here because the brief forbids prerequisites the parent's check does not need.
- **One edge into an existing non-leaf node.** `math.calculus.partial-derivatives -> math.calculus.multivariable-gradients`
  was added so the gradient node shares the atom instead of a future duplicate. It does not create a cycle
  (checked in the build). Drop it at merge time if edges into unexpanded nodes are unwanted.
- **Precalculus ids sit under `math.calculus.*`.** Exponent laws, lines, composition and algebraic manipulation
  are algebra, but no `math.algebra.*` area exists and the brief allows ids outside my prefix only when no
  other area would own them. Rename at merge time if an algebra area appears.
- **`algebraic-manipulation` is at the 3-hour limit** and bundles expand, collect, cancel and isolate. If
  another area needs factoring of quadratics or algebraic fractions, split it there rather than grow this one.
- **`stationary-points` is also 3 h** (first-derivative condition plus the sign or second-derivative test).
  Second derivatives are not a separate atom; a parent that needs curvature for its own sake (convexity,
  Hessians) should split it out.
- **Elementary nodes carry one learning source each**, from OpenStax Prealgebra where possible. These are
  written for adults returning to maths; a source aimed at children (Khan Academy grade units) would fit the
  "10-year-old" bar better, but could not be verified from here.
- **Not verified:** the hour estimates. They follow the size of the cited section or video, not any measurement.
- **merge.py does not read this folder yet.** It globs `research_notes/Recursive expansion/subgraph_B*.json`
  and requires `in_the_world`, where the Atoms brief asks for `used_in`. The structural checks run here were
  my own (unique ids, no clash with existing ids or aliases, every edge endpoint known, no cycles, every atom
  has prerequisites and a dependent, every path from the four leaves ends in a `kind: elementary` node, hours
  ≤ 3, sourced `used_in` for every atom within two levels of a leaf).
