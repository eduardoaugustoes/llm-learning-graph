"""Build subgraph_linalg.json for research_notes/Atoms (area: linalg).
Run: python3 build_linalg.py   (validates, then writes the JSON; prints a report)
"""
import json, glob, collections, sys
from pathlib import Path

ROOT = Path("~/llm-learning-graph")
OUT = ROOT / "research_notes" / "Atoms" / "subgraph_linalg.json"

VEC = "math.linalg.vectors-dot-product"
NP_ = "math.linalg.norms-projections"
MM = "math.linalg.matrix-multiplication"
CX = "math.complex.rotations-sinusoids"
SS = "math.signals.linear-recurrences-state-space"
LEAVES = [MM, NP_, VEC, CX, SS]
EXPLOG = "math.calculus.exponentials-logarithms"   # existing leaf, owned by another area
DERIV = "math.calculus.derivatives"                # existing leaf, owned by another area

KA = "https://www.khanacademy.org/math/"
OCW06 = "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/"
VMLS = "https://web.stanford.edu/~boyd/vmls/vmls.pdf"
MML = "https://mml-book.github.io/book/mml-book.pdf"

# ---- frontier sources (all fetched in this session unless tagged otherwise) ----
SRC = {
 "aiayn": ("Attention Is All You Need (Vaswani et al.)", 2017, "https://arxiv.org/html/1706.03762v7", "fetched"),
 "rope": ("RoFormer: Enhanced Transformer with Rotary Position Embedding (Su et al.)", 2021, "https://ar5iv.labs.arxiv.org/html/2104.09864", "fetched"),
 "yarn": ("YaRN: Efficient Context Window Extension of Large Language Models (Peng et al.)", 2023, "https://ar5iv.labs.arxiv.org/html/2309.00071", "fetched"),
 "mamba": ("Mamba: Linear-Time Sequence Modeling with Selective State Spaces (Gu & Dao)", 2023, "https://ar5iv.labs.arxiv.org/html/2312.00752", "fetched"),
 "arditi": ("Refusal in Language Models Is Mediated by a Single Direction (Arditi et al.)", 2024, "https://arxiv.org/html/2406.11717", "fetched"),
 "rmsnorm": ("Root Mean Square Layer Normalization (Zhang & Sennrich), abstract", 2019, "https://arxiv.org/abs/1910.07467", "fetched"),
 "lora": ("LoRA: Low-Rank Adaptation of Large Language Models (Hu et al.)", 2021, "https://ar5iv.labs.arxiv.org/html/2106.09685", "fetched"),
 "megatron": ("Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism (Shoeybi et al.)", 2019, "https://ar5iv.labs.arxiv.org/html/1909.08053", "fetched"),
 "mono": ("Towards Monosemanticity: Decomposing Language Models With Dictionary Learning (Anthropic)", 2023, "https://transformer-circuits.pub/2023/monosemantic-features/index.html", "fetched"),
 "bartlett": ("Benign Overfitting in Linear Regression (Bartlett et al.), abstract", 2019, "https://arxiv.org/abs/1906.11300", "fetched"),
 "framework": ("A Mathematical Framework for Transformer Circuits (Elhage et al.)", 2021, "https://transformer-circuits.pub/2021/framework/index.html", "fetched"),
 "ngpt": ("nGPT: Normalized Transformer with Representation Learning on the Hypersphere (Loshchilov et al.)", 2024, "https://ar5iv.labs.arxiv.org/html/2410.01131", "fetched"),
 "toy": ("Toy Models of Superposition (Elhage et al.)", 2022, "https://transformer-circuits.pub/2022/toy_model/index.html", "fetched"),
 "kaplan": ("Scaling Laws for Neural Language Models (Kaplan et al.), Sec. 2.1", 2020, "https://ar5iv.labs.arxiv.org/html/2001.08361", "fetched"),
 "cs336": ("Stanford CS336 Language Modeling from Scratch, Spring 2026 schedule", 2026, "https://cs336.stanford.edu/", "fetched"),
 "nvfp4": ("Pretraining Large Language Models with NVFP4 (NVIDIA), v2", 2026, "https://arxiv.org/html/2509.25149v2", "fetched"),
 "muon": ("Muon: An optimizer for hidden layers in neural networks (Keller Jordan)", 2024, "https://kellerjordan.github.io/posts/muon/", "fetched"),
 "lrh": ("The Linear Representation Hypothesis and the Geometry of Large Language Models (Park et al.), abstract", 2023, "https://arxiv.org/abs/2311.03658", "fetched"),
}
def U(key, claim):
    t, y, u, tag = SRC[key]
    return {"claim": claim, "title": t, "year": y, "url": u, "tag": tag}
def CH(chain):
    return {"claim": "chain: " + chain, "tag": "chain"}
def L(title, url):
    return {"title": title, "url": url}

NODES, EDGES = [], []
def node(id, name, definition, necessity, used_in, check, learn, hours, pre, to=(), kind="atom"):
    NODES.append({"id": id, "name": name, "kind": kind, "definition": definition, "necessity": necessity,
                  "used_in": used_in, "competence_check": check, "learn_from": learn, "hours": hours,
                  "status": "stable-foundation", "status_note": ""})
    for p, why in pre: EDGES.append([p, id, why])
    for d, why in to: EDGES.append([id, d, why])

E = lambda s: "elem." + s
LA = lambda s: "math.linalg." + s
CXP = lambda s: "math.complex." + s
SG = lambda s: "math.signals." + s
TR = lambda s: "math.trig." + s
PYTH = "math.geometry.pythagorean-theorem"
CIRC = "math.geometry.circumference-and-pi"
DIST = "math.algebra.distributive-law"

# =====================================================================================
# NOTATION AND ALGEBRA HELPERS
# =====================================================================================
node(LA("index-notation-and-sums"), "Subscripts and the summation sign",
     "A subscript names one item of a list (x_3 is the third number of x; A_23 is row 2, column 3 of a table). The sign Σ means 'add up the expression for every value of the index'.",
     "Every formula in the five leaves is written this way: the dot product is Σ a_i b_i, a matrix product is C_ik = Σ_j A_ij B_jk, the unrolled recurrence is Σ_k a^k b x_{t-k}. Without reading subscripts and Σ you cannot do the dot-product, matrix-product, einsum or unrolling checks from their definitions.",
     [U("aiayn", "The sinusoidal position encoding is defined with two subscripts, PE(pos, 2i) = sin(pos / 10000^(2i/d_model)); reading it requires index notation.")],
     "You can expand Σ_{i=1..4} a_i b_i into its four terms and evaluate it for two given lists, and read entry A_23 from a 3-by-4 table.",
     [L("Math is Fun: Sigma Notation", "https://www.mathsisfun.com/algebra/sigma-notation.html"),
      L("Khan Academy: Summation notation (video)", KA + "ap-calculus-ab/ab-integration-new/ab-6-3/v/sigma-notation-sum")],
     1.5,
     [(E("variables-and-expressions"), "a subscripted letter is a variable; the summand is an expression"),
      (E("addition-subtraction"), "Σ is repeated addition"),
      (E("patterns-and-sequences"), "the index steps through a list in order")])

node(DIST, "Distributive law and expanding a product of sums",
     "a(b + c) = ab + ac, and so (a + b)(c + d) = ac + ad + bc + bd: each term of one bracket multiplies each term of the other.",
     "Needed to multiply two complex numbers (a+bi)(c+di), to show (10q)·k = 10(q·k) and q·(k1+k2) = q·k1 + q·k2, and to unroll h_t = a(a h_{t-2} + b x_{t-1}) + b x_t. None of those checks can be done without expanding brackets.",
     [CH("distributive law -> complex multiplication -> multiplying adds angles -> math.complex.rotations-sinusoids; distributive law -> dot-product properties -> math.linalg.vectors-dot-product; distributive law -> unrolling a recurrence -> math.signals.linear-recurrences-state-space")],
     "You can expand 3(x + 2) and (a + b)(c + d) into separate terms and confirm each expansion by plugging in numbers.",
     [L("Khan Academy 6th grade: The distributive property (video)", KA + "cc-sixth-grade-math/cc-6th-expressions-and-variables/cc-6th-distributive-property/v/the-distributive-property"),
      L("Math is Fun: Expanding", "https://www.mathsisfun.com/algebra/expanding.html")],
     1.5,
     [(E("variables-and-expressions"), "the things being multiplied are letters"),
      (E("multiplication-division"), "each term multiplies each term"),
      (E("order-of-operations"), "brackets say what is done first")])

node(PYTH, "Pythagorean theorem",
     "In a right-angled triangle the square of the longest side equals the sum of the squares of the other two: c² = a² + b².",
     "The length of a vector is defined by it (length of (3,4) is √(3²+4²)), so the norm, cosine-similarity and modulus checks all rest on it; the Cauchy-Schwarz proof uses it for the split 'part along b plus part across b'.",
     [CH("Pythagorean theorem -> Euclidean length -> math.linalg.norms-projections (RMSNorm, gradient clipping, unit-norm decoder columns)")],
     "You can find the longest side of a triangle with short sides 3 and 4, and the diagonal of a 1-by-2 rectangle (√5 ≈ 2.24).",
     [L("Khan Academy 8th grade: Pythagorean theorem (lesson group)", KA + "cc-eighth-grade-math/cc-8th-geometry/cc-8th-pythagorean-theorem"),
      L("Math is Fun: Pythagoras' Theorem", "https://www.mathsisfun.com/pythagoras.html")],
     1.5,
     [(E("shapes-angles-area"), "right angles, triangles, squares on the sides"),
      (E("powers-and-roots"), "squaring and taking a square root")])

node(CIRC, "Circumference and π",
     "The distance around any circle is π ≈ 3.14 times its diameter, i.e. 2π ≈ 6.28 times its radius.",
     "Radians measure an angle by arc length, and one full turn is 2π radians because the circumference is 2π radii. The RoPE wavelength check ('2π/θ tokens per full rotation') has a 2π in it for this reason only.",
     [CH("circumference and π -> radians -> sinusoid wavelength 2π/θ -> math.complex.rotations-sinusoids (RoPE, YaRN)")],
     "You can compute the circumference of a circle of radius 2 (about 12.57) and say how many radius-lengths fit around any circle (about 6.28).",
     [L("Khan Academy 7th grade: Area and circumference of circles", KA + "cc-seventh-grade-math/cc-7th-geometry/cc-7th-area-circumference"),
      L("Math is Fun: Circle", "https://www.mathsisfun.com/geometry/circle.html")],
     1,
     [(E("shapes-angles-area"), "circle, radius, diameter"),
      (E("multiplication-division"), "circumference = 2 × π × radius"),
      (E("decimals-and-rounding"), "π ≈ 3.14")])

# =====================================================================================
# VECTORS AND THE DOT PRODUCT
# =====================================================================================
node(LA("vector-as-list"), "A vector is an ordered list of numbers",
     "A vector is a list of numbers in a fixed order; the count of numbers is its dimension, and each position means one thing (a feature, a coordinate).",
     "Every check in all three linear-algebra leaves starts from 'given two vectors…'. Without knowing what a vector and its dimension are you cannot compute a dot product, a norm or a matrix product.",
     [U("aiayn", "Attention maps a query and a set of key-value pairs to an output, 'where the query, keys, values, and output are all vectors'.")],
     "You can describe an object by four numbers written as a vector, state its dimension, and pick out its third component.",
     [L("3Blue1Brown: Vectors (Essence of Linear Algebra, ch. 1)", "https://www.3blue1brown.com/lessons/vectors"),
      L("Boyd & Vandenberghe, VMLS §1.1 Vectors", VMLS)],
     1,
     [(E("counting-and-place-value"), "counting the entries gives the dimension"),
      (E("reading-graphs-and-tables"), "a vector is one row or column of a table"),
      (E("negative-numbers"), "entries can be negative"),
      (E("decimals-and-rounding"), "entries are usually decimals")],
     [(VEC, "the leaf's objects are vectors as lists of numbers")])

node(LA("vector-as-arrow"), "A vector as an arrow (direction and length)",
     "A 2-D or 3-D vector can be drawn as an arrow from the origin to the point with those coordinates; it then has a direction and a length.",
     "The vectors leaf asks you to explain what positive, zero and negative dot products mean geometrically; that explanation is about arrows and the angle between them, so it cannot be given from lists alone.",
     [U("lrh", "The linear representation hypothesis says high-level concepts are represented linearly 'as directions in some representation space' — a direction is the arrow picture of a vector.")],
     "You can draw (3, −2) as an arrow from the origin and read the components of an arrow drawn on grid paper.",
     [L("3Blue1Brown: Vectors (Essence of Linear Algebra, ch. 1)", "https://www.3blue1brown.com/lessons/vectors"),
      L("Khan Academy: Vector intro for linear algebra (video)", KA + "linear-algebra/vectors-and-spaces/vectors/v/vector-introduction-linear-algebra")],
     1,
     [(LA("vector-as-list"), "the arrow's tip is the list read as coordinates"),
      (E("coordinate-plane"), "plotting a point from two numbers")],
     [(VEC, "the geometric reading of the dot product needs arrows")])

node(LA("vector-addition-scaling"), "Adding vectors and multiplying a vector by a number",
     "Vectors of the same dimension add entry by entry (arrows: tip to tail); multiplying by a number multiplies every entry (arrows: stretch, shrink or flip).",
     "The vectors leaf's definition is 'addition, scaling, dot product'. Projection (x − (x·r)r), steering (x + αv) and the state update A h + B x are all one addition and one scaling; none of their checks can be computed without it.",
     [U("arditi", "'Activation addition' adds a difference-in-means vector to the residual-stream activations at a layer to induce refusal: one vector addition with a scaling.")],
     "You can compute 2a − 3b for two 3-D vectors by hand and draw a + b tip-to-tail for two 2-D arrows.",
     [L("Khan Academy: Adding vectors algebraically & graphically (video)", KA + "linear-algebra/vectors-and-spaces/vectors/v/adding-vectors"),
      L("Boyd & Vandenberghe, VMLS §1.2–1.3 Vector addition, scalar-vector multiplication", VMLS)],
     1.5,
     [(LA("vector-as-list"), "operations act entry by entry"),
      (LA("vector-as-arrow"), "tip-to-tail and stretching pictures"),
      (E("addition-subtraction"), "entries are added"),
      (E("multiplication-division"), "entries are multiplied by the scalar"),
      (E("negative-numbers"), "subtracting and flipping direction")],
     [(VEC, "addition and scaling are half of the leaf's definition")])

