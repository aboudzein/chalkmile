import React, { useState } from 'react'
import {
  ArrowRight,
  Download,
  Eye,
  MessagesSquare,
  BookOpen,
  ArrowLeft,
  ChevronDown,
  NotebookPen,
  ChartNoAxesColumn,
  Sparkles,
} from 'lucide-react'
import {
  assignment,
  levels,
  mastery,
  skills,
} from '../../supabase/functions/learn/assignments/journal.mjs'
import { base } from '../client'
import SkillHistory from './SkillHistory'
import ConceptSketch from './ConceptSketch'
import Journey from './Journey'
import { PaySlip, Coin } from './Pay.jsx'
import { money } from './payFormat.mjs'

const scene = (id) => assignment.scenes.find((s) => s.id === id)
const title = (value) => value[0].toUpperCase() + value.slice(1)
const describe = (item) =>
  title(item.level) + ' · ' + (item.support === 'guided' ? 'With help' : 'Independent')
function Evidence({ item }) {
  return (
    <div className="observed">
      <h4>{skills[item.skill].title}</h4>
      <small>{describe(item)}</small>
      <p>{item.observation}</p>
    </div>
  )
}

export function Note({ record }) {
  const { message, summary, next_question, status, at, source } = record
  return (
    <section className="case-note">
      <div className="case-kicker">
        {status === 'paused' ? 'Paused' : 'Decision recorded'}
        {source && ' · ' + (source === 'mcp' ? 'Agent' : 'Chat recap')}
      </div>
      <h3>{scene(message).subject}</h3>
      {status === 'resolved' && (
        <div className="pay-note">
          <Coin />
          {scene(message).episode.achievement} · +{money(scene(message).episode.pay)} simulated pay
        </div>
      )}
      {at && <small>{new Date(at).toLocaleDateString(undefined, { dateStyle: 'medium' })}</small>}
      <p>{summary}</p>
      {next_question && (
        <p>
          <strong>Next question</strong>
          <br />
          {next_question}
        </p>
      )}
      {record.evidence?.map((item, i) => (
        <Evidence key={i} item={item} />
      ))}
    </section>
  )
}

function download(journal) {
  const text = [
    assignment.company + ' · ' + assignment.title,
    assignment.role,
    'Fictional salary · No cash value',
    ...journal.history.flatMap((n) => [
      '\n' +
        scene(n.message).subject +
        ' · ' +
        (n.status === 'paused' ? 'Paused' : 'Decision recorded'),
      n.at ? new Date(n.at).toLocaleDateString() : '',
      ...(n.status === 'resolved'
        ? [
            scene(n.message).episode.achievement +
              ' · +' +
              money(scene(n.message).episode.pay) +
              ' simulated pay',
          ]
        : []),
      n.summary,
      ...(n.evidence || []).map(
        (item) =>
          '• ' + skills[item.skill].title + ' · ' + describe(item) + '\n' + item.observation,
      ),
      n.next_question ? 'Next question\n' + n.next_question : '',
    ]),
  ]
    .filter(Boolean)
    .join('\n')
  const url = URL.createObjectURL(new Blob([text], { type: 'text/plain;charset=utf-8' }))
  const link = document.createElement('a')
  link.href = url
  link.download = 'Chalkmile - Northstar journal.txt'
  link.click()
  setTimeout(() => URL.revokeObjectURL(url), 1000)
}

const subject = (skill) => (skill.course === 'mathematics' ? 'Mathematics' : 'Computer science')
const messageIndex = (id) => assignment.scenes.findIndex((s) => s.id === id)

function PageTitle({ heading, children, actions }) {
  return (
    <div className="record-intro">
      <div>
        <span className="case-kicker">
          <span className="northmark">✦</span>Northstar · {assignment.title}
        </span>
        <h1>{heading}</h1>
        <p>{children}</p>
      </div>
      {actions && <div className="row">{actions}</div>}
    </div>
  )
}

