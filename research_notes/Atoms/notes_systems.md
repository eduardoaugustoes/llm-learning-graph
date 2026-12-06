# Atoms, area "systems" (cs.systems.*, phys.*)

Output: `subgraph_systems.json` — 71 atoms, 21 elementary nodes, 238 edges, 22 exclusions; 141.5 learning hours
across the atoms. Built 2026-12-05 by `build_systems.py` (kept in the session scratchpad,
`<scratchpad>/atoms-systems/build_systems.py`; the JSON is the durable artefact).

## The ask

Expand seven leaves down to elementary nodes, following `BRIEF.md`: cs.systems.computer-organisation,
cs.systems.machine-level-programming, cs.systems.memory-hierarchy, cs.systems.networking,
cs.systems.operating-systems-processes, cs.systems.parallel-computing, phys.electric-power-heat.

## How the decomposition was made

1. **Started from each leaf's `competence_check` and its outgoing edges**, not from a textbook table of contents.
   The merged graph (rebuilt in memory from `Recursive expansion/subgraph_B*.json` + `aliases.json` +
   `edge_removals.json`) gives each leaf 1–10 dependants with an edge reason; those reasons say what the leaf is
   used for (e.g. computer-organisation feeds only sys.gpu-architecture and sys.power-energy-cooling).
2. **Direct children = the nouns of the check.** Example: "describe how an adder and a multiply-accumulate unit are
   built and why dynamic power scales with V^2 f" gives adder-circuit, multiply-accumulate-unit and
   dynamic-switching-power; the definition adds fetch-decode-execute, registers-and-clock and simd-vector-lanes.
3. **Recursed on each atom's own check** until every prerequisite was a shared `elem.*` id. Longest chain is 11
   levels (networking and operating systems), shortest 6 (computer organisation, electric power).
4. **Cross-links were kept where the dependency is real**, which is why the seven leaves are one connected
   subgraph rather than seven trees: sockets need file descriptors (OS); JSON-RPC over stdio needs pipes (OS);
   call/return needs fetch-decode-execute (organisation); processes need memory addresses (C model) and
   fetch-decode-execute; threads need processes and scheduling; dynamic power needs the phys.* chain.
5. **The script asserts the structure**: no duplicate ids or edges, no cycles, every node reaches one of the seven
   leaves, every atom has prerequisites, hours ≤ 3, a sourced `used_in`, a "You can ..." check, and every path from
   a leaf bottoms out in `elem.*` or in one of two reused external leaves.

Per leaf (direct prerequisites / depth): computer-organisation 6 / 6; machine-level-programming 7 / 9;
memory-hierarchy 6 / 9; networking 8 / 11; operating-systems-processes 9 / 11; parallel-computing 7 / 10;
electric-power-heat 5 / 6.

## Hot spots (atoms needed by many parents)

Count = direct dependants inside this subgraph.

| Atom | Dependants | Why it matters |
|---|---|---|
| phys.units-prefixes-and-rates | 6 | Every quantitative check here (MWh, GB/s, GHz, coolant flow) is a rate with a prefix. Likely wanted by other areas too. |
| cs.systems.bytes-and-hex | 6 | Sizes and addresses for memory, networking, paging. |
| cs.systems.mlp.memory-addresses | 6 | The "row of numbered bytes" picture under pointers, locality, processes, paging. |
| cs.systems.os.fork-exec-wait | 6 | Every process atom above it; the core of the agent tool loop. |
| cs.systems.os.process-abstraction | 5 | Feeds OS and parallel computing. |
| cs.systems.org.registers-and-clock | 5 | MAC unit, instruction cycle, SIMD, clock frequency, context switches. |
| cs.systems.bandwidth-latency-transfer-time | 3 + 2 leaves | One formula serving memory hierarchy, networking and message passing; it is the input to sys.roofline-model and sys.collective-communication. |
| phys.energy-power-time, phys.energy-and-conservation | 4 each | Shared by the power leaf and the V^2 f chain. |

Elementary nodes used most: step-by-step-instructions, reading-graphs-and-tables, multiplication-division (6 each),
if-then-logic and fractions-ratios-percentages (5 each).

## Decisions, in order, and what changed along the way

- **Ids.** Atoms under one leaf use a short sub-prefix (`cs.systems.org.`, `.mlp.`, `.mem.`, `.net.`, `.os.`, `.par.`);
  three atoms shared across leaves sit at `cs.systems.*` or `phys.*` directly.
- **Assumed first that seven trees would do; overturned.** The processes, sockets and JSON-RPC atoms could not be
  given honest prerequisites without crossing leaves, so the subgraph is a DAG across all seven.
- **Assumed Khan Academy units would be the default `learn_from`; dropped.** Khan pages return a bot challenge to
  both `curl` and WebFetch, so no Khan URL could be confirmed and none is cited. Same for Cloudflare Learning (403).
  Replacements that were confirmed: Dive into Systems, OSTEP, OpenStax, Beej's guides, MDN, Algorithmica HPC,
  Maths Is Fun, BBC Bitesize, CS Unplugged, Crash Course Computer Science.
- **Assumed the Epoch power article computes GPU count × TDP × PUE; it does not.** The fetched page says it
  extrapolates compute, efficiency and duration trends and never mentions PUE. It is therefore cited only for the
  100 MW / 2.2x-per-year figures; phys.facility-overhead-pue's frontier use rests on the Llama 3 TDP sentence, and
  its PUE definition on Wikipedia and Google's efficiency page.
- **Two reused leaves from other areas**: `cs.programming.python` (prerequisite of sockets-client-server and
  worker-pool-task-queue, because their checks say "write") and `math.linalg.matrix-multiplication` (prerequisite
  of loop-order-cache-misses, which analyses that algorithm). Neither can create a cycle unless its own expansion
  points back into cs.systems.*.