node(LA("linear-combinations"), "Linear combinations (weighted sums of vectors)",
     "A linear combination scales several vectors by chosen weights and adds the results: w1·v1 + w2·v2 + … .",
     "A matrix-vector product is a linear combination of the matrix's columns, and the attention output is a weighted sum of value vectors; the matrix-product check ('multiply by hand') and the span/rank atoms cannot be understood without it.",
     [U("aiayn", "'The output is computed as a weighted sum of the values, where the weight assigned to each value is computed by a compatibility function of the query with the corresponding key.'")],
     "You can compute 0.5·v1 + 0.3·v2 + 0.2·v3 for three given vectors, and find the weights that build (3, 5) out of (1, 1) and (1, 2).",
     [L("3Blue1Brown: Linear combinations, span, and basis vectors (ch. 2)", "https://www.3blue1brown.com/lessons/span"),
      L("Khan Academy: Linear combinations and span (video)", KA + "linear-algebra/vectors-and-spaces/linear-combinations/v/linear-combinations-and-span")],
     1.5,
     [(LA("vector-addition-scaling"), "a linear combination is scalings followed by additions")],
     [(VEC, "several branch checks list linear combinations as part of the leaf")])

node(LA("dot-product-computation"), "Computing a dot product",
     "The dot product of two vectors of the same dimension is one number: multiply matching entries and add the products, a·b = Σ a_i b_i.",
     "It is the first verb of the vectors leaf's check ('compute dot products'), and the unit operation inside every matrix product, attention score, probe score and logit.",
     [U("aiayn", "Scaled dot-product attention: 'We compute the dot products of the query with all keys, divide each by √d_k, and apply a softmax'.")],
     "You can compute a·b by hand for two 4-D vectors that include negative entries.",
     [L("Math is Fun: Dot Product", "https://www.mathsisfun.com/algebra/vectors-dot-product.html"),
      L("Khan Academy: Vector dot product and vector length (video)", KA + "linear-algebra/vectors-and-spaces/dot-cross-products/v/vector-dot-product-and-vector-length"),
      L("Boyd & Vandenberghe, VMLS §1.4 Inner product", VMLS)],
     1,
     [(LA("vector-as-list"), "matching entries are paired"),
      (LA("index-notation-and-sums"), "the definition is Σ a_i b_i"),
      (E("multiplication-division"), "pairwise products"),
      (E("addition-subtraction"), "the products are summed"),
      (E("negative-numbers"), "products of negative entries")],
     [(VEC, "the leaf's check begins with computing dot products")])

node(LA("dot-product-properties"), "Dot product rules: order, scaling and sums",
     "a·b = b·a; (c·a)·b = c·(a·b); a·(b + c) = a·b + a·c. The dot product is linear in each argument.",
     "The vectors leaf (branch B3's check) asks you to show that scaling a query by 10 scales every attention logit by 10; the projection formula and the Cauchy-Schwarz proof are derived by these three rules.",
     [U("aiayn", "The logits are divided by √d_k because 'for large values of d_k, the dot products grow large in magnitude'; rescaling a vector rescales its dot products by the same factor.")],
     "You can show with algebra and with numbers that (10q)·k = 10(q·k) and q·(k1 + k2) = q·k1 + q·k2.",
     [L("Khan Academy: Proving vector dot product properties (video)", KA + "linear-algebra/vectors-and-spaces/dot-cross-products/v/proving-vector-dot-product-properties")],
     1,
     [(LA("dot-product-computation"), "the rules are about this operation"),
      (LA("vector-addition-scaling"), "the rules say how it interacts with adding and scaling"),
      (DIST, "each rule is the distributive law applied entry by entry")],
     [(VEC, "needed to show that scaling a query scales all its logits")])

node(LA("euclidean-length"), "Length of a vector (Euclidean norm)",
     "The length ‖x‖ of a vector is the square root of the sum of its squared entries; equivalently ‖x‖² = x·x. In 2-D this is the Pythagorean theorem.",
     "The norms leaf is about 'length of a vector'; cosine similarity divides by two lengths. Neither leaf's check can be started without computing ‖x‖.",
     [U("ngpt", "In nGPT 'all vectors forming the embeddings, MLP, attention matrices and hidden states are unit norm normalized' — a statement about the Euclidean length of each vector.")],
     "You can compute ‖(3, 4)‖ = 5 and ‖(1, 2, 2)‖ = 3, and explain the 3-D case as the Pythagorean theorem used twice.",
     [L("Khan Academy: Vector dot product and vector length (video)", KA + "linear-algebra/vectors-and-spaces/dot-cross-products/v/vector-dot-product-and-vector-length"),
      L("Boyd & Vandenberghe, VMLS §3.1 Norm", VMLS)],
     1.5,
     [(LA("vector-as-arrow"), "length is the arrow's length"),
      (LA("dot-product-computation"), "‖x‖² is x·x"),
      (PYTH, "the formula is the Pythagorean theorem"),
      (E("powers-and-roots"), "squares and a square root")],
     [(NP_, "the Euclidean norm is the leaf's first object"), (VEC, "cosine similarity divides by lengths")])

node(LA("unit-vectors-normalisation"), "Unit vectors and normalising",
     "A unit vector has length 1. Dividing a non-zero vector by its length gives the unit vector in the same direction (normalising).",
     "The norms leaf's check says 'normalise a vector'; the ablation formula x − (x·r̂)r̂ and cosine similarity only work as written when r̂ has length 1.",
     [U("mono", "The sparse autoencoder's decoder weights have 'columns of unit norm'; dictionary vectors are reset to unit norm during training."),
      U("arditi", "The refusal direction r is used through 'its corresponding unit-norm vector r̂'.")],
     "You can normalise (3, 4) to (0.6, 0.8), verify its length is 1, and say what normalising changes (length) and keeps (direction).",
     [L("Khan Academy: Unit vectors (video)", KA + "linear-algebra/matrix-transformations/lin-trans-examples/v/unit-vectors"),
      L("Boyd & Vandenberghe, VMLS §3.1 Norm (normalising) and §3.4 Angle", VMLS)],
     1,
     [(LA("euclidean-length"), "you divide by the length"),
      (LA("vector-addition-scaling"), "dividing by a number is a scaling"),
      (E("fractions-ratios-percentages"), "each entry becomes a fraction of the length")],
     [(NP_, "'normalise a vector' is part of the leaf's check")])

# ---- trigonometry needed by the angle formula and by rotations ----
node(TR("radians"), "Angles in degrees and radians",
     "An angle can be measured in degrees (a full turn is 360°) or in radians, the arc length it cuts on a circle of radius 1 (a full turn is 2π ≈ 6.28).",
     "RoPE's angles m·θ are in radians, and the leaf's check 'wavelength in tokens = 2π/θ' is the number of steps of size θ radians that make one full turn. Without radians the 2π has no meaning.",
     [U("yarn", "YaRN defines the wavelength of a RoPE dimension as λ_d = 2π/θ_d, 'the length of tokens needed in order for the RoPE embedding at dimension d to perform a full rotation (2π)'.")],
     "You can convert 90°, 180° and 45° to radians, and say how many steps of 0.1 radian make one full turn (about 63).",
     [L("Khan Academy Algebra 2: Intro to radians (video)", KA + "algebra2/x2ec2f6f830c9fb89:trig/x2ec2f6f830c9fb89:radians/v/introduction-to-radians"),
      L("BetterExplained: Intuitive Guide to Angles, Degrees and Radians", "https://betterexplained.com/articles/intuitive-guide-to-angles-degrees-and-radians/")],
     1.5,
     [(CIRC, "a full turn is 2π because the circumference is 2π radii"),
      (E("shapes-angles-area"), "what an angle is, degrees"),
      (E("fractions-ratios-percentages"), "an angle as a fraction of a full turn")])

node(TR("right-triangle-sine-cosine"), "Sine and cosine in a right triangle",
     "For an angle in a right triangle, cosine = adjacent side ÷ longest side and sine = opposite side ÷ longest side. So a stick of length L tilted at angle θ casts a 'shadow' of length L·cos θ.",
     "The scalar projection (the amount of one vector along another) is exactly this shadow, ‖a‖cos θ; without the ratio definition the phrase 'component along a direction' in the projection checks has no meaning.",
     [CH("right-triangle sine and cosine -> unit-circle definition -> dot-product angle formula -> math.linalg.vectors-dot-product; -> scalar projection -> math.linalg.norms-projections")],
     "You can give sine and cosine of both acute angles of a 3-4-5 triangle, and use cos 60° = 0.5 to find the shadow of a 10-unit stick tilted at 60° (5 units).",
     [L("Khan Academy Geometry: Triangle similarity & the trigonometric ratios (video)", KA + "geometry/hs-geo-trig/hs-geo-trig-ratios-intro/v/basic-trigonometry"),
      L("Math is Fun: Sine, Cosine, Tangent", "https://www.mathsisfun.com/sine-cosine-tangent.html")],
     2,
     [(E("shapes-angles-area"), "right triangles and angles"),
      (E("fractions-ratios-percentages"), "sine and cosine are ratios of sides"),
      (PYTH, "the three sides are tied by the Pythagorean theorem")])

node(TR("unit-circle-sine-cosine"), "Sine and cosine on the unit circle",
     "For any angle θ, the point reached by turning θ around a circle of radius 1 has coordinates (cos θ, sin θ). This extends sine and cosine to all angles, with signs, and gives cos² θ + sin² θ = 1.",
     "The dot-product angle formula needs cos θ for obtuse angles (negative dot products); the rotation matrix and e^{iθ} are written with cos θ and sin θ for arbitrary θ. The complex leaf's check ('write the 2-by-2 rotation matrix') is impossible without it.",
     [U("rope", "RoPE's rotation matrix for position m has entries cos mθ_i and ± sin mθ_i for each coordinate pair.")],
     "You can give (cos θ, sin θ) for θ = 0, π/2, π, 3π/2 and 2π/3 with the right signs, and explain why cos² θ + sin² θ = 1.",
     [L("Khan Academy Algebra 2: Unit circle definition of trig functions (video)", KA + "algebra2/x2ec2f6f830c9fb89:trig/x2ec2f6f830c9fb89:unit-circle/v/unit-circle-definition-of-trig-functions-1"),
      L("3Blue1Brown: Trigonometry fundamentals (Lockdown math)", "https://www.3blue1brown.com/lessons/ldm-trigonometry"),
      L("Math is Fun: Unit Circle", "https://www.mathsisfun.com/geometry/unit-circle.html")],
     2,
     [(TR("right-triangle-sine-cosine"), "the unit-circle definition extends the triangle ratios"),
      (TR("radians"), "angles on the unit circle are measured as arc length"),
      (E("coordinate-plane"), "cos and sin are the x and y coordinates of a point"),
      (E("negative-numbers"), "signs in the other three quadrants")])

node(TR("angle-addition-formulas"), "Angle-addition formulas",
     "cos(a + b) = cos a cos b − sin a sin b and sin(a + b) = sin a cos b + cos a sin b.",
     "The complex leaf's check 'show that multiplying two complex numbers adds their angles' is a direct application: expand the product and recognise these two formulas. Rotation matrices composing as R(a)R(b) = R(a+b) is the same identity.",
     [U("aiayn", "Sinusoids were chosen because 'for any fixed offset k, PE_{pos+k} can be represented as a linear function of PE_pos' — the angle-addition formulas are that linear function."),
      U("rope", "RoPE's relative-position property R_{n−m} = R_m^T R_n is the angle-addition identity for rotation matrices.")],
     "You can state both formulas and check them numerically for a = 30°, b = 60°.",
     [L("Math is Fun: Trigonometric Identities (angle sum and difference)", "https://www.mathsisfun.com/algebra/trigonometric-identities.html"),
      L("Khan Academy Precalculus: Trigonometry unit (angle addition identities lesson)", KA + "precalculus/x9e81a4f98389efdf:trig")],
     1.5,
     [(TR("unit-circle-sine-cosine"), "the formulas are about cos and sin of general angles")])

node(LA("dot-product-angle-formula"), "The dot product measures alignment: a·b = ‖a‖‖b‖cos θ",
     "The dot product equals the product of the two lengths and the cosine of the angle between the arrows. It is positive when they point the same way (angle under 90°), zero when perpendicular, negative when they point opposite ways.",
     "This is the second half of the vectors leaf's check: 'explain what a large positive, zero and negative value mean geometrically' and 'why a larger dot product means more attention'.",
     [U("ngpt", "nGPT normalises vectors so that 'matrix-vector multiplications [are] dot products representing cosine similarities bounded in [-1,1]'.")],
     "You can predict the sign of the dot product of two drawn 2-D arrows from the angle between them, confirm it by computing, and recover the 45° angle between (1, 0) and (1, 1).",
     [L("3Blue1Brown: Dot products and duality (ch. 9)", "https://www.3blue1brown.com/lessons/dot-products"),
      L("Khan Academy: Defining the angle between vectors (video)", KA + "linear-algebra/vectors-and-spaces/dot-cross-products/v/defining-the-angle-between-vectors"),
      L("BetterExplained: Understanding the Dot Product", "https://betterexplained.com/articles/vector-calculus-understanding-the-dot-product/")],
     2,
     [(LA("dot-product-computation"), "the left-hand side"),
      (LA("euclidean-length"), "the two lengths on the right-hand side"),
      (TR("unit-circle-sine-cosine"), "cos θ for any angle, including obtuse ones"),
      (LA("vector-as-arrow"), "the angle is between arrows")],
     [(VEC, "the geometric meaning the leaf's check asks for")])

node(LA("cosine-similarity"), "Cosine similarity",
     "cos θ = a·b / (‖a‖‖b‖): the dot product after both vectors are normalised. It runs from −1 to 1 and ignores the lengths of the vectors.",
     "The vectors leaf's check says 'compute cosine similarity by hand' and (branch B4) 'explain why it ignores document length'; ranking documents against a query (B8) is this number.",
     [U("arditi", "The paper plots the 'cosine similarity between last token residual stream activations and refusal direction' to show adversarial suffixes suppress that direction."),
      U("toy", "Superposition relies on there being exponentially many 'almost orthogonal' vectors, defined by small cosine similarity.")],
     "You can compute the cosine similarity of (1, 2, 2) with (2, 4, 4) and of (1, 0) with (0, 3), explain why doubling a vector does not change it, and rank three document vectors against a query by it.",
     [L("Boyd & Vandenberghe, VMLS §3.4 Angle", VMLS),
      L("Khan Academy: Defining the angle between vectors (video)", KA + "linear-algebra/vectors-and-spaces/dot-cross-products/v/defining-the-angle-between-vectors")],
     1,
     [(LA("dot-product-angle-formula"), "it is the cos θ of that formula, solved for"),
      (LA("unit-vectors-normalisation"), "it is the dot product of the two normalised vectors"),
      (LA("dot-product-properties"), "scaling either vector cancels, so length is ignored")],
     [(VEC, "'compute cosine similarity' is in the leaf's check")])

