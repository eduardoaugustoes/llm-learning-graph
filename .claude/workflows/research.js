export const meta = {
  name: 'research',
  description: 'Run one research round on the LLM learning graph from a config (docs/workflows/rounds/*.json): per part research, independent source verification, at most one fix round, then one merge check over all parts',
  whenToUse: 'Expanding or auditing the graph in ~/llm-learning-graph. Pass the round config JSON as args (read the file, pass the object). See docs/workflows/README.md and the graph-research skill.',
  phases: [
    { title: 'Parts', detail: 'per part, pipelined: research (template + round brief) -> verify every cited source -> fix rejects (at most one round)' },
    { title: 'Merge check', detail: 'one agent runs merge.py --extra over the round folder and reports problems, cycles and id conflicts; no commit' },
  ],
}

// The config is the single source of a run; docs/workflows/README.md documents every field.
const C = args
if (!C || !Array.isArray(C.parts) || !C.round || !C.brief) throw new Error('research: pass the round config object as args (docs/workflows/rounds/<id>.json)')

const ROOT = C.root || '/path/to/llm-learning-graph'
const ROUND = `${ROOT}/${C.round}`
const BRIEF = `${ROOT}/${C.brief}`
const TEMPLATE = `${ROOT}/${C.template || 'research_notes/BRIEF_TEMPLATE.md'}`
const SCRATCH = C.scratch
if (!SCRATCH) throw new Error('research: config.scratch (the session scratchpad folder for this run) is required')
const D = Object.assign({ researcher: 'opus', verifier: 'opus', writer: 'opus', maxFixRounds: 1 }, C.defaults || {})

// Field names are the safe ones from the template: needed_by, link, replaced_by_or_status, evidence.
// Prompts ask for decisions, evidence and consequences only (README, "The safety rule").
const RESEARCH = { type: 'object', properties: {
  status: { type: 'string', enum: ['DONE', 'PARTIAL', 'BLOCKED'] },
  nodes: { type: 'integer' }, edges: { type: 'integer' }, excluded: { type: 'integer' },
  files: { type: 'array', items: { type: 'string' } },
  gaps: { type: 'string', description: 'sources you could not open and claims left out, one line each' },
  concerns: { type: 'string' } }, required: ['status', 'nodes', 'edges', 'excluded', 'files', 'gaps', 'concerns'] }
const VERIFY = { type: 'object', properties: {
  accept: { type: 'integer' }, acceptModified: { type: 'integer' }, reject: { type: 'integer' },
  droppedSources: { type: 'integer', description: 'sources removed as fabricated, unreachable or snippet-only' },
  rejects: { type: 'array', items: { type: 'object', properties: {
    node: { type: 'string' },
    evidence: { type: 'string', description: 'URL and the passage re-read, or what the page actually says' },
    fix: { type: 'string', description: 'what would make it acceptable: a source to read, a merge into an existing id, or remove' } },
    required: ['node', 'evidence', 'fix'] } },
  unopened: { type: 'string', description: 'sources you could not open, one line each' },
  concerns: { type: 'string' } }, required: ['accept', 'acceptModified', 'reject', 'droppedSources', 'rejects', 'unopened', 'concerns'] }
const FIX = { type: 'object', properties: {
  resourced: { type: 'integer', description: 'rejected nodes kept with a newly fetched source' },
  removed: { type: 'integer' }, merged: { type: 'integer', description: 'rejected nodes folded into an existing id' },
  nodes: { type: 'integer' }, edges: { type: 'integer' }, concerns: { type: 'string' } },
  required: ['resourced', 'removed', 'merged', 'nodes', 'edges', 'concerns'] }
const MERGE = { type: 'object', properties: {
  ok: { type: 'boolean' },
  summary: { type: 'string', description: 'the Subgraphs, Nodes, Status, Evidence tags and Problems lines of merge.py, verbatim' },
  problems: { type: 'array', items: { type: 'string' } },
  cycles: { type: 'array', items: { type: 'string' } },
  conflicts: { type: 'array', items: { type: 'string' }, description: 'ids defined by two parts or by a part and an existing subgraph with a different meaning; ids that need an alias' },
  concerns: { type: 'string' } }, required: ['ok', 'summary', 'problems', 'cycles', 'conflicts', 'concerns'] }

const stops = []
const looksStopped = r => !r || /safety|safeguard|classifier|reasoning_extraction|usage polic/i.test(r.concerns || '')

