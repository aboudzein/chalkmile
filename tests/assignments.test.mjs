import test from 'node:test'
import assert from 'node:assert/strict'
import { mkdtemp, rm } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { Client } from '@modelcontextprotocol/sdk/client/index.js'
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js'
import { previewHandler, localStore } from '../scripts/preview-handler.mjs'
import { chatPrompt, connectedPrompt, recapRequest } from '../src/assignments/coach.mjs'
import { conceptSketches } from '../supabase/functions/learn/assignments/facts.mjs'
import { sample, exampleJournal } from '../src/assignments/example.mjs'
import catalog from '../supabase/functions/learn/catalog.json' with { type: 'json' }
import {
  assignment,
  skills,
  emptyJournal,
  advance,
  importText,
  coachContext,
  mastery,
  appendOnce,
  fromRows,
} from '../supabase/functions/learn/assignments/journal.mjs'

const update = (revision, ...entries) => ({
  assignment_id: assignment.id,
  version: 1,
  revision,
  entries,
})
const pause = {
  message: 'brief',
  status: 'paused',
  summary: 'Asked Mark about the desk log.',
  next_question: 'Who can confirm the room?',
}
const resolved = sample[0]
const exampleItem = resolved.evidence[0]
const directory = async (t) => {
  const root = await mkdtemp(join(tmpdir(), 'chalkmile-test-'))
  t.after(() => rm(root, { recursive: true, force: true }))
  return root
}

test('Northstar starts with the unconfirmed room, only the current message and no prescribed stack', () => {
  const fresh = coachContext(emptyJournal())
  assert.equal(fresh.current.id, 'brief')
  assert.equal(fresh.current.files.length, 3)
  assert.equal(fresh.completed, false)
  assert.deepEqual(fresh.previous_messages, [])
  assert.doesNotMatch(JSON.stringify(fresh.current), /RAG|retrieval|cosine|prototype|vector/)
  assert.deepEqual(Object.keys(fresh.optional_tools), ['framing'])
  for (const scene of assignment.scenes.slice(1)) {
    assert.ok(!JSON.stringify(fresh).includes(scene.subject))
    for (const file of scene.files) assert.ok(!JSON.stringify(fresh).includes(file.title))
  }
  assert.deepEqual(
    [...new Set(assignment.scenes.flatMap((s) => s.topics))].sort(),
    Object.keys(skills).sort(),
  )
})

test('paused handoffs preserve a specific question and do not advance or award evidence', () => {
  const fresh = emptyJournal()
  const journal = advance(fresh, update(0, pause))
  assert.equal(journal.position, 0)
  assert.equal(coachContext(journal).resume, pause.next_question)
  assert.deepEqual(mastery(journal.history), {})
  assert.deepEqual(fresh, emptyJournal())
  const next = advance(journal, update(1, resolved))
  const context = coachContext(next)
  assert.equal(context.current.id, 'demo')
  assert.equal(context.decisions.length, 1)
  assert.deepEqual(context.previous_messages[0].files, assignment.scenes[0].files)
  assert.doesNotMatch(JSON.stringify(context), /Help desk trace|Two live case records/)
})

test('accept a chat recap with several decisions, preview it safely, and reject incomplete or forged shapes', () => {
  const batch = update(0, ...sample)
  const parsed = importText('```json\n' + JSON.stringify(batch) + '\n```')
  assert.deepEqual(parsed, batch)
  const multiline =
    'Here is your note.\r\n```json\r\n' + JSON.stringify(batch) + '\r\n```\r\nSee you soon.'
  assert.deepEqual(importText(multiline), batch)
  assert.throws(() => importText(multiline + '\n' + multiline), /one recap/)
  assert.deepEqual(importText(packetWithNulls()), update(0, pause))
  function packetWithNulls() {
    return JSON.stringify(update(0, { ...pause, evidence: null }))
  }
  const result = advance(emptyJournal(), parsed)
  assert.equal(result.revision, 1)
  assert.equal(result.position, 4)
  assert.equal(coachContext(result).resume, sample.at(-1).next_question)
  for (const data of [
    { ...batch, assignment_id: 'unknown' },
    { ...batch, version: 2 },
    { ...batch, entries: [] },
    { ...batch, user_id: 'different' },
    { ...batch, entries: [{ ...resolved, transcript: 'raw chat' }] },
    update(0, { ...pause, summary: ' ' }),
    update(0, { ...pause, summary: 'x'.repeat(701) }),
    update(0, { ...pause, evidence: [{ ...exampleItem, level: 'master' }] }),
  ])
    assert.throws(() => importText(JSON.stringify(data)))
  assert.throws(() => importText('x'.repeat(40001)), /40,000/)
  assert.throws(() => importText('This is not a recap'), /JSON/)
})

