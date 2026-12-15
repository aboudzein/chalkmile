import React, { useState } from 'react'
import { ArrowDown, ArrowLeft, ArrowRight, RotateCcw, Check, Lightbulb } from 'lucide-react'

function Trace({ frames }) {
  const [index, move] = useState(0)
  const { cells, active, caption } = frames[index]
  return (
    <div role="group" aria-label="Step through the example" className="trace">
      <div className="spread">
        <strong>Step through the example</strong>
        <button className="link" disabled={!index} onClick={() => move(0)}>
          <RotateCcw /> Reset
        </button>
      </div>
      <div aria-live="polite" aria-atomic="true">
        <div className="row">
          {cells.map((cell, i) => (
            <span key={i} aria-current={active === i ? 'step' : undefined}>
              {cell}
            </span>
          ))}
        </div>
        <p>{caption}</p>
      </div>
      <div className="spread">
        <button disabled={!index} onClick={() => move(index - 1)}>
          <ArrowLeft /> Back
        </button>
        <small>
          {index + 1} of {frames.length}
        </small>
        <button
          className="primary"
          disabled={index === frames.length - 1}
          onClick={() => move(index + 1)}
        >
          Next <ArrowRight />
        </button>
      </div>
    </div>
  )
}

export default function Walkthrough({ guide }) {
  const [picked, pick] = useState(null)
  const q = guide.checkpoint
  const right = picked === q.correct
  return (
    <section className="walkthrough" aria-label="Worked example">
      <div className="spread">
        <div className="eyebrow">
          <Lightbulb /> Step by step
        </div>
        <button className="link" onClick={() => document.getElementById('practice').focus()}>
          Jump to practice <ArrowDown />
        </button>
      </div>
      <ol>
        {guide.steps.map(({ title, body, example, figure }, i) => (
          <li key={i}>
            <h3>{title}</h3>
            <p>{body}</p>
            {figure && (
              <img
                className="mathFigure"
                width="360"
                height="220"
                src={
                  import.meta.env.BASE_URL.replace(/\/$/, '') + '/figures/' + figure.file + '.svg'
                }
                alt={figure.alt}
              />
            )}
            {example && (
              <div
                className={
                  example.includes('\n') || example.startsWith(' ')
                    ? 'working multiline'
                    : 'working'
                }
              >
                {example}
              </div>
            )}
          </li>
        ))}
      </ol>
      {guide.trace && <Trace frames={guide.trace} />}
      <div className="checkpoint" role="group" aria-label="Try it">
        <div className="eyebrow">Try it</div>
        <p>{q.question}</p>
        <div className="row">
          {q.choices.map((label, i) => (
            <button
              key={i}
              aria-pressed={picked === i}
              onClick={() => pick(i)}
              className={picked === i ? (right ? 'primary' : 'miss') : ''}
            >
              {picked === i && right && <Check />}
              {label}
            </button>
          ))}
        </div>
        <div role="status">
          {picked !== null && (
            <>
              <strong>{right ? 'That’s right. ' : 'Try again. '}</strong>
              {q.explanation}
            </>
          )}
        </div>
      </div>
    </section>
  )
}
