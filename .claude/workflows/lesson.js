export const meta = {
  name: 'lesson',
  description: 'Take the next snapshot of the graph into the read-together book: locate the frontier, choose the next step, break it down if it is not child-sized, design the hands-on project, write the weekend, audit it until the gates pass, then stamp it',
  whenToUse: 'Writing or auditing a weekend of a course in ~/llm-learning-graph/lessons/ (next-word machine). Pass args {mode: "next" | "audit", ...}; see docs/workflows/README.md, section "The lesson workflow".',
  phases: [
    { title: 'Locate', detail: 'tools/lesson_path.py: what is taught, what is on the path, the candidates for the next step' },
    { title: 'Choose', detail: 'pick the next step: the smallest set of nodes on the path, in order; flag what is not child-sized' },
    { title: 'Decompose', detail: 'only if a chosen node is not child-sized: write a round brief and run the research workflow; stops for the merge' },
    { title: 'Design', detail: 'three hands-on project proposals from different angles, then one judge picks and grafts' },
    { title: 'Write', detail: 'the weekend file, its teaches list in stamps.json, its count claims; rebuild the book' },
    { title: 'Audit', detail: 'per round: graph path audit, precision check against the graph, prefix audit; a fixer applies findings; until all gates pass' },
    { title: 'Stamp', detail: 'mark the snapshot stamped in stamps.json, record the round in RESEARCH.md, rebuild the viewer data; no commit' },
  ],
}

// args (docs/workflows/README.md, "The lesson workflow"):
//   mode: "next" (default) builds the next weekend; "audit" audits and fixes an existing weekend file.
//   course: "lessons/next-word-machine" (default). weekend: number of the weekend to write or audit.
//   file: weekend file name for mode audit, e.g. "02-weekend2.html". date: "YYYY-MM-DD", used for the stamp.
//   scratch: session scratchpad folder (required). maxRounds: audit rounds, default 4.
//   models: {chooser, designer, judge, writer, checker, fixer}; default fable for all. root: repo root.
//   choose: optional list of node ids that replaces the Choose stage (the controller already decided).
//   context: optional text added to every prompt, e.g. the route chosen in a lesson-explore roadmap.
const A = args || {}
const ROOT = A.root || '~/llm-learning-graph'
const COURSE = `${ROOT}/${A.course || 'lessons/next-word-machine'}`
const BOOK = `${COURSE}/book`
const TOOL = `python3 ${ROOT}/tools/lesson_path.py --course ${A.course || 'lessons/next-word-machine'}`
const MODE = A.mode || 'next'
const SCRATCH = A.scratch
if (!SCRATCH) throw new Error('lesson: args.scratch (the session scratchpad folder) is required')
if (!A.date) throw new Error('lesson: args.date (YYYY-MM-DD) is required; the script has no clock')
if (MODE === 'audit' && !A.file) throw new Error('lesson: mode audit needs args.file')
const M = Object.assign({ chooser: 'fable', designer: 'fable', judge: 'fable', writer: 'fable', checker: 'fable', fixer: 'fable' }, A.models || {})
const MAX = A.maxRounds || 4
const N = A.weekend
const FILE = A.file || (N ? `${String(N).padStart(2, '0')}-weekend${N}.html` : null)

// Shared house rules. Prompts ask for decisions, evidence and consequences, never for an agent's own deliberation
// (docs/workflows/README.md, "The safety rule").
const HOUSE = `Project: a prerequisite graph (DAG) of the science behind frontier LLMs, repo ${ROOT}; graph.json is the source of truth.
The course ${COURSE} is a read-together book for a grown-up and a child of 8 to 10. It is a snapshot of one section of the graph, cut to a size the child can digest. The graph serves the goal; when the book and the graph disagree, the book changes.
Book rules: one source, two outputs. The text is ${BOOK}/src/NN-weekendN.html, blocks separated by the line <!-- ¶ -->; the sheets' data is ${COURSE}/kit/build.py; ${BOOK}/render_pdf.sh rebuilds index.html (screen) and next-word-machine.pdf (paper). Never create other HTML or PDF files. Simple English, sentences of 12 words or fewer, every term taught before it is used, a check (4 options, one correct, feedback on every option) right after every concept. Sheets P1, P2, P4, P6, P7, P8, P9 are printed: kit/build.py fails if they change, so work around their text.
The course state: ${COURSE}/stamps.json (target node, snapshots, the nodes each weekend teaches). The concept plan ${COURSE}/next-word-machine-course-plan.md is history: take concepts from the graph, not from the plan.
Graph tool: ${TOOL} status|audit <file>|next  (add --json).
Scratch only in ${SCRATCH}/lesson/; never use rm, discard with mv ... ~/.Trash/<unique name>. Do not commit. Do not dispatch subagents.
Write decisions, evidence (file:line, a node id with the text quoted from graph.json, or a URL with the passage) and consequences.${A.context ? '\nController context for this run: ' + A.context : ''}`