test('no skipping ahead, stale updates, graded guided work or unrelated skill claims', () => {
  for (const batch of [
    update(0, sample[1]),
    update(0, pause, resolved),
    update(0, { ...pause, next_question: undefined }),
    update(1, resolved),
    update(0, resolved, resolved),
    update(0, { ...pause, evidence: [{ ...exampleItem, support: 'guided' }] }),
    update(0, { ...pause, evidence: [{ ...exampleItem, skill: 'cost' }] }),
  ])
    assert.throws(() => advance(emptyJournal(), batch))
  const guided = { ...exampleItem, level: 'use', support: 'guided' }
  const group = advance(emptyJournal(), update(0, { ...pause, evidence: [guided] }))
  assert.equal(mastery(group.history).framing.support, 'guided')
  const independent = { ...guided, support: 'independent' }
  assert.equal(mastery([{ evidence: [independent, guided] }]).framing.support, 'independent')
  assert.equal(mastery([{ evidence: [exampleItem, guided] }]).framing.level, 'understand')
})

test('a final decision can close the assignment once and leave the full record for debrief', () => {
  const last = {
    message: 'change',
    status: 'resolved',
    summary: 'Held the rollout until we can check the case reference or refer the request.',
  }
  const end = advance(exampleJournal, update(exampleJournal.revision, last))
  const final = coachContext(end)
  assert.ok(final.completed)
  assert.equal(final.current, null)
  assert.equal(final.previous_messages.length, 5)
  assert.equal(final.decisions.length, 5)
  assert.throws(() => advance(end, update(end.revision, last)), /already closed/)
  assert.match(chatPrompt(end), /engagement is complete/)
  assert.doesNotMatch(chatPrompt(end), /Exact format/)
})

test('chat and connected prompts preserve mentor boundaries, resume context and privacy', () => {
  const journal = advance(emptyJournal(), update(0, pause))
  const text = chatPrompt(journal, 'framing')
  for (const fragment of [
    pause.next_question,
    'revision 1',
    'Chalkmile recap',
    'AI-generated work alone',
    skills.framing.bridge,
    'Harbor House room list',
    'Two live case records',
  ])
    assert.ok(text.includes(fragment))
  assert.doesNotMatch(text, /_chalkmile|sb_publishable|service_role/)
  const connected = connectedPrompt('http://localhost:4321/_chalkmile/private', true)
  assert.match(connected, /get_assignment/)
  assert.match(connected, /record_assignment/)
  assert.doesNotMatch(connected, /Two live case records|Maya Chen|Harbor House/)
  assert.match(connectedPrompt('https://localhost/functions/v1/learn', false), /OAuth/)
  const request = recapRequest(journal)
  assert.match(request, /revision 1/)
  assert.match(request, /since the last saved recap/)
  assert.ok(!request.includes(pause.next_question))
  assert.ok(!request.includes('Two live case records'))
})

test('append is idempotent, never overwrites a racing note, and keeps device profiles isolated', async (t) => {
  const root = await directory(t)
  const first = localStore('first', root)
  const second = localStore('second', root)
  const batch = update(0, pause)
  const saved = await appendOnce(first, batch, 'recap')
  assert.deepEqual(await appendOnce(first, batch, 'recap'), saved)
  await assert.rejects(appendOnce(first, update(0, resolved), 'mcp'), /changed/)
  assert.deepEqual(await second.list(), [])
  const again = localStore('first', root)
  assert.deepEqual(fromRows(await again.list()), saved)
  const races = await Promise.allSettled([
    appendOnce(first, update(1, resolved), 'mcp'),
    appendOnce(again, update(1, pause), 'mcp'),
  ])
  assert.equal(races.filter((r) => r.status === 'fulfilled').length, 1)
  assert.equal((await first.list()).length, 2)
})

