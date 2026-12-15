import { createMcpHandler, McpServer } from '@modelcontextprotocol/server'
import { z } from 'zod'
import type { SupabaseClient } from '@supabase/supabase-js'
import catalog from './catalog.json' with { type: 'json' }
import { context, guidance, finished } from './learning.mjs'
import { registerAssignments, assignmentGuidance } from './assignments/tools.mjs'
import { accountStore } from './assignments/store.mjs'

type Lesson = {
  title: string
  level: string
  goal: string
  question: string
  answer: string
  prerequisites: string[]
  chapter?: string
}
type Course = {
  id: string
  title: string
  version: string
  description: string
  lessons: Record<string, Lesson>
  chapters: Record<string, unknown>
}
const courses: Record<string, Course> = catalog
const id = z.string().min(1).max(96)
const course = z.object({ course_id: id })
const scope = course.extend({
  target: id
    .optional()
    .describe('Optional chapter ID from get_curriculum for a subject and its prerequisites'),
  extended: z.boolean().default(false),
})
const unit = course.extend({ lesson_id: id })
const event = unit.extend({
  event_id: z.uuid().describe('Fresh UUID per event. Reuse only when retrying the same write.'),
})
const note = z
  .string()
  .trim()
  .max(1200)
  .describe('Brief learning summary without secrets, personal details or conversation transcripts')
function lookup(key: string, lesson?: string) {
  if (!Object.hasOwn(courses, key)) throw Error('Unknown course. Call list_courses.')
  const c = courses[key]
  if (lesson && !Object.hasOwn(c.lessons, lesson))
    throw Error('Unknown lesson. Call get_curriculum.')
  return c
}
const clean = (row: Record<string, unknown>) => {
  const { user_id: _, ...fields } = row
  return fields
}
export function handler(db: SupabaseClient) {
  return createMcpHandler(() => {
    const server = new McpServer(
      { name: 'chalkmile', version: '0.1.0' },
      { instructions: assignmentGuidance + ' For regular course lessons: ' + guidance },
    )
    function tool<S extends z.ZodObject>(
      name: string,
      description: string,
      schema: S,
      fn: (args: z.output<S>) => unknown,
      write = false,
    ) {
      server.registerTool(
        name,
        {
          description,
          inputSchema: schema as z.ZodObject,
          annotations: {
            readOnlyHint: !write,
            destructiveHint: false,
            idempotentHint: true,
            openWorldHint: false,
          },
        },
        async (args) => {
          try {
            return {
              content: [
                { type: 'text' as const, text: JSON.stringify(await fn(args as z.output<S>)) },
              ],
            }
          } catch (e) {
            return {
              isError: true,
              content: [
                {
                  type: 'text' as const,
                  text: e instanceof Error ? e.message : 'Study request failed',
                },
              ],
            }
          }
        },
      )
    }
    async function progress(c: Course) {
      const { data, error } = await db.from('study_progress').select('*').eq('course_id', c.id)
      if (error)
        throw Error('Cannot load learning state. Check sign-in and database configuration.')
      return Object.fromEntries(data.map((r) => [r.lesson_id, clean(r)]))
    }
    async function recent(c: Course) {
      const { data, error } = await db
        .from('study_events')
        .select('lesson_id,outcome,note,created_at,source')
        .eq('course_id', c.id)
        .in('lesson_id', Object.keys(c.lessons))
        .order('created_at', { ascending: false })
        .limit(8)
      if (error) throw Error('Cannot read history')
      return data
    }
    async function record(args: z.output<typeof event> & { note?: string }, outcome: string) {
      const c = lookup(args.course_id, args.lesson_id)
      const { data, error } = await db.rpc('record_study', {
        p_course: c.id,
        p_lesson: args.lesson_id,
        p_event: args.event_id,
        p_version: c.version,
        p_source: 'mcp',
        p_outcome: outcome,
        p_note: args.note || '',
      })
      if (error)
        throw Error(
          'Could not save event. Check sign-in and reuse an event ID only for an identical request.',
        )
      return clean(Array.isArray(data) ? data[0] : data)
    }
    registerAssignments(tool, accountStore(db), catalog)
    tool('list_courses', 'List available courses and IDs.', z.object({}), () =>
      Object.values(courses).map(({ id, title, description, version, lessons }) => ({
        id,
        title,
        description,
        version,
        count: Object.keys(lessons).length,
      })),
    )
    tool(
      'get_curriculum',
      'List subject IDs, lessons and direct prerequisites. The chapter keys are subject IDs.',
      course,
      (a) => {
        const c = lookup(a.course_id)
        return {
          chapters: c.chapters,
          lessons: Object.entries(c.lessons).map(([id, l]) => ({
            id,
            title: l.title,
            chapter: l.chapter,
            level: l.level,
            requires: l.prerequisites,
          })),
        }
      },
    )
    tool(
      'get_learning_context',
      'Resume a course or subject path. Includes a suggested next lesson, recent attempts and coaching notes.',
      scope,
      async (a) => {
        const c = lookup(a.course_id),
          p = await progress(c),
          state = context(c, p, a.target, a.extended)
        return {
          course_id: c.id,
          ...state,
          current: state.next ? { ...c.lessons[state.next], progress: p[state.next] } : null,
          history: await recent(c),
          guidance,
        }
      },
    )
    tool(
      'get_progress',
      'Show completion, self-checks, outstanding IDs and progress by subject.',
      scope,
      async (a) => {
        const c = lookup(a.course_id),
          p = await progress(c)
        return context(c, p, a.target, a.extended)
      },
    )
    tool(
      'get_lesson',
      'Retrieve objective, prerequisites, worked example, question and tutor reference answer. Keep the answer hidden until the learner tries.',
      unit,
      async (a) => {
        const c = lookup(a.course_id, a.lesson_id),
          l = c.lessons[a.lesson_id],
          p = await progress(c)
        return {
          ...l,
          progress: p[a.lesson_id],
          missing: l.prerequisites.filter((i) => !finished(p[i])),
          guidance,
        }
      },
    )
    tool(
      'get_next_exercise',
      'Return a practice question without the answer. Vary the example on repeats.',
      scope,
      async (a) => {
        const c = lookup(a.course_id),
          p = await progress(c),
          k = context(c, p, a.target, a.extended).next
        return k
          ? {
              lesson_id: k,
              question: c.lessons[k].question,
              prior_attempts: p[k]?.attempts || 0,
              event_id: crypto.randomUUID(),
            }
          : { complete: true }
      },
    )
    tool(
      'start_session',
      'Set the active lesson when the learner starts studying it.',
      event,
      (a) => record(a, 'started'),
      true,
    )
    tool(
      'submit_attempt',
      'Record one actual learner attempt. independent means correct without help. Two consecutive independent successes complete a lesson. Reuse the exercise UUID on retry.',
      event.extend({
        outcome: z.enum(['guided', 'incorrect', 'independent']),
        note: note.optional(),
      }),
      (a) => record(a, a.outcome),
      true,
    )
    tool(
      'end_session',
      'Save a brief handoff for the next tutor, including misconceptions and where to resume. Grants no credit.',
      event.extend({ note: note.min(1) }),
      (a) => record(a, 'summary'),
      true,
    )
    return server
  })
}
