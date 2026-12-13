import { z } from 'zod'
import { readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'
const text = z.string().trim().min(1)
const id = z
  .string()
  .regex(/^[a-zA-Z0-9][a-zA-Z0-9_./-]{0,95}$/)
  .refine((s) => !(s in Object.prototype))
const url = z.url({ protocol: /^https$/ })
const level = z.enum(['required', 'extended'])
const course = z.strictObject({
  id,
  title: text,
  description: text,
  version: text,
  chapters: z.record(id, z.strictObject({ title: text, goal: text, level })),
  lessons: z.record(
    id,
    z.strictObject({
      chapter: id.optional(),
      title: text,
      level: z.enum(['required', 'extended', 'challenge']),
      goal: text,
      question: text,
      answer: text,
      prerequisites: z.array(id),
      url: url.optional(),
      additionalPath: z.array(id).optional(),
      sections: z
        .array(z.strictObject({ url, goal: text, required: z.array(id), extended: z.array(id) }))
        .optional(),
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
    if (l.level !== 'challenge') check(c.chapters[l.chapter]?.level === l.level, 'invalid chapter')
    for (const ref of l.prerequisites) {
      check(seen.has(ref), 'missing, cyclic or out-of-order prerequisite ' + ref)
      check(
        l.level === 'extended' || c.lessons[ref].level === 'required',
        'optional prerequisite on required path',
      )
    }
    for (const ref of [
      ...(l.additionalPath || []),
      ...(l.sections || []).flatMap((s) => s.required.concat(s.extended)),
    ])
      check(seen.has(ref), 'unresolved reference ' + ref)
    seen.add(k)
  }
  if (!Object.values(c.lessons).some((l) => l.level === 'required'))
    throw Error('No required lessons')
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
