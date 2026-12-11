export const meta = {
  name: 'lesson-explore',
  description: 'Before a weekend is written: propose several routes for the next weekends, sketch for each the breakdown into child atoms and the hands-on project, and rank them; changes nothing in the book or the graph',
  whenToUse: 'The mentor wants to see ahead: alternatives for the next weekends of a course in ~/llm-learning-graph/lessons/, ranked, before running the lesson workflow on the chosen one. Args {scratch, state: {status, next} file paths, ahead, routes}; see docs/workflows/README.md, "The lesson-explore workflow".',
  phases: [
    { title: 'Routes', detail: 'one agent proposes distinct routes for the next weekends from the graph frontier' },
    { title: 'Explore', detail: 'per route: the breakdown into child atoms, then the hands-on project of its first weekend' },
    { title: 'Rank', detail: 'a judge scores the routes and writes the roadmap' },
  ],
}

// args: scratch (required), root, course, ahead (weekends to look ahead, default 3), routes (default 4),
//   state: {status, next} absolute paths of `lesson_path.py status --json` and `next --json --top 12` output,
//   hints: optional list of route ideas the controller wants covered. models: {framer, explorer, judge}, default fable.
const A = args || {}
const ROOT = A.root || '~/llm-learning-graph'
const COURSE = `${ROOT}/${A.course || 'lessons/next-word-machine'}`
const SCRATCH = A.scratch
if (!SCRATCH) throw new Error('lesson-explore: args.scratch is required')
if (!A.state || !A.state.status || !A.state.next) throw new Error('lesson-explore: args.state {status, next} file paths are required')
const AHEAD = A.ahead || 3
const K = A.routes || 4
const M = Object.assign({ framer: 'fable', explorer: 'fable', judge: 'fable' }, A.models || {})

const HOUSE = `Project: a prerequisite graph (DAG) of the science behind frontier LLMs, repo ${ROOT}; graph.json is the source of truth (nodes with id, name, kind, definition, competence_check; edges [prerequisite, dependent, link]).
The course ${COURSE} is a read-together book for a grown-up and a child of 8 to 10. Each weekend is a snapshot of one section of the graph, cut to a size the child can digest, and it must move the child up the path to the target node in ${COURSE}/stamps.json. A child atom is one idea a child of 8 to 10 learns in one sitting of 45 minutes or less from paper and objects, placed at ages 5-9 by a curriculum source.
Course state: ${A.state.status} (what is taught, done, stamped) and ${A.state.next} (untaught nodes on the path that grow from a taught node). The book text is ${COURSE}/book/src/; the sheets are in ${COURSE}/kit/build.py (P1, P2, P4, P6, P7, P8, P9 are printed and frozen: reusing them is free, changing them is not allowed). ${COURSE}/next-word-machine-course-plan.md is the old plan: history, useful for ideas, not a source of concepts.
Graph tool: python3 ${ROOT}/tools/lesson_path.py status|next|audit <file> (add --json).
This is exploration: write nothing in the repo except where told. Scratch only in ${SCRATCH}/explore/; never use rm, discard with mv ... ~/.Trash/<unique name>. Do not commit. Do not dispatch subagents.
Write decisions, evidence (file:line, a node id with its text quoted from graph.json, or a URL with the passage) and consequences.`

const NODE = { type: 'object', properties: {
  id: { type: 'string', description: 'graph.json id, or new:<proposed-id> for a piece the graph does not have yet' },
  child_sized: { type: 'boolean' } }, required: ['id', 'child_sized'] }
const ROUTES = { type: 'object', properties: {
  routes: { type: 'array', items: { type: 'object', properties: {
    name: { type: 'string', description: 'short, plain English' },
    idea: { type: 'string', description: 'what the child gets out of it, one sentence' },
    weekends: { type: 'array', items: { type: 'object', properties: {
      weekend: { type: 'integer' }, nodes: { type: 'array', items: NODE }, one_line: { type: 'string' } },
      required: ['weekend', 'nodes', 'one_line'] } },
    toward_target: { type: 'string', description: 'which parents of the target node this route reaches or brings closer, by id, with the edge path' },
    decompose: { type: 'array', items: { type: 'string' }, description: 'node ids on the route that are not child-sized' },
    reuses: { type: 'string', description: 'printed sheets, objects and story it reuses (file:line)' } },
    required: ['name', 'idea', 'weekends', 'toward_target', 'decompose', 'reuses'] } },
  concerns: { type: 'string' } }, required: ['routes', 'concerns'] }
const BREAKDOWN = { type: 'object', properties: {
  pieces: { type: 'array', items: { type: 'object', properties: {
    parent: { type: 'string', description: 'the node it breaks down' },
    atom: { type: 'string', description: 'proposed id; reuse an existing graph id when one fits' },
    exists: { type: 'boolean', description: 'true when the atom id is already in graph.json' },
    name: { type: 'string' },
    competence_check: { type: 'string', description: 'what the child does on paper to prove it' },
    placement: { type: 'string', description: 'curriculum source placing it at ages 5-9 (URL and passage), or "none found"' },
    minutes: { type: 'integer' } },
    required: ['parent', 'atom', 'exists', 'name', 'competence_check', 'placement', 'minutes'] } },
  order: { type: 'array', items: { type: 'string' }, description: 'atoms in teaching order' },
  weekends_needed: { type: 'integer', description: 'weekends to teach the whole route at about 2 hours a weekend' },
  graph_change: { type: 'string', description: 'new nodes and edges the merge would add, as counts and a short list' },
  hard_part: { type: 'string', description: 'the piece most likely to be too big for a child of 8 to 10, and the evidence' },
  concerns: { type: 'string' } }, required: ['pieces', 'order', 'weekends_needed', 'graph_change', 'hard_part', 'concerns'] }