test('a real MCP client can start, ask for relevant course examples and resume in a fresh client', async (t) => {
  const root = await directory(t)
  async function connect() {
    const handler = previewHandler(localStore('mcp', root), catalog)
    const client = new Client({ name: 'tests', version: '1' })
    const transport = new StreamableHTTPClientTransport(new URL('http://localhost/mcp'), {
      fetch: async (url, init) =>
        init.method === 'POST'
          ? handler.fetch(new Request(url, init))
          : new Response(null, { status: 405 }),
    })
    await client.connect(transport)
    t.after(() => client.close())
    const run = async (name, args = {}) => {
      const response = await client.callTool({
        name,
        arguments: name === 'list_assignments' ? {} : { assignment_id: assignment.id, ...args },
      })
      if (response.isError) throw Error(response.content[0].text)
      return JSON.parse(response.content[0].text)
    }
    return { client, run }
  }
  const { client, run } = await connect()
  assert.deepEqual((await client.listTools()).tools.map((t) => t.name).sort(), [
    'get_assignment',
    'get_assignment_concept',
    'list_assignments',
    'record_assignment',
  ])
  assert.equal((await run('list_assignments'))[0].id, 'northstar-last-bus')
  await assert.rejects(run('get_assignment_concept', { skill: 'cost' }), /current assignment/)
  await assert.rejects(run('record_assignment', update(0, ...sample.slice(0, 2))))
  let ctx = await run('get_assignment')
  const seen = new Set()
  for (const entry of sample) {
    assert.equal(ctx.current.id, entry.message)
    for (const key of Object.keys(ctx.optional_tools)) {
      if (seen.has(key)) continue
      const value = await run('get_assignment_concept', { skill: key })
      assert.equal(value.topic, catalog[skills[key].course].lessons[skills[key].lesson].title)
      assert.ok(value.example.length > 1)
      assert.equal(value.case_visual, conceptSketches[key])
      assert.ok(value.case_example.example && value.case_example.transfer)
      assert.equal(value.answer, undefined)
      seen.add(key)
    }
    const args = update(ctx.revision, entry)
    ctx = await run('record_assignment', args)
    assert.deepEqual(await run('record_assignment', args), ctx)
  }
  assert.equal(seen.size, Object.keys(skills).length)
  const second = await connect()
  assert.deepEqual(await second.run('get_assignment'), ctx)
  const journal = await second.run('get_assignment', { view: 'journal' })
  assert.equal(journal.position, 4)
  assert.equal(journal.history.length, 5)
  assert.equal(ctx.previous_messages.length, 4)
  assert.equal(ctx.resume, sample.at(-1).next_question)
  assert.equal(ctx.evidence.applicability.level, 'design')
})

test('two similar quotes have different evidence chains and the pilot numbers reconcile', () => {
  const incident = assignment.scenes.find((s) => s.id === 'incident')
  assert.equal(incident.files.find((f) => f.id === 'replay').lines.length, 3)
  assert.match(incident.interviews.Lea, /on hold.*reserved for your family/)
  const cosine = (x, y) => (3 * x + 4 * y) / (5 * Math.hypot(x, y))
  assert.equal(cosine(6, 8), 1)
  assert.equal(cosine(4, 3), 0.96)
  const pilot = assignment.scenes.find((s) => s.id === 'decision')
  const rows = pilot.files[0].lines.slice(1, 3).map((line) => line.match(/\d+/g).map(Number))
  assert.deepEqual(rows, [
    [88, 8, 4],
    [76, 1, 23],
  ])
  const minutes = ([, wrong, sent]) => 40 * wrong + 5 * sent
  const hybrid = [rows[0][0] - 3, rows[0][1] - 6, rows[0][2] + 9]
  for (const row of [...rows, hybrid])
    assert.equal(
      row.reduce((a, b) => a + b),
      100,
    )
  assert.deepEqual([...rows, hybrid].map(minutes), [340, 155, 145])
  assert.equal(hybrid[2], 13)
})