const TEXT = { type: 'object', properties: { output: { type: 'string' }, concerns: { type: 'string' } }, required: ['output', 'concerns'] }
const CHOICE = { type: 'object', properties: {
  weekend: { type: 'integer' },
  title: { type: 'string', description: 'the weekend title, in the book style' },
  steps: { type: 'array', items: { type: 'object', properties: {
    node: { type: 'string' }, child_sized: { type: 'boolean' },
    evidence: { type: 'string', description: 'the competence_check quoted, and the taught parent it grows from' } },
    required: ['node', 'child_sized', 'evidence'] } },
  decompose: { type: 'array', items: { type: 'string' }, description: 'chosen node ids that are not child-sized; empty if all are' },
  left_out: { type: 'string', description: 'candidates not chosen, one line each with the consequence of leaving them' },
  concerns: { type: 'string' } }, required: ['weekend', 'title', 'steps', 'decompose', 'left_out', 'concerns'] }
const ROUND = { type: 'object', properties: {
  config: { type: 'string', description: 'absolute path of the research round config written' },
  configJson: { type: 'string', description: 'the config file content, verbatim' },
  concerns: { type: 'string' } }, required: ['config', 'configJson', 'concerns'] }
const DESIGN = { type: 'object', properties: {
  title: { type: 'string' },
  materials: { type: 'array', items: { type: 'string' }, description: 'things found at home, plus any sheet; reuse earlier weekends\' objects' },
  activities: { type: 'array', items: { type: 'object', properties: {
    node: { type: 'string' }, day: { type: 'string', enum: ['Saturday', 'Sunday'] }, minutes: { type: 'integer' },
    child_does: { type: 'string', description: 'what the child does with the hands, step by step' },
    check: { type: 'string', description: 'the paper check the child does; it must prove the node competence_check' } },
    required: ['node', 'day', 'minutes', 'child_does', 'check'] } },
  new_sheet: { type: 'string', description: 'a new sheet to print (number and content), or "none"' },
  continuity: { type: 'string', description: 'which earlier objects, sheets or story it reuses (file:line)' },
  concerns: { type: 'string' } }, required: ['title', 'materials', 'activities', 'new_sheet', 'continuity', 'concerns'] }
const JUDGED = { type: 'object', properties: {
  winner: { type: 'integer', description: '0, 1 or 2' },
  scores: { type: 'array', items: { type: 'object', properties: { proposal: { type: 'integer' }, hands_on: { type: 'integer' }, proves_check: { type: 'integer' }, one_idea_each: { type: 'integer' }, continuity: { type: 'integer' }, home_materials: { type: 'integer' } }, required: ['proposal', 'hands_on', 'proves_check', 'one_idea_each', 'continuity', 'home_materials'] } },
  spec: { type: 'string', description: 'absolute path of the design spec written' },
  grafted: { type: 'string', description: 'parts taken from the other proposals, one line each' },
  concerns: { type: 'string' } }, required: ['winner', 'scores', 'spec', 'grafted', 'concerns'] }
const WROTE = { type: 'object', properties: {
  file: { type: 'string' }, blocks: { type: 'integer' }, checks: { type: 'integer' },
  teaches: { type: 'array', items: { type: 'object', properties: { node: { type: 'string' }, line: { type: 'integer' } }, required: ['node', 'line'] } },
  build: { type: 'string', description: 'the last lines of render_pdf.sh output, verbatim' },
  concerns: { type: 'string' } }, required: ['file', 'blocks', 'checks', 'teaches', 'build', 'concerns'] }
