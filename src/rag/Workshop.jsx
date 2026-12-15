import React, { useState, useEffect, useRef } from 'react'
import {
  BookOpen,
  Compass,
  ChartNoAxesColumn,
  MessageCircle,
  Check,
  FlaskConical,
  ChevronRight,
  Lightbulb,
  ArrowRight,
  Play,
  CheckCircle2,
  RotateCcw,
  ArrowUpRight,
  Monitor,
  Info,
  ArrowLeft,
} from 'lucide-react'
import Ridge from './Ridge'
import { defaults, missions, pipeline, verdict } from './project.mjs'
import { Preview, Settings, Results } from './Lab'
import Panels from './Panels'
import Playground from './Playground'
import './workshop.css'

const base = import.meta.env.BASE_URL.replace(/\/$/, '') + '/'

const storage = 'chalkmile:challenge:rag:v1'
const blank = { stage: 0, input: defaults, completed: [], attempts: {}, practice: {}, runs: {} }
export default function Workshop({ topics }) {
  const [state, save] = useState(blank)
  const [loaded, ready] = useState(false)
  const [local, storageOk] = useState(true)
  const [modal, show] = useState('')
  const [hint, toggle] = useState(false)
  const [play, tryFiles] = useState(false)
  const work = useRef(null),
    notice = useRef(null)
  useEffect(() => {
    try {
      const stored = JSON.parse(localStorage.getItem(storage))
      if (
        stored &&
        missions[stored.stage] &&
        stored.input &&
        stored.runs &&
        stored.practice &&
        Array.isArray(stored.completed)
      )
        save({ ...blank, ...stored })
    } catch {
      storageOk(false)
    }
    ready(true)
  }, [])
  useEffect(() => {
    if (loaded)
      try {
        localStorage.setItem(storage, JSON.stringify(state))
      } catch {
        storageOk(false)
      }
  }, [state, loaded])
  const { stage, input, completed, attempts, runs } = state
  const mission = missions[stage]
  const ran = !!runs[stage]
  const result = pipeline(stage, ran ? input : defaults)
  const feedback = ran ? verdict(stage, input, result) : null
  function go(i) {
    toggle(false)
    show('')
    tryFiles(false)
    save({ ...state, stage: i })
    requestAnimationFrame(() => {
      if (work.current.getBoundingClientRect().top < 0)
        work.current.scrollIntoView({ block: 'start' })
    })
  }
  function sandbox() {
    show('')
    tryFiles(true)
    window.scrollTo(0, 0)
  }
  function change(value) {
    save({ ...state, input: value, runs: { ...runs, [stage]: false } })
  }
  function run() {
    const answer = verdict(stage, input, pipeline(stage, input))
    save({
      ...state,
      runs: { ...runs, [stage]: true },
      completed: answer.pass && !completed.includes(stage) ? [...completed, stage] : completed,
      attempts: { ...attempts, [stage]: (attempts[stage] || 0) + 1 },
    })
    requestAnimationFrame(() => notice.current?.scrollIntoView({ block: 'nearest' }))
  }
  return (
    <div className="workshop">
      <header>
        <div className="wrap workshopTop">
          <a className="logo" href={base}>
            <img src={base + 'mark.svg'} width="37" height="37" alt="" />
            Chalkmile
          </a>
          <nav>
            <button
              aria-current={!play ? 'page' : undefined}
              onClick={() => (play ? go(stage) : show('project'))}
            >
              <Compass />
              Challenges
            </button>
            <button onClick={() => show('knowledge')}>
              <BookOpen />
              Knowledge
            </button>
            <button onClick={() => show('progress')}>
              <ChartNoAxesColumn />
              Progress
            </button>
          </nav>
          <div className="row workshopActions">
            <span>
              <Monitor />
              {local ? 'On this device' : 'Storage unavailable'}
            </span>
            <button onClick={() => show('tutor')}>
              <MessageCircle />
              Ask tutor
            </button>
          </div>
        </div>
      </header>
      <main className="wrap ragMain" inert={!loaded}>
        <section className="ragHero">
          <Ridge />
          <div className="intro">
            <div className="eyebrow">
              <Compass />
              Agent development
            </div>
            <h1>Build a RAG agent</h1>
            <p>
              Turn a folder of documents into a support agent that answers questions and cites its
              sources.
            </p>
          </div>
        </section>
        <div className="ragProgress" ref={work}>
          <div className="milestones" role="group" aria-label="Build steps">
            {missions.map(({ name }, i) => (
              <button
                key={i}
                onClick={() => go(i)}
                aria-current={!play && stage === i ? 'step' : undefined}
                className={completed.includes(i) ? 'done' : ''}
              >
                <span>{completed.includes(i) ? <Check /> : i + 1}</span>
                {name}
              </button>
            ))}
          </div>
          <button
            className={'tryFiles' + (play ? ' primary' : '')}
            onClick={play ? () => go(stage) : sandbox}
          >
            {play ? (
              <>
                <ArrowLeft />
                Back to build
              </>
            ) : (
              <>
                <FlaskConical />
                Try your files
                <ArrowUpRight />
              </>
            )}
          </button>
        </div>
        <div hidden={play}>
          <div className="ragGrid" key={stage}>
            <section className="workpanel task">
              <div className="eyebrow">
                <span className="tasknum">
                  Challenge {stage + 1} of {missions.length}
                </span>
                <span> / </span>
                {mission.name}
              </div>
              <h2>{mission.title}</h2>
              <p>{mission.task}</p>
              <p className="mobileQ">{mission.question}</p>
              <Settings
                stage={stage}
                input={input}
                change={change}
                inspect={() => show('documents')}
              />
              <div className="actionbar">
                <button
                  className="primary"
                  onClick={run}
                  disabled={stage === 0 && input.source < 0}
                >
                  <Play fill="currentColor" />
                  {stage === 5 ? 'Run tests' : 'Run agent'}
                </button>
                <button className="textlink" aria-expanded={hint} onClick={() => toggle(!hint)}>
                  <Lightbulb />
                  {hint ? 'Hide hint' : 'Get a hint'}
                </button>
                {stage > 0 && (
                  <button
                    className="textlink restart"
                    title="Reset this experiment"
                    aria-label="Reset this experiment"
                    onClick={() => {
                      const updated = { ...input }
                      for (const key of [
                        [],
                        ['size', 'overlap'],
                        ['aliases'],
                        ['cosine'],
                        ['limit'],
                        ['threshold'],
                      ][stage])
                        updated[key] = defaults[key]
                      change(updated)
                    }}
                  >
                    <RotateCcw />
                  </button>
                )}
              </div>
              {hint && <p className="hint">{mission.hint}</p>}
              {stage === 5 && <Results input={ran ? input : defaults} />}
              {feedback && (
                <div
                  ref={notice}
                  className={'notice ' + (feedback.pass ? 'pass' : 'retry')}
                  role="status"
                >
                  <b>
                    {feedback.pass ? <CheckCircle2 /> : <Info />}
                    {feedback.pass ? 'It works!' : 'Try another approach'}
                  </b>
                  <p>{feedback.message}</p>
                  {feedback.pass && (
                    <button
                      className="primary"
                      onClick={() => (stage === 5 ? sandbox() : go(stage + 1))}
                    >
                      {stage === 5 ? 'Open playground' : 'Next · ' + missions[stage + 1].name}
                      <ArrowRight />
                    </button>
                  )}
                </div>
              )}
            </section>
            <div className="previewColumn">
              <Preview
                stage={stage}
                result={result}
                config={result.config}
                ran={ran}
                question={mission.question}
                inspectCode={() => show('code')}
                generate={() => show('answer')}
              />
              <button className="concept" onClick={() => show('lesson')}>
                <span>
                  <BookOpen />
                </span>
                <span>
                  <small>Learn as you go</small>
                  <b>{mission.concept}</b>
                </span>
                <ChevronRight />
              </button>
            </div>
          </div>
        </div>
        <div hidden={!play}>
          <Playground state={state} />
        </div>
        <div className="ragFooter spread">
          <button className="textlink" onClick={() => show('progress')}>
            <CheckCircle2 />
            {completed.length} of 6 challenges solved
          </button>
          <span>Local preview · No model or API key required</span>
        </div>
      </main>
      {modal && (
        <Panels key={modal} panel={modal} {...{ show, topics, state, save, go, sandbox, play }} />
      )}
    </div>
  )
}
