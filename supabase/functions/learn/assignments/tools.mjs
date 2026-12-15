import { z } from 'zod'
import { conceptSketches } from './facts.mjs'
import { examples } from './examples.mjs'
import { assignment, skills, updateSchema, appendOnce, fromRows, coachContext } from './journal.mjs'

const recordSchema = updateSchema.extend({ entries: updateSchema.shape.entries.max(1) })
const target = z.object({ assignment_id: z.literal(assignment.id) })

export const assignmentGuidance =
  'When asked for an assignment, use get_assignment. Follow its coaching and company brief instead of starting a course. All learning and implementation happen in the learner’s own conversation and tools. Record only real learner evidence, separate from course attempts.'

export function registerAssignments(tool, store, courses) {
  tool(
    'list_assignments',
    'Discover company briefs available for a conversation with the learner.',
    z.object({}),
    () => [
      {
        id: assignment.id,
        company: assignment.company,
        role: assignment.role,
        title: assignment.title,
        intro: assignment.intro,
      },
    ],
  )
  tool(
    'get_assignment',
    'Start or resume the current company message. Includes coaching, evidence, and short handoffs. Keep private coaching notes and future twists out of the conversation.',
    target.extend({
      view: z
        .enum(['coach', 'journal'])
        .optional()
        .describe('Omit for live coaching. The journal view is for the learner’s dashboard.'),
    }),
    async ({ view }) => {
      const journal = fromRows(await store.list())
      return view === 'journal' ? journal : coachContext(journal)
    },
  )
  tool(
    'get_assignment_concept',
    'Bring just enough math or CS into the current conversation to address a concrete obstacle. Use an available skill from get_assignment. No course prerequisite gate or automatic credit.',
    target.extend({ skill: z.enum(Object.keys(skills)) }),
    async ({ skill }) => {
      const s = skills[skill]
      const active = coachContext(fromRows(await store.list())).optional_tools
      if (!Object.hasOwn(active, skill))
        throw Error('Choose a skill from the current assignment context.')
      const course = courses[s.course]
      const { title, goal, guide, prerequisites } = course.lessons[s.lesson]
      return {
        skill,
        ...s,
        case_example: examples[skill],
        case_visual: conceptSketches[skill],
        course_title: course.title,
        topic: title,
        goal,
        example: guide.steps,
        prerequisites: prerequisites.map((id) => course.lessons[id].title),
        guidance:
          'Ask for a prediction first. Use the case_example if stuck or draw on the course example for foundations. Invite transfer to the live decision. Do not turn this into a course or expose solution keys.',
      }
    },
  )
  tool(
    'record_assignment',
    'Save an observed decision or pause using the exact current revision from get_assignment. Send one entry with message=current.id, status=resolved only when ready_when is satisfied, or paused plus next_question on a break. No credit for the AI’s work. Evidence is optional. Only independent reasoning can exceed use. Retry with identical arguments. The result includes the next context.',
    recordSchema,
    async (raw) => coachContext(await appendOnce(store, raw, 'mcp')),
    true,
  )
}