const PRECISION = { type: 'object', properties: {
  findings: { type: 'array', items: { type: 'object', properties: {
    line: { type: 'string', description: 'file:line' }, quote: { type: 'string' },
    kind: { type: 'string', enum: ['wrong', 'imprecise', 'outdated', 'off-path'] },
    evidence: { type: 'string', description: 'the graph node id and its text quoted, or a URL and the passage' },
    fix: { type: 'string', description: 'the replacement text, in the book style' } },
    required: ['line', 'quote', 'kind', 'evidence', 'fix'] } },
  checked: { type: 'integer', description: 'number of statements checked' },
  concerns: { type: 'string' } }, required: ['findings', 'checked', 'concerns'] }
const FIXED = { type: 'object', properties: {
  applied: { type: 'integer' }, declined: { type: 'array', items: { type: 'object', properties: { finding: { type: 'string' }, evidence: { type: 'string' } }, required: ['finding', 'evidence'] } },
  build: { type: 'string' }, concerns: { type: 'string' } }, required: ['applied', 'declined', 'build', 'concerns'] }

const stops = []
const looksStopped = r => !r || /safety|safeguard|classifier|reasoning_extraction|usage polic/i.test(r.concerns || '')
async function guarded(prompt, opts) {
  let r = await agent(prompt, opts)
  if (!looksStopped(r)) return r
  stops.push({ label: opts.label, result: r ? r.concerns : 'no result' })
  r = await agent(`${prompt}\n\nA previous attempt at this step ended early. Read what is already on disk and continue from it.`, Object.assign({}, opts, { label: opts.label + '-retry' }))
  if (!looksStopped(r)) return r
  stops.push({ label: opts.label + '-retry', result: r ? r.concerns : 'no result' })
  return null
}
const tool = async (cmd, label, phase) => {
  const r = await agent(`Run this command in ${ROOT} and return its stdout verbatim as output, nothing else: ${cmd}`, { label, phase, schema: TEXT, model: 'haiku', effort: 'low' })
  try { return JSON.parse(r.output) } catch (e) { throw new Error(`${label}: tool output is not JSON: ${r && r.output && r.output.slice(0, 200)}`) }
}

let file = FILE, weekend = N, choice = null, design = null, wrote = null