// A safety stop gets one fresh agent that continues from the files on disk; a second stop blocks only this part.
async function guarded(prompt, opts, part) {
  let r = await agent(prompt, opts)
  if (!looksStopped(r)) return r
  stops.push({ label: opts.label, attempt: 1, result: r ? 'concern: ' + r.concerns : 'no result' })
  log(`${opts.label}: stopped (${r ? 'safety-looking concern' : 'no result'}), one fresh retry`)
  r = await agent(`${prompt}

A previous attempt at this step ended early. First read what is already on disk (the output files named above) and continue from there; keep everything already written that meets the template.`,
    Object.assign({}, opts, { label: opts.label + '-retry' }))
  if (!looksStopped(r)) return r
  stops.push({ label: opts.label + '-retry', attempt: 2, result: r ? 'concern: ' + r.concerns : 'no result' })
  log(`${opts.label}: stopped twice, part ${part.key} BLOCKED`)
  return null
}

function common(P) {
  const O = P.out
  return `Project: a personal prerequisite graph (DAG) of the science behind frontier LLMs, repo ${ROOT}. Run: ${C.id}. Part: ${P.key} (${P.area}).
Read first: ${TEMPLATE} (the rules every round follows), then ${BRIEF} (this round's scope). ${C.context || ''}
This part owns the id prefixes ${(P.prefixes || []).join(', ') || '(see the round brief)'}. Leaves to expand: ${(P.leaves || []).join(', ') || '(see the round brief)'}. ${P.note || ''}
Output files, in ${ROUND}/: ${O.subgraph}, ${O.notes}${O.verdicts ? ', ' + O.verdicts : ''}${O.verifyNotes ? ', ' + O.verifyNotes : ''}. Write no other file in the repo. Never edit graph.json, never commit, never touch another part's files or any historical subgraph_*, verdicts_* or notes_* file outside these names.
Scratch only in ${SCRATCH}/${P.key}/; never use rm, discard with mv ... ~/.Trash/<unique name>. Do not dispatch subagents.
Write decisions, evidence (URL plus the passage re-read, or file:line) and consequences. Do not write out your own deliberation anywhere.`
}

async function research(P) {
  const O = P.out
  const r = await guarded(`${common(P)}

You are the researcher for part ${P.key}. Follow the template and the round brief: sourced deep research from current sources, the currency rule, the actionable-node rules, the output JSON shape with the field names the template gives. Write ${ROUND}/${O.subgraph} early and keep it valid JSON as you go; write ${ROUND}/${O.notes} at the end.
Return status (DONE, PARTIAL if you stopped with valid files but leaves left unexpanded, BLOCKED if nothing usable), counts of nodes, edges and excluded in the file, the files written, gaps, concerns.`,
    { label: `research:${P.key}`, phase: 'Parts', schema: RESEARCH, model: P.model || D.researcher }, P)
  if (!r) return { key: P.key, status: 'BLOCKED', blockedAt: 'research' }
  if (r.status === 'BLOCKED') { log(`${P.key}: research BLOCKED: ${r.concerns}`); return { key: P.key, status: 'BLOCKED', blockedAt: 'research', research: r } }
  log(`${P.key}: research ${r.status}, ${r.nodes} nodes, ${r.edges} edges, ${r.excluded} excluded`)
  return { key: P.key, status: r.status, research: r }
}

async function verify(prev, P) {
  if (!prev || prev.status === 'BLOCKED') return prev
  const O = P.out
  const v = await guarded(`${common(P)}

You are an independent verifier for part ${P.key}; you did not write it. Input: ${ROUND}/${O.subgraph} and ${ROUND}/${O.notes}.
For every node:
1. Re-open each cited source (in_the_world, used_in, learn_from). Check that the page exists, that its title, year and authors match, and that it says what the claim says, with the numbers, dates and model names given. Read in full where possible, not the abstract or a search snippet.
2. Check the node against the template: a "You can ..." competence_check, a specific learn_from, the necessity test (the parent's check fails without it), the currency rule, a canonical id (search the existing subgraph files and aliases.json for the same concept).
3. Verdict: accept, accept-modified (you corrected it in place) or reject.
Edit ${ROUND}/${O.subgraph} for accept-modified nodes only: correct the fields, and drop every source whose title is fabricated or that you could not confirm beyond a search snippet (keep the node if another confirmed source remains; otherwise it is a reject). Leave rejected nodes in the file for the fix step.
Write the per-node verdicts to ${ROUND}/${O.verdicts} as {"part": "${P.key}", "verdicts": [{"node": "...", "verdict": "accept|accept-modified|reject", "evidence": "URL and the passage re-read", "source_check": "what you re-read and found", "fix": "..."}]} and a short ${ROUND}/${O.verifyNotes}: counts, every reject and modification with its evidence, what you could not open.
Return the counts, the rejects with evidence and fix, the dropped-source count, unopened sources, concerns.`,
    { label: `verify:${P.key}`, phase: 'Parts', schema: VERIFY, model: D.verifier }, P)
  if (!v) return Object.assign({}, prev, { status: 'BLOCKED', blockedAt: 'verify' })
  log(`${P.key}: verify ${v.accept} accept, ${v.acceptModified} modified, ${v.reject} reject, ${v.droppedSources} sources dropped`)
  return Object.assign({}, prev, { verify: v })
}

