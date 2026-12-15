import test from 'node:test'
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import chapters from '../film/the-last-bus/chapters.json' with { type: 'json' }
import transcript from '../film/the-last-bus/transcript.json' with { type: 'json' }
import {
  assignment,
  advance,
  appendOnce,
  coachContext,
  emptyJournal,
  mastery,
  simulatedPay,
} from '../supabase/functions/learn/assignments/journal.mjs'
import {
  sketches,
  draft,
  conceptSketches,
  pages,
  pilot,
  queryVector,
  room,
  rollout,
} from '../supabase/functions/learn/assignments/facts.mjs'
import { chatPrompt, connectedPrompt } from '../src/assignments/coach.mjs'
import { sample, exampleJournals } from '../src/assignments/example.mjs'
import { payNotice } from '../src/assignments/payFormat.mjs'

const update = (revision, ...entries) => ({
  assignment_id: assignment.id,
  version: assignment.version,
  revision,
  entries,
})
const hold = {
  message: 'brief',
  status: 'paused',
  summary: 'Maya found a hold.',
  next_question: 'What does the entry say?',
}
const last = {
  message: 'change',
  status: 'resolved',
  summary: 'I would ask for a verified case reference and send unknown cases for review.',
}

test('the tutor can open with each colleague and only sees the episodes the learner has reached', () => {
  const context = coachContext(emptyJournal())
  assert.equal(context.episode_count, assignment.scenes.length)
  assert.equal(context.role, 'Product engineer')
  for (const [key, person] of Object.entries(assignment.people)) {
    assert.ok(context.interviews[person.name.split(' ')[0]])
    assert.equal(context.characters[key].quote, person.quote)
    const plain = chatPrompt(emptyJournal(), undefined, key)
    const connected = connectedPrompt('http://127.0.0.1:4321/preview', true, undefined, key)
    for (const prompt of [plain, connected]) {
      assert.ok(prompt.includes('I chose to speak with ' + person.name))
      assert.ok(prompt.includes(person.greeting))
    }
    assert.ok(!connected.includes(assignment.scenes.at(-1).subject))
  }
  let journal = emptyJournal()
  for (const [i, s] of assignment.scenes.entries()) {
    const next = coachContext(journal)
    assert.equal(next.current.episode.number, i + 1)
    assert.equal(next.current.episode.title, s.episode.title)
    assert.equal(next.current.episode.goal, s.episode.goal)
    assert.equal(next.current.episode.pay, s.episode.pay)
    assert.equal(next.current.sketch, sketches[s.id])
    assert.equal(next.achievements.length, i)
    for (const future of assignment.scenes.slice(i + 1)) {
      assert.ok(!JSON.stringify(next).includes(future.episode.title))
      assert.ok(!JSON.stringify(next).includes(future.episode.achievement))
    }
    journal = advance(journal, update(i, i === 4 ? last : sample[i]))
  }
  assert.equal(coachContext(journal).current, null)
  assert.equal(coachContext(journal).achievements.length, 5)
})

