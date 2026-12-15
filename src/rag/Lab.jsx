import React, { useState } from 'react'
import {
  FileText,
  Users,
  Folders,
  Wallet,
  Settings2,
  Check,
  ChevronDown,
  ArrowRight,
  Trees,
  Bot,
  BookOpen,
  CheckCircle2,
  Info,
  Braces,
  CircleDashed,
} from 'lucide-react'
import { split, chunks } from './engine.mjs'
import { docs, quotes, evaluate } from './project.mjs'

export const percent = (n) => Math.round(100 * n) + '%'
const descriptions = [
  'Profiles, sign-in and workspace access',
  'Uploads, sharing and deleted items',
  'Storage allowances and invoices',
  'Team invitations and support requests',
]
const icons = [Settings2, Folders, Wallet, Users]
export function Source({ i }) {
  const Icon = icons[i]
  return (
    <>
      <span className={'filebadge f' + i}>
        <Icon />
      </span>
      <span>
        <b>{docs[i].title}</b>
        <small>{descriptions[i]}</small>
      </span>
    </>
  )
}
export function Settings({ stage, input, change, inspect }) {
  const update = (patch) => change({ ...input, ...patch })
  if (stage === 0)
    return (
      <>
        <div className="sources" role="group" aria-label="Pick a source">
          {docs.map((doc, i) => (
            <button
              key={doc.title}
              aria-pressed={input.source === i}
              onClick={() => update({ source: i })}
            >
              <Source i={i} />
              <span className="radio">{input.source === i && <Check />}</span>
            </button>
          ))}
        </div>
        <button className="link textlink" onClick={inspect}>
          <BookOpen /> Read the documents
        </button>
      </>
    )
  if (stage === 1)
    return (
      <>
        <div className="pair">
          {['size', 'overlap'].map((key, i) => (
            <label key={key}>
              {i ? 'Overlap' : 'Chunk size'}
              <select
                value={input[key]}
                onChange={(e) => {
                  const x = Number(e.target.value)
                  update(i ? { overlap: x } : { size: x, overlap: Math.min(x - 1, input.overlap) })
                }}
              >
                {(i ? Array.from({ length: input.size }, (_, j) => j) : [1, 2, 3, 4]).map((n) => (
                  <option key={n} value={n}>
                    {n} {n === 1 ? 'sentence' : 'sentences'}
                  </option>
                ))}
              </select>
            </label>
          ))}
        </div>
        <div className="miniTitle">Passage preview</div>
        <div className="passages">
          {chunks(docs[1], input.size, input.overlap).map((p, i) => (
            <p key={i}>
              <b>{i + 1}</b>
              {p.text}
            </p>
          ))}
        </div>
      </>
    )
  if (stage === 2)
    return (
      <>
        <blockquote>
          “{split(docs[1].text)[1]}”<small>Files &amp; folders · Sentence 2</small>
        </blockquote>
        <div className="mapWords">
          {['restore', 'trashed', 'document'].map((word) => (
            <label key={word}>
              <span>{word}</span>
              <ArrowRight />
              <select
                aria-label={'Match ' + word}
                value={input.aliases[word] ?? ''}
                onChange={(e) => {
                  const next = { ...input.aliases }
                  if (e.target.value) next[word] = e.target.value
                  else delete next[word]
                  update({ aliases: next })
                }}
              >
                <option value="">Keep as is</option>
                {['deleted', 'file', 'folder', 'recover', 'trash', 'share'].map((w) => (
                  <option key={w}>{w}</option>
                ))}
              </select>
            </label>
          ))}
        </div>
      </>
    )
  if (stage === 3)
    return (
      <>
        <div className="sources" role="group" aria-label="Scoring rule">
          {['Raw word count', 'Cosine similarity'].map((label, i) => (
            <button
              key={label}
              aria-pressed={input.cosine === !!i}
              onClick={() => update({ cosine: !!i })}
            >
              <span>
                <b>{label}</b>
                <small>
                  {i
                    ? 'Divide the dot product by both vector lengths.'
                    : 'Add the products of matching word counts.'}
                </small>
              </span>
              <span className="radio">{input.cosine === !!i && <Check />}</span>
            </button>
          ))}
        </div>
      </>
    )
  if (stage === 4)
    return (
      <label className="slider">
        <span>
          Passages to send (top k) <b>{input.limit}</b>
        </span>
        <input
          type="range"
          min="1"
          max="5"
          step="1"
          value={input.limit}
          onChange={(e) => update({ limit: Number(e.target.value) })}
        />
        <small>
          Fewer passages <span>More context</span>
        </small>
      </label>
    )
  return (
    <label className="slider">
      <span>
        Minimum coverage <b>{percent(input.threshold)}</b>
      </span>
      <input
        type="range"
        min="0"
        max="100"
        step="5"
        value={input.threshold * 100}
        onChange={(e) => update({ threshold: Number(e.target.value) / 100 })}
      />
      <small>
        Accept any match <span>Require every term</span>
      </small>
    </label>
  )
}

export function Results({ input }) {
  const rows = evaluate(input)
  return (
    <div className="cases">
      <div className="spread">
        <b>Test questions</b>
        <b>
          {rows.filter((r) => r.ok).length} / {rows.length} passed
        </b>
      </div>
      {rows.map((r) => (
        <details key={r.question} className={r.ok ? 'ok' : 'fail'}>
          <summary>
            {r.ok ? <CheckCircle2 /> : <Info />}
            <span>
              {r.question}
              <small>
                Expect {r.wanted.toLowerCase()} · {r.accepted ? 'Answered' : 'Declined'}
              </small>
            </span>
            <b>{percent(r.coverage)}</b>
          </summary>
          <p>Missing terms · {r.missing.join(', ') || 'None'}</p>
          {r.accepted && quotes(r, r.config).map((q) => <p key={q.number}>{q.text}</p>)}
        </details>
      ))}
    </div>
  )
}

