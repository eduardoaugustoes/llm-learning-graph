# Notes: area `linalg` (math.linalg.*, math.complex.*, math.signals.*)

Output: `subgraph_linalg.json` (same folder). Built and validated by
`<scratchpad>/atoms-linalg/build_linalg.py` (scratchpad, not kept in the repo).

## The ask

Expand five leaves down to elementary nodes, following `BRIEF.md`:
`math.linalg.matrix-multiplication`, `math.linalg.norms-projections`, `math.linalg.vectors-dot-product`,
`math.complex.rotations-sinusoids`, `math.signals.linear-recurrences-state-space`.

## Result

| | |
|---|---|
| New atoms | 70 (111.5 h in total, none over 3 h) |
| Elementary nodes used | 18, all from the brief's shared list; no new `elem.*` id |
| Edges | 272, each with a reason |
| Excluded, with reason | 21 |
| Longest chain below a leaf | 4 atoms before an elementary node |
| Validator problems | 0 (no cycles, every atom reaches a leaf, every atom has prerequisites, every elementary node has none) |

Direct prerequisites per leaf: matrix-multiplication 13, norms-projections 16, vectors-dot-product 11,
rotations-sinusoids 7, linear-recurrences-state-space 6.

## Decisions, in order

1. **What counts as "the parent's check".** Each leaf has up to eleven competence checks, one per branch
   (B1–B11), and they differ. `merge.py` keeps the first branch's text, but the other branches' dependents rely
   on their own wording. I took the union of all branch checks as the target. This is why atoms such as
   `einsum-notation` (B11), `block-matrices` (B7), `rank-and-column-space` (B9), `rms-norm` (B3),
   `frobenius-norm` and `orthogonal-matrices` (B7), `cauchy-schwarz` (B2) and `minimum-norm-solution` (B1) exist.
   One clause was left out: B6's "write the backward pass of y = Wx" needs the chain rule and belongs to the
   calculus area (listed under excluded).

2. **Two routes to "project onto a subspace".** With an orthonormal basis it is a sum of one-vector projections
   (`projection-onto-subspace`). For arbitrary spanning vectors I chose the normal equations
   (`projection-via-normal-equations`) over Gram-Schmidt, because the leaf's dependent `math.stats.regression`
   is exactly that projection, and no frontier mechanism in the graph runs Gram-Schmidt. Gram-Schmidt is excluded.

3. **The minimum-norm check pulls in linear systems.** B1's "minimum-norm solution of an under-determined
   system" needs: two equations in two unknowns → Ax = b → Gaussian elimination → null space → the formula
   Aᵀ(AAᵀ)⁻¹b. That is five atoms serving one clause; they also serve the matrix leaf's "identity, inverse".

4. **Trigonometry had no owner.** The dot-product angle formula and the rotation matrix both need sine and
   cosine for any angle. I added four `math.trig.*` atoms (radians, right-triangle ratios, unit circle,
   angle addition) and two `math.geometry.*` atoms (Pythagorean theorem, circumference and π), plus
   `math.algebra.distributive-law`. These seven ids are outside my prefixes; see "For the merger".

5. **Euler's formula as notation, not as a theorem.** e^{iθ} is taught as the name of the unit-circle point
   with the angle-adding rule, which is all RoPE uses. The Taylor-series proof is excluded.

6. **An atom the leaf's check does not name but its dependent needs.** `conjugate-and-relative-angle`
   (z·conj(w) has the difference of the angles; its real part is the 2-D dot product) is the step by which
   RoPE's score depends only on m − n. The edge `math.complex.rotations-sinusoids → arch.position.rope` gives
   "relative position falls out of angle subtraction" as its reason, so I kept it.

7. **Stability without eigenvalues.** The leaf says "stability via the size of A". Mamba's A is diagonal
   (confirmed in the paper), so `diagonal-systems-and-matrix-powers` reduces the vector case to N scalar
   recurrences. The general case needs `math.linalg.eigen-svd`, which already exists and depends on these
   leaves; I did not add an edge from it.

8. **Discretisation kept, against the strict necessity rule.** `continuous-time-linear-system` and
   `discretisation` are not needed for the leaf's competence check; they are needed for the last clause of its
   definition and for Mamba, whose selection mechanism is an input-dependent step Δ. Both atoms say so in their
   `necessity` field. If the rule is applied strictly, drop these two (and the edge from
   `math.calculus.derivatives`).

## What I assumed and what turned out different

- I expected Khan Academy URLs to be checkable by HTTP status. They are not: every URL, including a made-up
  one, returns 200 with a bot-challenge page. I switched to the Wayback Machine availability API, which
  reported "no snapshot" for the made-up URL and for 10 of my first guesses; those were replaced.
- I expected `graph.json` to hold the five leaves. It holds only ROOT and B1–B11; the leaves live in
  `research_notes/Recursive expansion/subgraph_B*.json` and appear only after `merge.py` runs.