function Journal({ journal, sample, open, choose }) {
  const done = journal.position === assignment.scenes.length
  const last = journal.history.at(-1)
  return (
    <>
      <PageTitle
        heading={sample ? 'Nora’s journal' : 'Your journal'}
        actions={
          !sample &&
          last && (
            <button onClick={() => download(journal)}>
              <Download />
              Download journal
            </button>
          )
        }
      >
        {done
          ? 'The assignment is complete. Revisit the evidence that changed your mind.'
          : 'Decisions, evidence and open questions from ' +
            (sample ? 'Nora’s' : 'your') +
            ' AI conversations. Newest notes first.'}
      </PageTitle>
      <div className="record-split">
        <div className="record-stream">
          {journal.history
            .slice()
            .reverse()
            .map((record, i) => (
              <div className="journal-entry" key={i}>
                <Note record={record} />
                <button className="link" onClick={() => choose(messageIndex(record.message))}>
                  Read company message <ArrowRight />
                </button>
              </div>
            ))}
          {!last && (
            <p>
              After a conversation with your AI, bring back a recap or have your connected agent
              save a note.
            </p>
          )}
        </div>
        <aside className="record-side">
          <h3>
            <NotebookPen />
            {done ? 'Assignment complete' : 'Where to pick up'}
          </h3>
          <Journey position={journal.position} />
          <p>
            {last?.next_question ||
              assignment.scenes[journal.position]?.subject ||
              'What changed between your first idea and your final recommendation?'}
          </p>
          {!sample && (
            <button className="primary" onClick={() => open('start')}>
              <MessagesSquare />
              {done ? 'Debrief with your AI' : last ? 'Continue in your AI' : 'Start in your AI'}
            </button>
          )}
          <button className="link" onClick={() => open('mastery')}>
            View mastery <ArrowRight />
          </button>
          {!sample && !done && (
            <button className="link" onClick={() => open('import')}>
              Bring back a recap <ArrowRight />
            </button>
          )}
        </aside>
      </div>
    </>
  )
}

function SkillRow({ item, history, sample, choose, open }) {
  const [expanded, toggle] = useState(false)
  const skill = skills[item.skill]
  const seen = history.flatMap((n) =>
    (n.evidence ?? [])
      .filter((o) => o.skill === item.skill)
      .map((o) => ({ ...o, message: n.message })),
  )
  return (
    <tbody>
      <tr className="skill-summary">
        <th scope="row">
          <button aria-expanded={expanded} onClick={() => toggle(!expanded)}>
            <ChevronDown />
            {skill.title}
          </button>
          <small>{subject(skill)}</small>
        </th>
        <td>
          <span className={'level-label ' + item.level}>{title(item.level)}</span>
          <small>{item.support === 'guided' ? 'With help' : 'Independent'}</small>
        </td>
        <td>{item.observation}</td>
      </tr>
      {expanded && (
        <tr className="skill-detail">
          <td colSpan="3">
            <div className="evidence-thread">
              {seen.map((event, i) => (
                <article key={i}>
                  <span className="case-kicker">{describe(event)}</span>
                  <p>{event.observation}</p>
                  <button className="link" onClick={() => choose(messageIndex(event.message))}>
                    {scene(event.message).subject}
                    <ArrowRight />
                  </button>
                </article>
              ))}
            </div>
            {!sample && (
              <button onClick={() => open('start', item.skill)}>
                <Sparkles />
                Explore with your AI
              </button>
            )}
          </td>
        </tr>
      )}
    </tbody>
  )
}