test('pay comes from resolved episodes only and is separate from evidence, pauses and retries', async () => {
  const records = []
  const store = {
    list: async () => records,
    append: async (row) => {
      records.push(row)
      return row
    },
  }
  let journal = await appendOnce(store, update(0, hold), 'mcp')
  assert.equal(simulatedPay(journal.position).earned, 0)
  assert.equal(payNotice(0, 0), '')
  const resolved = {
    message: 'brief',
    status: 'resolved',
    summary: 'I will pilot a reference page and track unsupported promises.',
  }
  const packet = update(1, resolved)
  journal = await appendOnce(store, packet, 'mcp')
  assert.deepEqual(mastery(journal.history), {})
  assert.equal(coachContext(journal).simulated_pay.earned, 200)
  assert.equal(coachContext(journal).simulated_pay.cash_value, false)
  assert.equal(coachContext(journal).simulated_pay.next_payment, 400)
  await appendOnce(store, packet, 'mcp')
  assert.equal(records.length, 2)
  await assert.rejects(appendOnce(store, update(2, resolved), 'recap'), /different company message/)
  await assert.rejects(appendOnce(store, update(2, { ...sample[1], pay: 80000 }), 'recap'))
  journal = await appendOnce(store, update(2, ...sample.slice(1)), 'recap')
  assert.equal(journal.position, 4)
  assert.equal(simulatedPay(journal.position).earned, 2000)
  assert.equal(simulatedPay(journal.position).next_payment, 1000)
  assert.match(payNotice(1, 4), /€1,800 simulated pay.*5 unlocked/)
  assert.equal(coachContext(journal).achievements.at(-1).message, 'decision')
  journal = await appendOnce(store, update(3, last), 'mcp')
  assert.equal(simulatedPay(journal.position).earned, 3000)
  assert.equal(simulatedPay(journal.position).next_payment, 0)
  assert.match(payNotice(4, 5), /€1,000 simulated pay.*Story complete/)
  assert.equal(journal.position, assignment.scenes.length)
  assert.equal(coachContext(journal).simulated_pay.earned, simulatedPay(0).contract_total)
  await appendOnce(store, update(3, last), 'mcp')
  assert.equal(records.length, 4)
})

test('Nora’s example reveals her pay and decisions only as each episode is reached', () => {
  assert.deepEqual(
    exampleJournals.map((j) => simulatedPay(j.position).earned),
    [200, 600, 1200, 2000, 2000],
  )
  assert.deepEqual(
    exampleJournals.map((j) => j.history.length),
    [1, 2, 3, 4, 5],
  )
  assert.equal(exampleJournals.at(-1).history.at(-1).status, 'paused')
  assert.equal(simulatedPay(emptyJournal().position).earned, 0)
})
test('the company files, pictures and chat diagrams use consistent room records and match scores', () => {
  const files = assignment.scenes.flatMap((s) => s.files)
  const find = (id) => files.find((f) => f.id === id).lines
  assert.ok(find('listing')[0].includes(room.listed))
  assert.ok(find('listing')[2].includes('Sleeps ' + room.beds))
  assert.ok(find('hold')[0].includes(room.held))
  for (const [i, page] of pages.entries()) {
    assert.ok(find('versions')[i].toLowerCase().includes(page.claim.toLowerCase()))
    assert.ok(sketches.incident.includes(page.score.toFixed(2)))
    if (page.vector) {
      const dot = page.vector.reduce((total, x, i) => total + x * queryVector[i], 0)
      assert.equal(page.score, dot / (Math.hypot(...page.vector) * Math.hypot(...queryVector)))
    }
  }
  for (const d of pilot.desks) assert.equal(d.correct + d.wrong + d.referred, pilot.requests)
  for (const [i, r] of rollout.rules.entries())
    assert.ok(find('change')[i].includes(r.id + ' · ' + r.group))
  for (const s of assignment.scenes) {
    assert.ok(sketches[s.id])
    for (const skill of s.topics) assert.ok(conceptSketches[skill])
  }
  assert.ok(chatPrompt(emptyJournal(), 'framing').includes(conceptSketches.framing))
  assert.ok(
    connectedPrompt('http://127.0.0.1:4321/preview', true, 'cost').includes(conceptSketches.cost),
  )
})

