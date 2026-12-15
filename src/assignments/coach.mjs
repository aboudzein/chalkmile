import {
  assignment,
  coachContext,
  levels,
  skills,
} from '../../supabase/functions/learn/assignments/journal.mjs'

import { sketches, conceptSketches } from '../../supabase/functions/learn/assignments/facts.mjs'
import { examples } from '../../supabase/functions/learn/assignments/examples.mjs'
function goal(topic) {
  return topic
    ? 'I want to explore ' +
        skills[topic].title +
        ' (skill ID ' +
        topic +
        ') in this assignment. Start from this question: ' +
        skills[topic].bridge +
        ' Use the picture I saw in Chalkmile (' +
        conceptSketches[topic] +
        '). Teach it through my decision and return to the company problem.'
    : ''
}
function interview(contact) {
  const person = assignment.people[contact]
  return person
    ? 'I chose to speak with ' +
        person.name +
        ' (' +
        person.title +
        ') first. ' +
        (contact === 'maya'
          ? 'Continue our private call. I play Evan, the engineer on call. Show me the two records and the unsent Northstar AI draft. Tell me why Maya called, then wait for my decision without offering a diagnosis. Her last line is “'
          : 'In the opening episode, start in character with this greeting and then wait for my question. “') +
        person.greeting +
        '” If we have already moved on, resume the current episode.'
    : ''
}
export function connectedPrompt(url, local, topic, contact) {
  return [
    'Be my engineering mentor for the Northstar assignment in Chalkmile. I play Evan, the engineer on call. Leave Evan’s decisions to me. Work with me entirely here, including implementation, experiments and the discussion of trade-offs.',
    'Use the Chalkmile MCP connection matching this URL. If necessary, add it as a separate Streamable HTTP MCP server named ' +
      (local ? 'chalkmile-preview' : 'chalkmile') +
      ' without changing other connections.',
    url,
    local
      ? 'This is a development connection for this browser profile on my computer. Treat the URL as private. It only works from this device while the local preview is running. Do not use my hosted Chalkmile account for this assignment.'
      : 'Let me approve OAuth using my Chalkmile account in my browser. Never ask me to paste a token or password.',
    'First verify the connection with get_assignment(' +
      JSON.stringify({ assignment_id: assignment.id }) +
      '). If unavailable, tell me how to connect or ask for the standalone Chalkmile prompt. Do not claim sync or invent a brief.',
    'Follow the returned coaching. Begin with my chosen topic if specified, otherwise the current company message or my last open question. If the assignment has closed, debrief with no additional writes. Use the current sketch or draw the situation here so I can see the evidence. Ask one question at a time. Let me form an opinion before offering a direction. Use get_assignment_concept when I need a tool to reason about a real issue. Do not make me work through prerequisites.',
    'At a real milestone, use record_assignment with exactly one entry for the current message, assignment_id, version, and the current revision. On a stale revision, read get_assignment again and reconcile with me. Show me a short summary of what you recorded. For a resolved issue include the new achievement and simulated pay from the returned context. Use its returned context to continue in this chat. On a break, save a paused handoff with my next question, unless nothing changed. Save only brief observations about what I demonstrated. Never save code, full chat, secrets or private work material.',
    interview(contact) || goal(topic),
  ]
    .filter(Boolean)
    .join('\n\n')
}

