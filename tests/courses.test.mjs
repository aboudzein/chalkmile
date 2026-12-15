import test from 'node:test'
import assert from 'node:assert/strict'
import { validate } from '../scripts/catalog.mjs'
import catalog from '../supabase/functions/learn/catalog.json' with { type: 'json' }
import { context, pathFor } from '../supabase/functions/learn/learning.mjs'
const math = catalog.mathematics
for (const [course, core, total] of [
  [math, 96, 152],
  [catalog['computer-science'], 75, 105],
]) {
  test(course.id + ' subject paths include only the selected lessons and prerequisites', () => {
    assert.equal(Object.keys(course.chapters).length, 15)
    assert.equal(pathFor(course, '').length, core)
    assert.equal(pathFor(course, '', true).length, total)
    for (const target of Object.keys(course.chapters)) {
      for (const extended of [false, true]) {
        const ids = pathFor(course, target, extended)
        const expected = new Set(
          Object.keys(course.lessons).filter(
            (k) =>
              course.lessons[k].chapter === target &&
              (extended || course.lessons[k].level === 'required'),
          ),
        )
        for (const id of expected)
          for (const dep of course.lessons[id].prerequisites) expected.add(dep)
        assert.deepEqual(new Set(ids), expected)
        assert.equal(course.lessons[ids.at(-1)].chapter, target)
        const prior = new Set()
        for (const id of ids) {
          if (!extended) assert.equal(course.lessons[id].level, 'required')
          for (const dep of course.lessons[id].prerequisites) assert.ok(prior.has(dep))
          prior.add(id)
        }
      }
    }
  })
}
test('completed prerequisites count once, retired work stays outside current totals', () => {
  const progress = { N01: { status: 'self_checked' }, retired: { status: 'completed' } }
  const geometry = context(math, progress, 'geometry')
  assert.equal(geometry.completed, 1)
  assert.equal(
    geometry.subjects.reduce((n, s) => n + s.completed, 0),
    1,
  )
  assert.equal(geometry.total, 21)
  assert.equal(geometry.subjects.at(-1).id, 'geometry')
  assert.equal(geometry.assessments, 0)
  assert.ok(!pathFor(math, 'geometry').includes('E08'))
  assert.ok(pathFor(math, 'geometry', true).includes('E08'))
})
test('resume respects prerequisites, self-checks and tutor results', () => {
  const state = context(math, {
    N01: { status: 'self_checked' },
    N02: { status: 'completed' },
    A01: { status: 'practicing' },
  })
  assert.equal(state.completed, 2)
  assert.equal(state.next, 'N03')
  assert.equal(state.assessments, 1)
  assert.equal(state.self_checked, 1)
  assert.throws(() => pathFor(math, 'unlisted'))
})
test('a new course needs only content, supports nonnumeric lesson IDs', () => {
  const example = {
    id: 'writing',
    title: 'Clear prose',
    description: 'How to edit',
    version: '1',
    chapters: { words: { title: 'Words', goal: 'Pick a verb' } },
    lessons: {
      verbs: {
        chapter: 'words',
        title: 'Active verbs',
        level: 'required',
        goal: 'Name the action',
        question: 'What is the verb in “I ran”?',
        answer: 'Ran',
        prerequisites: [],
      },
    },
  }
  assert.equal(context(validate(example), {}).next, 'verbs')
  assert.equal(context(example, { verbs: { status: 'completed' } }).next, null)
  const copy = structuredClone(example)
  copy.lessons.verbs.prerequisites = ['verbs']
  assert.throws(() => validate(copy))
  copy.lessons.verbs.prerequisites = []
  copy.lessons.verbs.chapter = 'unknown'
  assert.throws(() => validate(copy))
})

test('all published lessons teach before testing and have a separate checkpoint', () => {
  for (const course of Object.values(catalog))
    for (const [id, lesson] of Object.entries(course.lessons)) {
      const { steps, checkpoint } = lesson.guide
      assert.ok(steps.length >= 3, id)
      assert.ok(
        steps.some((s) => s.example),
        id,
      )
      assert.notEqual(checkpoint.question, lesson.question, id)
      assert.ok(checkpoint.choices[checkpoint.correct], id)
    }
  const bad = structuredClone(math)
  const q = bad.lessons.N01.guide.checkpoint
  q.correct = q.choices.length
  assert.throws(() => validate(bad), /Missing correct choice/)
  q.correct = 0
  q.choices[0] = q.choices[1]
  assert.throws(() => validate(bad), /Duplicate choice/)
})

test('the catalog ships each illustration locally', async () => {
  const { access } = await import('node:fs/promises')
  for (const course of Object.values(catalog))
    for (const lesson of Object.values(course.lessons)) {
      for (const step of lesson.guide.steps) {
        if (step.figure) await access('public/figures/' + step.figure.file + '.svg')
      }
    }
})

test('CS traces highlight a visible cell and have enough frames to move', () => {
  const cs = structuredClone(catalog['computer-science'])
  assert.equal(context(cs, {}).next, 'CT01')
  const trace = cs.lessons.SS02.guide.trace
  assert.equal(trace.at(-1).cells[trace.at(-1).active], '11')
  trace[0].active = trace[0].cells.length
  assert.throws(() => validate(cs), /Missing highlighted cell/)
  trace[0].active = 0
  trace.length = 1
  assert.throws(() => validate(cs))
})

test('planner fragments retain the indentation of the assembled function', () => {
  const lessons = catalog['computer-science'].lessons
  const fragments = ['PJ03', 'PJ04'].map((id) =>
    lessons[id].guide.steps.map((step) => step.example).join('\n'),
  )
  assert.equal(fragments.join('\n\n'), lessons.PJ05.guide.steps[0].example)
})