test('each caption agrees with the transcript, the room records, and the first question in the AI', async () => {
  const vtt = await readFile(
    new URL('../public/films/the-last-bus.en.vtt', import.meta.url),
    'utf8',
  )
  const [format, ...cues] = vtt.trim().split(/\r?\n\r?\n/)
  assert.equal(format, 'WEBVTT')
  const spoken = []
  let previousEnd = 0
  const seconds = (code) => code.split(':').reduce((time, n) => time * 60 + Number(n), 0)
  for (const [index, cue] of cues.entries()) {
    const [number, stamp, ...body] = cue.split(/\r?\n/)
    assert.equal(Number(number), index + 1)
    const [start, , end] = stamp.split(' ')
    assert.ok(
      seconds(start) >= previousEnd &&
        seconds(end) > seconds(start) &&
        seconds(end) <= chapters.at(-1).end,
      stamp,
    )
    assert.ok(seconds(end) <= chapters[0].end || seconds(start) >= chapters[1].start)
    previousEnd = seconds(end)
    if (!body[0].startsWith('[')) spoken.push(body.join(' '))
  }
  const lines = transcript.filter(([role]) => role)
  assert.deepEqual(
    spoken,
    lines.map(([role, line]) => role + ': ' + line),
  )
  assert.equal(
    lines
      .slice(-2)
      .map(([, line]) => line)
      .join(' '),
    coachContext(emptyJournal()).resume,
  )
  const description = transcript
    .filter(([role]) => !role)
    .map(([, line]) => line)
    .join(' ')
  for (const text of [
    room.site,
    'Room ' + room.number,
    room.listed,
    room.held,
    'Held for',
    'number ' + room.route,
  ]) {
    assert.ok(description.includes(text), text)
  }
})

test('the learner inherits the unsent AI reply, the live call and an open investigation', () => {
  const first = coachContext(emptyJournal())
  const lines = transcript.filter(([role]) => role === 'Northstar AI')
  assert.equal(lines[0][1], 'I found three beds for tonight.')
  assert.equal(
    lines
      .slice(1)
      .map(([, words]) => words)
      .join(' '),
    draft,
  )
  assert.equal(chapters.length, 2)
  assert.equal(chapters[0].start, 0)
  assert.equal(chapters[0].end, chapters[1].start)
  assert.equal(chapters[1].title, 'On Call')
  assert.match(transcript[chapters[1].row][1], /You play Evan/)
  assert.match(first.coaching, /Only the learner speaks and makes decisions for Evan/)
  const script = transcript.map(([, words]) => words).join(' ')
  let position = -1
  for (const beat of [
    'three different buildings',
    'Are they expecting us?',
    'Not sent',
    draft,
    'stops above the Enter key',
    'I asked our AI to find a room.',
    'It just promised her one.',
    'You play Evan',
    'your team’s search engine',
    'Did you send that?',
    'No, I stopped myself.',
    'Send me the case.',
    'Four minutes apart.',
    'Did it see both?',
    'How many desks are on this version?',
    'All of them.',
    'Can you fix it?',
    'I’ll take it.',
    'A second family line rings',
    first.resume,
  ]) {
    const at = script.indexOf(beat, position + 1)
    assert.ok(at > position, beat)
    position = at
  }
  assert.ok(first.current.sketch.includes(draft))
  assert.match(first.current.sketch, /Northstar AI · Draft · Not sent/)
  assert.ok(
    first.current.files.find((f) => f.id === 'constraints').lines.some((s) => s.includes(draft)),
  )
  assert.match(first.current.body.join(' '), /engineer on call.*why our AI said yes/)
  assert.doesNotMatch(
    JSON.stringify(first.current),
    /N-18|R-09|clerk called back|replay|shadow mode/,
  )
  assert.match(first.private_coach_notes, /Keep the cause open/)
  for (const prompt of [
    chatPrompt(emptyJournal()),
    chatPrompt(emptyJournal(), undefined, 'maya'),
    connectedPrompt('http://127.0.0.1:4321/preview', true, undefined, 'maya'),
  ]) {
    assert.match(prompt, /I play Evan/)
    assert.match(prompt, /two records and the unsent Northstar AI draft/)
  }
})

test('the older Northstar scenario cannot award progress or pay in The Last Bus', () => {
  const fresh = emptyJournal()
  const oldRecap = { ...update(0, sample[0]), assignment_id: 'northstar' }
  assert.throws(() => advance(fresh, oldRecap), /assignment_id/)
  assert.deepEqual(fresh, emptyJournal())
  assert.equal(coachContext(fresh).simulated_pay.earned, 0)
  assert.ok(connectedPrompt('http://127.0.0.1:4321/preview', true).includes(assignment.id))
})