if (MODE === 'next') {
  phase('Locate')
  const status = await tool(`${TOOL} status --json`, 'locate:status', 'Locate')
  const next = await tool(`${TOOL} next --json --top 12`, 'locate:next', 'Locate')
  const drafts = status.snapshots.filter(s => s.state === 'draft')
  if (drafts.length && !A.allowDraft) return { status: 'STOPPED', at: 'Locate', note: `weekend ${drafts.map(d => d.file).join(', ')} is not stamped yet: run mode audit on it first, or pass allowDraft`, status_: status }
  weekend = weekend || (Math.max(0, ...status.snapshots.map(s => s.weekend || 0)) + 1)
  file = `${String(weekend).padStart(2, '0')}-weekend${weekend}.html`
  log(`next weekend: ${weekend}; ${next.candidates.length} candidates, ${next.dropped} dropped by --top`)

  phase('Choose')
  if (A.choose) {
    // a chosen node need not be a candidate (its taught parent may come earlier in the same weekend): size it from the graph
    const sz = await tool(`${TOOL} sized ${A.choose.join(' ')} --json`, 'locate:sized', 'Locate')
    const small = n => !!(sz[n] && sz[n].child_sized)
    choice = { weekend, title: A.title || `Weekend ${weekend}`, steps: A.choose.map(n => ({ node: n, child_sized: small(n), evidence: `chosen by the controller; tool sized: ${JSON.stringify(sz[n])}` })), decompose: A.choose.filter(n => !small(n)), left_out: '', concerns: '' }
  } else {
    choice = await guarded(`${HOUSE}

You choose the next step of the course: weekend ${weekend}, file ${file}.
Course state (tool status): ${JSON.stringify(status)}
Candidates (tool next; untaught nodes on the path to the target that grow from a taught node, fewest missing parents first): ${JSON.stringify(next.candidates)}
Read the last stamped weekend file in ${BOOK}/src/ and stamps.json.
Pick the smallest set of nodes, in teaching order, that moves the child one step up the path to the target: one or two nodes for a weekend (a weekend is about 2 hours over Saturday and Sunday). Prefer a node that feeds the target directly or through one node. A node that is taught only in part (stamps.json audit notes say so) may be chosen again for its other part; say which part.
For each chosen node give child_sized (a child of 8 to 10 learns it in one sitting of 45 minutes or less from paper and objects, and it needs only taught nodes and the assumed knowledge in the plan). List in decompose every chosen node that is not child-sized.
Return weekend, title, steps (node, child_sized, evidence), decompose, left_out, concerns.`, { label: 'choose', phase: 'Choose', schema: CHOICE, model: M.chooser })
    if (!choice) return { status: 'BLOCKED', at: 'Choose', stops }
  }
  log(`chosen: ${choice.steps.map(s => s.node + (s.child_sized ? '' : ' (not child-sized)')).join(', ')}`)

  if (choice.decompose.length) {
    phase('Decompose')
    const rnd = await guarded(`${HOUSE}

These chosen nodes are not child-sized: ${choice.decompose.join(', ')}. Write one research round that breaks them down into child atoms, in the same way as ${ROOT}/research_notes/Kid floor/BRIEF.md (read it, and ${ROOT}/research_notes/BRIEF_TEMPLATE.md, and ${ROOT}/docs/workflows/README.md).
Round folder: ${ROOT}/research_notes/Kid floor ${weekend}/ with BRIEF.md (scope only: the leaves, the child-atom unit, id prefixes elem.<leaf-slug>.<atom> for elementary ideas and the leaf's own prefix otherwise, the stop rule, the output names). Config: ${ROOT}/docs/workflows/rounds/kid-floor-w${weekend}.json, in the shape of ${ROOT}/docs/workflows/rounds/kid-floor-1.json: one part per leaf group, all models fable, scratch ${SCRATCH}/research-kid-floor-w${weekend}.
Before returning, run ${ROOT}/tools/brief_scan.sh on the brief and the config, and reword every line it prints into a request for a decision, evidence or a consequence, until it prints nothing.
Return config (path), configJson (the file content verbatim), concerns.`, { label: 'decompose:brief', phase: 'Decompose', schema: ROUND, model: M.chooser })
    if (!rnd) return { status: 'BLOCKED', at: 'Decompose', stops, choice }
    let cfg
    try { cfg = JSON.parse(rnd.configJson) } catch (e) { return { status: 'BLOCKED', at: 'Decompose', note: 'config is not JSON', config: rnd.config, choice } }
    const research = await workflow('research', cfg)
    return { status: 'MERGE_NEEDED', note: `merge the round (graph-research skill, After), commit, then run lesson again with mode next and choose: ${JSON.stringify(choice.steps.map(s => s.node))} or let it choose`, choice, config: rnd.config, research, stops }
  }

  phase('Design')
  const ANGLES = [
    'Continuity: reuse the objects the child already has (the story, sheet P2, the slips and cups, the rule card) and extend them.',
    'Play: a game for two players (parent and child) whose rules are the concept; whoever applies the concept wins.',
    'Build and measure: the child makes or measures something real (cards, a spinner, bricks, a paper machine) and records results in a table.',
  ]
  const proposals = await parallel(ANGLES.map((angle, i) => () => guarded(`${HOUSE}

Design the hands-on project for weekend ${weekend} ("${choice.title}"). It teaches, in this order: ${choice.steps.map(s => s.node).join(', ')}. Read each node in graph.json (competence_check, definition, learn_from) and the last stamped weekend in ${BOOK}/src/.
Your angle: ${angle}
Weekend 1 worked because the child did the real thing with their hands (a tally table of the story, sheet P2) and the concept was exactly that action. Make each node one action like that: the child's hands do the concept, and the check on paper proves the node's competence_check. Home materials only; at most one new sheet. Saturday is new ideas, Sunday is make or play.
Return the design (title, materials, activities per node with day, minutes, child_does and check, new_sheet, continuity, concerns). Write nothing to the repo.`, { label: `design:${i}`, phase: 'Design', schema: DESIGN, model: M.designer })))
  const ok = proposals.map((p, i) => ({ p, i })).filter(x => x.p)
  if (!ok.length) return { status: 'BLOCKED', at: 'Design', stops, choice }
  design = await guarded(`${HOUSE}

Three hands-on project proposals for weekend ${weekend} ("${choice.title}", nodes ${choice.steps.map(s => s.node).join(', ')}):
${ok.map(x => `Proposal ${x.i}: ${JSON.stringify(x.p)}`).join('\n')}
Score each from 1 to 5 on: hands_on (the child's hands do the concept), proves_check (the paper check proves the node's competence_check in graph.json), one_idea_each (one concept per activity, in order), continuity (builds on the earlier weekends' objects), home_materials. Pick the winner, graft the best parts of the others, and write the design spec to ${COURSE}/design/weekend${weekend}.md: the nodes in order, per activity the materials, what the child does, the check, the minutes, the new sheet if any, and the earlier objects it reuses (file:line).
Return winner, scores, spec (path), grafted, concerns.`, { label: 'design:judge', phase: 'Design', schema: JUDGED, model: M.judge })
  if (!design) return { status: 'BLOCKED', at: 'Design', stops, choice, proposals }

  phase('Write')
  wrote = await guarded(`${HOUSE}

Write weekend ${weekend}, "${choice.title}", as ${BOOK}/src/${file}, from the design spec ${design.spec}. Match the markup, block types and voice of the earlier weekend files exactly (read ${BOOK}/src/ and ${BOOK}/build.py for the block types it renders). Open with a recall check of the weekend before; end with a summary block and what comes next.
If the spec has a new sheet, add it to ${COURSE}/kit/build.py with the next free number; never change a printed sheet.
Add every count or number the text states to ${BOOK}/claims.py so it is computed, not typed.
In ${COURSE}/stamps.json add a snapshot {"weekend": ${weekend}, "file": "${file}", "stamped": null, "teaches": [{"node": id, "line": n}], "audit": ""} with one entry per node, at the line where the child first does it.
Run ${BOOK}/render_pdf.sh and fix until it passes (it runs build.py, claims.py and quiz_lint.py).
Return file, blocks, checks, teaches, build (last lines of the output), concerns.`, { label: 'write', phase: 'Write', schema: WROTE, model: M.writer })
  if (!wrote) return { status: 'BLOCKED', at: 'Write', stops, choice, design }
}