node(LA("orthogonality"), "Orthogonal (perpendicular) vectors",
     "Two vectors are orthogonal when their dot product is zero: neither has any component along the other.",
     "The norms leaf's check 'verify the result has zero component along the removed direction' is an orthogonality test; the vectors leaf (branch B11) asks what a zero dot product means for a probe.",
     [U("toy", "'Although it's only possible to have n orthogonal vectors in an n-dimensional space, it's possible to have exp(n) many almost orthogonal vectors' — the starting point of superposition.")],
     "You can test pairs of vectors for orthogonality, build a vector orthogonal to (2, 1), and say what a zero dot product between an activation and a probe direction means.",
     [L("MIT 18.06SC: Orthogonal Vectors and Subspaces", OCW06 + "least-squares-determinants-and-eigenvalues/orthogonal-vectors-and-subspaces/")],
     1,
     [(LA("dot-product-angle-formula"), "zero dot product means cos θ = 0, a right angle")],
     [(NP_, "orthogonality is in the leaf's definition and is how ablation is verified"),
      (VEC, "meaning of a zero dot product")])

# =====================================================================================
# NORMS AND PROJECTIONS
# =====================================================================================
node(LA("distance-between-vectors"), "Distance between two vectors",
     "The distance between a and b is the length of their difference, ‖a − b‖.",
     "The norms leaf's definition includes distance, and its dependents measure reconstruction and quantisation error as ‖x − x̂‖; the relative-error check (branch B7) cannot be computed without it.",
     [U("mono", "The sparse autoencoder is trained with an 'L2 reconstruction' (MSE) loss, the squared distance between an activation and its reconstruction.")],
     "You can compute ‖a − b‖ for two 3-D vectors and the squared error between a vector and its rounded copy.",
     [L("Boyd & Vandenberghe, VMLS §3.2 Distance", VMLS)],
     1,
     [(LA("euclidean-length"), "distance is the length of a difference"),
      (LA("vector-addition-scaling"), "forming a − b")],
     [(NP_, "distance is part of the leaf's definition")])

node(LA("l1-max-and-l0-norms"), "Other ways to measure size: L1, max and the count of non-zeros",
     "L1 norm: sum of absolute values. Max norm: largest absolute value. 'L0': how many entries are non-zero. Each measures the size of a vector differently from the Euclidean (L2) norm.",
     "The norms leaf's definition says 'Euclidean and other norms' and branch B3's check asks for the max norm; sparse-autoencoder sparsity is an L1 or L0 quantity, so those dependents cannot be read without it.",
     [U("mono", "The autoencoder loss is 'L2 reconstruction + L1 on hidden layer activation'; the L1 penalty 'encourage[s] sparsity'.")],
     "You can compute the L1 norm (7), L2 norm (5), max norm (4) and number of non-zeros (2) of (3, −4, 0, 0), and say which of them a sparsity penalty uses.",
     [L("Deisenroth, Faisal & Ong, Mathematics for Machine Learning §3.1 Norms", MML),
      L("Math is Fun: Absolute Value", "https://www.mathsisfun.com/numbers/absolute-value.html")],
     1.5,
     [(LA("vector-as-list"), "norms are computed from the entries"),
      (LA("euclidean-length"), "the L2 norm they are compared with"),
      (E("negative-numbers"), "absolute value drops the sign")],
     [(NP_, "'other norms' in the leaf's definition; sparsity penalties")])

node(LA("rms-norm"), "Root-mean-square (RMS) of a vector",
     "RMS(x) = √(mean of the squared entries) = ‖x‖ / √d. It is the typical size of one entry, so it does not grow just because the vector has more entries.",
     "Branch B3's check on the norms leaf asks for the RMS norm, and its dependent RMSNorm divides each vector by exactly this number.",
     [U("rmsnorm", "RMSNorm 'regularizes the summed inputs to a neuron in one layer according to root mean square (RMS)'.")],
     "You can compute the RMS of (3, −4, 0, 0) (2.5), show it equals ‖x‖/√d, and rescale the vector so its RMS is 1.",
     [L("Boyd & Vandenberghe, VMLS §3.1 Norm (root-mean-square value)", VMLS)],
     1,
     [(LA("euclidean-length"), "RMS is the length divided by √d"),
      (E("averages"), "the 'mean' in root-mean-square"),
      (E("powers-and-roots"), "squares and a square root")],
     [(NP_, "RMS is one of the norms the leaf's check asks for")])

node(LA("scalar-projection"), "Component of a vector along a direction",
     "For a unit vector u, the number a·u is how far a reaches in the direction of u (its 'shadow' on the line of u), equal to ‖a‖cos θ.",
     "It is the meaning of 'a dot product with a unit vector' (vectors leaf, branch B9) and the first step of every projection in the norms leaf's check; a probe score and 'shift along a persona direction' are this number.",
     [U("arditi", "Directional ablation 'zeroes out the component along r̂ for every residual stream activation'; that component is the scalar r̂·x.")],
     "You can compute the component of (3, 4) along the direction of (1, 0) and along the direction of (1, 1) (normalising first), and describe each as a shadow length.",
     [L("3Blue1Brown: Dot products and duality (ch. 9)", "https://www.3blue1brown.com/lessons/dot-products"),
      L("Khan Academy: Introduction to projections (video)", KA + "linear-algebra/matrix-transformations/lin-trans-examples/v/introduction-to-projections")],
     1.5,
     [(LA("dot-product-angle-formula"), "a·u = ‖a‖cos θ when ‖u‖ = 1"),
      (LA("unit-vectors-normalisation"), "the direction must be a unit vector"),
      (TR("right-triangle-sine-cosine"), "the shadow is the adjacent side of a right triangle")],
     [(NP_, "first step of projecting onto a direction"), (VEC, "what a dot product with a unit vector measures")])

node(LA("projection-onto-vector"), "Projecting a vector onto another vector",
     "The projection of a onto b is the vector along b closest to a: proj = (a·b / b·b)·b. For a unit vector u it is (a·u)u.",
     "The norms leaf's check says 'compute the projection of one vector onto another'.",
     [U("arditi", "Directional ablation subtracts r̂ r̂ᵀ x, the projection of the activation x onto the unit direction r̂.")],
     "You can project (2, 3) onto (1, 1) and get (2.5, 2.5).",
     [L("Khan Academy: Introduction to projections (video)", KA + "linear-algebra/matrix-transformations/lin-trans-examples/v/introduction-to-projections"),
      L("MIT 18.06SC: Projections onto Subspaces (first part: onto a line)", OCW06 + "least-squares-determinants-and-eigenvalues/projections-onto-subspaces/")],
     1.5,
     [(LA("scalar-projection"), "the projection is the component times the unit direction"),
      (LA("vector-addition-scaling"), "the result is a scaled copy of b"),
      (LA("dot-product-properties"), "the formula for a non-unit b follows from the scaling rule")],
     [(NP_, "'project one vector onto another' is the leaf's check")])

node(LA("projecting-out-a-direction"), "Removing a direction (orthogonal decomposition)",
     "Any vector splits as a = (part along u) + (part orthogonal to u). Subtracting the projection, a − (a·u)u, leaves the part with zero component along u. The squared lengths add: ‖a‖² = ‖along‖² + ‖across‖².",
     "It is the norms leaf's check in branches B9 and B11 word for word: 'remove a given direction from a set of activation vectors by projection and verify the result has zero component along it'.",
     [U("arditi", "Directional ablation: x′ ← x − r̂ r̂ᵀ x, applied to every residual-stream activation, removes refusal behaviour.")],
     "You can remove the direction (1, 1)/√2 from three given vectors, verify each result has zero dot product with it, and check ‖a‖² = ‖along‖² + ‖across‖² for one of them.",
     [L("Arditi et al. 2024, §2.4 Model interventions: Directional ablation", "https://arxiv.org/html/2406.11717"),
      L("Deisenroth, Faisal & Ong, Mathematics for Machine Learning §3.8 Orthogonal Projections", MML)],
     1.5,
     [(LA("projection-onto-vector"), "the part that is subtracted"),
      (LA("orthogonality"), "the remainder is orthogonal to the direction"),
      (LA("vector-addition-scaling"), "the subtraction"),
      (PYTH, "the lengths of the two parts add in squares")],
     [(NP_, "'project a vector out of a direction and verify orthogonality' is the leaf's check")])

node(LA("cauchy-schwarz"), "Cauchy-Schwarz inequality: |a·b| ≤ ‖a‖‖b‖",
     "A dot product can never be larger in size than the product of the two lengths, with equality only when the vectors are parallel. Equivalently, cosine similarity always lies between −1 and 1.",
     "Branch B2's check on the norms leaf asks you to prove it; its dependent 'attention-logit control' rests on it (normalised queries and keys give logits bounded by 1).",
     [U("ngpt", "With unit-norm vectors, dot products are 'cosine similarities bounded in [-1,1]' — the Cauchy-Schwarz bound.")],
     "You can prove |a·b| ≤ ‖a‖‖b‖ from the split 'a = part along b + part orthogonal to b' and say when equality holds.",
     [L("Khan Academy: Proof of the Cauchy-Schwarz inequality (video)", KA + "linear-algebra/vectors-and-spaces/dot-cross-products/v/proof-of-the-cauchy-schwarz-inequality"),
      L("Boyd & Vandenberghe, VMLS §3.4 (Cauchy-Schwarz inequality)", VMLS)],
     1.5,
     [(LA("projecting-out-a-direction"), "the proof: the part along b is no longer than a itself"),
      (LA("dot-product-angle-formula"), "it says |cos θ| ≤ 1")],
     [(NP_, "'prove |a·b| ≤ |a||b|' is in the leaf's check")])

node(LA("span-and-subspace"), "Span and subspaces",
     "The span of some vectors is everything you can build from them by linear combinations: a line, a plane, or a higher-dimensional flat sheet through the origin. Such a set is called a subspace.",
     "The norms leaf's check says 'project a vector onto a subspace'; rank and null space (matrix leaf, minimum-norm check) are subspaces. You cannot state those checks without the word.",
     [U("lora", "LoRA writes the update as ΔW = BA with B ∈ R^{d×r}; every column of ΔW is a combination of B's r columns, i.e. lies in their span.")],
     "You can decide whether (3, 5) is in the span of (1, 1) and (1, 2), whether (1, 2, 3) is in the span of (1, 0, 0) and (0, 1, 0), and describe the span of two non-parallel 3-D vectors.",
     [L("3Blue1Brown: Linear combinations, span, and basis vectors (ch. 2)", "https://www.3blue1brown.com/lessons/span"),
      L("Khan Academy: Linear subspaces (video)", KA + "linear-algebra/vectors-and-spaces/subspace-basis/v/linear-subspaces")],
     2,
     [(LA("linear-combinations"), "a span is the set of all linear combinations"),
      (LA("vector-as-arrow"), "lines and planes through the origin")])

node(LA("linear-independence"), "Linear independence",
     "A set of vectors is independent when none of them can be built from the others; each one adds a new direction to the span.",
     "Rank is 'the number of independent columns'; the matrix leaf's check in branch B9 (why rank(AB) ≤ min(rank A, rank B)) cannot be stated without it.",
     [U("lora", "LoRA's update BA has 'rank r ≪ min(d, k)': at most r independent columns.")],
     "You can decide whether three given 3-D vectors are independent by finding, or failing to find, a combination of two that gives the third.",
     [L("Khan Academy: Introduction to linear independence (video)", KA + "linear-algebra/vectors-and-spaces/linear-independence/v/linear-algebra-introduction-to-linear-independence"),
      L("MIT 18.06SC: Independence, Basis and Dimension", OCW06 + "ax-b-and-the-four-subspaces/independence-basis-and-dimension/")],
     1.5,
     [(LA("span-and-subspace"), "independent means not in the span of the others")])

node(LA("orthonormal-basis"), "Orthonormal basis",
     "A set of unit vectors that are all orthogonal to each other. In such a basis the coordinate of a vector along each basis vector is just a dot product.",
     "Projection onto a subspace is the sum of projections onto the vectors of an orthonormal basis; branch B9's definition of the norms leaf names orthonormal bases, and an orthogonal matrix is one whose columns form such a basis.",
     [U("toy", "A model with n dimensions can give n features their own orthogonal direction (a basis); superposition is what happens when there are more features than that.")],
     "You can verify that two given vectors are an orthonormal basis of a plane and find a vector's coordinates in it with two dot products.",
     [L("Khan Academy: Introduction to orthonormal bases (video)", KA + "linear-algebra/alternate-bases/orthonormal-basis/v/linear-algebra-introduction-to-orthonormal-bases")],
     1.5,
     [(LA("orthogonality"), "the basis vectors are mutually orthogonal"),
      (LA("unit-vectors-normalisation"), "each has length 1"),
      (LA("span-and-subspace"), "a basis spans the subspace"),
      (LA("scalar-projection"), "coordinates are components along each basis vector")],
     [(NP_, "orthonormal bases are in the leaf's definition (branch B9)")])

node(LA("projection-onto-subspace"), "Projecting onto a subspace with an orthonormal basis",
     "The projection of a vector onto a subspace is the closest point of the subspace. With an orthonormal basis q1…qk it is the sum (a·q1)q1 + … + (a·qk)qk, or QQᵀa with the basis as the columns of Q; what is left over is orthogonal to the whole subspace.",
     "The norms leaf's check in branch B1: 'project a vector onto a subspace'.",
     [U("toy", "'If one projects a vector into a lower-dimensional space, one can't reconstruct the original vector' in general — the setting superposition and sparse recovery start from.")],
     "You can project (1, 2, 3) onto the plane spanned by the orthonormal vectors (1, 1, 0)/√2 and (0, 0, 1), and verify the remainder is orthogonal to both.",
     [L("Khan Academy: Projections onto subspaces (video)", KA + "linear-algebra/alternate-bases/orthogonal-projections/v/linear-algebra-projections-onto-subspaces"),
      L("Deisenroth, Faisal & Ong, Mathematics for Machine Learning §3.8 Orthogonal Projections", MML)],
     2,
     [(LA("orthonormal-basis"), "the formula sums over an orthonormal basis"),
      (LA("projection-onto-vector"), "each term is a projection onto one basis vector"),
      (LA("projecting-out-a-direction"), "the remainder is orthogonal to the subspace"),
      (LA("matrix-vector-product"), "the compact form QQᵀa"),
      (LA("transpose"), "Qᵀ in QQᵀa")],
     [(NP_, "'project a vector onto a subspace' is the leaf's check")])

