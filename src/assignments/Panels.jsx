import React, { useRef, useEffect } from 'react'
import {
  X,
  ArrowRight,
  Eye,
  Sparkles,
  Check,
  BriefcaseBusiness,
  NotebookPen,
  MessagesSquare,
} from 'lucide-react'
import { assignment } from '../../supabase/functions/learn/assignments/journal.mjs'
import { Account } from '../Account'
import { VectorView, Replay } from './Diagrams'
import { Handoff, Recap } from './Handoff'
import './panels.css'

function File({ detail }) {
  const { lines, kind, title, id, highlight } = detail
  return (
    <>
      <h2>{title}</h2>
      {id === 'trace' && <VectorView />}
      {id === 'replay' && <Replay />}
      {kind === 'Team chat' ? (
        <section className="file-chat">
          {lines.map((l, i) => {
            const [person, text] = l.split(' · ')
            return (
              <p key={l} className={highlight === i ? 'source-line' : undefined}>
                <strong>{person}</strong>
                <br />
                {text}
              </p>
            )
          })}
        </section>
      ) : (
        <section className="file-sheet">
          {lines.map((l, i) => (
            <p key={l} className={highlight === i ? 'source-line' : undefined}>
              {l}
            </p>
          ))}
        </section>
      )}
    </>
  )
}
function About({ open, changeSample }) {
  return (
    <>
      <h2>How it works</h2>
      <div className="case-how">
        <div>
          <BriefcaseBusiness />
          <div>
            <b>Meet the team</b>
            <p>
              You’re Evan, the engineer on call. Choose who to talk to in your AI, or start with
              Maya’s request and the case files.
            </p>
          </div>
        </div>
        <div>
          <MessagesSquare />
          <div>
            <b>Work in your own AI</b>
            <p>
              Let it help you build and test. As the company sends updates, decide what matters,
              investigate surprises and ask for the math or computer science you need.
            </p>
          </div>
        </div>
        <div>
          <NotebookPen />
          <div>
            <b>Earn your simulated salary</b>
            <p>
              Each resolved issue pays once and opens the next episode. Your connected agent saves
              the decision. In any other chat, ask for a Chalkmile recap and bring it here. Pauses
              save your place. All pay is fictional.
            </p>
          </div>
        </div>
      </div>
      <button className="primary" onClick={() => open('start')}>
        <Sparkles />
        Open AI options <ArrowRight />
      </button>
      <button className="link" onClick={() => changeSample(true)}>
        <Eye />
        Preview a learner’s journey
      </button>
    </>
  )
}

function Assignments({ journal, choose, changeSample, sample }) {
  return (
    <>
      <h2>Assignments</h2>
      <section className="case-note">
        <div className="case-kicker">Northstar · {assignment.role}</div>
        <h3>{assignment.title}</h3>
        <p>{assignment.intro}</p>
        <button className="link" onClick={() => choose(null)}>
          {sample
            ? 'Back to the example'
            : journal.position === assignment.scenes.length
              ? 'Review assignment'
              : journal.history.length
                ? 'Resume assignment'
                : 'Read the brief'}{' '}
          <ArrowRight />
        </button>
      </section>
      <button onClick={() => changeSample(!sample)}>
        {sample ? (
          'Return to my assignment'
        ) : (
          <>
            <Eye />
            Preview a learner’s journey
          </>
        )}
      </button>
    </>
  )
}

const panels = {
  start: Handoff,
  connect: Handoff,
  about: About,
  file: File,
  assignments: Assignments,
  import: Recap,
}
export default function Panels(props) {
  const { name, detail, close, user, sample } = props
  const ref = useRef(null)
  const Panel = panels[name]
  useEffect(() => {
    const dialog = ref.current
    dialog.showModal()
    const overflow = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    return () => {
      document.body.style.overflow = overflow
      dialog.close()
    }
  }, [])
  return (
    <dialog
      className="case-dialog"
      ref={ref}
      onClick={(e) => {
        if (e.target === ref.current) close()
      }}
      onCancel={close}
      aria-label={name === 'file' ? detail.title : 'Chalkmile · ' + name}
    >
      <div className="stack modal">
        <button className="icon close" aria-label="Close" onClick={close}>
          <X />
        </button>
        <div className="case-kicker">
          <span className="northmark">✦</span>
          {sample ? 'Example · ' : ''}Northstar · {name === 'file' ? detail.kind : assignment.title}
        </div>
        {name === 'account' ? (
          <Account user={user} close={close} destination="assignment" failed={!!detail} />
        ) : (
          <Panel {...props} />
        )}
        {name === 'file' && (
          <button onClick={close}>
            <Check />
            Back to message
          </button>
        )}
      </div>
    </dialog>
  )
}
