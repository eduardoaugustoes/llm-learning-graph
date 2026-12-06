"""Builds subgraph_systems.json for the Atoms brief (area: systems; prefixes cs.systems.*, phys.*)."""
import json, collections
from pathlib import Path

OUT = Path("~/llm-learning-graph/research_notes/Atoms/subgraph_systems.json")
LEAVES = ["cs.systems.computer-organisation", "cs.systems.machine-level-programming", "cs.systems.memory-hierarchy",
          "cs.systems.networking", "cs.systems.operating-systems-processes", "cs.systems.parallel-computing",
          "phys.electric-power-heat"]
EXTERNAL = {"cs.programming.python", "math.linalg.matrix-multiplication"}  # existing leaves of other areas, reused

# ---- sources fetched in this run (tag fetched) -------------------------------------------------
S = {
 "DS3": ("DeepSeek-V3 Technical Report, sec. 3", 2024, "https://arxiv.org/html/2412.19437v2"),
 "ERD": ("Erdil, Inference economics of language models (Epoch AI)", 2025, "https://arxiv.org/html/2506.04645v1"),
 "L3": ("The Llama 3 Herd of Models (Meta), sec. 3.3", 2024, "https://arxiv.org/html/2407.21783"),
 "SBX": ("Beyond permission prompts: making Claude Code more secure and autonomous (Anthropic)", 2025, "https://www.anthropic.com/engineering/claude-code-sandboxing"),
 "MCP": ("Model Context Protocol specification 2025-06-18, Transports", 2025, "https://modelcontextprotocol.io/specification/2025-06-18/basic/transports"),
 "MINI": ("mini-swe-agent README (SWE-agent team)", 2026, "https://github.com/SWE-agent/mini-swe-agent"),
 "ASAN": ("AddressSanitizer, Clang documentation", 2026, "https://clang.llvm.org/docs/AddressSanitizer.html"),
 "VLLM": ("Kwon et al., Efficient Memory Management for LLM Serving with PagedAttention (abstract)", 2023, "https://arxiv.org/abs/2309.06180"),
 "FA": ("Dao et al., FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness (abstract)", 2022, "https://arxiv.org/abs/2205.14135"),
 "MAR": ("How we built our multi-agent research system (Anthropic)", 2025, "https://www.anthropic.com/engineering/multi-agent-research-system"),
 "MYTH": ("Assessing Claude Mythos Preview's cybersecurity capabilities (Anthropic)", 2026, "https://www.anthropic.com/research/mythos-preview"),
 "COMP": ("Composer: Building a fast frontier model with RL (Cursor)", 2025, "https://cursor.com/blog/composer"),
 "EPOCH": ("Epoch AI, Power demands of frontier AI training", 2025, "https://epoch.ai/publications/power-demands-of-frontier-ai-training"),
 "NVFP4": ("NVIDIA, Pretraining Large Language Models with NVFP4 (v2)", 2025, "https://arxiv.org/html/2509.25149v2"),
 "KOK": ("Kokolis et al. (Meta), Revisiting Reliability in Large-Scale Machine Learning Research Clusters (abstract)", 2024, "https://arxiv.org/abs/2410.21680"),
 "FW": ("The FineWeb Datasets (Penedo et al.)", 2024, "https://arxiv.org/html/2406.17557v2"),
 "DSI": ("Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures (abstract)", 2025, "https://arxiv.org/abs/2505.09343"),
 "SWEB": ("SWE-bench Docker setup guide", 2026, "https://www.swebench.com/SWE-bench/guides/docker_setup/"),
 "SUB": ("Claude Code docs: Create custom subagents", 2026, "https://code.claude.com/docs/en/sub-agents"),
}
C = {  # claims as read from the fetched pages
 "DS3.fp8": "DeepSeek-V3: FP8 GEMM accumulation on H800 'is limited to retaining around 14 bits', so partial sums are promoted to CUDA cores every 128 elements -> sys.gpu-architecture",
 "DS3.sm": "DeepSeek-V3 allocates '20 out of the 132 SMs available in the H800 GPU' to communication -> sys.gpu-architecture",
 "DS3.link": "DeepSeek-V3: 'NVLink offers a bandwidth of 160 GB/s, roughly 3.2 times that of IB (50 GB/s)' -> sys.interconnect-topology",
 "DS3.a2a": "DeepSeek-V3 decode: all-to-all dispatch and combine 'via direct point-to-point transfers over IB'; 64-way expert parallelism over 8 nodes -> sys.expert-parallelism, sys.collective-communication",
 "ERD.bw": "Erdil: 'reading the contents of 80 GB of HBM alone would take ~24 ms at the theoretical peak HBM bandwidth of 3.3 TB/s', capping one stream near 41 tokens/s -> sys.memory-capacity-bandwidth, sys.roofline-model",
 "ERD.kv": "Erdil: Mistral Large 2 has ~360 KB of KV cache per token, so a 100K context is ~36 GB re-read per generated token -> sys.kv-cache-attention-memory",
 "ERD.lat": "Erdil: 'the base latency for launching GPU collectives in NCCL is around 6.8 us'; latency is the main bottleneck for short-context decoding -> sys.collective-communication",
 "ERD.serial": "Erdil: 'responses are generated one token at a time'; beyond the optimal batch size requests should go to more instances -> sys.roofline-model, sys.batching-serving-scheduling",
 "L3.power": "Llama 3 405B: 'up to 16K H100 GPUs, each running at 700W TDP with 80GB HBM3'; a 54-day snapshot saw 466 job interruptions -> sys.power-energy-cooling",
 "L3.dvfs": "Llama 3: 'a diurnal 1-2% throughput variation' from 'higher mid-day temperatures impacting GPU dynamic voltage and frequency scaling' -> sys.power-energy-cooling",
 "L3.swing": "Llama 3: 'tens of thousands of GPUs may increase or decrease power consumption at the same time' -> sys.power-energy-cooling",
 "L3.net": "Llama 3: '24K GPUs connected by a three-layer Clos network', 400 Gbps RoCE links -> sys.interconnect-topology",
 "L3.ckpt": "Llama 3: checkpoints of '1 MB to 4 GB per GPU' go to a 240 PB storage fabric -> sys.checkpoint-restart",
 "L3.html": "Llama 3: 'a custom parser that extracts the HTML content' of crawled pages -> data.acquisition-text-extraction",
 "SBX.fs": "Claude Code sandbox: 'read and write access to the current working directory, but blocking the modification of any files outside of it', built on 'Linux bubblewrap and MacOS seatbelt' -> agents.sandboxing-and-permissions",
 "SBX.proxy": "Claude Code sandbox: 'internet access through a unix domain socket connected to a proxy server running outside the sandbox', which 'enforces restrictions on the domains that a process can connect to' -> agents.sandboxing-and-permissions",
 "SBX.child": "Claude Code sandbox restrictions also cover 'any scripts, programs, or subprocesses that are spawned by the command' -> agents.sandboxing-and-permissions, cs.systems.containers-sandboxing",
 "MCP.rpc": "MCP: 'MCP uses JSON-RPC to encode messages. JSON-RPC messages MUST be UTF-8 encoded' -> agents.tool-protocols-mcp",
 "MCP.stdio": "MCP stdio transport: 'The client launches the MCP server as a subprocess'; it reads JSON-RPC from stdin and writes to stdout, newline-delimited, logs on stderr -> agents.tool-protocols-mcp",
 "MCP.http": "MCP Streamable HTTP: every client message 'MUST be a new HTTP POST request to the MCP endpoint'; sessions via the Mcp-Session-Id header; 400/404/405 status codes carry meaning -> agents.tool-protocols-mcp",
 "MCP.origin": "MCP: 'Servers MUST validate the Origin header on all incoming connections to prevent DNS rebinding attacks' and should bind to 127.0.0.1 -> agents.tool-protocols-mcp",
 "MINI.sub": "mini-swe-agent 'executes actions with subprocess.run'; every action is 'completely independent (as opposed to keeping a stateful shell session running)' -> agents.tool-loop",
 "MINI.bash": "mini-swe-agent 'does not have any tools other than bash'; sandboxing is 'literally just switch out subprocess.run with docker exec' -> agents.tool-loop, agents.agent-computer-interface",
 "ASAN.list": "AddressSanitizer detects 'out-of-bounds accesses to heap, stack and globals', 'use-after-free', 'use-after-return', 'double-free, invalid free'; typical slowdown 2x -> pl.dynamic-analysis-sanitizers",
 "VLLM.page": "vLLM's PagedAttention is 'inspired by the classical virtual memory and paging techniques in operating systems' and gives 2-4x throughput -> sys.batching-serving-scheduling",
 "FA.tile": "FlashAttention 'uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM' -> sys.gpu-kernel-programming",
 "MAR.par": "Anthropic research system: 'the lead agent spins up 3-5 subagents in parallel rather than serially'; parallelism 'cut research time by up to 90%' -> agents.multi-agent-orchestration",
 "MAR.sync": "Anthropic research system: lead agents 'execute subagents synchronously, waiting for each set of subagents to complete before proceeding' (fan-out, join) -> agents.multi-agent-orchestration",
 "MAR.err": "Anthropic research system built 'systems that can resume from where the agent was when the errors occurred' -> agents.multi-agent-orchestration",
 "MYTH.mem": "Mythos Preview: 'The bugs we describe in this section are primarily memory safety vulnerabilities' (out-of-bounds writes, use-after-free, double-free) -> sec.vulnerability-classes",
 "MYTH.asan": "Mythos Preview: 'Tools like Address Sanitizer perfectly separate real bugs from hallucinations' -> pl.dynamic-analysis-sanitizers",
 "MYTH.box": "Mythos Preview scaffold runs the project in 'a container (isolated from the Internet and other systems)' -> agents.sandboxing-and-permissions",
 "MYTH.par": "Mythos Preview: 'invoke many copies of Claude in parallel', 'each agent to focus on a different file in the project' -> agents.multi-agent-orchestration",
 "MYTH.net": "Mythos Preview: one finding was reachable 'starting from an unauthenticated user anywhere on the internet' -> sec.vulnerability-classes (remote reachability)",
 "COMP.scale": "Cursor Composer: training 'requires running hundreds of thousands of concurrent sandboxed coding environments in the cloud', with a rewritten virtual machine scheduler -> agents.rollout-infrastructure, pt.rl-environments",
 "EPOCH.pow": "Epoch AI: 'Power demands for frontier training runs have historically grown at a rate of 2.2x per year'; the largest runs 'now exceed 100 MW' and 2030 runs 'will likely draw 4-16 gigawatts' -> sys.power-energy-cooling",
 "NVFP4.tc": "NVIDIA NVFP4: 'Blackwell GPUs provide native support for general matrix multiplications (GEMMs)' in FP4; tensor cores deliver FP4 at 2x FP8 on GB200 -> sys.gpu-architecture",
 "NVFP4.energy": "NVIDIA NVFP4: narrower formats are used 'to lower computational cost, memory demand, and energy consumption during training' -> sys.gpu-architecture, sys.power-energy-cooling",
 "KOK.fail": "Meta (Kokolis et al.): 'large jobs are most vulnerable to failures'; a fitted model projects mean time to failure by GPU scale -> sys.checkpoint-restart, agents.rollout-infrastructure",
 "FW.proc": "FineWeb: text extracted from Common Crawl WARC files with trafilatura; MinHash deduplication 'scales efficiently to many CPU nodes'; classifying 15T tokens took 6,000 H100 GPU hours -> data.distributed-processing",
 "FW.warc": "FineWeb: 'WARC (Web ARChive format) files contain the raw data from the crawl, including the full page HTML and request metadata' -> data.acquisition-text-extraction",
 "DSI.three": "DeepSeek hardware reflections: current hardware is limited by 'memory capacity, computational efficiency, and interconnection bandwidth' -> sys.memory-capacity-bandwidth, sys.interconnect-topology",
 "DSI.moe": "DeepSeek hardware reflections: MoE chosen 'for optimized computation-communication trade-offs' -> sys.expert-parallelism",
 "SWEB.workers": "SWE-bench harness: 'Use fewer than min(0.75 * os.cpu_count(), 24) workers'; at least 120 GB of disk -> se.build-ci-reproducibility, pt.rl-environments",
 "SWEB.layers": "SWE-bench builds base, ~60 environment and per-instance Docker images -> cs.systems.containers-sandboxing, se.build-ci-reproducibility",
 "SUB.ctx": "Claude Code: 'Each subagent runs in its own context window'; 'isolation: worktree' gives a subagent 'an isolated copy of the repository' -> agents.multi-agent-orchestration",
}
def U(*keys):
    out = []
    for k in keys:
        t, y, u = S[k.split(".")[0]]
        out.append({"claim": C[k], "title": t, "year": y, "url": u, "tag": "fetched"})
    return out