node(LA("projection-via-normal-equations"), "Projecting onto a subspace given any spanning vectors (normal equations)",
     "When the subspace is the span of the columns of A (not orthonormal), the projection of b is A x̂ where x̂ solves AᵀA x̂ = Aᵀb. The condition says the leftover b − A x̂ is orthogonal to every column. This is least squares.",
     "The norms leaf's check 'project a vector onto a subspace' for a subspace handed to you as arbitrary vectors; the leaf's dependent math.stats.regression is this projection ('least squares is orthogonal projection onto the column space').",
     [U("bartlett", "Benign-overfitting theory studies linear regression, where the fitted values are the projection of the targets onto the span of the features; the paper characterises when the minimum-norm interpolating rule predicts well.")],
     "You can project b = (1, 2, 2) onto the column space of a given 3-by-2 matrix A by solving AᵀA x̂ = Aᵀb, and check the remainder b − A x̂ is orthogonal to both columns.",
     [L("MIT 18.06SC: Projections onto Subspaces", OCW06 + "least-squares-determinants-and-eigenvalues/projections-onto-subspaces/")],
     2.5,
     [(LA("projection-onto-subspace"), "the orthonormal case, which this generalises"),
      (LA("transpose"), "Aᵀ appears in the equations"),
      (LA("gaussian-elimination"), "solving AᵀA x̂ = Aᵀb"),
      (LA("linear-systems-as-matrix-equation"), "the normal equations are a linear system"),
      (LA("orthogonality"), "the condition is 'remainder orthogonal to every column'")],
     [(NP_, "projection onto a subspace given by arbitrary vectors; least squares")])

node(LA("null-space-and-solution-sets"), "Systems with many solutions and the null space",
     "When there are fewer equations than unknowns, Ax = b usually has infinitely many solutions: one particular solution plus any vector that A sends to zero. Those vectors form the null space of A.",
     "The norms leaf's check in branch B1, 'find the minimum-norm solution of an under-determined linear system', presupposes knowing that such a system has a whole family of solutions and what that family looks like.",
     [U("bartlett", "In the overparameterised regime many parameter vectors fit the training data perfectly; theory singles out 'the minimum norm interpolating prediction rule' among them.")],
     "You can write every solution of x1 + x2 + x3 = 3 as one particular solution plus a combination of two null-space vectors.",
     [L("Khan Academy: Introduction to the null space of a matrix (video)", KA + "linear-algebra/vectors-and-spaces/null-column-space/v/introduction-to-the-null-space-of-a-matrix"),
      L("MIT 18.06SC: Solving Ax = b: Row Reduced Form R", OCW06 + "ax-b-and-the-four-subspaces/solving-ax-b-row-reduced-form-r/")],
     2,
     [(LA("linear-systems-as-matrix-equation"), "the system Ax = b"),
      (LA("gaussian-elimination"), "elimination reveals the free unknowns"),
      (LA("span-and-subspace"), "the null space is a subspace")])

node(LA("minimum-norm-solution"), "Minimum-norm solution of an under-determined system",
     "Among all solutions of Ax = b, the shortest is the one with no null-space component; it is x = Aᵀ(AAᵀ)⁻¹b. Any other solution is this one plus a null-space vector, which is orthogonal to it and so only adds length.",
     "It is the norms leaf's check in branch B1 verbatim: 'find the minimum-norm solution of an under-determined linear system'.",
     [U("bartlett", "'We give a characterization of linear regression problems for which the minimum norm interpolating prediction rule has near-optimal prediction accuracy.'")],
     "You can find the minimum-norm solution of x1 + 2·x2 = 5 (it is (1, 2)), compute x = Aᵀ(AAᵀ)⁻¹b for a given 2-by-3 system, and explain why adding a null-space vector makes any solution longer.",
     [L("Stanford EE263 lecture slides: Least-norm solutions of underdetermined equations", "https://ee263.stanford.edu/lectures/min-norm.pdf")],
     2.5,
     [(LA("null-space-and-solution-sets"), "the family of solutions being searched"),
      (LA("projecting-out-a-direction"), "orthogonal parts add in squared length, so removing the null-space part shortens"),
      (LA("euclidean-length"), "'minimum norm' means shortest"),
      (LA("transpose"), "Aᵀ in the formula"),
      (LA("identity-and-inverse"), "(AAᵀ)⁻¹ in the formula")],
     [(NP_, "'minimum-norm solution of an under-determined system' is the leaf's check")])

node(LA("frobenius-norm"), "Size of a matrix: the Frobenius norm",
     "Treat the matrix as one long vector and take its Euclidean length: ‖A‖_F = √(sum of all squared entries). The relative error of an approximation Â is ‖A − Â‖_F / ‖A‖_F.",
     "Branch B7's check on the norms leaf: 'compute the relative Frobenius error of a quantised matrix'.",
     [U("muon", "Muon's orthogonalisation is defined as the nearest (semi-)orthogonal matrix in Frobenius norm: argmin_O ‖O − G‖_F.")],
     "You can compute ‖A‖_F for a 2-by-2 matrix and the relative error ‖A − Â‖_F/‖A‖_F after rounding its entries to whole numbers.",
     [L("Boyd & Vandenberghe, VMLS §6.3 Transpose, addition, and norm (matrix norm)", VMLS)],
     1,
     [(LA("euclidean-length"), "it is the Euclidean length of the entries"),
      (LA("matrix-as-table"), "the entries of a matrix"),
      (LA("distance-between-vectors"), "error is the norm of a difference")],
     [(NP_, "relative Frobenius error is in the leaf's check (branch B7)")])

node(LA("orthogonal-matrices"), "Orthogonal matrices keep lengths and dot products",
     "A square matrix Q whose columns are an orthonormal basis satisfies QᵀQ = I. Multiplying by it changes no length and no dot product: ‖Qx‖ = ‖x‖ and (Qx)·(Qy) = x·y. Rotations are the main example.",
     "Branch B7's check on the norms leaf: 'show an orthogonal transform preserves the product while spreading outliers'. It is also why rotating query and key by the same rotation leaves their dot product unchanged.",
     [U("nvfp4", "NVFP4 training applies random Hadamard transforms (orthogonal matrices) to the inputs of matrix products to spread outliers before 4-bit quantisation."),
      U("rope", "'R is an orthogonal matrix, which ensures stability during the process of encoding position information.'")],
     "You can verify QᵀQ = I for a 2-by-2 rotation and for the 2-by-2 Hadamard matrix divided by √2, and show with numbers that ‖Qx‖ = ‖x‖ and (Qx)·(Qy) = x·y.",
     [L("Khan Academy: Orthogonal matrices preserve angles and lengths (video)", KA + "linear-algebra/alternate-bases/orthonormal-basis/v/lin-alg-orthogonal-matrices-preserve-angles-and-lengths"),
      L("MIT 18.06SC: Orthogonal Matrices and Gram-Schmidt (first half)", OCW06 + "least-squares-determinants-and-eigenvalues/orthogonal-matrices-and-gram-schmidt/")],
     2,
     [(LA("orthonormal-basis"), "the columns form one"),
      (LA("transpose"), "the defining equation uses Qᵀ"),
      (LA("matrix-matrix-product"), "QᵀQ is a matrix product"),
      (LA("identity-and-inverse"), "the product equals the identity; Qᵀ is the inverse")],
     [(NP_, "orthogonal transforms are in the leaf's check (branch B7)")])

# =====================================================================================
# MATRICES AND MATRIX MULTIPLICATION
# =====================================================================================
node(LA("matrix-as-table"), "A matrix is a table of numbers with a shape",
     "A matrix is a rectangular table of numbers with m rows and n columns (shape m × n). Each row and each column is a vector; A_ij is the entry in row i, column j.",
     "Every clause of the matrix leaf's check (multiply by hand, predict shapes) needs rows, columns, entries and shapes.",
     [U("lora", "LoRA states its matrices by shape: W0 ∈ R^{d×k}, B ∈ R^{d×r}, A ∈ R^{r×k}.")],
     "You can state the shape of a given table of numbers, read entry A_23, and list its rows and its columns as vectors.",
     [L("Khan Academy Precalculus: Intro to matrices (video)", KA + "precalculus/x9e81a4f98389efdf:matrices/x9e81a4f98389efdf:mat-intro/v/introduction-to-the-matrix"),
      L("Math is Fun: Matrices", "https://www.mathsisfun.com/algebra/matrix-introduction.html")],
     1,
     [(LA("vector-as-list"), "rows and columns are vectors"),
      (LA("index-notation-and-sums"), "the two-subscript entry A_ij"),
      (E("reading-graphs-and-tables"), "reading a cell by row and column")])

node(LA("matrix-vector-product"), "Matrix times vector",
     "A x is a vector with one entry per row of A: the dot product of that row with x. The same result is the linear combination of A's columns with the entries of x as weights.",
     "A matrix-matrix product is matrix-vector products done column by column, so the leaf's 'multiply matrices by hand' rests on this; a layer's forward pass y = Wx and a logit vector are exactly this product.",
     [U("ngpt", "nGPT lets one 'view matrix-vector multiplications as dot products representing cosine similarities': each output entry is a row of the matrix dotted with the input.")],
     "You can compute a 2-by-3 matrix times a 3-vector two ways — as two row dot products and as a combination of three columns — and get the same answer.",
     [L("3Blue1Brown: Linear transformations and matrices (ch. 3)", "https://www.3blue1brown.com/lessons/linear-transformations"),
      L("MIT 18.06SC: The Geometry of Linear Equations (row and column pictures)", OCW06 + "ax-b-and-the-four-subspaces/the-geometry-of-linear-equations/"),
      L("Eli Bendersky: Visualizing matrix multiplication as a linear combination", "https://eli.thegreenplace.net/2015/visualizing-matrix-multiplication-as-a-linear-combination/")],
     2,
     [(LA("matrix-as-table"), "rows, columns and shape"),
      (LA("dot-product-computation"), "each output entry is a row dot product"),
      (LA("linear-combinations"), "the column picture")],
     [(MM, "matrix-vector products are the leaf's first operation")])

node(LA("linear-maps"), "A matrix is a linear map",
     "Multiplying by a matrix is a function from vectors to vectors that respects adding and scaling: A(x + y) = Ax + Ay and A(cx) = c·Ax. The columns of A are where the map sends the basic vectors (1,0,…), (0,1,…), ….",
     "The matrix leaf's definition opens with 'matrices as linear maps'; understanding a product as 'do one map, then another' and the rank bound both need the map view.",
     [U("framework", "The framework paper treats each part of a transformer as a linear map on the residual stream and describes a zero-layer model as the single map T = W_U W_E.")],
     "You can write the matrix of a map from where it sends (1, 0) and (0, 1), predict where it sends (2, 3), and explain why f(x, y) = (x + 1, y) is not linear.",
     [L("3Blue1Brown: Linear transformations and matrices (ch. 3)", "https://www.3blue1brown.com/lessons/linear-transformations"),
      L("Khan Academy: Linear transformations (video)", KA + "linear-algebra/matrix-transformations/linear-transformations/v/linear-transformations")],
     2,
     [(LA("matrix-vector-product"), "the map is x ↦ Ax"),
      (LA("vector-addition-scaling"), "linearity is stated with adding and scaling"),
      (E("functions-as-rules"), "a map is a rule from inputs to outputs")],
     [(MM, "'matrices as linear maps' opens the leaf's definition")])

node(LA("matrix-matrix-product"), "Matrix times matrix (row-by-column rule)",
     "For A of shape m × n and B of shape n × p, AB has shape m × p and its entry (i, k) is the dot product of row i of A with column k of B. The inner sizes must match.",
     "'You can multiply matrices by hand' is the first clause of the matrix leaf's check in almost every branch.",
     [U("aiayn", "Dot-product attention 'is much faster and more space-efficient in practice, since it can be implemented using highly optimized matrix multiplication code'.")],
     "You can multiply a 2-by-3 matrix by a 3-by-2 matrix by hand, and explain why a 2-by-3 times a 2-by-3 is not defined.",
     [L("Khan Academy Precalculus: Intro to matrix multiplication (video)", KA + "precalculus/x9e81a4f98389efdf:matrices/x9e81a4f98389efdf:multiplying-matrices-by-matrices/v/matrix-multiplication-intro"),
      L("Math is Fun: How to Multiply Matrices", "https://www.mathsisfun.com/algebra/matrix-multiplying.html"),
      L("MIT 18.06SC: Multiplication and Inverse Matrices", OCW06 + "ax-b-and-the-four-subspaces/multiplication-and-inverse-matrices/")],
     2,
     [(LA("matrix-vector-product"), "AB is A applied to each column of B"),
      (LA("matrix-as-table"), "rows of A, columns of B, shapes")],
     [(MM, "'multiply matrices by hand' is the leaf's check")])

node(LA("shape-rule-for-chains"), "Shape bookkeeping for chains of products",
     "(m × n)(n × p) gives m × p: inner sizes must agree and disappear, outer sizes survive. In a chain, apply the rule link by link.",
     "'Predict output shapes of a chain of products' is a clause of the matrix leaf's check in branches B1, B2, B4, B6 and B8.",
     [U("lora", "LoRA's product BA has B ∈ R^{d×r} and A ∈ R^{r×k}: the inner size r cancels and the result is d × k, the shape of the frozen weight.")],
     "You can give the output shape of (4×8)(8×8)(8×2)(2×1) and find the illegal link in a second chain.",
     [L("Khan Academy Precalculus: Properties of matrix multiplication (article)", KA + "precalculus/x9e81a4f98389efdf:matrices/x9e81a4f98389efdf:properties-of-matrix-multiplication/a/properties-of-matrix-multiplication"),
      L("Boyd & Vandenberghe, VMLS §10.1 Matrix-matrix multiplication", VMLS)],
     1,
     [(LA("matrix-matrix-product"), "the rule comes from the definition of the product")],
     [(MM, "'predict output shapes of a chain' is the leaf's check")])

node(LA("matrix-product-as-composition"), "A matrix product is 'do one map, then the other'",
     "(AB)x = A(Bx): the product AB is the single map that applies B first and then A. So order matters (AB ≠ BA in general) but grouping does not ((AB)C = A(BC)).",
     "The matrix leaf's definition says 'multiplication as composition … associativity'. Its dependents use both facts: circuit paths are products of weight matrices, and the low-rank trick is (qᵀU)(W x) = qᵀ(U W x).",
     [U("framework", "Paths through a transformer are written as products of weight matrices applied right to left, starting from T = W_U W_E for the zero-layer model."),
      U("lora", "LoRA computes W0 x + B(Ax): associativity lets it apply the two small matrices in turn instead of forming the d × k product BA.")],
     "You can compute RS and SR for a 90° rotation R and a stretch S, show they differ, apply them to a vector as (RS)x and as R(Sx), and explain why (AB)C = A(BC).",
     [L("3Blue1Brown: Matrix multiplication as composition (ch. 4)", "https://www.3blue1brown.com/lessons/matrix-multiplication"),
      L("Khan Academy: Compositions of linear transformations 1 (video)", KA + "linear-algebra/matrix-transformations/composition-of-transformations/v/compositions-of-linear-transformations-1")],
     2,
     [(LA("matrix-matrix-product"), "the product being interpreted"),
      (LA("linear-maps"), "each factor is a map"),
      (E("functions-as-rules"), "composition is feeding one rule's output to the next")],
     [(MM, "composition and associativity are in the leaf's definition")])