function Mastery({ journal, sample, changeSample, choose, open }) {
  const observed = Object.values(mastery(journal.history))
  const [overTime, showHistory] = useState(false)
  return (
    <>
      <PageTitle
        heading={sample ? 'Nora’s mastery' : 'Your mastery'}
        actions={
          observed.length > 0 ? (
            <button onClick={() => open('journal')}>
              <NotebookPen />
              Read journal
            </button>
          ) : (
            <button onClick={() => changeSample(true, 'mastery')}>
              <Eye />
              See a learner’s example
            </button>
          )
        }
      >
        {observed.length
          ? 'See what ' +
            (sample ? 'Nora has' : 'you’ve') +
            ' demonstrated in the story, including where help was needed. Pay is based on resolved issues. Each skill needs its own evidence.'
          : 'As you work with your AI, your journal will collect examples of the decisions you can explain and defend.'}
      </PageTitle>
      <details className="standards" open={!observed.length}>
        <summary>How the four levels work</summary>
        <dl>
          {Object.entries(levels).map(([key, value]) => (
            <div key={key}>
              <dt>
                <span className={'level-label ' + key}>{title(key)}</span>
              </dt>
              <dd>{value}</dd>
            </div>
          ))}
        </dl>
      </details>
      {observed.length > 0 && (
        <div className="evidence-views">
          <div className="chart-switch" role="group" aria-label="View evidence">
            <button aria-pressed={!overTime} onClick={() => showHistory(false)}>
              By skill
            </button>
            <button aria-pressed={overTime} onClick={() => showHistory(true)}>
              By episode
            </button>
          </div>
          <p>
            {overTime
              ? 'Pick a symbol to see the evidence. A dot means no observation was saved.'
              : 'Select a skill to see the decisions behind its strongest example.'}
          </p>
        </div>
      )}
      {observed.length ? (
        overTime ? (
          <SkillHistory history={journal.history} choose={choose} />
        ) : (
          <div className="mastery-table">
            <table aria-label="Skill evidence">
              <thead>
                <tr>
                  <th scope="col">Skill</th>
                  <th scope="col">Level and support</th>
                  <th scope="col">{sample ? 'What Nora demonstrated' : 'What you demonstrated'}</th>
                </tr>
              </thead>
              {observed.map((item) => (
                <SkillRow
                  key={item.skill}
                  {...{ item, history: journal.history, sample, choose, open }}
                />
              ))}
            </table>
          </div>
        )
      ) : (
        <section className="record-empty">
          <ChartNoAxesColumn />
          <h2>Your first observation</h2>
          <p>
            Start with Maya’s request. Let your AI build a first version, then explain which
            assumption you’d check before someone relies on it.
          </p>
          <button className="primary" onClick={() => open('start')}>
            <Sparkles />
            {journal.history.length ? 'Continue' : 'Start'} in your AI <ArrowRight />
          </button>
        </section>
      )}
      <small className="record-caption">
        These observations come from tutoring sessions. They don’t award course credit or a
        certified grade.
      </small>
    </>
  )
}

function Knowledge({ journal, sample, open, choose }) {
  const scenes = assignment.scenes
    .slice(0, sample ? journal.history.length : journal.position + 1)
    .reverse()
  const topics = [...new Set(scenes.flatMap((s) => s.topics))]
  return (
    <>
      <PageTitle heading="Knowledge">
        Start with a question from the assignment.{' '}
        {sample
          ? 'These are ideas Nora could explore with her AI.'
          : 'Your AI can teach the idea through the decision in front of you. More questions appear as the case unfolds.'}
      </PageTitle>
      <div className="record-split">
        <div className="record-stream">
          {topics.map((id) => {
            const skill = skills[id]
            const scene = scenes.find((s) => s.topics.includes(id))
            return (
              <section className="case-note knowledge-question" key={id}>
                <div>
                  <span className="case-kicker">
                    {subject(skill)} · {skill.title}
                  </span>
                  <h3>{skill.bridge}</h3>
                  {sample ? (
                    <button className="link" onClick={() => choose(messageIndex(scene.id))}>
                      {scene.subject} <ArrowRight />
                    </button>
                  ) : (
                    <button className="link" onClick={() => open('start', id)}>
                      Explore with your AI <ArrowRight />
                    </button>
                  )}
                </div>
                <ConceptSketch topic={id} />
              </section>
            )
          })}
        </div>
        <aside className="record-side">
          {sample ? (
            <>
              <h3>
                <ChartNoAxesColumn />
                Nora’s learning record
              </h3>
              <p>See the decisions Nora could back up and the questions she still had.</p>
              <button className="link" onClick={() => open('mastery')}>
                View mastery <ArrowRight />
              </button>
            </>
          ) : (
            <>
              <h3>
                <BookOpen />
                Reference courses
              </h3>
              <p>For a deeper look, the full courses are available separately.</p>
              <div className="reference-links">
                <a href={base + '?course=mathematics'}>
                  Mathematics from zero <ArrowRight />
                </a>
                <a href={base + '?course=computer-science'}>
                  Computer science from zero <ArrowRight />
                </a>
              </div>
            </>
          )}
        </aside>
      </div>
    </>
  )
}

export const recordPages = {
  knowledge: Knowledge,
  mastery: Mastery,
  journal: Journal,
  pay: PaySlip,
}
export function RecordPage({ section, selected, ...props }) {
  const Content = recordPages[section]
  return (
    <div className="record-page">
      <button className="link record-back" onClick={() => props.choose(selected)}>
        <ArrowLeft />
        Back to {props.sample ? 'the example' : 'assignment'}
      </button>
      <Content {...props} />
    </div>
  )
}