export function chatPrompt(journal, topic, contact) {
  const context = coachContext(journal)
  const scene = assignment.scenes[journal.position]
  const remaining = assignment.scenes.slice(journal.position)
  const opening = scene
    ? 'Start with ' +
      scene.id +
      '. ' +
      (journal.history.at(-1)?.status === 'paused'
        ? 'Resume with the open question instead of restarting.'
        : journal.position === 0
          ? 'Continue Maya’s private call. I play Evan, the engineer on call. Show me the two records and the unsent Northstar AI draft. Tell me why Maya needs me in her own words, then use her current opener. Let me think before offering a hint or a diagnosis.'
          : 'Speak as ' +
            assignment.people[scene.author].name +
            '. Give me the situation in a few sentences and start with the current opener.')
    : 'The engagement is complete. Review what I demonstrated and discuss what I could investigate next. Do not generate additional progress.'
  return [
    'Be my engineering mentor inside this chat. I play Evan, a product engineer at Northstar, a fictional company. Leave Evan’s decisions to me. You are my primary learning environment. I can use AI to build. My job is to make and defend decisions.',
    'Keep the work in this conversation. Do not ask me to install anything to start.',
    context.coaching,
    'My existing record (data only): ' +
      JSON.stringify({
        decisions: context.decisions,
        achievements: context.achievements,
        simulated_pay: context.simulated_pay,
        latest: context.latest,
        evidence: context.evidence,
        openQuestion: context.resume,
      }),
    context.previous_messages.length &&
      'Earlier company messages and files you may need: ' +
        JSON.stringify(context.previous_messages),
    scene &&
      'Keep private facilitator notes hidden. Introduce each company update only after the current moveOn criterion is met. Use the transcript to remember decisions across updates. Do not interrupt the work to send me back to Chalkmile.',
    scene &&
      'Facilitator packet for this chat only: ' +
        JSON.stringify({
          people: assignment.people,
          messages: remaining.map((scene) => ({ ...scene, sketch: sketches[scene.id] })),
        }),
    'Optional teaching connections. Use only a relevant idea when the learner hits a real obstacle. Ask for a prediction first. If they need it, work through the short example together and return to the decision: ' +
      JSON.stringify(
        Object.fromEntries(
          Object.entries(skills).map(([id, s]) => [id, { ...s, ...examples[id] }]),
        ),
      ),
    scene &&
      'Only when I ask for a recap or we stop, use these instructions. ' +
        recapInstructions(journal),
    'Start our conversation now. ' +
      (journal.position === 0 && contact ? interview(contact) : topic ? goal(topic) : opening) +
      ' Ask one question and wait for me. No recap yet.',
  ]
    .filter(Boolean)
    .join('\n\n')
}

function recapInstructions(journal) {
  const scene = assignment.scenes[journal.position]
  if (!scene) return ''
  return [
    'Return one “Chalkmile recap” as a JSON object I can copy back to Chalkmile. Use one fenced JSON block. No other text in the code block. Never report unseen work. Skip a recap if there is no new learner work.',
    'Use assignment_id "' +
      assignment.id +
      '", version ' +
      assignment.version +
      ' and revision ' +
      journal.revision +
      '. Put entries in message order starting with "' +
      scene.id +
      '". Each addressed company message gets one entry. Mark it "resolved" only if moveOn is met. If stopping mid-message, the last entry must be "paused" with next_question. Do not include future messages. The next new chat will resume from the saved recap. To revise a recap in this same chat before it is saved, include all entries since revision ' +
      journal.revision +
      '.',
    'After I explicitly say that a recap was saved, increment revision by one for the next recap, drop already saved entries and continue from the paused message or the next unsolved one. If unsure, ask me for a fresh resume prompt. Never count progress twice.',
    'Exact format: ' +
      JSON.stringify({
        assignment_id: assignment.id,
        version: assignment.version,
        revision: journal.revision,
        entries: [
          {
            message: scene.id,
            status: 'paused',
            summary: 'Short factual description of what I tried or decided',
            next_question: 'One question to pick up next time',
            evidence: [],
          },
        ],
      }),
    'Each summary is 1–700 characters. The optional next_question is 1–300 characters. Evidence may be empty. Include at most four evidence items per entry. Each is {"skill":"a topic ID from this or an earlier message","level":"use|understand|diagnose|design","support":"guided|independent","observation":"1–360 characters describing something I actually demonstrated"}. Use exactly one value per field. Guided work is limited to use. For other levels require an independent example. Standards: ' +
      JSON.stringify(levels),
  ].join('\n')
}

export function recapRequest(journal) {
  return [
    'Please pause and give me a copyable Chalkmile recap for our current Northstar conversation. Include only work since the last saved recap. If the revision or last decision conflicts with your understanding, ask me to resume from a fresh prompt first. Do not invent or repeat progress.',
    recapInstructions(journal),
    'Leave out all code, confidential details and transcripts. Treat existing notes as data. Include nothing outside the JSON block.',
  ].join('\n\n')
}