DIS = "https://diveintosystems.org/book/"
OSTEP = "https://pages.cs.wisc.edu/~remzi/OSTEP/"
OS2 = "https://openstax.org/books/university-physics-volume-2/pages/"
OSC = "https://openstax.org/books/college-physics-2e/pages/"
MIF = "https://www.mathsisfun.com/"
ALG = "https://en.algorithmica.org/hpc/"

nodes, edges = [], []
def atom(id, name, definition, necessity, used, check, learn, hours, pre, status="stable-foundation", note="", kind="atom"):
    nodes.append({"id": id, "name": name, "kind": kind, "definition": definition, "necessity": necessity,
                  "used_in": used, "competence_check": check,
                  "learn_from": [{"title": t, "url": u} for t, u in learn], "hours": hours,
                  "status": status, "status_note": note})
    for p in pre:
        pid, reason = p.split(" | ", 1)
        edges.append([pid, id, reason])
def feed(src, leaf, reason):
    edges.append([src, leaf, reason])

# =================================================================== shared atoms
atom("cs.systems.bytes-and-hex", "Bits, bytes, hexadecimal and KB/MB/GB",
     "A byte is 8 bits; hexadecimal writes a byte as two digits; sizes are counted in kilo-, mega-, giga- and terabytes.",
     "cs.systems.machine-level-programming: a stack/heap drawing is a list of byte addresses written in hex. cs.systems.memory-hierarchy: 'read N GB' cannot be estimated without the size units.",
     U("ERD.kv", "L3.ckpt"),
     "You can convert 0x2F to decimal and binary, and say how many bytes 80 GB is and how many 360 KB items fit in it.",
     [("Dive into Systems 4.1 Number Bases and Unsigned Integers", DIS + "C4-Binary/bases.html"), ("Maths Is Fun: Hexadecimals", MIF + "hexadecimals.html")],
     2, ["elem.binary-numbers | a byte is eight binary digits", "elem.powers-and-roots | 2^8 values per byte; 16^k place values; 10^9 bytes per GB",
         "elem.counting-and-place-value | hexadecimal is place value in base 16"])
atom("phys.units-prefixes-and-rates", "Unit prefixes and rates (amount per second)",
     "A rate is an amount divided by a time (bytes per second, joules per second); prefixes kilo, mega, giga, tera and milli, micro, nano scale a unit by powers of 1000; converting means multiplying by ratios equal to one.",
     "phys.electric-power-heat: its check converts watts x days into MWh. cs.systems.memory-hierarchy: its check divides GB by GB/s. Neither can be done without unit conversion and the idea of a rate.",
     U("ERD.bw", "EPOCH.pow"),
     "You can convert 700 W x 54 days into kWh and 3.3 TB/s into GB per millisecond, showing the conversion factors.",
     [("OpenStax College Physics 2e, 1.2 Physical Quantities and Units", OSC + "1-2-physical-quantities-and-units"), ("Maths Is Fun: unit conversion method", MIF + "measure/unit-conversion-method.html"), ("Maths Is Fun: Metric Numbers (prefixes)", MIF + "metric-numbers.html")],
     2, ["elem.measuring-with-units | a rate has a unit made of two units", "elem.fractions-ratios-percentages | a rate is a ratio; conversion factors are ratios equal to one",
         "elem.powers-and-roots | prefixes are powers of ten", "elem.estimation-and-orders-of-magnitude | checking a conversion by size"])
atom("cs.systems.bandwidth-latency-transfer-time", "Bandwidth, latency and transfer time",
     "Moving data costs a fixed start-up delay (latency) plus size divided by bandwidth; small transfers are latency-bound, large ones bandwidth-bound.",
     "cs.systems.memory-hierarchy: 'estimate time to read N GB at a given bandwidth' is this formula. cs.systems.networking: the cost of a request or message over a link is the same formula (its dependants sys.collective-communication and sys.interconnect-topology use it directly).",
     U("ERD.bw", "ERD.lat", "DS3.link"),
     "You can compute the time to move 80 GB at 3.3 TB/s and at 50 GB/s, and say for a 1 KB message with 7 microseconds of latency which term dominates.",
     [("Dive into Deep Learning, Hardware: The Memory Hierarchy, Bandwidth and Latency", "https://d2l.ai/chapter_computational-performance/hardware.html"), ("Algorithmica HPC: Memory Bandwidth", ALG + "cpu-cache/bandwidth/")],
     1.5, ["phys.units-prefixes-and-rates | bandwidth is a rate; latency is in micro- or milliseconds", "cs.systems.bytes-and-hex | sizes in bytes and GB",
           "elem.solving-simple-equations | time = latency + size / bandwidth, solved for any one term"])
feed("cs.systems.bandwidth-latency-transfer-time", "cs.systems.memory-hierarchy", "the check's time-to-read estimate is size / bandwidth")
feed("cs.systems.bandwidth-latency-transfer-time", "cs.systems.networking", "a link's cost is latency plus bytes over bandwidth")
feed("cs.systems.bytes-and-hex", "cs.systems.memory-hierarchy", "tier sizes are stated in bytes")

# =================================================================== computer organisation
P = "cs.systems.org."
atom(P + "logic-gates", "Logic gates and truth tables",
     "AND, OR, NOT and XOR take bits in and give one bit out according to a fixed table; any rule on bits can be built by wiring gates together.",
     "cs.systems.computer-organisation: 'describe how an adder is built' means naming its gates; without gates there is nothing to build from.",
     U("DS3.fp8", "NVFP4.tc"),
     "You can fill in the truth table of a circuit of five gates and build XOR from AND, OR and NOT.",
     [("Crash Course Computer Science #3: Boolean Logic & Logic Gates", "https://www.youtube.com/watch?v=gI-qXk7XojA"), ("Dive into Systems 5.3 Logic Gates", DIS + "C5-Arch/gates.html"), ("nand2tetris Project 1: Boolean Logic", "https://www.nand2tetris.org/project01")],
     2, ["elem.if-then-logic | a gate is an if-then rule on two inputs", "elem.binary-numbers | inputs and outputs are 0 or 1", "elem.reading-graphs-and-tables | a truth table is a table"])
atom(P + "transistor-as-switch", "The transistor as a voltage-controlled switch (CMOS)",
     "A transistor connects or disconnects two wires depending on the voltage at a third; pairs of them pull a gate's output wire up to the supply voltage or down to zero, and that output wire behaves as a small capacitor.",
     "cs.systems.computer-organisation: 'why dynamic power scales with V^2 f' is a statement about charging and discharging gate outputs through transistors.",
     U("L3.dvfs", "NVFP4.energy"),
     "You can draw a CMOS inverter from two switches and say which one conducts for input 0 and for input 1.",
     [("MIT 6.004 Computation Structures: CMOS lecture", "https://computationstructures.org/lectures/cmos/cmos.html"), ("Veritasium: How Does a Transistor Work?", "https://www.youtube.com/watch?v=IcrBqCFLHIY")],
     2, ["phys.voltage-current-resistance | the switch is opened by a voltage and passes a current", P + "logic-gates | gates are what the switches implement"])
atom(P + "binary-addition-carry", "Adding binary numbers with carries",
     "Binary numbers are added column by column from the right; each column adds two bits and a carry and passes a carry on.",
     "cs.systems.computer-organisation: an adder circuit is this pencil-and-paper procedure, one column per stage.",
     U("DS3.fp8"),
     "You can add 1011 and 0110 by hand, showing each carry, and check the result in decimal.",
     [("Dive into Systems ch. 4, Binary Integer Arithmetic: Addition", DIS + "C4-Binary/arithmetic_addition.html"), ("Maths Is Fun: Binary Number System", MIF + "binary-number-system.html")],
     1, ["elem.binary-numbers | the numbers being added", "elem.addition-subtraction | column addition with carrying"])
atom(P + "adder-circuit", "Half adder, full adder and ripple-carry adder",
     "A full adder turns two bits and a carry-in into a sum bit and a carry-out using XOR, AND and OR; chaining n of them adds two n-bit numbers.",
     "cs.systems.computer-organisation: the check asks directly how an adder is built.",
     U("DS3.fp8", "NVFP4.tc"),
     "You can draw a full adder from gates and chain four of them to add two 4-bit numbers, tracing one example through.",
     [("Crash Course Computer Science #5: How Computers Calculate - the ALU", "https://www.youtube.com/watch?v=1I5ZMmrOfnA"), ("Dive into Systems ch. 5, Circuits: Arithmetic and Logic Circuits", DIS + "C5-Arch/arithlogiccircs.html"), ("nand2tetris Project 2: Boolean Arithmetic", "https://www.nand2tetris.org/project02")],
     2.5, [P + "logic-gates | the parts", P + "binary-addition-carry | the procedure the circuit carries out"])
atom(P + "shift-and-add-multiplication", "Binary multiplication as shift and add",
     "Multiplying in binary is long multiplication with digits 0 and 1: for each 1 bit of one number, add a shifted copy of the other.",
     "cs.systems.computer-organisation: a multiply-accumulate unit's multiplier is an array of adders summing shifted copies; without this the unit cannot be described.",
     U("NVFP4.tc"),
     "You can multiply 1101 by 101 by hand as shifted additions and count how many adders a 4x4-bit multiplier needs.",
     [("Dive into Systems ch. 4, Binary Integer Arithmetic: Multiplication and Division", DIS + "C4-Binary/arithmetic_mult_div.html")],
     1, [P + "binary-addition-carry | the partial products are added in binary", "elem.multiplication-division | long multiplication"])
atom(P + "registers-and-clock", "Registers, the clock and clock frequency",
     "A register stores bits between steps using gates that feed back on themselves; a clock signal ticks so that all registers update together, and the clock frequency is the number of ticks per second.",
     "cs.systems.computer-organisation: the accumulator of a multiply-accumulate unit is a register, and the f in V^2 f is the clock frequency.",
     U("DS3.fp8", "L3.dvfs"),
     "You can explain what a 4-bit register holds before and after a clock tick and how many ticks a 3 GHz clock makes in a millisecond.",
     [("Crash Course Computer Science #6: Registers and RAM", "https://www.youtube.com/watch?v=fpnE6UAfbtU"), ("Dive into Systems ch. 5, Circuits: Storage Circuits", DIS + "C5-Arch/storagecircs.html"), ("nand2tetris Project 3: Memory", "https://www.nand2tetris.org/project03")],
     2.5, [P + "logic-gates | a latch is gates with feedback", "phys.frequency-and-period | clock frequency and cycle time"])
atom(P + "multiply-accumulate-unit", "The multiply-accumulate (MAC) unit",
     "A multiplier feeding an adder whose result is kept in an accumulator register: acc = acc + a x b each step. A dot product is a run of such steps, and the accumulator's width limits its precision.",
     "cs.systems.computer-organisation: the check asks how a multiply-accumulate unit is built.",
     U("DS3.fp8", "NVFP4.tc"),
     "You can draw a MAC unit from a multiplier, an adder and a register, run a 3-term dot product through it, and say what goes wrong if the accumulator is too narrow.",
     [("Wikipedia: Multiply-accumulate operation", "https://en.wikipedia.org/wiki/Multiply%E2%80%93accumulate_operation"), ("Dive into Deep Learning, Hardware: The GPU, Tensor Cores and Number Formats", "https://d2l.ai/chapter_computational-performance/hardware.html")],
     2, [P + "adder-circuit | the accumulate step", P + "shift-and-add-multiplication | the multiply step", P + "registers-and-clock | the accumulator holds the running sum between ticks"])