node(LA("transpose"), "Transpose",
     "Aᵀ swaps rows and columns: (Aᵀ)_ij = A_ji. A dot product is a·b = aᵀb, and (AB)ᵀ = BᵀAᵀ.",
     "The matrix leaf's definition lists the transpose; 'express a batch of dot products as one matrix product' is Q Kᵀ, which cannot be written without it; backward passes multiply by Wᵀ.",
     [U("aiayn", "Attention(Q, K, V) = softmax(Q Kᵀ / √d_k) V.")],
     "You can transpose a 2-by-3 matrix, write a·b as aᵀb, and verify (AB)ᵀ = BᵀAᵀ on a small example.",
     [L("Khan Academy: Transpose of a matrix (video)", KA + "linear-algebra/matrix-transformations/matrix-transpose/v/linear-algebra-transpose-of-a-matrix")],
     1,
     [(LA("matrix-as-table"), "rows become columns"),
      (LA("matrix-matrix-product"), "the rule (AB)ᵀ = BᵀAᵀ"),
      (LA("dot-product-computation"), "a·b written as aᵀb")],
     [(MM, "transpose is in the leaf's definition")])

node(LA("batched-dot-products-as-matmul"), "Many dot products at once: Q Kᵀ",
     "Stack n query vectors as the rows of Q and m key vectors as the rows of K. Then Q Kᵀ is an n × m table whose entry (i, j) is q_i · k_j: all pairwise dot products in one matrix product.",
     "It is the matrix leaf's check in branch B1 ('express a batch of dot products as one matrix product') and B8 ('write attention scores as a product of query and key matrices').",
     [U("aiayn", "'We compute the attention function on a set of queries simultaneously, packed together into a matrix Q. The keys and values are also packed together into matrices K and V.'")],
     "You can stack 3 queries and 4 keys as rows, compute Q Kᵀ by hand for small numbers, state its shape (3 × 4), and point to the entry that holds q2 · k3.",
     [L("3Blue1Brown: Attention in transformers, step-by-step", "https://www.3blue1brown.com/lessons/attention"),
      L("Jay Alammar: The Illustrated Transformer (section 'Matrix Calculation of Self-Attention')", "https://jalammar.github.io/illustrated-transformer/")],
     1.5,
     [(LA("matrix-matrix-product"), "entry (i, j) is row i of Q dotted with column j of Kᵀ"),
      (LA("transpose"), "Kᵀ turns key rows into columns"),
      (LA("dot-product-computation"), "what each entry is")],
     [(MM, "'a batch of dot products as one matrix product' is the leaf's check")])

node(LA("matmul-operation-count"), "Counting the work in a matrix product",
     "An (m × n)(n × p) product has m·p entries, each a dot product of length n: m·n·p multiplications and about as many additions, so about 2·m·n·p floating-point operations (FLOPs).",
     "The matrix leaf's check in branches B2, B3, B5, B6, B7: 'count the scalar multiplications in an m-by-n times n-by-p product' and 'state the FLOP count'.",
     [U("kaplan", "The forward pass costs about 2N + 2·n_layer·n_ctx·d_model add-multiply operations, 'where the factor of two comes from the multiply-accumulate operation used in matrix multiplication'.")],
     "You can count the multiplications in a 2×3 by 3×2 product (12), state the general count m·n·p and FLOPs ≈ 2·m·n·p, and estimate the FLOPs for a 4096×4096 weight applied to 1000 vectors (about 3 × 10^10).",
     [L("Boyd & Vandenberghe, VMLS §10.1 Matrix-matrix multiplication (complexity)", VMLS),
      L("Stanford CS336 Spring 2026, lecture 2: PyTorch, resource accounting (FLOPs)", "https://cs336.stanford.edu/")],
     1,
     [(LA("matrix-matrix-product"), "the count follows from the row-by-column rule"),
      (E("multiplication-division"), "m × n × p"),
      (E("estimation-and-orders-of-magnitude"), "the answers are powers of ten")],
     [(MM, "the operation count is in the leaf's check")])

node(LA("block-matrices"), "Multiplying matrices in blocks",
     "A matrix can be cut into sub-matrices (blocks). If the cuts line up, the product follows the ordinary row-by-column rule with blocks in place of numbers, e.g. [X1 X2]·[A1; A2] = X1A1 + X2A2.",
     "Branch B7's check on the matrix leaf: 'multiply block-partitioned matrices by hand'; its dependent (tensor parallelism) splits a weight matrix across GPUs this way.",
     [U("megatron", "Megatron-LM parallelises the MLP's matrix product either by splitting 'the weight matrix A along its rows and input X along its columns', giving Y = GeLU(X1A1 + X2A2), or by splitting A along its columns so each part is computed independently.")],
     "You can split a 2×4 matrix X into [X1 X2] and a 4×2 matrix A into [A1; A2], verify XA = X1A1 + X2A2, and verify that splitting A by columns gives XA = [XA1 XA2].",
     [L("Wikipedia: Block matrix (section 'Multiplication')", "https://en.wikipedia.org/wiki/Block_matrix"),
      L("Boyd & Vandenberghe, VMLS §6.1 Matrices (block matrices and submatrices)", VMLS)],
     1.5,
     [(LA("matrix-matrix-product"), "the same rule applied to blocks"),
      (LA("shape-rule-for-chains"), "the cuts must make every block product legal")],
     [(MM, "block-partitioned products are in the leaf's check (branch B7)")])

node(LA("solving-two-equations-two-unknowns"), "Solving two equations in two unknowns",
     "Two linear equations in x and y can be solved by eliminating one unknown: add or subtract multiples of the equations so one letter disappears, solve, then substitute back.",
     "Gaussian elimination is this move repeated; without it you cannot find a matrix inverse or solve the normal equations, which the inverse and minimum-norm checks require.",
     [CH("two equations, two unknowns -> Gaussian elimination -> identity and inverse -> math.linalg.matrix-multiplication; -> minimum-norm solution -> math.linalg.norms-projections")],
     "You can solve x + y = 5, 2x − y = 1 by elimination and check the answer in both equations.",
     [L("Khan Academy 8th grade: Systems of equations", KA + "cc-eighth-grade-math/cc-8th-systems-topic"),
      L("Math is Fun: Systems of Linear Equations", "https://www.mathsisfun.com/algebra/systems-linear-equations.html")],
     2,
     [(E("solving-simple-equations"), "after elimination one simple equation remains"),
      (E("variables-and-expressions"), "the unknowns are letters"),
      (E("negative-numbers"), "subtracting one equation from another")])

node(LA("linear-systems-as-matrix-equation"), "A system of linear equations is Ax = b",
     "Several linear equations in several unknowns can be written as one matrix equation Ax = b: the rows of A hold the coefficients. Solving it asks 'which combination of A's columns gives b?'.",
     "The norms leaf's minimum-norm check is phrased as 'an under-determined linear system'; the inverse is defined as the thing that solves Ax = b. Both need the translation between equations and matrices.",
     [CH("Ax = b -> null space and solution sets -> minimum-norm solution -> math.linalg.norms-projections (benign overfitting); Ax = b -> Gaussian elimination -> identity and inverse -> math.linalg.matrix-multiplication")],
     "You can rewrite a system of two or three equations as Ax = b and back, and restate it as a question about combining the columns of A.",
     [L("MIT 18.06SC: The Geometry of Linear Equations", OCW06 + "ax-b-and-the-four-subspaces/the-geometry-of-linear-equations/")],
     1,
     [(LA("matrix-vector-product"), "the left side Ax"),
      (LA("solving-two-equations-two-unknowns"), "the object being rewritten")])

node(LA("gaussian-elimination"), "Solving Ax = b by elimination",
     "Subtract multiples of earlier equations from later ones until the system is triangular, then solve from the bottom up. The same steps show when there is no solution or a whole family of solutions.",
     "You cannot compute a matrix inverse by hand (matrix leaf's definition), solve the normal equations, or describe the solution family of an under-determined system (norms leaf, branch B1) without it.",
     [CH("Gaussian elimination -> identity and inverse -> math.linalg.matrix-multiplication; -> projection via normal equations / null space -> math.linalg.norms-projections. No frontier system in the graph runs elimination itself (Muon, for instance, replaces a factorisation by Newton-Schulz matrix products); it is here as the hand method.")],
     "You can solve a 3-by-3 system by elimination and back-substitution, and recognise from the eliminated form a system with no solution and one with infinitely many.",
     [L("MIT 18.06SC: Elimination with Matrices", OCW06 + "ax-b-and-the-four-subspaces/elimination-with-matrices/"),
      L("Khan Academy: Solving a system of 3 equations and 4 variables using reduced row echelon form (video)", KA + "linear-algebra/vectors-and-spaces/matrices-elimination/v/matrices-reduced-row-echelon-form-1"),
      L("Math is Fun: Solving Systems of Linear Equations Using Matrices", "https://www.mathsisfun.com/algebra/systems-linear-equations-matrices.html")],
     2.5,
     [(LA("linear-systems-as-matrix-equation"), "the system being solved"),
      (LA("solving-two-equations-two-unknowns"), "the elimination move, repeated"),
      (E("step-by-step-instructions"), "it is a fixed recipe of steps")])

node(LA("identity-and-inverse"), "Identity matrix and matrix inverse",
     "The identity I leaves every vector unchanged (ones on the diagonal, zeros elsewhere). The inverse A⁻¹ undoes A: A⁻¹A = AA⁻¹ = I. Only square matrices that squash no direction to zero have one.",
     "The matrix leaf's definition lists 'identity, inverse'; the minimum-norm formula Aᵀ(AAᵀ)⁻¹b and the zero-order-hold formula contain an inverse.",
     [U("mamba", "Mamba's zero-order-hold rule is Ā = exp(ΔA), B̄ = (ΔA)⁻¹(exp(ΔA) − I)·ΔB: an inverse and an identity matrix.")],
     "You can verify AI = A, find the inverse of [[2, 1], [1, 1]] and check AA⁻¹ = I, and give a 2-by-2 matrix with no inverse with the reason.",
     [L("3Blue1Brown: Inverse matrices, column space, and null space (ch. 7)", "https://www.3blue1brown.com/lessons/inverse-matrices"),
      L("Math is Fun: Inverse of a Matrix", "https://www.mathsisfun.com/algebra/matrix-inverse.html")],
     2,
     [(LA("matrix-product-as-composition"), "the inverse is the map that undoes A"),
      (LA("gaussian-elimination"), "finding A⁻¹ is solving AX = I"),
      (LA("linear-systems-as-matrix-equation"), "x = A⁻¹b solves Ax = b")],
     [(MM, "identity and inverse are in the leaf's definition")])

node(LA("rank-and-column-space"), "Column space and rank",
     "The column space of A is the span of its columns: every output Ax lies in it. The rank is its dimension, the number of independent columns. A product can never have higher rank than either factor: rank(AB) ≤ min(rank A, rank B).",
     "Branch B9's check on the matrix leaf: 'explain why rank(AB) is at most min(rank A, rank B)'; the dependent low-rank-projection node is about this bound.",
     [U("lora", "'We constrain its update by representing the latter with a low-rank decomposition W0 + ΔW = W0 + BA, where B ∈ R^{d×r}, A ∈ R^{r×k}, and the rank r ≪ min(d, k).'")],
     "You can find the rank of a 3-by-3 matrix whose third column is the sum of the first two, and explain why a product B·A with B of shape d × r and A of shape r × k has rank at most r.",
     [L("3Blue1Brown: Inverse matrices, column space, and null space (ch. 7)", "https://www.3blue1brown.com/lessons/inverse-matrices"),
      L("Khan Academy: Dimension of the column space or rank (video)", KA + "linear-algebra/vectors-and-spaces/null-column-space/v/dimension-of-the-column-space-or-rank"),
      L("MIT 18.06SC: Column Space and Nullspace", OCW06 + "ax-b-and-the-four-subspaces/column-space-and-nullspace/")],
     2,
     [(LA("span-and-subspace"), "the column space is a span"),
      (LA("linear-independence"), "rank counts independent columns"),
      (LA("matrix-vector-product"), "Ax is a combination of columns, so it lies in the column space"),
      (LA("matrix-product-as-composition"), "outputs of AB pass through B then A, so they are limited by both")],
     [(MM, "the rank bound is in the leaf's check (branch B9)")])

node(LA("tensors-and-batch-axes"), "Arrays with more than two axes and the batch axis",
     "A tensor is a block of numbers with several axes, e.g. batch × position × feature. A matrix product applied to it acts on the last axis (or last two) and repeats unchanged over the others.",
     "Branch B11's check on the matrix leaf: 'multiply a batch of vectors by a weight matrix, state the output shape'. Real model code only ever multiplies batched arrays.",
     [U("cs336", "CS336 (Spring 2026) spends lecture 2 on 'PyTorch (einops), resource accounting': naming and tracking tensor axes before any architecture is taught.")],
     "You can give the shape of the result when a 32 × 10 × 64 array (batch, position, feature) is multiplied by a 64 × 128 weight, and say which axis the product acted on.",
     [L("CS231n: Python Numpy Tutorial (sections 'Arrays' and 'Broadcasting')", "https://cs231n.github.io/python-numpy-tutorial/"),
      L("Einops tutorial, part 1: basics", "https://einops.rocks/1-einops-basics/")],
     1.5,
     [(LA("matrix-as-table"), "a tensor is a stack of tables"),
      (LA("shape-rule-for-chains"), "the rule applies to the last axes"),
      (LA("matrix-matrix-product"), "the operation being repeated over the batch")],
     [(MM, "batched products and their shapes are in the leaf's check (branch B11)")])

node(LA("einsum-notation"), "Writing products with index letters (einsum)",
     "Name each axis with a letter; an output entry is the sum, over every letter missing from the output, of the product of input entries. 'ij,jk->ik' is the matrix product; 'bd,od->bo' applies a weight to a batch of vectors.",
     "Branch B11's check on the matrix leaf: 'write the same operation as an einsum'.",
     [U("cs336", "CS336 (Spring 2026) teaches einops-style named-axis operations in lecture 2 as the way to write tensor products.")],
     "You can write a dot product, a matrix product and a batched matrix-vector product as einsum strings ('i,i->', 'ij,jk->ik', 'bd,od->bo') and predict each output shape.",
     [L("Tim Rocktäschel: Einsum is All you Need", "https://rockt.ai/2018/04/30/einsum"),
      L("Einops documentation: einsum", "https://einops.rocks/api/einsum/")],
     1.5,
     [(LA("index-notation-and-sums"), "einsum is Σ notation with the Σ left out"),
      (LA("matrix-matrix-product"), "the operation being rewritten"),
      (LA("tensors-and-batch-axes"), "letters name axes of batched arrays")],
     [(MM, "'write the same operation as an einsum' is the leaf's check (branch B11)")])