const PROJECT = { type: 'object', properties: {
  title: { type: 'string' },
  materials: { type: 'array', items: { type: 'string' } },
  saturday: { type: 'string', description: 'what the child does with their hands, step by step, and the atom each step teaches' },
  sunday: { type: 'string', description: 'the make or play part' },
  check: { type: 'string', description: 'the paper check, and the competence_check it proves' },
  later: { type: 'array', items: { type: 'string' }, description: 'one line per later weekend of the route: its project' },
  new_sheet: { type: 'string' },
  concerns: { type: 'string' } }, required: ['title', 'materials', 'saturday', 'sunday', 'check', 'later', 'new_sheet', 'concerns'] }
const RANKED = { type: 'object', properties: {
  ranking: { type: 'array', items: { type: 'object', properties: {
    route: { type: 'string' }, rank: { type: 'integer' },
    scores: { type: 'object', properties: { goal: { type: 'integer' }, granularity: { type: 'integer' }, hands_on: { type: 'integer' }, continuity: { type: 'integer' }, cost: { type: 'integer' } }, required: ['goal', 'granularity', 'hands_on', 'continuity', 'cost'] },
    benefits: { type: 'string' }, risks: { type: 'string' },
    choose: { type: 'array', items: { type: 'string' }, description: 'node ids to pass to the lesson workflow as choose for the first weekend of this route' } },
    required: ['route', 'rank', 'scores', 'benefits', 'risks', 'choose'] } },
  roadmap: { type: 'string', description: 'absolute path of the roadmap written' },
  concerns: { type: 'string' } }, required: ['ranking', 'roadmap', 'concerns'] }

phase('Routes')
const framed = await agent(`${HOUSE}

Propose ${K} distinct routes for the next ${AHEAD} weekends, starting with the first weekend not yet in stamps.json. Read the state files, the target node and its parents in graph.json, the done weekends in ${COURSE}/book/src/, and the sheets in kit/build.py.
Routes must differ in the first weekend's main node, not only in order. Each route moves up the path to the target; name, by id, which parents of the target it reaches or brings closer. A route may use a node the graph does not have yet (id new:<proposed-id>); mark every node that is not child-sized so it is broken down.
${A.hints && A.hints.length ? 'Cover these ideas among the routes: ' + A.hints.join('; ') : ''}
Return routes (name, idea, weekends with nodes and one_line, toward_target, decompose, reuses) and concerns.`, { label: 'routes', phase: 'Routes', schema: ROUTES, model: M.framer })
if (!framed || !framed.routes.length) return { status: 'BLOCKED', at: 'Routes', framed }
log(`routes: ${framed.routes.map(r => r.name).join(' | ')}`)

const explored = await pipeline(framed.routes,
  (route, _r, i) => agent(`${HOUSE}

Route ${i + 1}, "${route.name}": ${JSON.stringify(route)}
Break every node of this route that is not child-sized into child atoms, down to the level of ${ROOT}/research_notes/Kid floor/ (read BRIEF.md there and two of its subgraph files for the unit). Reuse graph.json atoms when one fits (search by id, name and competence_check). For each new atom find a curriculum source placing it at ages 5-9 (a national curriculum, a state standard, or a published scheme of work), with the URL and the passage.
Return pieces, order, weekends_needed, graph_change, hard_part, concerns.`, { label: `breakdown:${i + 1}`, phase: 'Explore', schema: BREAKDOWN, model: M.explorer }),
  (breakdown, route, i) => breakdown && agent(`${HOUSE}

Route ${i + 1}, "${route.name}": ${JSON.stringify(route)}
Its breakdown into child atoms: ${JSON.stringify(breakdown)}
Design the hands-on project of the route's first weekend. Weekend 1 worked because the child did the real thing with their hands (a tally table of the story, sheet P2) and the concept was exactly that action; Weekend 2 turned the table into slips in cups and chances. Make each atom one action like that, with a paper check that proves its competence_check. Home materials and the printed sheets; at most one new sheet. Saturday is new ideas, Sunday is make or play. Then one line per later weekend of the route.
Return title, materials, saturday, sunday, check, later, new_sheet, concerns.`, { label: `project:${i + 1}`, phase: 'Explore', schema: PROJECT, model: M.explorer }).then(project => ({ route, breakdown, project })),
)
const ok = explored.filter(Boolean)
if (!ok.length) return { status: 'BLOCKED', at: 'Explore', framed }

phase('Rank')
const ranked = await agent(`${HOUSE}

${ok.length} routes for the next weekends, each with its breakdown into child atoms and its first hands-on project:
${ok.map((x, i) => `Route ${i + 1}: ${JSON.stringify(x)}`).join('\n\n')}
Score each route from 1 to 5 on: goal (how far up the path to the target it moves the child, by edges to the target's parents in graph.json), granularity (every atom child-sized, placement evidence found, few new atoms without a source), hands_on (the child's hands do the concept and the check proves it), continuity (builds on Weekends 1 and 2 and the printed sheets), cost (fewer new nodes, no change to printed sheets, fewer weekends to a visible payoff). Rank them, with benefits and risks for each, and the node ids to pass to the lesson workflow as choose for the route's first weekend.
Write the roadmap to ${COURSE}/design/roadmap-weekend${(ok[0].route.weekends[0] || {}).weekend || 'next'}.md: the ranking table, per route the weekends, the atoms in order, the first project, benefits, risks, and the choose list.
Return ranking, roadmap (path), concerns.`, { label: 'rank', phase: 'Rank', schema: RANKED, model: M.judge })
return { status: ranked ? 'RANKED' : 'BLOCKED', ranked, explored: ok }