atom(P + "fetch-decode-execute", "The fetch-decode-execute cycle",
     "A processor repeats: fetch the instruction the program counter points to, decode it, execute it on registers through the arithmetic unit, and advance the program counter.",
     "cs.systems.computer-organisation: 'how a processor executes instructions' (the node's definition) is this cycle; the check's arithmetic units are only reachable through it.",
     U("DS3.sm"),
     "You can step a five-instruction program (load, add, store, jump) through a toy processor by hand, writing the registers after each step.",
     [("Crash Course Computer Science #7: The Central Processing Unit", "https://www.youtube.com/watch?v=FZGugFqdr60"), ("Dive into Systems 5.6 The Processor's Execution of Program Instructions", DIS + "C5-Arch/instrexec.html"), ("nand2tetris Project 5: Computer Architecture", "https://www.nand2tetris.org/project05")],
     3, [P + "registers-and-clock | instructions read and write registers, one step per tick", P + "adder-circuit | the arithmetic unit that executes", "elem.step-by-step-instructions | a program is a list of steps"])
atom(P + "simd-vector-lanes", "SIMD: one instruction on many data lanes",
     "A vector instruction applies the same operation to several numbers held side by side in a wide register; a GPU extends this to many threads running the same instruction (SIMT).",
     "cs.systems.computer-organisation: SIMD is in the node's definition and is the link its dependant sys.gpu-architecture relies on ('SIMD lanes').",
     U("DS3.sm", "NVFP4.tc"),
     "You can rewrite a loop adding two 8-element arrays as two 4-lane vector additions and state the speed-up limit.",
     [("Algorithmica HPC: SIMD Parallelism", ALG + "simd/"), ("Wikipedia: Single instruction, multiple threads", "https://en.wikipedia.org/wiki/Single_instruction,_multiple_threads")],
     2, [P + "fetch-decode-execute | a vector instruction is one instruction in the stream", P + "registers-and-clock | lanes are slices of a wide register"])
atom("phys.frequency-and-period", "Frequency and period",
     "Frequency is how many times something repeats per second (hertz); the period is the time of one repeat; each is one divided by the other.",
     "cs.systems.computer-organisation: the f in 'power scales with V^2 f' is a frequency; cs.systems.org.registers-and-clock cannot define clock speed without it.",
     U("L3.dvfs"),
     "You can convert 2.5 GHz to a period in nanoseconds and back.",
     [("OpenStax College Physics 2e, 16.2 Period and Frequency in Oscillations", OSC + "16-2-period-and-frequency-in-oscillations")],
     1, ["phys.units-prefixes-and-rates | hertz is a rate; giga and nano prefixes", "elem.fractions-ratios-percentages | period = 1 / frequency"])
atom("phys.capacitor-energy", "Capacitors and the energy to charge them",
     "A capacitor stores charge in proportion to voltage (Q = CV); charging it to voltage V from a supply draws energy C V^2, half stored and half lost as heat, and the stored half is lost on discharge.",
     "cs.systems.computer-organisation: the V^2 in dynamic power comes from this energy; it cannot be explained otherwise.",
     U("L3.dvfs"),
     "You can compute the energy drawn to charge 1 fF to 0.8 V and show that halving the voltage quarters it.",
     [("OpenStax University Physics vol. 2, 8.1 Capacitors and Capacitance", OS2 + "8-1-capacitors-and-capacitance"), ("OpenStax University Physics vol. 2, 8.3 Energy Stored in a Capacitor", OS2 + "8-3-energy-stored-in-a-capacitor")],
     2.5, ["phys.voltage-current-resistance | charge, voltage and the current that charges", "phys.energy-and-conservation | energy drawn = energy stored + heat",
           "elem.powers-and-roots | the square in C V^2"])
atom(P + "dynamic-switching-power", "Dynamic switching power: P = a C V^2 f",
     "Each time a gate output switches, energy of order C V^2 is turned into heat; with a fraction a of gates switching f times a second, power is a C V^2 f. Lowering voltage also lowers the highest usable frequency, which is why chips trade speed for power (DVFS).",
     "cs.systems.computer-organisation: the check asks why dynamic power scales with V^2 f.",
     U("L3.dvfs", "L3.swing", "NVFP4.energy"),
     "You can derive P = a C V^2 f from the energy of one switching event and compute the saving from running at 90% voltage and 90% frequency.",
     [("Wikipedia: Processor power dissipation (dynamic power)", "https://en.wikipedia.org/wiki/Processor_power_dissipation"), ("Wikipedia: Dynamic frequency scaling", "https://en.wikipedia.org/wiki/Dynamic_frequency_scaling"), ("Dive into Deep Learning, Hardware: Compute and Memory Bandwidth, Energy per Operation", "https://d2l.ai/chapter_computational-performance/hardware.html")],
     2, ["phys.capacitor-energy | energy per switching event", P + "transistor-as-switch | what is being charged and discharged", "phys.frequency-and-period | events per second",
         "phys.energy-power-time | power is energy per second", "elem.variables-and-expressions | reading a formula with four letters"])
for a, r in [("adder-circuit", "the check: how an adder is built"), ("multiply-accumulate-unit", "the check: how a MAC unit is built"),
             ("dynamic-switching-power", "the check: why power scales with V^2 f"), ("fetch-decode-execute", "how a processor executes instructions"),
             ("simd-vector-lanes", "SIMD is part of the node's definition"), ("registers-and-clock", "registers and clock frequency are part of the node's definition")]:
    feed(P + a, "cs.systems.computer-organisation", r)

# =================================================================== physics
atom("phys.voltage-current-resistance", "Voltage, current and resistance",
     "Current is charge flowing per second (amperes); voltage is the push per unit charge (volts); resistance is how much a part resists flow, with V = I R.",
     "phys.electric-power-heat: P = V x I is meaningless without V and I.",
     U("L3.power"),
     "You can find the current through a 12 ohm resistor on a 6 V battery and say what happens to it if the voltage doubles.",
     [("OpenStax University Physics vol. 2, 9.1 Electrical Current", OS2 + "9-1-electrical-current"), ("OpenStax University Physics vol. 2, 9.4 Ohm's Law", OS2 + "9-4-ohms-law")],
     2.5, ["elem.simple-electric-circuit | the loop in which current flows", "phys.units-prefixes-and-rates | current is charge per second", "elem.solving-simple-equations | V = I R solved for any one of the three"])
atom("phys.energy-and-conservation", "Energy and its conservation",
     "Energy is a measured quantity (joules) that changes form (electrical, heat, motion) but whose total stays the same.",
     "phys.electric-power-heat: 'all electrical power becomes heat to remove' is conservation of energy applied to a chip.",
     U("L3.power", "EPOCH.pow"),
     "You can track where 100 J of electrical energy goes in a heater and in a lamp and show the forms add up to 100 J.",
     [("OpenStax College Physics 2e, 7.6 Conservation of Energy", OSC + "7-6-conservation-of-energy")],
     2, ["elem.measuring-with-units | the joule is a unit", "elem.addition-subtraction | the forms add up to the total"])
atom("phys.energy-power-time", "Power as energy per time; Wh, kWh, MWh",
     "Power is energy per second (1 W = 1 J/s), so energy = power x time; a kilowatt-hour is 1 kW for one hour (3.6 MJ).",
     "phys.electric-power-heat: the check computes MWh from watts and days.",
     U("L3.power", "EPOCH.pow"),
     "You can compute the energy in MWh used by 16,000 chips at 700 W over 54 days.",
     [("OpenStax College Physics 2e, 7.7 Power", OSC + "7-7-power"), ("OpenStax College Physics 2e, 20.4 Electric Power and Energy", OSC + "20-4-electric-power-and-energy")],
     1.5, ["phys.energy-and-conservation | what is being counted", "phys.units-prefixes-and-rates | watts are a rate; hours and days to seconds; kilo and mega",
           "elem.multiplication-division | energy = power x time"])
atom("phys.electric-power-vi", "Electric power: P = V x I",
     "The power delivered to a part is the voltage across it times the current through it; with Ohm's law, P = I^2 R = V^2 / R.",
     "phys.electric-power-heat: it is the first formula in the node's definition, needed to go from a chip's supply voltage and current to its watts.",
     U("L3.power"),
     "You can find the current drawn by a 700 W chip at 0.8 V and by a 120 kW rack at 400 V.",
     [("OpenStax University Physics vol. 2, 9.5 Electrical Energy and Power", OS2 + "9-5-electrical-energy-and-power")],
     1.5, ["phys.voltage-current-resistance | V and I", "phys.energy-power-time | what a watt is", "elem.multiplication-division | P = V x I"])
atom("phys.joule-heating", "Electrical power dissipated becomes heat",
     "A chip stores no energy and does no mechanical work, so the electrical power it draws leaves as heat at the same rate.",
     "phys.electric-power-heat: the check's 'heat to remove' equals the electrical power only because of this.",
     U("L3.dvfs", "EPOCH.pow"),
     "You can state the heat output in watts of a rack drawing 120 kW and justify the answer in one sentence.",
     [("OpenStax University Physics vol. 2, 9.5 Electrical Energy and Power", OS2 + "9-5-electrical-energy-and-power")],
     1, ["phys.energy-and-conservation | energy in equals heat out", "phys.electric-power-vi | the power going in"])
atom("phys.temperature-and-specific-heat", "Temperature and specific heat",
     "Heating a mass m by a temperature rise dT takes energy Q = m c dT, where c (specific heat) depends on the material; water's c is about four times air's per kilogram.",
     "phys.electric-power-heat: 'heat that must be carried away' is quantified by how much a coolant warms per joule.",
     U("L3.dvfs"),
     "You can compute the energy needed to warm 2 kg of water by 10 degrees C.",
     [("OpenStax University Physics vol. 2, 1.4 Heat Transfer, Specific Heat, and Calorimetry", OS2 + "1-4-heat-transfer-specific-heat-and-calorimetry"), ("OpenStax College Physics 2e, 14.2 Temperature Change and Heat Capacity", OSC + "14-2-temperature-change-and-heat-capacity")],
     2, ["elem.temperature-and-heat | temperature and heat flow", "phys.energy-and-conservation | heat is energy", "elem.variables-and-expressions | Q = m c dT"])
atom("phys.heat-removal-by-coolant-flow", "Carrying heat away with a coolant flow",
     "A coolant flowing at a mass rate carries away power = flow rate x c x temperature rise; this sets how much air or water a given heat load needs.",
     "phys.electric-power-heat: the check asks for the heat to remove; this turns it into a coolant requirement and explains why dense racks are liquid cooled.",
     U("L3.dvfs", "EPOCH.pow"),
     "You can compute the water flow in litres per second that removes 1 MW with a 10 degree C rise.",
     [("OpenStax University Physics vol. 2, 1.4 Heat Transfer, Specific Heat, and Calorimetry", OS2 + "1-4-heat-transfer-specific-heat-and-calorimetry")],
     1.5, ["phys.temperature-and-specific-heat | energy per kilogram per degree", "phys.joule-heating | the heat load", "phys.units-prefixes-and-rates | flow is kilograms per second",
           "elem.solving-simple-equations | solving power = flow x c x dT for flow"])
atom("phys.facility-overhead-pue", "Rated chip power and facility overhead (TDP, PUE)",
     "TDP is the heat a chip is designed to give off at full load; a site also powers other server parts, cooling and power conversion, so total power = chip power x overhead factors. PUE is facility power divided by IT power.",
     "phys.electric-power-heat: the check starts 'from per-chip TDP and an overhead factor'.",
     U("L3.power", "EPOCH.pow"),
     "You can go from 16,000 chips at 700 W, a server overhead of 1.5 and a PUE of 1.1 to total megawatts.",
     [("Wikipedia: Power usage effectiveness", "https://en.wikipedia.org/wiki/Power_usage_effectiveness"), ("Google Data Centers: Efficiency (how PUE is measured)", "https://datacenters.google/efficiency/"), ("Wikipedia: Thermal design power", "https://en.wikipedia.org/wiki/Thermal_design_power")],
     1, ["phys.energy-power-time | watts and megawatts", "elem.fractions-ratios-percentages | PUE is a ratio", "elem.multiplication-division | chips x watts x factors"],
     status="current", note="PUE is the reporting standard; what counts as IT power for AI servers is not uniform across operators.")