# =====================================================================================
# COMPLEX NUMBERS, ROTATIONS, SINUSOIDS
# =====================================================================================
node(CXP("imaginary-unit"), "The number i and complex numbers",
     "i is a new number with i² = −1. A complex number a + bi has a real part a and an imaginary part b; complex numbers add part by part.",
     "The complex leaf's check is about multiplying complex numbers; you cannot begin without i and the form a + bi.",
     [CH("i and a + bi -> complex multiplication -> multiplying adds angles -> math.complex.rotations-sinusoids (RoPE's e^{imθ})")],
     "You can simplify i², i³ and i⁴, and add (2 + 3i) + (1 − 5i).",
     [L("Khan Academy Algebra 2: Intro to the imaginary numbers (video)", KA + "algebra2/x2ec2f6f830c9fb89:complex/x2ec2f6f830c9fb89:imaginary/v/introduction-to-i-and-imaginary-numbers"),
      L("BetterExplained: A Visual, Intuitive Guide to Imaginary Numbers", "https://betterexplained.com/articles/a-visual-intuitive-guide-to-imaginary-numbers/")],
     1.5,
     [(E("negative-numbers"), "i² is a negative number"),
      (E("powers-and-roots"), "i is a square root of −1"),
      (E("variables-and-expressions"), "a + bi is handled like an expression in the letter i")])

node(CXP("complex-plane"), "Complex numbers as points in the plane",
     "a + bi is the point (a, b). Its distance from the origin is the modulus √(a² + b²); the angle of its arrow from the positive real axis is the argument.",
     "The complex leaf's definition starts 'complex numbers as points in the plane', and 'adds their angles' in its check refers to this angle.",
     [U("rope", "RoPE treats each pair of embedding coordinates as one complex number — a point in the plane — so that position can be encoded by turning it.")],
     "You can plot 3 + 4i and −2i, give the modulus of 3 + 4i (5) and the angle of 1 + i (π/4).",
     [L("Khan Academy Precalculus: Plotting numbers on the complex plane (video)", KA + "precalculus/x9e81a4f98389efdf:complex/x9e81a4f98389efdf:complex-plane/v/plotting-complex-numbers-on-the-complex-plane"),
      L("Math is Fun: Complex Plane", "https://www.mathsisfun.com/algebra/complex-plane.html")],
     1.5,
     [(CXP("imaginary-unit"), "the numbers being plotted"),
      (E("coordinate-plane"), "a + bi sits at the point (a, b)"),
      (PYTH, "the modulus"),
      (TR("unit-circle-sine-cosine"), "the angle of a point")],
     [(CX, "'complex numbers as points in the plane' opens the leaf's definition")])

node(CXP("complex-multiplication"), "Multiplying complex numbers",
     "(a + bi)(c + di) = (ac − bd) + (ad + bc)i: expand the brackets and replace i² by −1.",
     "The complex leaf's check asks you to show what multiplying two complex numbers does; you must be able to carry out the multiplication.",
     [U("rope", "In two dimensions RoPE's query is f_q(x_m, m) = (W_q x_m)·e^{imθ}: a complex number multiplied by another complex number.")],
     "You can multiply (1 + 2i)(3 − i) to get 5 + 5i, and show that multiplying any a + bi by i turns its arrow a quarter turn.",
     [L("Khan Academy Algebra 2: Multiplying complex numbers (video)", KA + "algebra2/x2ec2f6f830c9fb89:complex/x2ec2f6f830c9fb89:complex-mul/v/multiplying-complex-numbers"),
      L("Math is Fun: Complex Number Multiplication", "https://www.mathsisfun.com/algebra/complex-number-multiply.html")],
     1,
     [(CXP("imaginary-unit"), "i² = −1"),
      (DIST, "expanding (a + bi)(c + di) into four terms")])

node(CXP("polar-form"), "Polar form of a complex number",
     "Any complex number can be written from its modulus r and angle θ as r(cos θ + i sin θ), instead of from its two coordinates.",
     "'Multiplying adds the angles' can only be stated and shown for numbers written with their angles, i.e. in polar form.",
     [CH("polar form -> multiplying adds angles -> math.complex.rotations-sinusoids (RoPE rotates each coordinate pair by the angle mθ)")],
     "You can convert 1 + i to √2(cos π/4 + i sin π/4) and 2(cos π/2 + i sin π/2) back to 2i.",
     [L("Khan Academy Precalculus: Complex numbers unit (polar form lessons)", KA + "precalculus/x9e81a4f98389efdf:complex"),
      L("BetterExplained: Intuitive Arithmetic With Complex Numbers", "https://betterexplained.com/articles/intuitive-arithmetic-with-complex-numbers/")],
     1.5,
     [(CXP("complex-plane"), "modulus and angle of a point"),
      (TR("unit-circle-sine-cosine"), "the point at angle θ is (cos θ, sin θ)")])

node(CXP("multiplication-adds-angles"), "Multiplying complex numbers multiplies lengths and adds angles",
     "(cos a + i sin a)(cos b + i sin b) = cos(a + b) + i sin(a + b). So multiplying by a number of modulus 1 and angle θ rotates the plane by θ.",
     "It is the first clause of the complex leaf's check: 'show that multiplying two complex numbers adds their angles'.",
     [U("rope", "RoPE multiplies the complex form of each query pair by e^{imθ}, turning it by an angle proportional to its position m.")],
     "You can expand (cos a + i sin a)(cos b + i sin b), use the angle-addition formulas to get cos(a + b) + i sin(a + b), and check it numerically for 30° and 60°.",
     [L("Khan Academy Precalculus: Visualizing complex number multiplication (article)", KA + "precalculus/x9e81a4f98389efdf:complex/x9e81a4f98389efdf:complex-mul-div-polar/a/visualizing-complex-multiplication"),
      L("3Blue1Brown: Complex number fundamentals (Lockdown math)", "https://www.3blue1brown.com/lessons/ldm-complex-numbers")],
     2,
     [(CXP("polar-form"), "both factors written with their angles"),
      (CXP("complex-multiplication"), "expanding the product"),
      (TR("angle-addition-formulas"), "recognising cos(a + b) and sin(a + b) in the result")],
     [(CX, "'multiplying two complex numbers adds their angles' is the leaf's check")])

node(CXP("eulers-formula"), "Euler's formula as shorthand: e^{iθ} = cos θ + i sin θ",
     "e^{iθ} names the point at angle θ on the unit circle. Because multiplying adds angles, it obeys the exponent rule e^{ia}·e^{ib} = e^{i(a+b)}; multiplying by e^{iθ} is a rotation by θ, and e^{imθ} is m such rotations.",
     "The complex leaf's definition says 'multiplication by e^{iθ} as rotation; Euler's formula', and RoPE is written in this notation; the formula in the paper cannot be read without it.",
     [U("rope", "RoPE's 2-D solution is f_q(x_m, m) = (W_q x_m) e^{imθ}.")],
     "You can write e^{iπ/2} and e^{iπ} as a + bi, rotate 1 + i by 90° by multiplying by e^{iπ/2}, and explain e^{imθ} as m steps of angle θ.",
     [L("3Blue1Brown: What is Euler's formula actually saying? (Lockdown math)", "https://www.3blue1brown.com/lessons/ldm-eulers-formula"),
      L("BetterExplained: Intuitive Understanding of Euler's Formula", "https://betterexplained.com/articles/intuitive-understanding-of-eulers-formula/"),
      L("MIT 18.03SC: Complex Arithmetic and Exponentials", "https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-i-first-order-differential-equations/complex-arithmetic-and-exponentials/")],
     2,
     [(CXP("multiplication-adds-angles"), "the fact the notation records"),
      (TR("radians"), "θ is in radians"),
      (EXPLOG, "the exponent rule e^x·e^y = e^{x+y} that the notation borrows")],
     [(CX, "e^{iθ} and Euler's formula are in the leaf's definition")])

node(CXP("conjugate-and-relative-angle"), "Conjugates and the angle between two complex numbers",
     "The conjugate of a + bi is a − bi (same length, opposite angle). So z·conj(w) has angle (angle of z − angle of w), and its real part equals the 2-D dot product of the two arrows.",
     "The leaf's one dependent, RoPE, needs 'relative position falls out of angle subtraction': rotating q by mθ and k by nθ and taking the dot product leaves only (m − n)θ. That step is this identity.",
     [U("rope", "RoPE requires the query-key inner product to depend only on the relative position m − n, and gets g = Re[(W_q x_m)(W_k x_n)* e^{i(m−n)θ}], where * is the complex conjugate.")],
     "You can compute z·conj(w) for z = e^{i·5θ} and w = e^{i·3θ} and show it depends only on 5 − 3, and check that Re(z·conj(w)) equals the dot product for z = 1 + 2i, w = 3 + i (both give 5).",
     [L("RoFormer (Su et al. 2021), §3.2.1 'A 2D case' and §3.4.1", "https://ar5iv.labs.arxiv.org/html/2104.09864"),
      L("Khan Academy Algebra 2: Complex numbers unit (complex conjugates lesson)", KA + "algebra2/x2ec2f6f830c9fb89:complex")],
     1.5,
     [(CXP("multiplication-adds-angles"), "conjugating flips the angle, so the product subtracts angles"),
      (CXP("eulers-formula"), "written as e^{imθ}·e^{−inθ} = e^{i(m−n)θ}"),
      (CXP("complex-plane"), "conjugate as a mirror image"),
      (LA("dot-product-computation"), "the real part is the 2-D dot product")],
     [(CX, "angle subtraction is what the leaf's dependent (RoPE) uses")])

node(CXP("rotation-matrix-2d"), "The 2-by-2 rotation matrix",
     "R(θ) = [[cos θ, −sin θ], [sin θ, cos θ]] turns every 2-D vector by θ. It does to (x, y) exactly what multiplying x + iy by e^{iθ} does, and R(a)R(b) = R(a + b).",
     "Second clause of the complex leaf's check: 'write the 2-by-2 rotation matrix'.",
     [U("rope", "'RoPE encodes the absolute position with a rotation matrix': a block-diagonal matrix of 2-by-2 rotations by mθ_i, one per coordinate pair.")],
     "You can write R(θ), rotate (1, 0) and (0, 1) by 90° and (1, 1) by 45°, confirm the last matches multiplying 1 + i by e^{iπ/4}, and check R(30°)R(60°) = R(90°).",
     [L("3Blue1Brown: Linear transformations and matrices (ch. 3, rotation example)", "https://www.3blue1brown.com/lessons/linear-transformations"),
      L("RoFormer (Su et al. 2021), §3.2.2 'General form'", "https://ar5iv.labs.arxiv.org/html/2104.09864")],
     2,
     [(TR("unit-circle-sine-cosine"), "the entries; (1, 0) is sent to (cos θ, sin θ)"),
      (LA("linear-maps"), "the columns are where the basic vectors land"),
      (LA("matrix-vector-product"), "applying the matrix"),
      (LA("matrix-product-as-composition"), "R(a)R(b) is one rotation after another"),
      (CXP("multiplication-adds-angles"), "the same rotation in complex form")],
     [(CX, "'write the 2-by-2 rotation matrix' is the leaf's check")])

node(SG("sinusoid-frequency-wavelength"), "Sinusoids: frequency and wavelength",
     "As m steps through 0, 1, 2, …, the values cos(θ·m) and sin(θ·m) are the coordinates of a point going round the unit circle θ radians per step. θ is the (angular) frequency; the pattern repeats every 2π/θ steps, the wavelength.",
     "Third clause of the complex leaf's check ('compute the wavelength in tokens') and the leaf's definition ('frequency and wavelength of sinusoids').",
     [U("yarn", "'λ_d = 2π/θ_d … The wavelength describes the length of tokens needed in order for the RoPE embedding at dimension d to perform a full rotation (2π).'"),
      U("aiayn", "'Each dimension of the positional encoding corresponds to a sinusoid.'")],
     "You can compute the wavelength of sin(θ·m) for θ = 0.01 radian per token (about 628 tokens), sketch one period, and say what doubling θ does to the wavelength.",
     [L("Khan Academy Algebra 2: Midline, amplitude, and period review (article)", KA + "algebra2/x2ec2f6f830c9fb89:trig/x2ec2f6f830c9fb89:amp-mid-period/a/midline-amplitude-and-period-review"),
      L("BetterExplained: Intuitive Understanding of Sine Waves", "https://betterexplained.com/articles/intuitive-understanding-of-sine-waves/"),
      L("MIT 18.03SC: Sinusoidal Functions", "https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-i-first-order-differential-equations/sinusoidal-functions/")],
     2,
     [(TR("unit-circle-sine-cosine"), "a sinusoid is a coordinate of a point going round the circle"),
      (TR("radians"), "one period is 2π radians"),
      (E("functions-as-rules"), "position in, value out"),
      (E("reading-graphs-and-tables"), "reading period and height off a wave graph")],
     [(CX, "'frequency and wavelength of sinusoids' is in the leaf's definition")])

node(SG("geometric-frequency-ladder"), "A ladder of frequencies in geometric progression",
     "Position encodings use many frequencies at once, each a fixed factor slower than the last: θ_i = base^(−2i/d) for i = 0 … d/2 − 1. The wavelengths 2π/θ_i then run from 2π tokens up to almost 2π·base tokens.",
     "Third clause of the complex leaf's check: 'compute the wavelength in tokens of RoPE's slowest pair for a given base'. The leaf's why-needed says YaRN and base changes rescale exactly these frequencies.",
     [U("aiayn", "'The wavelengths form a geometric progression from 2π to 10000·2π.'"),
      U("yarn", "YaRN writes the per-dimension wavelength as λ_d = 2π·b^(2d/|D|) and rescales the frequencies by dimension to extend the context window.")],
     "You can list θ_i = 10000^(−2i/8) for i = 0, 1, 2, 3 (1, 0.1, 0.01, 0.001) and compute the slowest pair's wavelength (2π·1000 ≈ 6283 tokens).",
     [L("Attention Is All You Need, §3.5 Positional Encoding", "https://arxiv.org/html/1706.03762v7"),
      L("YaRN (Peng et al. 2023), §3 Methodology, eq. 13 (wavelength)", "https://ar5iv.labs.arxiv.org/html/2309.00071")],
     1.5,
     [(SG("sinusoid-frequency-wavelength"), "each rung is one sinusoid with wavelength 2π/θ"),
      (SG("geometric-sequences"), "the frequencies are a geometric sequence"),
      (EXPLOG, "base^(−2i/d) is a fractional, negative power")],
     [(CX, "'wavelength of RoPE's slowest pair for a given base' is the leaf's check")])