function Citation({ hit, i, open = false }) {
  return (
    <details className="citation" open={open}>
      <summary>
        <FileText />
        <span>
          [{i + 1}] {hit.title}
        </span>
        <small>{hit.start === hit.end ? '§ ' + hit.start : '§ ' + hit.start + '–' + hit.end}</small>
        <ChevronDown />
      </summary>
      <p>{hit.text}</p>
    </details>
  )
}

export function Ranking({ result, config }) {
  return (
    <div className="ranks">
      <div className="miniTitle">Ranked passages</div>
      {result.ranked.slice(0, 4).map((hit, i) => (
        <details key={i} open={i === 0}>
          <summary>
            <b>{i + 1}</b>
            <span>
              {hit.title} · §{hit.start}
            </span>
            <b>{config.cosine ? hit.score.toFixed(3) : hit.score}</b>
            <ChevronDown />
          </summary>
          <p>{hit.text}</p>
          <small>
            {config.cosine
              ? hit.dot +
                ' ÷ (' +
                result.queryLength.toFixed(2) +
                ' × ' +
                hit.length.toFixed(2) +
                ') ≈ ' +
                hit.score.toFixed(3)
              : 'Dot product = ' + hit.dot}
          </small>
        </details>
      ))}
    </div>
  )
}

export function Preview({ stage, question, result, config, ran = true, inspectCode, generate }) {
  const [showTrace, trace] = useState(false)
  const answers =
    stage === 1 && result.accepted
      ? [{ text: result.hits[0].text, number: 1 }]
      : quotes(result, config)
  return (
    <section className="workpanel preview" aria-label="Agent preview">
      <div className="previewbar">
        <div className="row">
          <span className="agentlogo">
            <Trees />
          </span>
          <div>
            <b>{stage === undefined ? 'Your agent' : 'Pine Drive'}</b>
            <small>Agent preview</small>
          </div>
        </div>
        <span
          className="mode"
          title="This local preview selects sentences directly from the sources."
        >
          {ran ? 'Extractive' : 'Before your run'}
        </span>
      </div>
      <div className="conversation">
        <div className="question">{question}</div>
        <div className="botreply">
          <span>
            <Bot />
          </span>
          <div>
            <b>{stage === undefined ? 'Source excerpts' : 'Support agent'}</b>
            <div aria-live="polite">
              {answers.length ? (
                answers.map((a) => (
                  <p key={a.number}>
                    {a.text}{' '}
                    <a
                      href={'#passage-' + a.number}
                      onClick={(e) => {
                        e.preventDefault()
                        const el = e.currentTarget.closest('section').querySelectorAll('.citation')[
                          a.number - 1
                        ]
                        if (el) {
                          el.open = true
                          el.querySelector('summary').focus()
                        }
                      }}
                    >
                      [{a.number}]
                    </a>
                  </p>
                ))
              ) : (
                <p>
                  {stage === 0 && !ran
                    ? 'I don’t have a source for that yet. Connect a document so I can check.'
                    : result.hits.length
                      ? 'I couldn’t find enough evidence to answer that.'
                      : 'I couldn’t find a matching passage in the connected documents.'}
                </p>
              )}
            </div>
          </div>
        </div>
        {stage === 0 && !ran ? (
          <div className="emptySource">
            <CircleDashed /> No source connected
          </div>
        ) : null}
        {result.accepted && (
          <div className="references">
            {result.hits.map((hit, i) => (
              <Citation key={i + hit.title + hit.start} hit={hit} i={i} open={stage === 1} />
            ))}
          </div>
        )}
        {stage === 2 && (
          <div className="words">
            {result.terms.map((t) => (
              <span key={t} className={result.missing.includes(t) ? 'missing' : ''}>
                {t}
              </span>
            ))}
          </div>
        )}
        {(stage === 3 || stage === 4) && <Ranking result={result} config={config} />}
        {stage === 5 && (
          <div className="emptySource">
            Word coverage {percent(result.coverage)} · Cutoff {percent(config.threshold)}
          </div>
        )}
      </div>
      {ran && generate && result.accepted && (
        <div className="aiChoice">
          <button className="textlink" onClick={generate}>
            Generate with your AI <ArrowRight />
          </button>
        </div>
      )}
      <div className="previewfoot">
        <div className="spread">
          <button className="textlink" aria-expanded={showTrace} onClick={() => trace(!showTrace)}>
            <ChevronDown /> Under the hood
          </button>
          {inspectCode && (
            <button className="textlink" onClick={inspectCode}>
              <Braces /> View code
            </button>
          )}
        </div>
        {showTrace && (
          <div className="traceText">
            <p>
              This local preview quotes matching sentences. A language model can use the same
              passages to write a response in your agent.
            </p>
            <p>
              <b>Query terms</b> · {result.terms.join(', ') || 'None'}
            </p>
            <p>
              <b>Passages scored</b> · {result.ranked.length} ·{' '}
              {config.cosine ? 'Cosine similarity' : 'Word counts'}
            </p>
            <p>
              <b>Coverage</b> · {percent(result.coverage)}
              {result.missing.length ? ' · Missing ' + result.missing.join(', ') : ''}
            </p>
            {stage !== 3 && stage !== 4 && result.ranked.length > 0 && (
              <Ranking result={result} config={config} />
            )}
          </div>
        )}
      </div>
    </section>
  )
}