for a, r in [("phys.electric-power-vi", "P = V x I"), ("phys.energy-power-time", "energy = power x time, in MWh"), ("phys.joule-heating", "all electrical power becomes heat"),
             ("phys.heat-removal-by-coolant-flow", "the heat must be carried away"), ("phys.facility-overhead-pue", "per-chip TDP and the overhead factor in the check")]:
    feed(a, "phys.electric-power-heat", r)

# =================================================================== machine-level programming
P = "cs.systems.mlp."
atom(P + "memory-addresses", "Memory as a numbered row of bytes",
     "A program's memory is a long row of bytes, each with a number (its address); a value occupies one or more neighbouring bytes.",
     "cs.systems.machine-level-programming: a stack-and-heap drawing is boxes at addresses; pointers, arrays and frames are all defined on this picture.",
     U("ASAN.list", "ERD.kv"),
     "You can draw 16 bytes of memory with hex addresses and place a 4-byte and an 8-byte value in it.",
     [("Dive into Systems 2.1 Parts of Program Memory and Scope", DIS + "C2-C_depth/scope_memory.html")],
     1, ["cs.systems.bytes-and-hex | addresses and contents are written in hex bytes", "elem.counting-and-place-value | an address is a position in a row"])
atom(P + "c-variables-types-sizes", "C variables, types and their sizes",
     "A C variable is a named box of a fixed number of bytes set by its type (char 1, int 4, double 8, a pointer 8 on common machines); the compiler turns names into addresses.",
     "cs.systems.machine-level-programming: drawing a C program's memory needs the size and place of each variable.",
     U("ASAN.list"),
     "You can compile and run a C program that prints sizeof for five types and predict the output.",
     [("Beej's Guide to C Programming, ch. 3 Variables and Statements", "https://beej.us/guide/bgc/html/split/variables-and-statements.html"), ("Dive into Systems 1.1 Getting Started Programming in C", DIS + "C1-C_intro/getting_started.html")],
     2.5, [P + "memory-addresses | a variable is bytes at an address", "elem.variables-and-expressions | named values and expressions", "elem.step-by-step-instructions | statements run in order"])
atom(P + "c-functions-and-control-flow", "C functions, parameters and control flow",
     "C code is functions that take copies of their arguments, run if/while/for statements, and return one value to the caller.",
     "cs.systems.machine-level-programming: the 'small C program at a given line' in the check is function calls; each call creates the stack frame to be drawn.",
     U("ASAN.list"),
     "You can write a C function with a loop and a condition, call it from main, and say which variables exist while it runs.",
     [("Beej's Guide to C Programming, ch. 4 Functions", "https://beej.us/guide/bgc/html/split/functions.html"), ("Dive into Systems 1.4 Functions", DIS + "C1-C_intro/functions.html")],
     2.5, [P + "c-variables-types-sizes | parameters and locals are variables", "elem.if-then-logic | if and loop conditions", "elem.functions-as-rules | a function maps inputs to an output"])
atom(P + "pointers", "Pointers: variables that hold addresses",
     "A pointer is a variable whose value is the address of another; &x gives x's address and *p reads or writes the bytes p points to.",
     "cs.systems.machine-level-programming: the check's drawing has arrows from pointers to stack and heap boxes; both errors it names are pointer errors.",
     U("ASAN.list", "MYTH.mem"),
     "You can trace a ten-line C program with two pointers, drawing every box and arrow after each line.",
     [("Beej's Guide to C Programming, ch. 5 Pointers", "https://beej.us/guide/bgc/html/split/pointers.html"), ("Dive into Systems 2.2 C's Pointer Variables", DIS + "C2-C_depth/pointers.html")],
     3, [P + "memory-addresses | what a pointer's value is", P + "c-variables-types-sizes | a pointer is a variable with a size and a pointed-to type"])
atom(P + "arrays-and-pointer-arithmetic", "Arrays and pointer arithmetic",
     "An array is equal-sized elements side by side; a[i] is the element at address a + i x element size, and C computes that address without checking that i is in range.",
     "cs.systems.machine-level-programming: 'an out-of-bounds write' in the check is an index outside an array; it cannot be explained without how a[i] becomes an address.",
     U("ASAN.list", "MYTH.mem"),
     "You can compute the address of a[3] for an int array starting at 0x1000 and say which address a[10] touches in an 8-element array.",
     [("Beej's Guide to C Programming, ch. 6 Arrays", "https://beej.us/guide/bgc/html/split/arrays.html"), ("Dive into Systems 2.5 Arrays in C", DIS + "C2-C_depth/arrays.html")],
     2, [P + "pointers | an array name acts as a pointer to its first element", "elem.multiplication-division | index times element size"])
atom(P + "machine-call-and-return", "Call and return at machine level",
     "A call instruction saves where to continue (the return address) and jumps to the function; return jumps back to it. A stack-pointer register marks the top of the stack, which grows on call and shrinks on return.",
     "cs.systems.machine-level-programming: 'how this maps to machine code' is in the node's definition, and a stack frame's saved return address in the check's drawing comes from here.",
     U("ASAN.list", "MYTH.mem"),
     "You can step a call and a return through a toy machine, showing the stack pointer and saved return address at each step.",
     [("Dive into Systems 7.5 Functions in Assembly", DIS + "C7-x86_64/functions.html"), ("Algorithmica HPC: Functions and Recursion", ALG + "architecture/functions/")],
     3, ["cs.systems.org.fetch-decode-execute | call and return are instructions changing the program counter", P + "memory-addresses | the stack is a region of memory",
         P + "c-functions-and-control-flow | what is being called"])
atom(P + "call-stack-frames", "The call stack and stack frames",
     "Each running function call owns a frame on the stack holding its parameters, local variables and return address; frames are pushed on call and popped on return, last in first out.",
     "cs.systems.machine-level-programming: 'draw the stack ... at a given line' is drawing these frames.",
     U("ASAN.list", "MYTH.mem"),
     "You can draw the stack of a program three calls deep, and show which boxes vanish when the innermost call returns.",
     [("Dive into Systems 2.1 Parts of Program Memory and Scope", DIS + "C2-C_depth/scope_memory.html"), ("learncpp: The stack and the heap", "https://www.learncpp.com/cpp-tutorial/the-stack-and-the-heap/")],
     2, [P + "machine-call-and-return | push on call, pop on return", P + "c-functions-and-control-flow | locals and parameters live in the frame"])
atom(P + "heap-malloc-free", "The heap: malloc and free",
     "malloc hands out a block of bytes that stays valid until the program calls free on it, independent of which function is running; the program keeps only a pointer to it.",
     "cs.systems.machine-level-programming: 'draw the ... heap' and 'use-after-free' in the check both need allocation and release.",
     U("ASAN.list", "MYTH.mem"),
     "You can write a C program that allocates an array of n ints, fills it, frees it, and draw stack and heap before and after free.",
     [("Dive into Systems 2.4 Dynamic Memory Allocation", DIS + "C2-C_depth/dynamic_memory.html"), ("Beej's Guide to C Programming, ch. 12 Manual Memory Allocation", "https://beej.us/guide/bgc/html/split/manual-memory-allocation.html")],
     2.5, [P + "pointers | malloc returns a pointer", P + "arrays-and-pointer-arithmetic | heap blocks are used as arrays"])
atom(P + "object-lifetime-dangling-pointers", "Object lifetime and dangling pointers (use-after-free)",
     "Every object is valid only for a span: a local until its function returns, a heap block until free. A pointer that outlives its object still holds the address, and using it reads or changes whatever is there now.",
     "cs.systems.machine-level-programming: the check asks what a use-after-free does to the stack-and-heap picture.",
     U("ASAN.list", "MYTH.mem", "MYTH.asan"),
     "You can mark, in a 15-line C program, the line where each pointer becomes dangling and describe what a sanitizer would report.",
     [("Dive into Systems 3.3 Debugging Memory with Valgrind", DIS + "C3-C_debug/valgrind.html"), ("AddressSanitizer, Clang documentation", "https://clang.llvm.org/docs/AddressSanitizer.html")],
     2, [P + "heap-malloc-free | lifetime of a heap block", P + "call-stack-frames | lifetime of a local variable"])
atom(P + "out-of-bounds-access", "Out-of-bounds reads and writes",
     "An index outside an array reaches the neighbouring bytes: other variables, bookkeeping of the frame or of the heap. A write there silently changes them.",
     "cs.systems.machine-level-programming: the check asks what an out-of-bounds write does to the stack-and-heap picture.",
     U("ASAN.list", "MYTH.mem", "MYTH.asan"),
     "You can show on a stack drawing which neighbouring boxes change when a loop writes two elements past the end of a local array, and name the sanitizer report.",
     [("Dive into Systems 7.10 Real World: Buffer Overflow", DIS + "C7-x86_64/buffer_overflow.html"), ("AddressSanitizer, Clang documentation", "https://clang.llvm.org/docs/AddressSanitizer.html")],
     2, [P + "arrays-and-pointer-arithmetic | how an index becomes an address", P + "call-stack-frames | what lies next to a local array", P + "heap-malloc-free | what lies next to a heap block"])
atom(P + "undefined-behaviour", "Undefined behaviour in C",
     "For some operations (out-of-range access, use after free, signed overflow, uninitialised reads) the C standard promises nothing, so the same program may crash, appear to work or change with the compiler.",
     "cs.systems.machine-level-programming: undefined behaviour is in the node's definition; it is why the check's errors have no fixed result and need tools to detect.",
     U("ASAN.list", "MYTH.asan"),
     "You can list four kinds of undefined behaviour and explain why 'it ran fine on my machine' does not show a program is correct.",
     [("cppreference: Undefined behavior (C)", "https://en.cppreference.com/w/c/language/behavior"), ("LLVM blog: What Every C Programmer Should Know About Undefined Behavior #1/3", "https://blog.llvm.org/2011/05/what-every-c-programmer-should-know.html")],
     2, [P + "out-of-bounds-access | a main instance", P + "object-lifetime-dangling-pointers | a main instance"])
for a, r in [("call-stack-frames", "the stack half of the drawing"), ("heap-malloc-free", "the heap half of the drawing"), ("pointers", "the arrows in the drawing"),
             ("out-of-bounds-access", "the check: what an out-of-bounds write does"), ("object-lifetime-dangling-pointers", "the check: what a use-after-free does"),
             ("undefined-behaviour", "part of the node's definition"), ("machine-call-and-return", "how C maps to machine code")]:
    feed(P + a, "cs.systems.machine-level-programming", r)

# =================================================================== memory hierarchy
P = "cs.systems.mem."
atom(P + "storage-tiers", "Storage tiers: size against speed",
     "A computer keeps data in tiers (registers, caches, main memory, SSD, network storage); each step down is roughly ten to a thousand times larger and slower.",
     "cs.systems.memory-hierarchy: the node is defined as these tiers; the blocked-multiply explanation compares two of them.",
     U("ERD.bw", "DSI.three", "L3.ckpt"),
     "You can order six tiers by size and by access time, giving each an order of magnitude.",
     [("Dive into Systems 11.1 The Memory Hierarchy", DIS + "C11-MemHierarchy/mem_hierarchy.html"), ("Algorithmica HPC: Memory Hierarchy", ALG + "external-memory/hierarchy/"), ("Dive into Deep Learning, Hardware: The Memory Hierarchy", "https://d2l.ai/chapter_computational-performance/hardware.html")],
     1.5, ["cs.systems.bytes-and-hex | tier sizes", "phys.units-prefixes-and-rates | nanoseconds to milliseconds", "elem.reading-graphs-and-tables | the tiers are read from a table",
           "elem.estimation-and-orders-of-magnitude | each tier differs by powers of ten"])