- **Three new elementary ids**, because no shared id fits: `elem.measuring-with-units`,
  `elem.simple-electric-circuit`, `elem.temperature-and-heat`.
- **Memory-error atoms stay at the level the leaf asks for**: what the error is, what it changes in the picture, what
  a sanitizer reports. How errors are exploited is excluded.
- **`used_in` for elementary nodes** uses tag `chain` with no URL (the brief allows deeper nodes to state the chain
  instead of a source). All 139 `used_in` entries on atoms are tagged `fetched`.

## Atoms whose necessity is weaker than the brief's rule

The rule is "if the parent's check can be done without it, do not add it". Four atoms are kept on the strength of
the parent's *definition* and of dependants' edge reasons rather than the check itself; each says so in its
`necessity` field:

- cs.systems.net.proxies-and-egress-filtering (definition lists proxies; agents.sandboxing-and-permissions rests on it)
- cs.systems.os.virtual-memory-paging (isolation; sys.batching-serving-scheduling reuses paging)
- cs.systems.os.cpu-scheduling-time-slicing (sys.batching-serving-scheduling reuses scheduling) — the weakest
- cs.systems.par.message-passing (four sys.* dependants are message-passing systems)

Removing them is a one-line change each if the rule is applied strictly.

## Sources

Frontier uses, each fetched in this run (WebFetch) and quoted in `used_in` claims:
DeepSeek-V3 report https://arxiv.org/html/2412.19437v2 · Erdil, Inference economics https://arxiv.org/html/2506.04645v1 ·
Llama 3 https://arxiv.org/html/2407.21783 · Claude Code sandboxing https://www.anthropic.com/engineering/claude-code-sandboxing ·
MCP transports https://modelcontextprotocol.io/specification/2025-06-18/basic/transports · mini-swe-agent README
https://github.com/SWE-agent/mini-swe-agent · AddressSanitizer docs https://clang.llvm.org/docs/AddressSanitizer.html ·
PagedAttention https://arxiv.org/abs/2309.06180 · FlashAttention https://arxiv.org/abs/2205.14135 · Anthropic multi-agent
research system https://www.anthropic.com/engineering/multi-agent-research-system · Mythos Preview
https://www.anthropic.com/research/mythos-preview · Cursor Composer https://cursor.com/blog/composer · Epoch power
https://epoch.ai/publications/power-demands-of-frontier-ai-training · NVFP4 https://arxiv.org/html/2509.25149v2 ·
Kokolis et al. https://arxiv.org/abs/2410.21680 · FineWeb https://arxiv.org/html/2406.17557v2 · DeepSeek hardware
reflections https://arxiv.org/abs/2505.09343 · SWE-bench Docker guide https://www.swebench.com/SWE-bench/guides/docker_setup/ ·
Claude Code subagents https://code.claude.com/docs/en/sub-agents

Long pages were read only to the first 100,000 characters (DeepSeek-V3, Erdil, Llama 3, FineWeb, subagents docs);
every quoted sentence comes from the part read.

Decompositions were checked against the tables of contents of Dive into Systems (https://diveintosystems.org/book/),
OSTEP (https://pages.cs.wisc.edu/~remzi/OSTEP/) and Algorithmica HPC (https://en.algorithmica.org/hpc/), all fetched.

`learn_from`: all 155 distinct URLs returned HTTP 200 on at least one pass (`curl`, browser user agent). Page titles were confirmed for
OpenStax, Maths Is Fun, MDN, Beej, the four Crash Course videos and the Dive into Systems chapter pages.

## Gaps and what is not verified

- **nand2tetris project pages** returned 200 on the first pass and 403 on the second (rate limiting); kept.
- **Sub-section names inside a page** (e.g. "Circuits: Storage Circuits" in Dive into Systems ch. 5, the
  Dive into Deep Learning hardware sub-headings, Kurose & Ross "1.5", "2.4") were not all confirmed at heading
  level; the page URL is correct, the sub-heading wording may differ.
- **The d2l.ai hardware page** now carries section number 13.2 and LLM-era content (tensor cores, roofline); the
  graph's existing leaves cite it as "ch. 13.4". Not corrected there — outside this area's files.
- **Hours are estimates**, not measured. Seven atoms sit at the 3-hour limit (fetch-decode-execute, pointers,
  cache-lines-hits-misses, tcp-reliable-stream-ports, virtual-memory-paging, machine-call-and-return,
  sockets-client-server); pointers and TCP are the likeliest to need splitting for a real learner.
- **C basics rest on elementary nodes here** (c-variables-types-sizes, c-functions-and-control-flow). When the
  area expanding cs.programming.python lands, these should be re-pointed at its variables/loops/functions atoms,
  and `cs.systems.net.json-serialisation` may duplicate one of its atoms.
- **Possible duplicates with other areas**: phys.units-prefixes-and-rates and elem.measuring-with-units (any area
  doing unit arithmetic), cs.systems.bytes-and-hex (the area expanding cs.text.unicode-utf8 or
  math.numerics.floating-point), cs.systems.org.logic-gates (math.discrete.logic-boolean-functions). These need an
  alias pass at merge time.
- **`merge.py` does not yet read the Atoms directory**, so the subgraph was validated by the build script's own
  assertions, not by the repository's merge check.

## Open, and whose call

- Apply the necessity rule strictly and drop the four atoms listed above? — graph owner.
- Accept the three new `elem.*` ids or fold them into existing ones? — whoever runs the cross-area alias pass.
- Accept the `chain` tag on elementary `used_in`, or change it to match a validator? — graph owner.
