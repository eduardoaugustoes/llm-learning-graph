# Atoms pass: probability (math.prob.*, math.stats.*, math.game-theory.*)

This pass expands four leaves: `math.prob.conditional-bayes`, `math.prob.distributions`, `math.prob.random-variables-expectation` and `math.game-theory.zero-sum-minimax`.

The result is in `subgraph_probability.json`:

- 66 nodes: 47 atoms and 19 shared `elem.*` nodes.
- 195 edges and 9 exclusions.
- The atoms add up to 82.5 hours. No atom is over 3 hours.

`python3 merge.py` reports `Problems: 0` with the calculus subgraph also present.

## Method

- **Target.** I took the union of all the competence checks that branches B1–B11 wrote for these leaves. For example:
  - B1: factor a joint over four variables.
  - B10: Beta-Binomial on per-item pass counts.
  - B7: minimum of N exponential lifetimes.
  - B2: expert-load histogram compared with uniform.
  - B4: truncated Gaussian tails.

  Each atom's `necessity` names the check it serves. An atom was added only if some check could not be done without it.
- **Main textbook.** The main `learn_from` is Piech, *Probability for Computer Scientists*, the Stanford CS109 reader, one section per atom. CS336 names CS109 as its probability prerequisite (graph evidence, B1).
  - Game theory uses Karlin & Peres, *Game Theory, Alive*, chapter 2. I checked its section list in the PDF.
  - The elementary nodes use Math is Fun pages.
  - I checked every `learn_from` URL with curl and each returned HTTP 200. I avoided Khan Academy and probabilitycourse.com because both block automated clients, so their pages could not be checked.
- **Depth.** These are the longest chains from each leaf down to `elem.*`:

  | Leaf | Longest chain (edges) |
  |---|---|
  | `math.prob.distributions` | 12 |
  | `math.prob.random-variables-expectation` | 12 |
  | `math.prob.conditional-bayes` | 8 |
  | `math.game-theory.zero-sum-minimax` | 7 |

  The longest chain runs: CLT → sample mean → variance of sums → independent RVs → independence → product rule → conditional probability → joint tables → axioms → events → elementary.
- **Game-theory chain.** Payoff matrix → best response and dominance → maximin and saddle points → mixed strategies (needs `math.prob.expected-value`) → solving a 2x2 game by equalising payoffs.

## Decisions, including reversals

- **`equally-likely-outcomes` had no parent at first.** merge.py flagged it as not reaching ROOT. My original reason for it, "pass rates as frequencies", did not hold up: no check needs it for that. The real dependent is the combinations atom, because pass@k = 1 − C(n−c,k)/C(n,k) is a ratio of equally likely counts. I added that edge.
- **Softmax with temperature and top-k/top-p is a `math.prob` atom.** The leaf checks ask for sampling with temperature. `ml.softmax-classification` is a topic further up, not a prerequisite.
- **Dropped atoms:** log probabilities, a separate covariance atom, the multinomial, a commit-then-respond (Stackelberg) atom, MGFs, and measure theory. No check needs them. The reasons are in `excluded`.

## Hot spots (most dependents inside this subgraph)

| Atom | Dependents |
|---|---|
| `math.prob.expected-value` | 10 |
| `math.prob.variance-standard-deviation` | 7 |
| `math.prob.random-variable-pmf` | 6 |
| `math.prob.categorical-distribution` | 6 |
| `math.prob.probability-axioms-complement` | 5 |
| `math.prob.independence` | 5 |
| `math.prob.bernoulli` | 5 |
| `math.prob.continuous-density-cdf` | 5 |
| `math.calculus.exponentials-logarithms` (external) | 5 |

`math.prob.renormalisation` feeds conditioning, categorical construction, truncation and constrained decoding.

## Evidence

There are 60 `used_in` entries, tagged 57 fetched and 3 memory.

**Fetched in this pass:**

- Miller 2024 (arxiv.org/html/2411.00640v1): SE = sqrt(s(1−s)/n); "the Central Limit Theorem is applicable to any evals..."; resampling K answers divides the conditional variance by K.
- Leviathan et al. 2023 (PDF): the number of accepted tokens is "a capped geometric variable"; residual sampling uses norm(max(0, p − q)).
- Kutasov et al. 2025 (abstract): safety went from 50% to 96% against the default attack, and fell to 17% against a red team that knows when resampling happens.
- Shumailov et al. 2024 (Nature PDF): early collapse loses the tails; a recursively refitted Gaussian goes to zero variance.
- Hugging Face, "How to generate": top-k and top-p "redistribute" the probability mass over the kept tokens.

**Reused from the graph (40 entries, marked with a `via` field):** these are fetched sources from branches B1–B11 that I did not re-fetch.

**Tagged memory (3 entries):** the Codex pass@k estimator 1 − C(n−c,k)/C(n,k) (Chen et al. 2021, arXiv 2107.03374). It is not verified in this pass.

Two deep atoms (`sigma-notation`, `area-under-curve`) have a chain statement in `used_in` instead of a frontier source.

## Open items (for the graph owner to decide)

- **Possible duplicates with other areas.** `math.prob.sigma-notation`, `math.prob.geometric-series` and `math.prob.area-under-curve` are general maths and sit under my prefix only because no area owned them when I wrote this. If a calculus or algebra area defines the same ideas, map them in `aliases.json`. The current `subgraph_calculus.json` has no such nodes.
- **`elem.*` text.** I wrote my own text for 19 `elem.*` nodes. The calculus area also defines most of them, so merge.py keeps whichever text loads first. The ids are the shared ones.
- **No `math.stats.*` atoms.** None was needed to bottom out these four leaves. The stats topics (`estimation-mle`, `hypothesis-testing-ci`, `regression`) are not leaves in this pass.