# =====================================================================================
# LINEAR RECURRENCES AND STATE SPACE
# =====================================================================================
node(SG("geometric-sequences"), "Geometric sequences: repeated multiplication by the same number",
     "Start at 1 and multiply by a at every step: 1, a, a², a³, …. If a is between −1 and 1 the terms shrink to zero; if a is 1 they stay; if a is bigger than 1 (or below −1) they blow up; a negative a flips sign each step.",
     "The recurrence leaf's check 'say for which a the state forgets or explodes' is a question about a^t; the unrolled weights are b·a^k.",
     [U("aiayn", "'The wavelengths form a geometric progression from 2π to 10000·2π.'"),
      U("mamba", "Mamba's transition Ā_t = exp(ΔA) comes out as a sigmoid, a number between 0 and 1, so repeated multiplication by it shrinks the old state.")],
     "You can write the first six terms of a^t for a = 0.5, 1, 2 and −0.9, say which shrink, stay, explode or alternate, and find how many steps it takes 0.9^t to fall below 0.5 (7).",
     [L("Khan Academy Algebra 1: Intro to geometric sequences (video)", KA + "algebra/x2f8bb11595b61c86:sequences/x2f8bb11595b61c86:introduction-to-geometric-sequences/v/geometric-sequences-introduction"),
      L("Math is Fun: Geometric Sequences and Sums", "https://www.mathsisfun.com/algebra/sequences-sums-geometric.html")],
     1.5,
     [(E("patterns-and-sequences"), "a sequence built by a fixed rule"),
      (E("powers-and-roots"), "a^t is a power"),
      (E("multiplication-division"), "each term is the previous one times a"),
      (E("fractions-ratios-percentages"), "a ratio below 1 shrinks"),
      (E("negative-numbers"), "negative ratios alternate in sign")])

node(SG("first-order-recurrence"), "A recurrence: the next state from the current state and the new input",
     "h_t = a·h_{t−1} + b·x_t: keep a fraction a of what you had, add b times what just arrived. Starting from h_0, the rule produces the states one step at a time.",
     "First clause of the recurrence leaf's check: 'simulate h_t = a h_{t−1} + b x_t'.",
     [U("mamba", "After discretisation a state space model 'can be computed in two ways, either as a linear recurrence or a global convolution'; generation runs in recurrent mode, one step per token.")],
     "You can fill in a table of h_1 … h_4 for h_t = 0.5·h_{t−1} + x_t with h_0 = 0 and inputs 4, 0, 0, 2 (4, 2, 1, 2.5).",
     [L("Khan Academy Algebra 1: Recursive formulas for arithmetic sequences (video)", KA + "algebra/x2f8bb11595b61c86:sequences/x2f8bb11595b61c86:constructing-arithmetic-sequences/v/recursive-formula-for-arithmetic-sequence"),
      L("MIT 6.003 Signals and Systems, Lecture 2: Discrete-Time (DT) Systems (difference equations)", "https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-2-discrete-time-dt-systems/")],
     1.5,
     [(E("patterns-and-sequences"), "each term is made from the one before"),
      (E("step-by-step-instructions"), "the rule is applied once per step"),
      (E("variables-and-expressions"), "a, b, h and x are letters in an expression"),
      (LA("index-notation-and-sums"), "h_t and h_{t−1} are subscripted"),
      (E("reading-graphs-and-tables"), "the simulation is a table with one row per step")],
     [(SS, "'simulate h_t = a h_{t−1} + b x_t' is the leaf's check")])

node(SG("unrolling-a-recurrence"), "Unrolling a recurrence into a weighted sum of past inputs",
     "Substituting the rule into itself gives h_t = b·x_t + a·b·x_{t−1} + a²·b·x_{t−2} + … + a^t·h_0: the input from k steps ago carries weight b·a^k.",
     "Third clause of the recurrence leaf's check: 'unroll the recurrence into a closed-form weighted sum of past inputs'.",
     [U("mamba", "The same model 'can be computed … either as a linear recurrence or a global convolution'; the convolution form is the unrolled weighted sum over past inputs, used for parallel training.")],
     "You can unroll h_3 for h_t = a·h_{t−1} + b·x_t into b(x_3 + a·x_2 + a²·x_1) + a³·h_0 and state the weight on the input from k steps ago.",
     [L("MIT 6.003 Signals and Systems, Lecture 2: Discrete-Time (DT) Systems (step-by-step solution, unit-sample response)", "https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-2-discrete-time-dt-systems/"),
      L("Sasha Rush & Sidd Karamcheti: The Annotated S4 (Part 1, 'Tangent: A Mechanics Example' and 'SSMs as convolutions')", "https://srush.github.io/annotated-s4/")],
     2,
     [(SG("first-order-recurrence"), "the rule being substituted into itself"),
      (SG("geometric-sequences"), "the weights b·a^k"),
      (DIST, "expanding a(a·h + b·x) + b·x"),
      (LA("index-notation-and-sums"), "writing the result as Σ_k a^k b x_{t−k}")],
     [(SS, "'unroll into a closed-form weighted sum of past inputs' is the leaf's check")])

node(SG("scalar-stability"), "Forgetting, remembering and exploding",
     "In h_t = a·h_{t−1} + b·x_t an old input's weight is b·a^k. If |a| < 1 it fades (the state forgets, faster for smaller |a|); if a = 1 it is kept forever (a running sum); if |a| > 1 it grows without limit.",
     "Second clause of the recurrence leaf's check: 'say for which a the state forgets or explodes'.",
     [U("mamba", "With input-dependent parameters the model can 'selectively propagate or forget information along the sequence length dimension depending on the current token'; a large step Δ means 'forgetting its current state'.")],
     "You can say for a = 0.9, 1, 1.1 and −0.5 whether an old input is forgotten, kept or blown up, compute how many steps halve its weight at a = 0.9 (7), and say what a = 0 does.",
     [L("MIT 6.003 Signals and Systems, Lecture 3: Feedback, Poles, and Fundamental Modes", "https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-3-feedback-poles-and-fundamental-modes/")],
     1.5,
     [(SG("geometric-sequences"), "the behaviour of a^k"),
      (SG("unrolling-a-recurrence"), "the weight of an old input is b·a^k")],
     [(SS, "'for which a the state forgets or explodes' is the leaf's check")])

node(SG("state-space-form"), "State-space form: a vector state with matrices A, B, C",
     "The state is a vector h of fixed size N. Each step: h_t = A·h_{t−1} + B·x_t, and the output is read off as y_t = C·h_t. The state is the only memory, and its size does not grow with the length of the sequence.",
     "The recurrence leaf's definition is this system ('h_t = A h_{t−1} + B x_t, y_t = C h_t'); its why-needed ('fixed-size state is the alternative to a KV cache') is a statement about the vector state.",
     [U("mamba", "A structured state space model maps input to output 'through an implicit latent state h(t) ∈ R^N', with A ∈ R^{N×N}, B ∈ R^{N×1}, C ∈ R^{1×N}.")],
     "You can simulate three steps of h_t = A h_{t−1} + B x_t, y_t = C h_t for a given 2×2 A, 2×1 B and 1×2 C, state every shape, and explain why memory use is the same at step 3 and step 3000.",
     [L("Maarten Grootendorst: A Visual Guide to Mamba and State Space Models (section 'What is a State Space?')", "https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mamba-and-state"),
      L("Stanford EE263, Lecture 1: Overview (linear dynamical systems)", "https://ee263.stanford.edu/lectures/overview.pdf")],
     2,
     [(SG("first-order-recurrence"), "the one-number version"),
      (LA("matrix-vector-product"), "A·h, B·x and C·h"),
      (LA("vector-addition-scaling"), "adding A·h and B·x")],
     [(SS, "the state-space system is the leaf's definition")])

node(SG("diagonal-systems-and-matrix-powers"), "Powers of A: when a vector state forgets",
     "Unrolling the vector recurrence gives h_t = Σ_k A^k·B·x_{t−k}: old inputs are weighted by powers of A. If A is diagonal the system is N separate one-number recurrences and A^k just raises each diagonal entry to the k-th power, so each channel forgets at its own rate.",
     "The leaf's definition says 'stability via the size of A'. For the diagonal A that Mamba-style layers actually use, this atom is that statement in full; the general case needs eigenvalues (math.linalg.eigen-svd, already in the graph).",
     [U("mamba", "'The most popular form of structure is diagonal, which we also use', so A, B, C 'can all be represented by N numbers' and the model is applied independently to each channel.")],
     "You can show for A = diag(0.9, 0.5) that the vector recurrence is two separate scalar recurrences, compute A³, say which channel forgets faster, and write h_3 as a sum over A^k·B·x_{3−k}.",
     [L("Boyd & Vandenberghe, VMLS §9.1 Linear dynamical systems and §10.3 Matrix power", VMLS),
      L("Mamba (Gu & Dao 2023), §2 State Space Models ('Structure and dimensions')", "https://ar5iv.labs.arxiv.org/html/2312.00752")],
     2,
     [(SG("state-space-form"), "the vector recurrence being unrolled"),
      (SG("unrolling-a-recurrence"), "the same substitution, with matrices"),
      (SG("scalar-stability"), "each diagonal entry obeys the one-number rule"),
      (LA("matrix-product-as-composition"), "A^k is A applied k times")],
     [(SS, "'stability via the size of A' is in the leaf's definition")])

node(SG("continuous-time-linear-system"), "A linear system in continuous time",
     "Instead of a rule for the next step, give the rate of change at every instant: h′(t) = a·h(t) + b·x(t). With a negative a the state leaks away on its own and is pushed back up by the input.",
     "Discretising 'a continuous-time system' (leaf's definition) presupposes knowing what such a system is. Note: the leaf's competence check itself can be done without this atom; it is included because the definition and the dependent arch.mixers.linear-time-hybrids (Mamba) start from the continuous form.",
     [U("mamba", "State space models 'are inspired by a particular continuous system that maps a 1-dimensional function or sequence x(t) ↦ y(t) through an implicit latent state h(t)'.")],
     "You can say, for h′ = −2h + x with constant input x = 4, whether h is rising or falling at h = 1 and at h = 3, and what value it settles at (2).",
     [L("Khan Academy AP Calculus AB: Differential equations unit (intro lessons)", KA + "ap-calculus-ab/ab-differential-equations-new"),
      L("Sasha Rush & Sidd Karamcheti: The Annotated S4 (Part 1: State Space Models)", "https://srush.github.io/annotated-s4/")],
     2,
     [(DERIV, "h′ is a rate of change"),
      (SG("first-order-recurrence"), "the step-by-step analogue it is compared with"),
      (E("functions-as-rules"), "h and x are functions of time")])

node(SG("discretisation"), "Turning a continuous-time system into a recurrence (discretisation)",
     "Choose a step size Δ and hold the input constant over each step. Euler's rule gives ā = 1 + Δ·a, b̄ = Δ·b; the exact 'zero-order hold' rule gives ā = e^{Δ·a}, b̄ = (e^{Δ·a} − 1)·b/a. The result is the recurrence h_t = ā·h_{t−1} + b̄·x_t. A larger Δ makes ā smaller, so more of the old state is forgotten in one step.",
     "The leaf's definition ends 'discretising a continuous-time system'. Note: the leaf's competence check can be done without it; it is kept because in the dependent arch.mixers.linear-time-hybrids the recurrence's a and b are produced by this rule, and Mamba's selection mechanism is an input-dependent Δ.",
     [U("mamba", "Mamba discretises with the zero-order hold, Ā = exp(ΔA), B̄ = (ΔA)⁻¹(exp(ΔA) − I)·ΔB, and reads Δ as a gate: large Δ means 'focusing on the current input for longer … and forgetting its current state'.")],
     "You can discretise h′ = −h + x with Δ = 0.1 by Euler (ā = 0.9, b̄ = 0.1) and by zero-order hold (ā ≈ 0.905, b̄ ≈ 0.095), and explain why Δ = 2 forgets more of the old state than Δ = 0.1.",
     [L("Wikipedia: Discretization (sections 'Discretization of linear state space models' and 'Approximations')", "https://en.wikipedia.org/wiki/Discretization"),
      L("Mamba (Gu & Dao 2023), §2 'Discretization' and §3.5.2 'Interpretation of Selection Mechanisms'", "https://ar5iv.labs.arxiv.org/html/2312.00752")],
     2.5,
     [(SG("continuous-time-linear-system"), "the system being discretised"),
      (SG("first-order-recurrence"), "the form of the result"),
      (SG("scalar-stability"), "why a smaller ā forgets more"),
      (EXPLOG, "e^{Δ·a} in the zero-order-hold rule")],
     [(SS, "'discretising a continuous-time system' is in the leaf's definition")])