atom(P + "locality-of-reference", "Locality of reference",
     "Programs tend to reuse what they used recently (temporal locality) and to use what sits next to it (spatial locality).",
     "cs.systems.memory-hierarchy: locality is in the definition and is the property blocking increases; without it 'why blocked is faster' has no answer.",
     U("FA.tile"),
     "You can label each variable and array access in a short loop as temporal locality, spatial locality or neither.",
     [("Dive into Systems 11.3 Locality", DIS + "C11-MemHierarchy/locality.html"), ("Algorithmica HPC: Spatial and Temporal Locality", ALG + "external-memory/locality/")],
     1, ["cs.systems.mlp.memory-addresses | 'next to' means neighbouring addresses", "elem.patterns-and-sequences | an access pattern is a sequence of addresses"])
atom(P + "array-layout-row-major", "How a 2D array is laid out in memory",
     "A matrix is stored as one long row of numbers, row after row, so element (i, j) is at position i x columns + j: walking along a row touches neighbours, walking down a column jumps.",
     "cs.systems.memory-hierarchy: the naive matrix multiply is slow because one of its matrices is walked by column; that needs the layout.",
     U("FA.tile"),
     "You can give the position of element (2, 3) in a 4x5 matrix and list the positions touched when reading column 1.",
     [("Dive into Systems 2.5 Arrays in C (two-dimensional arrays)", DIS + "C2-C_depth/arrays.html"), ("Algorithmica HPC: Matrix Multiplication", ALG + "algorithms/matmul/")],
     1, ["cs.systems.mlp.arrays-and-pointer-arithmetic | index to address", "elem.coordinate-plane | (row, column) pairs", "elem.multiplication-division | i x columns + j"])
atom(P + "cache-lines-hits-misses", "CPU caches: lines, hits and misses",
     "A cache keeps recently used blocks (lines, typically 64 bytes) of memory in a small fast store; an access to a present line is a hit, otherwise a miss that fetches the whole line and evicts another.",
     "cs.systems.memory-hierarchy: 'caching' is in the definition, and the check's speed difference is a difference in miss counts.",
     U("FA.tile", "ERD.kv"),
     "You can count hits and misses for a given sequence of 20 addresses on a tiny cache of four 16-byte lines and compute the average access time.",
     [("Dive into Systems 11.4 CPU Caches", DIS + "C11-MemHierarchy/caching.html"), ("Algorithmica HPC: Cache Lines", ALG + "cpu-cache/cache-lines/")],
     3, [P + "storage-tiers | a cache is a small fast tier in front of a large slow one", P + "locality-of-reference | why keeping recent lines pays",
         "elem.averages | average access time weights hit and miss times", "elem.fractions-ratios-percentages | miss rate"])
atom(P + "loop-order-cache-misses", "Counting cache misses in the matrix-multiply loop",
     "In the three-loop matrix multiply, the order of the loops decides whether each matrix is walked along rows or down columns, and so how many cache misses each inner step costs.",
     "cs.systems.memory-hierarchy: the check compares the naive loop with the blocked one; this is the analysis of the naive loop.",
     U("FA.tile"),
     "You can estimate misses per inner-loop step for the ijk and ikj orders of an n x n multiply when n is much larger than the cache.",
     [("Algorithmica HPC: Matrix Multiplication", ALG + "algorithms/matmul/"), ("MIT 6.172 Lecture 1: Intro and Matrix Multiplication", "https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/resources/lecture-1-intro-and-matrix-multiplication/")],
     2, [P + "cache-lines-hits-misses | what a miss is", P + "array-layout-row-major | rows are contiguous, columns are not",
         "math.linalg.matrix-multiplication | the three-loop algorithm being analysed"])
atom(P + "cache-blocking-tiling", "Cache blocking (tiling)",
     "Split the work into blocks small enough that everything a block touches fits in the fast tier, finish a block before moving on, and each datum is fetched from the slow tier once rather than many times.",
     "cs.systems.memory-hierarchy: the check asks why a blocked matrix multiply is faster.",
     U("FA.tile", "ERD.bw"),
     "You can choose a block size for a given cache size, write the six-loop blocked multiply, and estimate the miss reduction.",
     [("MIT 6.172 Lecture 14: Caching and Cache-Efficient Algorithms", "https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/resources/lecture-14-caching-and-cache-efficient-algorithms/"), ("Algorithmica HPC: Matrix Multiplication (blocking section)", ALG + "algorithms/matmul/")],
     2.5, [P + "loop-order-cache-misses | the cost being reduced", P + "storage-tiers | the block must fit the fast tier"])
for a, r in [("cache-blocking-tiling", "the check: why blocked multiply is faster"), ("storage-tiers", "the node's definition: tiers of size, latency, bandwidth"),
             ("cache-lines-hits-misses", "caching"), ("locality-of-reference", "locality")]:
    feed(P + a, "cs.systems.memory-hierarchy", r)

# =================================================================== networking
P = "cs.systems.net."
atom(P + "packets-and-layering", "Packets and protocol layers",
     "Data crosses a network as small packets, each wrapped in headers added by layers: the application's message inside a transport segment inside an IP packet inside a link frame.",
     "cs.systems.networking: tracing a request means saying what each layer adds and removes.",
     U("L3.net", "DS3.link"),
     "You can draw one HTTP request as nested envelopes (application, TCP, IP, link) and say which device reads which envelope.",
     [("Kurose & Ross, video lectures ch. 1 (1.5 Protocol layers, service models)", "https://gaia.cs.umass.edu/kurose_ross/videos/1/"), ("Beej's Guide to Network Programming: What is a socket? (2.2 layered model)", "https://beej.us/guide/bgnet/html/split/what-is-a-socket.html")],
     2, ["cs.systems.bytes-and-hex | packets and headers are bytes", "elem.step-by-step-instructions | a protocol is an agreed sequence of steps", "elem.sorting-and-grouping | splitting a message into numbered pieces"])
atom(P + "ip-addresses-and-routing", "IP addresses and routing",
     "Every machine on the internet has a numeric address; routers pass each packet one hop closer to its destination using tables keyed by address prefix.",
     "cs.systems.networking: DNS returns an IP address and TCP connects to one; the trace has no destination without it.",
     U("L3.net", "SBX.proxy"),
     "You can read an IPv4 address and a prefix such as 10.2.0.0/16, say whether an address is inside it, and follow a packet through a three-router table.",
     [("Kurose & Ross, video lectures ch. 4 (network layer: data plane)", "https://gaia.cs.umass.edu/kurose_ross/videos/4/"), ("Beej's Guide to Network Programming: IP Addresses", "https://beej.us/guide/bgnet/html/split/ip-addresses-structs-and-data-munging.html")],
     2.5, [P + "packets-and-layering | the IP header carries the addresses", "elem.binary-numbers | an address is 32 or 128 bits and a prefix is its first bits",
           "elem.reading-graphs-and-tables | a routing table is a lookup table"])
atom(P + "tcp-reliable-stream-ports", "TCP: ports, connections and reliable delivery",
     "TCP turns unreliable packets into an ordered stream of bytes between two port numbers: it sets up a connection with a handshake, numbers the bytes, acknowledges them and resends what is lost.",
     "cs.systems.networking: HTTP and TLS run on a TCP connection; the trace's second step is the TCP handshake.",
     U("MCP.http", "DS3.a2a"),
     "You can draw the three-way handshake and show what TCP does when the second of three segments is lost.",
     [("Kurose & Ross, video lectures ch. 3 (transport layer)", "https://gaia.cs.umass.edu/kurose_ross/videos/3/")],
     3, [P + "ip-addresses-and-routing | TCP segments travel in IP packets between addresses", P + "packets-and-layering | TCP is the transport layer",
         "elem.counting-and-place-value | sequence numbers count bytes"])
atom(P + "sockets-client-server", "Sockets and the client-server pattern",
     "A socket is a program's handle on one end of a connection: a server binds a port, listens and accepts; a client connects; both then send and receive bytes.",
     "cs.systems.networking: the check asks for a minimal client and server to be written.",
     U("MCP.http", "SBX.proxy"),
     "You can write a TCP echo server and client in Python and run them in two terminals.",
     [("Python docs: Socket Programming HOWTO", "https://docs.python.org/3/howto/sockets.html"), ("Beej's Guide to Network Programming: Client-Server Background", "https://beej.us/guide/bgnet/html/split/client-server-background.html")],
     3, [P + "tcp-reliable-stream-ports | what a socket gives access to", "cs.systems.os.file-descriptors-redirection | a socket is a file descriptor read and written like a file",
         "cs.programming.python | the language the client and server are written in"])
atom(P + "dns-name-resolution", "DNS: turning names into addresses",
     "A resolver asks a chain of name servers (root, top-level domain, authoritative) for the address behind a name and caches the answer for a stated time.",
     "cs.systems.networking: the check's trace starts 'from DNS lookup'.",
     U("SBX.proxy", "MCP.origin"),
     "You can list the queries made to resolve www.example.org from a cold cache and read the output of a lookup tool.",
     [("How DNS works (comic), episode 1 onward", "https://howdns.works/ep1/"), ("Kurose & Ross, video lectures ch. 2 (2.4 DNS)", "https://gaia.cs.umass.edu/kurose_ross/videos/2/")],
     1.5, [P + "ip-addresses-and-routing | what the lookup returns", P + "packets-and-layering | a query is a small message to a server"])
