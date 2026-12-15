import React, { useState, useEffect, useRef } from 'react'
import { BookOpen, X, CheckCircle2, ChevronRight, Copy, ArrowRight } from 'lucide-react'
import { missions, docs, configuration, practiceCases, pipeline } from './project.mjs'
import { groundedPrompt } from './engine.mjs'
import engine from './engine.mjs?raw'
import { Source } from './Lab'

const base = import.meta.env.BASE_URL.replace(/\/$/, '') + '/'
export function CopyButton({ text, children }) {
  const [status, set] = useState('')
  return (
    <>
      <button
        onClick={async () => {
          try {
            await navigator.clipboard.writeText(text)
            set('done')
          } catch {
            set('manual')
          }
        }}
      >
        <Copy />
        {status === 'done' ? 'Copied' : children}
      </button>
      {status === 'manual' && (
        <textarea
          aria-label="Copy text manually"
          readOnly
          rows="6"
          onFocus={(e) => e.target.select()}
          value={text}
        />
      )}
    </>
  )
}

export default function Panels({ panel, show, topics, state, save, go, sandbox, play }) {
  const ref = useRef(null)
  useEffect(() => {
    ref.current.showModal()
  }, [])
  const [index, setIndex] = useState(state.stage)
  const [picked, pick] = useState(null)
  const { completed, attempts, practice } = state
  const mission = missions[index],
    topic = topics[index]
  const [question, choices, correct, explanation] = practiceCases[index]
  const close = () => show('')
  const [detail, detailOpen] = useState(panel === 'lesson')
  const config = configuration(index, state.input)
  const tutor = play
    ? 'I am testing a retrieval-augmented generation agent on my own documents. Help me design test questions and evaluate citations. Do not ask me to disclose private documents. Ask one question at a time.'
    : [
        'Coach me while I build a retrieval-augmented generation (RAG) agent from scratch in Chalkmile. Give one hint or question at a time. Wait for my attempt before giving a solution.',
        'Current task: ' + mission.task,
        'Customer question: ' + mission.question,
        'Fictional Pine Drive sources: ' + JSON.stringify(docs),
        'Current settings: ' + JSON.stringify(config),
        'Attempts on this challenge: ' + (attempts[index] || 0),
        'If I get stuck, teach ' +
          mission.concept +
          ' using a small example. Give me a fresh problem to check my understanding.',
      ].join('\n\n')
  return (
    <dialog
      ref={ref}
      onCancel={close}
      onClick={(e) => {
        if (e.target === ref.current) close()
      }}
      aria-label="Challenge tools"
    >
      <div className="stack modal">
        <button className="icon close" aria-label="Close" onClick={close}>
          <X />
        </button>
        <div className="eyebrow">Build a RAG agent</div>
        {panel === 'project' && (
          <>
            <h2>How this project works</h2>
            <p>
              Build a retrieval-augmented generation (RAG) pipeline for Pine Drive, a fictional
              storage service. Solve a customer’s problem first, then explore the computer science
              and math behind your fix.
            </p>
            <p>
              Each experiment starts with a known working version of earlier steps. Jump between
              them freely. Your changes, attempts and concept checks stay in this browser.
            </p>
            <p>
              In the playground, use your own files and export the search tool for your AI agent.
              The website quotes the text directly. Your AI can compose a full response.
            </p>
            <button className="primary" onClick={() => go(index)}>
              Resume · {mission.name}
              <ArrowRight />
            </button>
            <button onClick={sandbox}>Try your files</button>
          </>
        )}
        {panel === 'documents' && (
          <>
            <h2>Pine Drive documents</h2>
            {docs.map((d, i) => (
              <div key={i} className="readDoc">
                <div className="row">
                  <Source i={i} />
                </div>
                <p>{d.text}</p>
                <button
                  className="link"
                  onClick={() => {
                    save({
                      ...state,
                      input: { ...state.input, source: i },
                      runs: { ...state.runs, 0: false },
                    })
                    close()
                  }}
                >
                  Use this source <ArrowRight />
                </button>
              </div>
            ))}
          </>
        )}
        {panel === 'progress' && (
          <>
            <h2>Your progress</h2>
            <p>
              {completed.length} of 6 challenges solved · {Object.keys(practice).length} of 6
              concept checks passed
            </p>
            <div className="stageList">
              {missions.map((m, i) => (
                <button key={i} onClick={() => go(i)}>
                  {completed.includes(i) ? <CheckCircle2 /> : i + 1}
                  <span>
                    {m.name}
                    <small>
                      {attempts[i] || 0} runs ·{' '}
                      {practice[i] ? 'Concept checked' : 'Concept unchecked'}
                    </small>
                  </span>
                  <ChevronRight />
                </button>
              ))}
            </div>
            <p>
              Progress is saved on this device. Solving a challenge does not mark a course lesson
              complete.
            </p>
            <button onClick={() => show('knowledge')}>
              Explore the concepts
              <ArrowRight />
            </button>
          </>
        )}
        {panel === 'knowledge' && !detail && (
          <>
            <h2>Knowledge behind the build</h2>
            <p>Open the idea you need, try a different example and return to your work.</p>
            <div className="stageList">
              {topics.map((t, i) => (
                <button
                  key={t.id}
                  onClick={() => {
                    setIndex(i)
                    detailOpen(true)
                  }}
                >
                  <BookOpen />
                  <span>
                    {missions[i].concept}
                    <small>
                      {t.course} · {t.title}
                    </small>
                  </span>
                  {practice[i] ? <CheckCircle2 /> : <ChevronRight />}
                </button>
              ))}
            </div>
            <a href={base}>Browse full courses ↗</a>
          </>
        )}
        {detail && (
          <>
            <h2>{mission.concept}</h2>
            <p>{mission.lesson}</p>
            <details className="foundation">
              <summary>
                {topic.course} · {topic.title}
              </summary>
              {topic.steps.map((s, i) => (
                <div key={i}>
                  <b>{s.title}</b>
                  <p>{s.body}</p>
                  {s.example && <div className="working">{s.example}</div>}
                </div>
              ))}
            </details>
            <h3>Try a different example</h3>
            <p>{question}</p>
            <div className="row">
              {choices.map((answer, i) => (
                <button
                  key={i}
                  className={picked === i ? (i === correct ? 'primary' : 'miss') : ''}
                  onClick={() => {
                    pick(i)
                    if (i === correct) save({ ...state, practice: { ...practice, [index]: true } })
                  }}
                >
                  {answer}
                </button>
              ))}
            </div>
            {picked !== null && (
              <p role="status">
                <b>{picked === correct ? 'Correct. ' : 'Try again. '}</b>
                {explanation}
              </p>
            )}
            <button className="link" onClick={close}>
              Back to your build <ArrowRight />
            </button>
          </>
        )}
        {panel === 'code' && (
          <>
            <h2>Inside the retriever</h2>
            <p>
              These are the JavaScript functions this page runs. Experiment with the settings, then
              compare the scores under the preview.
            </p>
            <Code source={engine} index={index} config={config} />
            <CopyButton text={engine}>Copy retrieval engine</CopyButton>
          </>
        )}
        {panel === 'answer' && (
          <>
            <h2>Generate with your AI</h2>
            <p>
              The preview extracts text. To generate an answer, paste this question and the
              retrieved evidence into your AI chat. Check whether every claim matches its citation.
            </p>
            <textarea
              aria-label="Answer prompt"
              readOnly
              rows={11}
              value={groundedPrompt(mission.question, pipeline(index, state.input))}
            />
            <CopyButton text={groundedPrompt(mission.question, pipeline(index, state.input))}>
              Copy answer prompt
            </CopyButton>
          </>
        )}
        {panel === 'tutor' && (
          <>
            <h2>Ask your AI tutor</h2>
            <p>
              Paste this into your preferred AI chat. The prompt describes your current challenge.
              It leaves out personal files and questions.
            </p>
            <textarea aria-label="Tutor prompt" readOnly rows={9} value={tutor} />
            <CopyButton text={tutor}>Copy tutor prompt</CopyButton>
          </>
        )}
      </div>
    </dialog>
  )
}
function Code({ source, index, config }) {
  const name = ['retrieve', 'chunks', 'tokens', 'score', 'retrieve', 'retrieve'][index]
  const start = source.indexOf('export function ' + name + '(')
  return (
    <>
      <pre>{source.slice(start, source.indexOf('\n}', start) + 2)}</pre>
      <details>
        <summary>Current settings</summary>
        <pre>{JSON.stringify(config, null, 2)}</pre>
      </details>
      <details>
        <summary>Full engine</summary>
        <pre>{source}</pre>
      </details>
    </>
  )
}
