import { z } from 'zod'
import { readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'
const text = z.string().trim().min(1)
const id = z
  .string()
  .regex(/^[a-zA-Z0-9][a-zA-Z0-9_./-]{0,95}$/)
  .refine((s) => !(s in Object.prototype))
const level = z.enum(['required', 'extended'])
const guide = z.strictObject({
  steps: z
    .array(
      z.strictObject({
        title: text,
        body: text,
        // Preserve leading indentation in pseudocode fragments.
        example: z.string().regex(/\S/).optional(),
        figure: z.strictObject({ file: z.string().regex(/^[a-z0-9-]+$/), alt: text }).optional(),
      }),
    )
    .min(2),
  trace: z
    .array(
      z
        .strictObject({
          cells: z.array(text).min(1),
          active: z.number().int().nonnegative(),
          caption: text,
        })
        .refine((f) => f.active < f.cells.length, 'Missing highlighted cell'),
    )
    .min(2)
    .optional(),
  checkpoint: z
    .strictObject({
      question: text,
      choices: z
        .array(text)
        .min(2)
        .refine((a) => new Set(a).size === a.length, 'Duplicate choice'),
      correct: z.number().int().nonnegative(),
      explanation: text,
    })
    .refine((q) => q.correct < q.choices.length, 'Missing correct choice'),
})
const course = z.strictObject({
  id,
  title: text,
  description: text,
  version: text,
  chapters: z.record(id, z.strictObject({ title: text, goal: text })),
  lessons: z.record(
    id,
    z.strictObject({
      chapter: id,
      title: text,
      level,
      goal: text,
      guide: guide.optional(),
      question: text,
      answer: text,
      prerequisites: z.array(id),
    }),
  ),
})
export function validate(input) {
  const c = course.parse(input),
    seen = new Set()
  for (const [k, l] of Object.entries(c.lessons)) {
    function check(ok, msg) {
      if (!ok) throw Error(c.id + '/' + k + ': ' + msg)
    }
    check(Object.hasOwn(c.chapters, l.chapter), 'invalid chapter')
    for (const ref of l.prerequisites) {
      check(seen.has(ref), 'missing, cyclic or out-of-order prerequisite ' + ref)
      check(
        l.level === 'extended' || c.lessons[ref].level === 'required',
        'optional prerequisite on required path',
      )
    }
    seen.add(k)
  }
  if (!seen.size) throw Error('No lessons')
  for (const key of Object.keys(c.chapters)) {
    if (!Object.values(c.lessons).some((l) => l.chapter === key && l.level === 'required'))
      throw Error('No core lessons for ' + key)
  }
  return c
}
if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const courses = {}
  for (const name of readdirSync('courses')
    .sort()
    .filter((f) => f.endsWith('.json'))) {
    const c = validate(JSON.parse(readFileSync('courses/' + name)))
    if (c.id + '.json' !== name) throw Error('Filename must match course ID')
    courses[c.id] = c
  }
  if (!Object.keys(courses).length) throw Error('Empty catalog')
  writeFileSync('supabase/functions/learn/catalog.json', JSON.stringify(courses))
}