// Audit loop: the graph gate, the precision gate and the prefix gate, then one fixer, until all pass or MAX rounds.
phase('Audit')
const trail = []
let passed = false, last = null
const audited = MODE === 'audit' ? `weekend file ${file} (audit mode)` : `weekend ${weekend}, ${file}`
for (let round = 1; round <= MAX && !passed; round++) {
  const graph = await tool(`${TOOL} audit ${file} --json`, `audit:graph-${round}`, 'Audit')
  const precision = await guarded(`${HOUSE}

Check ${audited} statement by statement against the graph. Read ${BOOK}/src/${file} and, for context, the weekends before it.
For every statement about language models, chatbots, LLMs, chance, counting or how a machine works, find the graph node that covers it (search graph.json by id, name, definition and competence_check) and compare. Report a finding when the statement is wrong (kind wrong), out of date (kind outdated), or imprecise in a way that a later weekend would have to undo (kind imprecise); a quiz that marks as wrong an answer that is true of current practice is kind wrong. Wrong, outdated and off-path findings block the stamp; imprecise ones are fixed but do not block, so use imprecise only for wording that a later weekend would have to correct. Simplifications that the book names as simplifications are fine.
These nodes are off the path to the target (tool audit): ${JSON.stringify(graph.off_path)}. For each, report the passage that teaches it as an off-path finding, with the text to cut or replace.
Return findings (line, quote, kind, evidence, fix), checked, concerns. Edit nothing.`, { label: `audit:precision-${round}`, phase: 'Audit', schema: PRECISION, model: M.checker })
  const span = await tool(`${TOOL} ranges ${file} --json`, `audit:ranges-${round}`, 'Audit')
  const prefix = await workflow({ scriptPath: '~/.claude/skills/progressive-course/prefix-audit.workflow.js' }, {
    blocks: `${BOOK}/book.blocks.html`, round: `nwm-${file.replace('.html', '')}-${round}`, cwd: BOOK, reportDir: `${BOOK}/audit`,
    ranges: span.ranges, readers: span.ranges.length,
    assumed: `${COURSE}/next-word-machine-course-plan.md`, reader: 'a child of 8 to 10 reading together with a parent; short English sentences' })
  const pf = (precision && precision.findings) || []
  const blocking = pf.filter(f => f.kind !== 'imprecise')  // imprecise findings are fixed but do not block a stamp
  const pc = prefix ? (prefix.confirmed || []).length + (prefix.other || []).length : -1
  last = { round, offPath: graph.off_path, notCurrent: graph.not_current, precision: pf.length, blocking: blocking.length, prefixStop: prefix && prefix.stopRuleMet, prefixFindings: pc }
  trail.push(last)
  log(`round ${round}: off-path ${graph.off_path.length}, precision ${pf.length} (${blocking.length} blocking), prefix findings ${pc}, stop rule ${prefix && prefix.stopRuleMet}`)
  passed = !!(precision && prefix && prefix.stopRuleMet && !graph.off_path.length && !graph.not_current.length && !blocking.length)
  if (passed && !pc) break
  // a passing round still has its non-blocking findings fixed once before the stamp (the progressive-course stop rule)
  const fix = await guarded(`${HOUSE}

Apply the audit findings to ${BOOK}/src/${file} (and only that weekend; a weekend already done by a learner (${COURSE}/progress.json, private, may be absent) is never edited: report its findings as declined with evidence "done by a learner").
Graph audit (tool): off-path ${JSON.stringify(graph.off_path)}, not current ${JSON.stringify(graph.not_current)}. Cut or replace each off-path passage, and remove its node from the snapshot's teaches list in stamps.json; a node listed only through a taught_in field in research_notes is a record: leave the record, and note the cut in the snapshot's audit field.
Precision findings: ${JSON.stringify(pf)}
Prefix audit: confirmed ${JSON.stringify(prefix ? prefix.confirmed : 'not run')}; other ${JSON.stringify(prefix ? prefix.other : [])}; reports in ${BOOK}/audit/.
Fix every finding, keeping the checks after every concept and the line numbers in stamps.json teaches in step with the file. Decline a finding only with evidence (run it, or quote graph.json). Run ${BOOK}/render_pdf.sh until it passes.
Return applied, declined (finding, evidence), build (last lines), concerns.`, { label: `audit:fix-${round}`, phase: 'Audit', schema: FIXED, model: M.fixer })
  trail[trail.length - 1].fixed = fix ? fix.applied : 'blocked'
  if (!fix || passed) break
}

if (!passed) return { status: 'NOT_STAMPED', file, weekend, trail, choice, design, wrote, stops }

phase('Stamp')
const stamp = await guarded(`${HOUSE}

All gates passed for ${file} (trail: ${JSON.stringify(trail)}). In ${COURSE}/stamps.json set the snapshot for ${file}: "stamped": "${A.date}", and "audit": one line with the trail and the gates passed. Append a dated entry for this weekend to ${COURSE}/RESEARCH.md: the nodes taught (with line), the design spec path, the audit trail, and what was cut. Then run python3 ${ROOT}/viewer/payload.py bundle and python3 ${ROOT}/merge.py, and return their last lines as output.`, { label: 'stamp', phase: 'Stamp', schema: TEXT, model: M.writer })
return { status: stamp ? 'STAMPED' : 'BLOCKED', at: stamp ? null : 'Stamp', file, weekend, trail, choice, design, wrote, stamp: stamp && stamp.output, stops }