- I planned a `math.trig.sinusoid…` atom; it fits `math.signals.*`, which I own, so it is
  `math.signals.sinusoid-frequency-wavelength`.

## Hot spots

Atoms that feed all five leaves: `vector-as-list`, `vector-as-arrow`, `vector-addition-scaling`,
`linear-combinations`, `dot-product-computation`, `index-notation-and-sums`.

Most direct dependents: `matrix-matrix-product` (10), `vector-addition-scaling` (9), `euclidean-length` (9),
`matrix-vector-product` (8), `dot-product-computation` (8), `unit-circle-sine-cosine` (6), `transpose` (6).

Elementary nodes feeding all five leaves: addition-subtraction, multiplication-division, negative-numbers,
variables-and-expressions, coordinate-plane, patterns-and-sequences, reading-graphs-and-tables,
counting-and-place-value, decimals-and-rounding. `elem.negative-numbers` has the most direct dependents (8).

Likely shared with other areas: `index-notation-and-sums` (probability and calculus will need Σ),
`math.algebra.distributive-law`, `math.signals.geometric-sequences` (also learning-rate decay, moving averages).

## For the merger

- **Ids outside my prefixes (7):** `math.algebra.distributive-law`, `math.geometry.pythagorean-theorem`,
  `math.geometry.circumference-and-pi`, `math.trig.radians`, `math.trig.right-triangle-sine-cosine`,
  `math.trig.unit-circle-sine-cosine`, `math.trig.angle-addition-formulas`. Alias them if another area made
  the same atoms.
- **Summation notation** is `math.linalg.index-notation-and-sums` only because I had to keep it in my prefix;
  a neutral id would be better if another area has one.
- **Edges from other areas' leaves into my atoms (4):** `math.calculus.exponentials-logarithms` →
  `eulers-formula`, `geometric-frequency-ladder`, `discretisation`; `math.calculus.derivatives` →
  `continuous-time-linear-system`. What is actually needed from the first is small: the rule e^x·e^y = e^{x+y},
  fractional and negative powers, and the value of e^x. Rewire to that area's sub-atoms once they exist.
- **Elementary nodes** carry my own short text and Khan Academy unit links; other areas will define the same
  ids differently. `elem.powers-and-roots` here means whole-number powers and square roots only.

## Sources and how each was checked

Frontier uses (`used_in`): 18 sources, each fetched in this session with `curl` and searched for the phrase
the claim rests on. Full text was read for Attention Is All You Need, RoFormer, YaRN, Mamba, Arditi et al.,
LoRA, Megatron-LM, Towards Monosemanticity, the Transformer Circuits framework paper, nGPT, Toy Models of
Superposition, Kaplan et al., NVFP4, and the Muon post. Only the abstract was read for RMSNorm, Bartlett et
al., and Park et al.; those claims are limited to what the abstract says. The CS336 claim rests on the
schedule page line "PyTorch (einops), resource accounting (FLOPs, memory, arithmetic intensity)".

Learning resources (`learn_from`):
- 3Blue1Brown, BetterExplained, Math is Fun, MIT OCW, EE263, einops, CS231n, Wikipedia, and the blog posts:
  fetched, status 200, page title matches.
- Khan Academy: existence confirmed through a Wayback snapshot only, not by loading the live page.
- VMLS and MML section numbers (e.g. "VMLS §3.4 Angle", "MML §3.8") are from memory. The PDFs load, but I did
  not open them to confirm the numbering.

## Gaps

- **Seven atoms within two levels of a leaf have no sourced frontier use**, only a chain to their parent:
  `distributive-law`, `pythagorean-theorem`, `right-triangle-sine-cosine`, `linear-systems-as-matrix-equation`,
  `gaussian-elimination`, `imaginary-unit`, `polar-form`. They are school mathematics that no frontier paper
  cites directly. The brief asks for a mechanism plus source at this depth, so this is a shortfall against it.
- Two `used_in` claims are my reading rather than the paper's words: Bartlett (that fitted values are a
  projection) and Toy Models for `orthonormal-basis`.
- Hours are estimates; nothing was tested on a learner. The "a 10-year-old could follow it" bar was applied to
  the elementary nodes only by matching them to grade 3–8 Khan Academy units.
- Not done: the backward pass of y = Wx (calculus area), and stability of a non-diagonal A (needs
  `math.linalg.eigen-svd`).

## Open, and whose call

- Keep or drop the two discretisation atoms (decision 8): the graph owner's call on how strictly to read the
  necessity rule.
- Whether the union of branch checks (decision 1) is the right target, or only the canonical B1/B2 text. Using
  only the canonical text would remove about ten atoms.
- Final ids for the seven out-of-prefix atoms and for summation notation: the merger's call.