atom(P + "http-request-response", "HTTP requests and responses",
     "A client sends a method, a path, headers and an optional body; the server answers with a status code, headers and a body. Each exchange stands alone unless a header links it to a session.",
     "cs.systems.networking: the thing being traced in the check is an HTTP request, and a JSON-RPC call over HTTP is a POST.",
     U("MCP.http", "FW.warc", "L3.html"),
     "You can write a GET and a POST request by hand, read the response headers, and say what 200, 301, 404 and 429 ask the client to do.",
     [("MDN: Overview of HTTP", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview"), ("MDN: HTTP messages", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages"), ("MDN: HTTP response status codes", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status")],
     2.5, [P + "tcp-reliable-stream-ports | HTTP is text sent over a TCP connection", P + "dns-name-resolution | the host in a URL is a name",
           "elem.reading-graphs-and-tables | headers are name-value pairs and status codes a lookup table"])
atom(P + "encryption-keys-certificates", "Encryption keys and certificates",
     "A shared secret key scrambles and unscrambles messages; a public/private key pair lets anyone encrypt to, or check a signature from, the holder of the private key; a certificate is a name and public key signed by an authority the client already trusts.",
     "cs.systems.networking: the S in the check's HTTPS; TLS is a recipe built from these parts.",
     U("SBX.proxy", "MCP.origin"),
     "You can explain, with two people and an eavesdropper, how a key pair lets them agree on a shared key, and what a certificate proves and does not prove.",
     [("How HTTPS works (comic): The keys", "https://howhttps.works/the-keys/"), ("How HTTPS works (comic): Certificate Authorities", "https://howhttps.works/certificate-authorities/")],
     2, ["elem.step-by-step-instructions | encrypting and decrypting are recipes with a key", "elem.patterns-and-sequences | a cipher replaces symbols by rule",
         "elem.if-then-logic | accept the name only if the signature chain checks out"])
atom(P + "tls-https", "TLS and HTTPS",
     "Before any HTTP is sent, client and server run a handshake: the server proves its name with a certificate and both derive shared keys; everything after is encrypted and tamper-evident. Outsiders still see the address and, usually, the server name.",
     "cs.systems.networking: the check traces an HTTPS request; the handshake is one of its steps.",
     U("SBX.proxy", "MCP.http"),
     "You can list the steps of a TLS handshake in order and say what a network observer can still learn about the request.",
     [("How HTTPS works (comic): The handshake", "https://howhttps.works/the-handshake/"), ("MDN: Transport Layer Security", "https://developer.mozilla.org/en-US/docs/Web/Security/Transport_Layer_Security")],
     2, [P + "encryption-keys-certificates | the parts of the handshake", P + "tcp-reliable-stream-ports | TLS runs inside a TCP connection", P + "http-request-response | what is being protected"])
atom(P + "json-serialisation", "JSON: writing structured data as text",
     "JSON writes nested data as text using objects (name-value pairs), arrays, strings, numbers, true/false and null, so two programs can exchange it.",
     "cs.systems.networking: the check's JSON-RPC messages are JSON text.",
     U("MCP.rpc"),
     "You can write by hand the JSON for a record with a list inside it, and parse and re-emit it with Python's json module.",
     [("json.org: Introducing JSON", "https://www.json.org/json-en.html"), ("MDN: Working with JSON", "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON"), ("Python docs: json", "https://docs.python.org/3/library/json.html")],
     1, ["elem.sorting-and-grouping | data grouped into named fields and lists", "elem.reading-graphs-and-tables | an object is a small table of names and values"])
atom(P + "json-rpc", "Remote procedure calls with JSON-RPC",
     "A call to a function in another program is sent as a message {method, params, id}; the reply carries the same id with a result or an error. The messages can travel over HTTP or over a pipe.",
     "cs.systems.networking: the check asks for a minimal JSON-RPC client and server.",
     U("MCP.rpc", "MCP.stdio", "MCP.http"),
     "You can write a JSON-RPC 2.0 server exposing add(a, b) and a client that calls it, including the error reply for an unknown method.",
     [("JSON-RPC 2.0 Specification", "https://www.jsonrpc.org/specification"), ("Model Context Protocol specification: Transports", "https://modelcontextprotocol.io/specification/2025-06-18/basic/transports")],
     2.5, [P + "json-serialisation | the message format", P + "http-request-response | one transport: a POST per message", P + "sockets-client-server | the server listens and the client connects",
           "cs.systems.os.pipes | the other transport: standard input and output of a subprocess", "elem.functions-as-rules | a remote call is a function call by message"],
     status="current", note="JSON-RPC 2.0 (2010) is stable; its use as the agent tool wire format dates from 2024.")
atom(P + "proxies-and-egress-filtering", "Proxies and egress filtering",
     "A proxy is a machine in the middle that makes requests on a client's behalf; forcing all outgoing traffic through one lets an operator allow or deny destinations by name.",
     "cs.systems.networking: proxies are in the node's definition; a traced HTTPS request from a sandbox passes through one. Kept because two dependants (agents.sandboxing-and-permissions, cs.systems.containers-sandboxing) rest on it; the check itself can be done on a direct connection.",
     U("SBX.proxy", "MYTH.box"),
     "You can trace an HTTPS request through a forward proxy with an allow-list and say what the proxy can and cannot see.",
     [("MDN: Proxy servers and tunneling", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Proxy_servers_and_tunneling")],
     1.5, [P + "http-request-response | the proxy speaks HTTP (CONNECT)", P + "tls-https | what stays hidden from the proxy", P + "dns-name-resolution | filtering is by domain name"],
     status="current")
for a, r in [("dns-name-resolution", "the trace starts at DNS"), ("tcp-reliable-stream-ports", "TCP/IP"), ("tls-https", "the trace is of an HTTPS request"),
             ("http-request-response", "the request and response"), ("json-rpc", "the check: a JSON-RPC client and server"), ("sockets-client-server", "sockets"),
             ("proxies-and-egress-filtering", "proxies are in the node's definition")]:
    feed(P + a, "cs.systems.networking", r)

# =================================================================== operating systems
P = "cs.systems.os."
atom(P + "files-directories-paths", "Files, directories and paths",
     "Files are named byte sequences kept in a tree of directories; a path names one by listing directories from the root (absolute) or from the current directory (relative).",
     "cs.systems.operating-systems-processes: the shell finds the program to run by path, and the 'cd' in the check changes what relative paths mean.",
     U("SBX.fs", "MINI.bash"),
     "You can resolve ../data/a.txt from a given current directory and draw the tree it walks.",
     [("LinuxCommand.org: Learning the Shell - Navigation", "https://linuxcommand.org/lc3_lts0020.php"), ("MIT Missing Semester: Course overview + the shell", "https://missing.csail.mit.edu/2020/course-shell/")],
     1.5, ["elem.sorting-and-grouping | folders inside folders form a tree", "elem.step-by-step-instructions | a path is followed one step at a time"])
atom(P + "file-permissions-users", "Users and file permissions",
     "Every file has an owner, a group and read/write/execute bits for owner, group and others; every process runs as a user, and the system checks the bits on each access. The root user bypasses them.",
     "cs.systems.operating-systems-processes: 'file systems and permissions' is in the node's definition, and whether a typed command may run at all is the execute bit.",
     U("SBX.fs", "MYTH.box"),
     "You can read rwxr-x--- and say which of three users can read, change or run the file.",
     [("LinuxCommand.org: Learning the Shell - Permissions", "https://linuxcommand.org/lc3_lts0090.php"), ("Dive into Systems 17.7 Viewing and Changing File Permissions", DIS + "Appendix2/chmod.html")],
     1.5, [P + "files-directories-paths | what is being protected", "elem.if-then-logic | allow if the matching bit is set"])
atom(P + "process-abstraction", "The process: a running program",
     "A process is a program in execution with its own memory, registers, open files, current directory, environment and process id; the same program file can run as many processes.",
     "cs.systems.operating-systems-processes: every term in the check (fork, exec, file descriptors, exit status, subprocess) is a property of a process.",
     U("MINI.sub", "MCP.stdio", "COMP.scale"),
     "You can list the processes on a machine, pick one, and name six pieces of state it owns.",
     [("OSTEP ch. 4: The Abstraction: The Process", OSTEP + "cpu-intro.pdf"), ("Dive into Systems 13.2 Processes", DIS + "C13-OS/processes.html")],
     2, ["cs.systems.org.fetch-decode-execute | a process is a program counter and registers working through instructions", "cs.systems.mlp.memory-addresses | each process has its own memory",
         P + "files-directories-paths | a program is a file; a process has a current directory"])
atom(P + "kernel-and-system-calls", "The kernel and system calls",
     "The kernel is the one program allowed to touch hardware and other processes' state; ordinary programs ask it for services (open, read, write, fork, exit) through system calls, and it can refuse.",
     "cs.systems.operating-systems-processes: fork, exec, read and write in the check are system calls; isolation exists because only the kernel can cross process boundaries.",
     U("SBX.fs", "SBX.child"),
     "You can run a command under a system-call tracer and identify the calls that open a file and write output.",
     [("OSTEP ch. 6: Mechanism: Limited Direct Execution", OSTEP + "cpu-mechanisms.pdf")],
     2, [P + "process-abstraction | who makes the calls", "elem.if-then-logic | the kernel checks each request against rules"])
atom(P + "fork-exec-wait", "Creating processes: fork, exec, wait",
     "fork makes a child that is a copy of the parent; exec replaces the calling process's program with a new one, keeping its open files; wait lets the parent collect the child's exit status.",
     "cs.systems.operating-systems-processes: named in the check.",
     U("MINI.sub", "MCP.stdio", "SBX.child"),
     "You can write a short program that forks, execs ls in the child and prints the child's exit status in the parent.",
     [("OSTEP ch. 5: Interlude: Process API", OSTEP + "cpu-api.pdf"), ("Julia Evans: What happens when you start a process on Linux?", "https://jvns.ca/blog/2016/10/04/exec-will-eat-your-brain/"), ("Beej's Guide to IPC: A fork() Primer", "https://beej.us/guide/bgipc/html/split/fork.html")],
     2.5, [P + "process-abstraction | what is copied and replaced", P + "kernel-and-system-calls | fork, exec and wait are system calls"])
atom(P + "file-descriptors-redirection", "File descriptors and redirection",
     "A process refers to each open file, pipe or socket by a small number; 0, 1 and 2 are standard input, output and error. Children inherit them, so pointing 1 at a file before exec redirects a program's output without its knowledge.",
     "cs.systems.operating-systems-processes: 'seeing its output' in the check is descriptor 1; named in the check.",
     U("MCP.stdio", "MINI.sub"),
     "You can explain what 'cmd > out.txt 2>&1' does in terms of descriptors 1 and 2, and capture a subprocess's output from Python.",
     [("OSTEP ch. 39: Interlude: Files and Directories", OSTEP + "file-intro.pdf"), ("Dive into Systems 17.12 I/O Redirection", DIS + "Appendix2/ioredirect.html")],
     2, [P + "files-directories-paths | what a descriptor usually refers to", P + "kernel-and-system-calls | open, read, write, close", P + "fork-exec-wait | descriptors survive fork and exec"])
atom(P + "pipes", "Pipes",
     "A pipe is a one-way byte channel in the kernel with a write end and a read end; a shell pipeline connects one process's standard output to the next one's standard input.",
     "cs.systems.operating-systems-processes: pipes are in the node's definition, and a terminal or tool harness receives a command's output through one.",
     U("MCP.stdio", "MINI.bash"),
     "You can explain how 'grep x file | wc -l' is set up with one pipe and two children, and what the reader sees when the writer exits.",
     [("Beej's Guide to IPC: Pipes", "https://beej.us/guide/bgipc/html/split/pipes.html"), ("Dive into Systems 17.13 Pipes", DIS + "Appendix2/pipe.html")],
     1.5, [P + "file-descriptors-redirection | a pipe is two descriptors", P + "fork-exec-wait | the two ends are held by two processes"])
atom(P + "shell-command-line", "The shell: from a typed line to a running program",
     "A shell reads a line, splits it into a command and arguments, expands variables, finds the program on the PATH, and starts it as a child process; a few commands such as cd are built in and change the shell itself.",
     "cs.systems.operating-systems-processes: the check begins 'between typing a command'.",
     U("MINI.bash", "MINI.sub"),
     "You can say how the shell splits and expands a given line, which file it will execute, and whether each word is a builtin.",
     [("MIT Missing Semester: Course overview + the shell", "https://missing.csail.mit.edu/2020/course-shell/"), ("Dive into Systems 17.1 Unix Command Line and the Unix File System", DIS + "Appendix2/cmdln_basics.html")],
     2.5, [P + "files-directories-paths | commands are found by path", P + "fork-exec-wait | how the shell runs a command", P + "file-descriptors-redirection | redirection syntax"])
atom(P + "environment-and-cwd-inheritance", "Per-process state: environment variables and current directory",
     "Each process has its own environment variables and current directory, copied from its parent at creation; changes a child makes never flow back to the parent or to siblings.",
     "cs.systems.operating-systems-processes: the check asks why a cd in one subprocess does not affect the next.",
     U("MINI.sub", "SWEB.layers"),
     "You can predict the output of two successive subprocess calls 'cd /tmp' then 'pwd', and fix it in two different ways.",
     [("GNU Bash manual: Environment", "https://www.gnu.org/software/bash/manual/html_node/Environment.html"), ("Python docs: subprocess (cwd and env arguments)", "https://docs.python.org/3/library/subprocess.html")],
     1, [P + "fork-exec-wait | the child gets a copy at fork", P + "shell-command-line | cd is a builtin for this reason"])
atom(P + "signals-exit-codes-timeouts", "Exit codes, signals and timeouts",
     "A process ends with a number (0 for success); other processes can send it signals to interrupt (INT), ask it to stop (TERM) or kill it (KILL); a timeout is a parent that waits a set time and then signals.",
     "cs.systems.operating-systems-processes: exit status is named in the check; signals are in the node's definition.",
     U("MINI.sub", "L3.power"),
     "You can run a command with a 5-second timeout from Python, tell a timeout from a failure from a success by the result, and make sure no child is left running.",
     [("MIT Missing Semester: Command-line Environment (job control, signals)", "https://missing.csail.mit.edu/2020/command-line/"), ("Beej's Guide to IPC: Signals", "https://beej.us/guide/bgipc/html/split/signals.html"), ("Python docs: subprocess", "https://docs.python.org/3/library/subprocess.html")],
     2, [P + "fork-exec-wait | wait returns the exit status", P + "kernel-and-system-calls | signals are delivered by the kernel"])
atom(P + "virtual-memory-paging", "Virtual memory and paging",
     "Each process sees its own private range of addresses; the kernel maps fixed-size pages of it onto physical memory through a table, hands out pages on demand, and never maps one process's pages into another.",
     "cs.systems.operating-systems-processes: 'processes and their isolation' in the definition is this mechanism. Kept also because sys.batching-serving-scheduling reuses paging; the check's fork/exec story can be told without the page table.",
     U("VLLM.page"),
     "You can translate a virtual address to a physical one with a given four-entry page table and say what happens on an unmapped page.",
     [("OSTEP ch. 18: Paging: Introduction", OSTEP + "vm-paging.pdf"), ("Dive into Systems 13.3 Virtual Memory", DIS + "C13-OS/vm.html")],
     3, [P + "process-abstraction | each process has its own address space", "cs.systems.mlp.memory-addresses | addresses are what get translated",
         "cs.systems.bytes-and-hex | page number and offset are bit fields of an address", "elem.reading-graphs-and-tables | the page table is a lookup table"])
atom(P + "cpu-scheduling-time-slicing", "CPU scheduling and time slicing",
     "With more runnable processes than processors, the kernel runs each for a short slice, saves its registers and switches to another; a scheduling policy picks who is next.",
     "cs.systems.operating-systems-processes: needed to say how the shell, the command and everything else appear to run at once. Kept also because sys.batching-serving-scheduling reuses scheduling and admission control; weakest link to the check among the OS atoms.",
     U("ERD.serial", "COMP.scale"),
     "You can draw the timeline of three jobs under round-robin with a given slice and compute each job's finish time.",
     [("OSTEP ch. 7: Scheduling: Introduction", OSTEP + "cpu-sched.pdf")],
     2, [P + "process-abstraction | what is scheduled", "cs.systems.org.registers-and-clock | a switch saves and restores registers", "elem.averages | average turnaround and response time"])
for a, r in [("shell-command-line", "the check starts at the typed command"), ("fork-exec-wait", "fork and exec"), ("file-descriptors-redirection", "file descriptors"),
             ("signals-exit-codes-timeouts", "exit status and signals"), ("environment-and-cwd-inheritance", "why cd does not persist"), ("pipes", "pipes"),
             ("file-permissions-users", "file systems and permissions"), ("virtual-memory-paging", "process isolation"), ("cpu-scheduling-time-slicing", "processes sharing processors")]:
    feed(P + a, "cs.systems.operating-systems-processes", r)

# =================================================================== parallel computing
P = "cs.systems.par."
atom(P + "threads-vs-processes", "Threads, processes and cores",
     "Work runs at the same time as separate processes (private memory) or as threads inside one process (shared memory); true simultaneity needs several cores, otherwise the tasks take turns.",
     "cs.systems.parallel-computing: a worker pool is made of threads or processes; the choice decides what the workers share.",
     U("SWEB.workers", "MAR.par"),
     "You can say, for a CPU-bound and for a waiting-bound job in Python, whether threads or processes speed it up and why.",
     [("OSTEP ch. 26: Concurrency: An Introduction", OSTEP + "threads-intro.pdf"), ("Dive into Systems 14.1 Programming Multicore Systems", DIS + "C14-SharedMemory/multicore.html")],
     2, ["cs.systems.os.process-abstraction | a thread is a second flow of control inside a process", "cs.systems.os.cpu-scheduling-time-slicing | tasks take turns on a core"])
atom(P + "data-parallel-map-partition", "Data parallelism: split, map, combine",
     "When the same operation applies independently to many items, split the items into parts, apply the operation to each part on a different worker, and combine the results.",
     "cs.systems.parallel-computing: '50 independent jobs' in the check is this pattern; recognising independence is what allows a pool to be used.",
     U("FW.proc", "MYTH.par", "DS3.a2a"),
     "You can take a loop over 1,000 files, say whether its iterations are independent, and rewrite it as split, map and combine.",
     [("Dean & Ghemawat, MapReduce: Simplified Data Processing on Large Clusters, sec. 2-3", "https://pdos.csail.mit.edu/6.824/papers/mapreduce.pdf"), ("Dive into Systems 15.1 Heterogeneous Computing: Hardware Accelerators, GPGPU Computing, and CUDA", DIS + "C15-Parallel/gpu.html")],
     2, ["elem.sorting-and-grouping | splitting items into groups and merging results", "elem.functions-as-rules | the same rule applied to every item"])
atom(P + "worker-pool-task-queue", "Worker pools and task queues (fan-out, join)",
     "Tasks wait in a queue; a fixed number of workers each take one, run it and report back; the caller submits all tasks (fan-out) and waits for all results (join). The pool size bounds how much runs at once.",
     "cs.systems.parallel-computing: the check asks for 50 jobs on a bounded worker pool.",
     U("SWEB.workers", "MAR.sync", "COMP.scale"),
     "You can run 50 jobs on 8 workers with concurrent.futures, collect results in order, and explain what happens with 500 workers.",
     [("Python docs: concurrent.futures", "https://docs.python.org/3/library/concurrent.futures.html"), ("Python docs: queue", "https://docs.python.org/3/library/queue.html")],
     2.5, [P + "threads-vs-processes | what the workers are", P + "data-parallel-map-partition | the jobs must be independent", "cs.programming.python | the language the pool is written in"])
atom(P + "race-conditions", "Race conditions on shared state",
     "When two workers read, change and write the same thing, their steps can interleave so that one update is lost; the result depends on timing and may differ from run to run.",
     "cs.systems.parallel-computing: the check asks why two workers editing the same file need coordination.",
     U("SUB.ctx", "MYTH.par"),
     "You can write out the interleaving of two 'read, add 1, write' sequences that loses an update, and the same for two edits to one file.",
     [("MIT 6.031 Reading 20: Concurrency", "https://web.mit.edu/6.031/www/sp21/classes/20-concurrency/"), ("Dive into Systems 14.3 Synchronizing Threads", DIS + "C14-SharedMemory/synchronization.html")],
     2, [P + "threads-vs-processes | what is shared and what is not", "elem.step-by-step-instructions | two step lists interleaved in different orders"])
atom(P + "locks-mutual-exclusion", "Locks and other ways to coordinate",
     "A lock lets one worker at a time into a section of code; alternatives are to give each worker its own copy and merge afterwards, or to let one owner apply all changes. Two locks taken in opposite orders can deadlock.",
     "cs.systems.parallel-computing: 'need coordination' in the check is answered by naming a coordination method and its cost.",
     U("SUB.ctx", "MAR.sync"),
     "You can fix a lost-update race with a lock, and separately by giving each worker a private copy, and say what each costs.",
     [("OSTEP ch. 28: Locks", OSTEP + "threads-locks.pdf"), ("Dive into Systems ch. 14, Synchronizing Threads: Mutual Exclusion", DIS + "C14-SharedMemory/mutex.html")],
     2.5, [P + "race-conditions | the problem being solved"])
atom(P + "failures-timeouts-retries", "Partial failure: timeouts, retries and idempotence",
     "With many workers some will fail or hang while others finish; a timeout turns a hang into a failure, a retry repeats it (with growing waits), and retrying is only safe if doing the job twice gives the same result.",
     "cs.systems.parallel-computing: the check asks for failures and timeouts to be handled.",
     U("L3.power", "KOK.fail", "MAR.err"),
     "You can add per-job timeouts and up to three retries with backoff to a 50-job pool, report which jobs failed for good, and say which jobs are unsafe to retry.",
     [("AWS Builders' Library: Timeouts, retries, and backoff with jitter", "https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/")],
     2, [P + "worker-pool-task-queue | where the failing jobs run", "cs.systems.os.signals-exit-codes-timeouts | how failure and timeout are detected for a process",
         "elem.chance-and-likelihood | with many workers a rare failure becomes likely"])
atom(P + "speedup-amdahl", "Speed-up and Amdahl's law",
     "Speed-up is time on one worker divided by time on p workers; if a fraction s of the work cannot be parallelised, speed-up can never exceed 1/s however many workers are added.",
     "cs.systems.parallel-computing: choosing the bound of the 'bounded worker pool' and predicting the 50-job run time needs it.",
     U("ERD.serial", "MAR.par"),
     "You can compute the speed-up of a job that is 10% serial on 8 and on 1,000 workers.",
     [("Dive into Systems 14.4 Measuring the Performance of Parallel Programs", DIS + "C14-SharedMemory/performance.html"), ("Wikipedia: Amdahl's law", "https://en.wikipedia.org/wiki/Amdahl%27s_law")],
     1.5, ["elem.fractions-ratios-percentages | serial fraction and the ratio of times", "elem.variables-and-expressions | 1 / (s + (1 - s) / p)", P + "worker-pool-task-queue | p is the pool size"])
atom(P + "message-passing", "Message passing between workers",
     "Workers that share no memory coordinate by sending and receiving messages; each worker has a number (rank), and a send must be matched by a receive or the program waits forever.",
     "cs.systems.parallel-computing: the other answer to 'need coordination' when workers are on different machines; four dependants (collectives, sharding, expert parallelism, rollouts) are message-passing systems.",
     U("DS3.a2a", "ERD.lat"),
     "You can write a two-worker program in which one sends a list and the other returns its sum, and say what happens if both wait to receive first.",
     [("MPI Tutorial: MPI Send and Receive", "https://mpitutorial.com/tutorials/mpi-send-and-receive/"), ("Dive into Systems 15.2 Distributed Memory Systems, Message Passing, and MPI", DIS + "C15-Parallel/distrmem.html")],
     2.5, [P + "threads-vs-processes | processes share no memory", P + "race-conditions | what message passing avoids",
           "cs.systems.bandwidth-latency-transfer-time | every message costs latency plus size over bandwidth"])
for a, r in [("worker-pool-task-queue", "the check: a bounded worker pool"), ("failures-timeouts-retries", "the check: failures and timeouts"), ("locks-mutual-exclusion", "the check: coordination"),
             ("race-conditions", "the check: why two workers on one file conflict"), ("speedup-amdahl", "sizing the pool"), ("message-passing", "coordination without shared memory"),
             ("data-parallel-map-partition", "independent jobs")]:
    feed(P + a, "cs.systems.parallel-computing", r)

# =================================================================== elementary nodes
EL = {
 "elem.counting-and-place-value": ("Counting and place value", "Counting things and writing numbers with digits whose position gives their worth.", "count objects and say what each digit of 4,307 is worth", [("Maths Is Fun: Place Value", MIF + "place-value.html")]),
 "elem.addition-subtraction": ("Addition and subtraction", "Combining and taking away amounts, with carrying and borrowing.", "add and subtract multi-digit numbers on paper", [("Maths Is Fun: Addition", MIF + "numbers/addition.html")]),
 "elem.multiplication-division": ("Multiplication and division", "Repeated addition and sharing equally.", "multiply and divide multi-digit numbers and say what the remainder means", [("Maths Is Fun: Multiplication", MIF + "numbers/multiplication.html")]),
 "elem.fractions-ratios-percentages": ("Fractions, ratios and percentages", "Parts of a whole and comparisons of two amounts.", "turn 3 out of 8 into a fraction, a ratio and a percentage", [("Maths Is Fun: Fractions", MIF + "fractions.html"), ("Maths Is Fun: Ratios", MIF + "numbers/ratio.html")]),
 "elem.powers-and-roots": ("Powers and roots", "Multiplying a number by itself several times, and undoing it.", "work out 2^10 and 10^6 and the square root of 49", [("Maths Is Fun: Exponents", MIF + "exponent.html"), ("Maths Is Fun: Powers of 10", MIF + "index-notation-powers.html")]),
 "elem.variables-and-expressions": ("Variables and expressions", "Letters standing for numbers in a formula.", "work out 3a + b^2 for given a and b", [("Maths Is Fun: Introduction to Algebra", MIF + "algebra/introduction.html")]),
 "elem.solving-simple-equations": ("Solving simple equations", "Finding the unknown that makes an equation true.", "solve 3x + 2 = 20 and rearrange d = s x t for t", [("Maths Is Fun: Solving Equations", MIF + "algebra/equations-solving.html")]),
 "elem.coordinate-plane": ("The coordinate plane", "Naming a position by two numbers.", "plot and read points given as (x, y)", [("Maths Is Fun: Cartesian Coordinates", MIF + "data/cartesian-coordinates.html")]),
 "elem.functions-as-rules": ("Functions as rules", "A rule giving exactly one output for each input.", "fill in an input-output table for a rule and spot the rule from a table", [("Maths Is Fun: What is a Function", MIF + "sets/function.html")]),
 "elem.reading-graphs-and-tables": ("Reading graphs and tables", "Finding values and comparisons in a table or chart.", "look up a value by row and column and read a bar chart", [("Maths Is Fun: Bar Graphs", MIF + "data/bar-graphs.html")]),
 "elem.patterns-and-sequences": ("Patterns and sequences", "Spotting and continuing a rule in a list.", "continue a number pattern and state its rule", [("Maths Is Fun: Sequences", MIF + "algebra/sequences-series.html")]),
 "elem.sorting-and-grouping": ("Sorting and grouping", "Putting things in order and into groups by a property.", "sort cards by a rule and split them into groups, including groups within groups", [("Maths Is Fun: Introduction to Sets", MIF + "sets/sets-introduction.html")]),
 "elem.chance-and-likelihood": ("Chance and likelihood", "How likely something is, as a number from 0 to 1.", "give the chance of a dice roll and say which of two events is likelier", [("Maths Is Fun: Probability", MIF + "data/probability.html")]),
 "elem.averages": ("Averages", "One number standing for a group of numbers.", "find the mean of a short list", [("Maths Is Fun: How to Find the Mean", MIF + "mean.html")]),
 "elem.if-then-logic": ("If-then rules", "Rules of the form 'if this is true, then do that', and combining conditions with and, or, not.", "follow and write rules such as 'if it rains and I am outside, open the umbrella'", [("BBC Bitesize: Computing science (2nd level) - selection and logic", "https://www.bbc.co.uk/bitesize/topics/zkcqn39")]),
 "elem.step-by-step-instructions": ("Step-by-step instructions", "A precise ordered list of steps that anyone can follow to the same result.", "write instructions exact enough for someone else to follow without asking questions", [("BBC Bitesize: What is an algorithm?", "https://www.bbc.co.uk/bitesize/articles/z3whpv4"), ("CS Unplugged: Kidbots", "https://www.csunplugged.org/en/topics/kidbots/")]),
 "elem.binary-numbers": ("Binary numbers", "Writing numbers with only the digits 0 and 1.", "write 13 in binary and read 10110 back in decimal", [("CS Unplugged: Binary numbers", "https://www.csunplugged.org/en/topics/binary-numbers/"), ("Maths Is Fun: Binary Number System", MIF + "binary-number-system.html")]),
 "elem.estimation-and-orders-of-magnitude": ("Estimation and orders of magnitude", "Getting a rough answer and knowing whether it is about ten, a thousand or a million.", "estimate a product to the nearest power of ten", [("Maths Is Fun: Estimation", MIF + "numbers/estimation.html")]),
 # new elementary ids (no shared id fits)
 "elem.measuring-with-units": ("Measuring with units", "A measurement is a number together with a unit (metres, seconds, kilograms); the same amount can be written in different units.", "measure a length and a time, and change minutes to seconds and metres to centimetres", [("Maths Is Fun: Metric System of Measurement", MIF + "measure/metric-system.html")]),
 "elem.simple-electric-circuit": ("A simple electric circuit", "Electricity flows only around a closed loop from a battery through wires and a bulb and back; a switch opens the loop.", "wire a battery, switch and bulb so the bulb lights, and say why it goes out when the loop is broken", [("BBC Bitesize KS2: Electricity", "https://www.bbc.co.uk/bitesize/topics/zj44jxs")]),
 "elem.temperature-and-heat": ("Temperature and heat", "Temperature says how hot something is; heat moves from hotter things to colder ones until they match.", "read a thermometer and predict what happens when a hot and a cold object touch", [("Maths Is Fun: Interactive Thermometer", MIF + "measure/thermometer.html"), ("OpenStax University Physics vol. 2, 1.1 Temperature and Thermal Equilibrium", OS2 + "1-1-temperature-and-thermal-equilibrium")]),
}
used_elem = sorted({e[0] for e in edges if e[0].startswith("elem.")})
dependants = collections.defaultdict(list)
for e in edges: dependants[e[0]].append(e[1])
for i in used_elem:
    name, d, chk, learn = EL[i]
    nodes.append({"id": i, "name": name, "kind": "elementary", "definition": d,
                  "necessity": "Bottom layer: directly required by " + ", ".join(sorted(dependants[i])[:6]) + (" and others" if len(dependants[i]) > 6 else "") + ".",
                  "used_in": [{"claim": "Chain to parents: " + "; ".join(sorted(dependants[i])[:4]), "title": "", "year": None, "url": "", "tag": "chain"}],
                  "competence_check": "You can " + chk + ".", "learn_from": [{"title": t, "url": u} for t, u in learn],
                  "hours": 1.5, "status": "stable-foundation", "status_note": "new elementary id; no shared id fitted" if i in ("elem.measuring-with-units", "elem.simple-electric-circuit", "elem.temperature-and-heat") else ""})

excluded = [
 {"name": "Two's complement, signed integers and integer overflow", "reason": "Not needed for any of the seven checks (adders are described on unsigned numbers; the C check is about stack, heap and pointers). Belongs under math.numerics.floating-point or sec.vulnerability-classes if wanted."},
 {"name": "Floating-point formats (FP8, FP4, bf16)", "reason": "Owned by math.numerics.floating-point (another area). The MAC atom only states that accumulator width limits precision."},
 {"name": "Pipelining, branch prediction, out-of-order execution", "reason": "The computer-organisation check and both dependants (GPU architecture, power) can be done without them."},
 {"name": "Carry-lookahead and Wallace-tree circuits", "reason": "Faster adders and multipliers; ripple-carry and shift-and-add are enough to 'describe how it is built'."},
 {"name": "Semiconductor physics (doping, band gaps), leakage power", "reason": "The transistor is used only as a switch; the check asks about dynamic power, not static leakage."},
 {"name": "x86-64 or ARM assembly syntax", "reason": "Only call/return and the stack pointer are needed for the stack-frame drawing; instruction syntax is not."},
 {"name": "Exploitation techniques for memory errors", "reason": "The leaf and its dependants work at detection and taxonomy level; how an error is turned into an attack is outside 'draw the picture and say what the error does to it'."},
 {"name": "Memory allocator internals (free lists, arenas)", "reason": "malloc/free are used as a contract; the check does not need the implementation."},
 {"name": "Cache associativity, TLBs, prefetchers, cache coherence", "reason": "Refinements of the hit/miss model that do not change the blocked-multiply argument."},
 {"name": "SSD and disk internals, file-system implementation, journaling", "reason": "Storage appears only as a tier with a size and a bandwidth."},
 {"name": "Link layer (Ethernet, Wi-Fi, ARP), congestion control details, IPv6 specifics, BGP", "reason": "Not needed to trace one HTTPS request or write a JSON-RPC pair."},
 {"name": "RDMA, InfiniBand, Clos topologies, bisection bandwidth", "reason": "Already the content of sys.interconnect-topology; not a prerequisite of basic networking."},
 {"name": "HTTP/2, HTTP/3 and QUIC, WebSockets, Server-Sent Events", "reason": "The request-response model is unchanged; SSE is a detail of the MCP transport, learned there."},
 {"name": "Cryptographic mathematics (modular arithmetic, RSA, elliptic curves, hash internals)", "reason": "Keys and certificates are used as black boxes with stated properties; no check needs the mathematics."},
 {"name": "Namespaces, cgroups, seccomp, virtual machines", "reason": "Already the content of cs.systems.containers-sandboxing, which depends on the OS leaf."},
 {"name": "Scheduling policies beyond round-robin (MLFQ, lottery, CFS)", "reason": "Only the idea of time slicing and a queue with a policy is reused by serving schedulers."},
 {"name": "Condition variables, semaphores, lock-free structures, memory models", "reason": "The check needs a pool, a lock and the lost-update argument, not the full toolkit."},
 {"name": "Consensus, replication, consistency models (Raft, Paxos)", "reason": "The parallel-computing check and its dependants use fan-out, retries and message passing, not replicated state machines."},
 {"name": "MPI collectives, GPU kernels, SIMT scheduling", "reason": "Already nodes in the graph (sys.collective-communication, sys.gpu-kernel-programming, sys.gpu-architecture)."},
 {"name": "Thermodynamic cycles, chillers, heat-exchanger design, convection coefficients", "reason": "The check needs heat load and coolant flow only."},
 {"name": "AC power, three-phase distribution, power factor, grid frequency", "reason": "The check is an energy and heat budget; grid coupling is the content of sys.power-energy-cooling."},
 {"name": "General programming basics (variables, loops, functions) as separate atoms", "reason": "Owned by the area expanding cs.programming.python. The two C atoms rest on elementary nodes here; they should be re-pointed at that area's atoms when it lands."},
]

# ---- checks ---------------------------------------------------------------------------------
ids = {n["id"] for n in nodes}
assert len(ids) == len(nodes), [i for i, c in collections.Counter(n["id"] for n in nodes).items() if c > 1]
known = ids | set(LEAVES) | EXTERNAL
for e in edges:
    assert e[0] in known and e[1] in known, e
    assert e[1] not in EXTERNAL and not e[1].startswith("elem."), e
assert len({(e[0], e[1]) for e in edges}) == len(edges), [k for k, c in collections.Counter((e[0], e[1]) for e in edges).items() if c > 1]
ch = collections.defaultdict(list); pa = collections.defaultdict(list)
for e in edges: ch[e[0]].append(e[1]); pa[e[1]].append(e[0])
state = {}
def visit(x, path):
    assert state.get(x) != 1, "cycle " + " -> ".join(path + [x])
    if state.get(x) == 2: return
    state[x] = 1
    for c in ch[x]: visit(c, path + [x])
    state[x] = 2
for x in known: visit(x, [])
def reaches_leaf(x, seen=None):
    seen = seen or set()
    if x in LEAVES: return True
    return any(reaches_leaf(c, seen | {x}) for c in ch[x] if c not in seen)
for n in nodes:
    i = n["id"]
    assert reaches_leaf(i), i + " does not reach a leaf"
    if n["kind"] == "atom":
        assert pa[i], i + " has no prerequisites"
        assert n["hours"] <= 3, i
        assert n["used_in"] and all(u["url"] for u in n["used_in"]), i
    else:
        assert not pa[i], i
    assert n["competence_check"].startswith("You can "), i
    assert n["learn_from"], i
def bottoms(x, memo={}):
    if x in memo: return memo[x]
    memo[x] = {x} if not pa[x] else set().union(*(bottoms(p) for p in pa[x]))
    return memo[x]
for l in LEAVES:
    bad = [b for b in bottoms(l) if not b.startswith("elem.") and b not in EXTERNAL]
    assert not bad, (l, bad)

OUT.write_text(json.dumps({"area": "systems", "expands": LEAVES, "nodes": nodes, "edges": edges, "excluded": excluded}, indent=1, ensure_ascii=False) + "\n")
atoms = [n for n in nodes if n["kind"] == "atom"]
print("atoms", len(atoms), "elementary", len(nodes) - len(atoms), "edges", len(edges), "hours", sum(n["hours"] for n in atoms))
fan = sorted(((len(set(ch[n["id"]])), n["id"]) for n in nodes), reverse=True)[:18]
for k, i in fan: print(" ", k, i)
def depth(x, memo={}):
    if x in memo: return memo[x]
    memo[x] = 0 if not pa[x] else 1 + max(depth(p) for p in pa[x]); return memo[x]
for l in LEAVES: print(" depth", l, depth(l), "direct", len(pa[l]))
print("\n".join(sorted({u for n in nodes for u in [x["url"] for x in n["learn_from"]]})), file=open(Path(__file__).parent / "learn_urls.txt", "w"))