# =====================================================================================
# ELEMENTARY (the bottom): shared ids from the brief
# =====================================================================================
ELEM = {
 "counting-and-place-value": ("Counting and place value", "Counting things one by one and reading numbers by the value of each digit's place.",
   "You can count the entries in a list of numbers and read a number such as 4,096 aloud.",
   [L("Khan Academy 4th grade: Place value", KA + "cc-fourth-grade-math/cc-4th-place-value-rounding")]),
 "addition-subtraction": ("Addition and subtraction", "Combining amounts and taking amounts away.",
   "You can add a column of four numbers and subtract one number from another.",
   [L("Khan Academy 3rd grade: Addition, subtraction, and estimation", KA + "cc-third-grade-math/imp-addition-and-subtraction")]),
 "multiplication-division": ("Multiplication and division", "Repeated addition, and sharing into equal parts.",
   "You can multiply two two-digit numbers and divide one number by another.",
   [L("Khan Academy 3rd grade: Intro to multiplication", KA + "cc-third-grade-math/intro-to-multiplication")]),
 "negative-numbers": ("Negative numbers", "Numbers below zero; adding, subtracting and multiplying with them; absolute value as distance from zero.",
   "You can compute 3 − 5, (−2) × 4 and (−2) × (−3), and give the absolute value of −7.",
   [L("Khan Academy 6th grade: Negative numbers", KA + "cc-sixth-grade-math/cc-6th-negative-number-topic")]),
 "fractions-ratios-percentages": ("Fractions, ratios and percentages", "Parts of a whole and comparisons of two amounts by division.",
   "You can say what fraction 3 is of 5, and find half and a tenth of a number.",
   [L("Khan Academy 5th grade: Add and subtract fractions", KA + "cc-fifth-grade-math/imp-fractions-3"),
    L("Khan Academy 6th grade: Ratios", KA + "cc-sixth-grade-math/cc-6th-ratios-prop-topic")]),
 "decimals-and-rounding": ("Decimals and rounding", "Numbers with digits after the point, and shortening them to a chosen number of places.",
   "You can add 0.6 and 0.25 and round 3.14159 to two places.",
   [L("Khan Academy 5th grade: Decimal place value", KA + "cc-fifth-grade-math/imp-place-value-and-decimals")]),
 "powers-and-roots": ("Powers and roots", "Multiplying a number by itself several times (3² = 9, 2³ = 8), and the reverse (√9 = 3).",
   "You can compute 3², 2⁵ and √25, and estimate √5 between 2 and 3.",
   [L("Khan Academy 6th grade: Arithmetic operations (exponents lessons)", KA + "cc-sixth-grade-math/cc-6th-arithmetic-operations"),
    L("Khan Academy 8th grade: Intro to square roots (video)", KA + "cc-eighth-grade-math/cc-8th-numbers-operations/cc-8th-roots/v/introduction-to-square-roots")]),
 "order-of-operations": ("Order of operations", "Brackets first, then powers, then multiplying and dividing, then adding and subtracting.",
   "You can evaluate 2 + 3 × (4 − 1)² correctly.",
   [L("Khan Academy 6th grade: Intro to order of operations (video)", KA + "cc-sixth-grade-math/cc-6th-arithmetic-operations/cc-6th-order-of-operations/v/introduction-to-order-of-operations")]),
 "variables-and-expressions": ("Variables and expressions", "Letters standing for numbers, and formulas built from them that you evaluate by plugging numbers in.",
   "You can evaluate 2a + b for a = 3, b = −1.",
   [L("Khan Academy 6th grade: Variables & expressions", KA + "cc-sixth-grade-math/cc-6th-expressions-and-variables")]),
 "solving-simple-equations": ("Solving simple equations", "Finding the number that makes an equation such as 3x + 1 = 10 true.",
   "You can solve 3x + 1 = 10 and check the answer.",
   [L("Khan Academy 6th grade: Equations & inequalities", KA + "cc-sixth-grade-math/cc-6th-equations-and-inequalities")]),
 "coordinate-plane": ("The coordinate plane", "Locating a point by two numbers: how far across and how far up.",
   "You can plot (3, −2) and read the coordinates of a plotted point.",
   [L("Khan Academy 6th grade: Coordinate plane", KA + "cc-sixth-grade-math/x0267d782:coordinate-plane")]),
 "functions-as-rules": ("Functions as rules", "A rule that turns each input into exactly one output.",
   "You can apply the rule 'double it and add one' to several inputs and tabulate the outputs.",
   [L("Khan Academy 8th grade: Linear equations and functions", KA + "cc-eighth-grade-math/cc-8th-linear-equations-functions")]),
 "reading-graphs-and-tables": ("Reading graphs and tables", "Finding a value in a table by its row and column, and reading values off a graph.",
   "You can read the entry in row 2, column 3 of a table and the height of a curve at a given point.",
   [L("Khan Academy 3rd grade: Represent and interpret data", KA + "cc-third-grade-math/represent-and-interpret-data")]),
 "patterns-and-sequences": ("Patterns and sequences", "Lists of numbers made by a rule, where each term comes from its position or from the term before.",
   "You can continue 3, 6, 12, 24, … and state the rule.",
   [L("Khan Academy 4th grade: Factors, multiples and patterns", KA + "cc-fourth-grade-math/imp-factors-multiples-and-patterns")]),
 "averages": ("Averages", "The mean: add the values and divide by how many there are.",
   "You can find the mean of 9, 16, 0 and 0.",
   [L("Khan Academy: Statistics intro: Mean, median, & mode (video)", KA + "statistics-probability/summarizing-quantitative-data/mean-median-basics/v/statistics-intro-mean-median-and-mode")]),
 "shapes-angles-area": ("Shapes, angles and area", "Triangles, rectangles and circles; right angles and degrees; the area of a square.",
   "You can spot the right angle in a triangle, say that a full turn is 360°, and find the area of a 3-by-3 square.",
   [L("Khan Academy 4th grade: Plane figures", KA + "cc-fourth-grade-math/imp-geometry-2"),
    L("Khan Academy 4th grade: Measuring angles", KA + "cc-fourth-grade-math/imp-measurement-and-data-2")]),
 "step-by-step-instructions": ("Following step-by-step instructions", "Carrying out a recipe of steps in order, repeating a step when told to.",
   "You can follow a five-step written procedure and repeat one of its steps a given number of times.",
   [L("Khan Academy: What is an algorithm and why should you care? (video)", "https://www.khanacademy.org/computing/computer-science/algorithms/intro-to-algorithms/v/what-are-algorithms")]),
 "estimation-and-orders-of-magnitude": ("Estimation and orders of magnitude", "Rounding to a power of ten to judge roughly how big a result is.",
   "You can estimate 4,096 × 4,096 × 1,000 as roughly 1.6 × 10^10.",
   [L("Khan Academy 5th grade: Powers of ten", KA + "cc-fifth-grade-math/powers-of-ten")]),
}

EXCLUDED = [
 {"name": "Determinants", "reason": "No check of the five leaves uses a determinant; invertibility is explained as 'squashes no direction' instead."},
 {"name": "Cross product", "reason": "3-D only; no dependent of the leaves uses it."},
 {"name": "Eigenvalues, eigenvectors, SVD", "reason": "Already a node (math.linalg.eigen-svd) that depends on these leaves, not a prerequisite of them. Stability of a general (non-diagonal) A needs it; the diagonal case used by Mamba-style layers does not."},
 {"name": "Gram-Schmidt / QR factorisation", "reason": "One can project onto a subspace given by arbitrary vectors through the normal equations, so the check can be done without it; no dependent of the leaves uses it by hand."},
 {"name": "Law of cosines (proof of a·b = |a||b|cos θ)", "reason": "The check asks to compute and interpret, not to prove the identity; the 2-D case follows from the angle-subtraction formula already included."},
 {"name": "Abstract vector spaces and axioms", "reason": "Everything in the leaves is about lists of real numbers; the axioms add nothing needed for the checks."},
 {"name": "Change of basis", "reason": "Belongs under math.linalg.eigen-svd; not needed to multiply matrices or project."},
 {"name": "Outer product and the gradient of y = Wx", "reason": "Branch B6's check adds 'write the backward pass of y = Wx'; that needs the chain rule and is owned by the calculus area (math.calculus.jacobians / chain-rule). Flagged in the notes for that area."},
 {"name": "Strassen and other fast multiplication algorithms", "reason": "Not used by any frontier system in the graph; the cost model everywhere is 2mnp."},
 {"name": "Taylor-series proof of Euler's formula", "reason": "e^{iθ} is used only as notation for the unit-circle point with the angle-adding rule; the series proof needs calculus and is not needed for RoPE."},
 {"name": "Roots of unity, De Moivre's theorem, complex division", "reason": "RoPE only multiplies by unit complex numbers and conjugates."},
 {"name": "Tangent and the other trigonometric functions; inverse trig", "reason": "Only sine and cosine appear in rotations and the dot-product formula. Recovering an angle from its cosine is done by table or calculator in the one check that asks for it."},
 {"name": "Fourier series and transforms", "reason": "The leaf needs single sinusoids and their wavelengths, not decomposition of signals."},
 {"name": "Geometric series sum 1/(1 − a)", "reason": "Gives the steady state under constant input, which the leaf's check does not ask for; the unrolled weighted sum and a^k suffice."},
 {"name": "Exponential moving average and Adam's bias correction", "reason": "A special case (a = β, b = 1 − β) that belongs to the optimisation branch, not a prerequisite of the leaf."},
 {"name": "z-transform, transfer functions, poles in the complex plane", "reason": "Classical signal-processing tools for the same recurrences; the leaf's check is done in the time domain."},
 {"name": "Controllability, observability, Kalman filter", "reason": "Control-theory uses of state space; no dependent in the graph uses them."},
 {"name": "HiPPO initialisation of A", "reason": "History of S4; Mamba found simple real diagonal initialisations work as well for language."},
 {"name": "Matrix exponential for a general matrix", "reason": "With diagonal A the zero-order hold is the scalar exponential applied per channel, which is what the atom teaches."},
 {"name": "Input-dependent (selective) recurrence and gating", "reason": "This is the parent topic arch.mixers.linear-time-hybrids itself, not a prerequisite of the leaf."},
 {"name": "Matrix (operator/spectral) norms", "reason": "Already a node (math.linalg.matrix-norms-duality) that depends on the norms leaf; only the Frobenius norm is asked for by a check."},
]

def build():
    # elementary nodes actually used
    used_elem = sorted({e[0] for e in EDGES if e[0].startswith("elem.")})
    children = collections.defaultdict(list)
    for a, b, _ in EDGES: children[a].append(b)
    names = {n["id"]: n["name"] for n in NODES}
    for eid in used_elem:
        key = eid[5:]
        nm, d, chk, lf = ELEM[key]
        deps = sorted(set(children[eid]))
        NODES.append({"id": eid, "name": nm, "kind": "elementary", "definition": d,
                      "necessity": "Bottom of the graph. Needed directly by: " + "; ".join(names[x] for x in deps) + ".",
                      "used_in": [CH(eid + " -> " + deps[0] + " -> … -> one of the five expanded leaves")],
                      "competence_check": chk, "learn_from": lf, "hours": 1,
                      "status": "stable-foundation", "status_note": ""})
    return {"area": "linalg", "expands": LEAVES, "nodes": NODES, "edges": EDGES, "excluded": EXCLUDED}

def validate(sg):
    problems = []
    ids = [n["id"] for n in sg["nodes"]]
    if len(ids) != len(set(ids)): problems.append("duplicate ids: " + str([i for i, c in collections.Counter(ids).items() if c > 1]))
    ids = set(ids)
    # ids already in the merged graph
    al = json.loads((ROOT / "research_notes/Recursive expansion/aliases.json").read_text())
    existing = set()
    for f in glob.glob(str(ROOT / "research_notes/Recursive expansion/subgraph_B*.json")):
        for n in json.loads(Path(f).read_text())["nodes"]:
            existing.add(al.get(n["id"], {}).get("canonical", n["id"]))
    clash = ids & existing
    if clash: problems.append("new ids clash with merged graph: " + str(clash))
    known = ids | existing
    parents, children = collections.defaultdict(list), collections.defaultdict(list)
    seen = set()
    for e in sg["edges"]:
        if len(e) != 3 or not e[2]: problems.append("edge without reason: " + str(e))
        if (e[0], e[1]) in seen: problems.append("duplicate edge: " + str(e[:2]))
        seen.add((e[0], e[1]))
        for x in e[:2]:
            if x not in known: problems.append("edge references unknown id: " + x)
        parents[e[1]].append(e[0]); children[e[0]].append(e[1])
    for l in LEAVES:
        if l not in existing: problems.append("leaf not in merged graph: " + l)
        if not parents[l]: problems.append("leaf not expanded: " + l)
    owned = ("math.linalg.", "math.complex.", "math.signals.")
    for n in sg["nodes"]:
        i = n["id"]
        for k in ("name", "kind", "definition", "necessity", "used_in", "competence_check", "learn_from", "hours", "status"):
            if not n.get(k): problems.append(f"{i}: missing {k}")
        if not n["competence_check"].startswith("You can "): problems.append(f"{i}: check must start 'You can '")
        if n["hours"] > 3: problems.append(f"{i}: over 3 hours")
        for lf in n["learn_from"]:
            if not lf.get("url", "").startswith("http"): problems.append(f"{i}: learn_from without url")
        if n["kind"] == "elementary":
            if parents[i]: problems.append(f"{i}: elementary node has prerequisites")
        else:
            if not parents[i]: problems.append(f"{i}: atom has no prerequisites (not elementary)")
        if not children[i]: problems.append(f"{i}: feeds nothing")
    # cycles + reachability to a leaf + every path bottoms out in elementary
    state = {}
    def visit(x, path):
        if state.get(x) == 1: problems.append("cycle: " + " -> ".join(path + [x])); return
        if state.get(x) == 2: return
        state[x] = 1
        for c in children[x]: visit(c, path + [x])
        state[x] = 2
    for x in list(ids): visit(x, [])
    reach = set(LEAVES); frontier = list(LEAVES); dist = {l: 0 for l in LEAVES}
    while frontier:
        x = frontier.pop(0)
        for p in parents[x]:
            if p not in dist: dist[p] = dist[x] + 1; frontier.append(p)
    for i in ids:
        if i not in dist: problems.append(f"{i}: does not reach an expanded leaf")
    kinds = {n["id"]: n["kind"] for n in sg["nodes"]}
    external = {EXPLOG, DERIV}
    for i in ids:
        if kinds[i] == "atom":
            for p in parents[i]:
                if p not in ids and p not in external: problems.append(f"{i}: prerequisite {p} is neither new nor a declared external leaf")
    # used_in: atoms within two levels of a leaf need a sourced frontier use
    near_without = []
    for n in sg["nodes"]:
        if n["kind"] == "atom" and dist.get(n["id"], 99) <= 2 and not any(u.get("url") for u in n["used_in"]):
            near_without.append(n["id"])
    foreign = sorted(i for i in ids if not i.startswith(owned) and not i.startswith("elem."))
    return problems, dist, near_without, foreign, parents, children

if __name__ == "__main__":
    sg = build()
    problems, dist, near_without, foreign, parents, children = validate(sg)
    atoms = [n for n in sg["nodes"] if n["kind"] == "atom"]
    elems = [n for n in sg["nodes"] if n["kind"] == "elementary"]
    print(f"atoms {len(atoms)}  elementary {len(elems)}  edges {len(sg['edges'])}  excluded {len(sg['excluded'])}")
    print("hours (atoms):", sum(n["hours"] for n in atoms), " max depth below a leaf:", max(dist.values()))
    print("problems:", len(problems))
    for p in problems: print("  -", p)
    print("atoms within 2 levels without a sourced frontier use:", near_without)
    print("ids outside owned prefixes:", foreign)
    ids = {n["id"] for n in sg["nodes"]}
    fan = sorted(((len(set(children[i])), i) for i in ids), reverse=True)
    print("hot spots (direct dependents):")
    for c, i in fan[:22]: print(f"  {c:3d}  {i}")
    # leaves reached per node
    def leaves_reached(i, memo={}):
        if i in memo: return memo[i]
        r = set()
        for c in children[i]:
            r |= {c} if c in LEAVES else leaves_reached(c)
        memo[i] = r; return r
    print("nodes feeding 4+ of the 5 leaves:")
    for i in sorted(ids):
        r = leaves_reached(i)
        if len(r) >= 4: print(f"  {len(r)}  {i}")
    for l in LEAVES:
        print(l, "<-", len(parents[l]), "direct prerequisites")
    if problems and "--force" not in sys.argv: sys.exit(1)
    OUT.write_text(json.dumps(sg, indent=1, ensure_ascii=False) + "\n")
    json.loads(OUT.read_text())
    print("wrote", OUT)
