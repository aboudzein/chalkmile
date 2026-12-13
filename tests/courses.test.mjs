import test from 'node:test'
import assert from 'node:assert/strict'
import { validate } from '../scripts/catalog.mjs'
import catalog from '../supabase/functions/learn/catalog.json' with { type: 'json' }
import { context, pathFor } from '../supabase/functions/learn/learning.mjs'
const math = catalog.mathematics
test('all math dependencies resolve inside every path', () => {
  const tasks = Object.keys(math.lessons).filter((id) => math.lessons[id].level === 'challenge')
  assert.equal(tasks.length, 15)
  assert.equal(pathFor(math, '').length, 88)
  assert.equal(pathFor(math, '', true).length, 113)
  for (const target of tasks)
    for (const extended of [false, true]) {
      const path = pathFor(math, target, extended)
      assert.equal(path.at(-1), target)
      for (const k of path)
        for (const j of math.lessons[k].prerequisites)
          assert.ok(path.indexOf(j) >= 0 && path.indexOf(j) < path.indexOf(k))
    }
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
test('a second course needs only content, supports nonnumeric lesson IDs and no challenges', () => {
  const example = {
    id: 'writing',
    title: 'Clear prose',
    description: 'How to edit',
    version: '1',
    chapters: { words: { title: 'Words', level: 'required', goal: 'Pick a verb' } },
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
  copy.lessons.verbs.url = 'javascript:void(0)'
  assert.throws(() => validate(copy))
})