async function fix(prev, P) {
  if (!prev || prev.status === 'BLOCKED' || !prev.verify || !prev.verify.reject) return prev
  if (D.maxFixRounds < 1) { log(`${P.key}: ${prev.verify.reject} rejects left in the file (maxFixRounds 0)`); return prev }
  const O = P.out
  const f = await guarded(`${common(P)}

Fix step for part ${P.key} (one round, no re-verification follows). The verifier rejected these nodes in ${ROUND}/${O.subgraph}:
${JSON.stringify(prev.verify.rejects, null, 2)}
For each: either find and read a current source that supports it (tag fetched, with the passage) and correct the node, or fold it into the existing id the verifier names, or remove it. After removing or folding, fix the edges so none dangles and every remaining node still reaches the leaves the part expands. Append a "Fix round" section to ${ROUND}/${O.verifyNotes} listing each rejected node and what was done, with the evidence. Do not touch accepted nodes.
Return the counts resourced, removed and merged, the node and edge counts now in the file, concerns.`,
    { label: `fix:${P.key}`, phase: 'Parts', schema: FIX, model: D.writer }, P)
  if (!f) return Object.assign({}, prev, { status: 'BLOCKED', blockedAt: 'fix' })
  if (f.resourced) log(`${P.key}: fix re-sourced ${f.resourced} node(s) that no verifier re-checked`)
  return Object.assign({}, prev, { fix: f })
}

phase('Parts')
const parts = await pipeline(C.parts, (_, P) => research(P), (prev, P) => verify(prev, P), (prev, P) => fix(prev, P))

const done = parts.filter(p => p && p.status !== 'BLOCKED')
phase('Merge check')
let merge = null
if (done.length) {
  merge = await guarded(`Project: the LLM learning graph, repo ${ROOT}. Run: ${C.id}. You check that this round merges; you change nothing in the repo.
Parts finished: ${done.map(p => p.key).join(', ')}. Their subgraph files are in ${ROUND}/ (${C.parts.filter(P => done.some(p => p.key === P.key)).map(P => P.out.subgraph).join(', ')}).
1. In ${ROOT} run python3 merge.py and keep its output (the baseline), then python3 merge.py --extra "${ROUND}" (check only; it never writes). Quote the Subgraphs, Nodes, Status, Evidence tags and Problems lines of the second run verbatim in summary.
2. List every problem line, every cycle, and every id conflict: an id defined in two parts, or a new id whose concept already exists under another id in research_notes/Recursive expansion/subgraph_B*.json, research_notes/Atoms/subgraph_*.json or aliases.json. For each conflict give both ids and the files.
3. ok is true only when the second run has 0 problems and no cycles.
Do not edit any file, do not write graph.json, do not commit: the controller merges. Scratch only in ${SCRATCH}/merge-check/; never rm.`,
    { label: 'merge-check', phase: 'Merge check', schema: MERGE, model: D.writer }, { key: 'merge-check' })
} else {
  log('merge check skipped: every part is BLOCKED')
}

const result = {
  run: C.id,
  parts: C.parts.map((P, k) => {
    const p = parts[k] || { key: P.key, status: 'BLOCKED', blockedAt: 'pipeline' }
    return {
      key: P.key, status: p.status, blockedAt: p.blockedAt || null,
      counts: p.fix ? { nodes: p.fix.nodes, edges: p.fix.edges, excluded: p.research ? p.research.excluded : null }
        : p.research ? { nodes: p.research.nodes, edges: p.research.edges, excluded: p.research.excluded } : null,
      verdicts: p.verify ? { accept: p.verify.accept, acceptModified: p.verify.acceptModified, reject: p.verify.reject, droppedSources: p.verify.droppedSources } : null,
      fix: p.fix ? { resourced: p.fix.resourced, removed: p.fix.removed, merged: p.fix.merged } : null,
      gaps: p.research ? p.research.gaps : null,
    }
  }),
  blocked: C.parts.filter((P, k) => !parts[k] || parts[k].status === 'BLOCKED').map(P => P.key),
  stops,
  merge,
}
log(`done: ${result.parts.length - result.blocked.length} parts finished, ${result.blocked.length} blocked, ${stops.length} stop(s), merge ${merge ? (merge.ok ? 'ok' : 'NOT ok') : 'not run'}`)
return result
