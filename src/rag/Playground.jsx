import React, { useState, useRef } from 'react'
import { ChevronDown, Download, FilePlus2, FlaskConical, Play, X } from 'lucide-react'
import { buildIndex, retrieve, groundedPrompt } from './engine.mjs'
import { docs, reference, missions } from './project.mjs'
import { Preview, percent } from './Lab'
import { CopyButton } from './Panels'
import { setup, makeTool } from './export.mjs'
import engine from './engine.mjs?raw'
import agent from './agent.mjs?raw'

export default function Playground({ state }) {
  const [files, setFiles] = useState([])
  const [sample, selectSample] = useState(true)
  const [question, ask] = useState(missions[4].question)
  const [run, setRun] = useState(null)
  const [warning, warn] = useState('')
  const [custom, configure] = useState(null)
  const [loading, busy] = useState(false)
  const [text, write] = useState('')
  const [title, name] = useState('')
  const viewport = useRef(null)
  const assembled = missions.every((_, i) => state.runs[i] && state.completed.includes(i))
  const config = custom ?? (assembled ? state.input : reference)
  const active = sample ? docs : files
  const update = (patch) => {
    configure({ ...config, ...patch })
    setRun(null)
  }
  function add(batch) {
    const next = [...files, ...batch]
    if (next.length > 20 || new Blob(next.map((f) => f.text)).size > 500000)
      throw Error('This demo fits 20 files and 500 KB of text in total.')
    if (batch.some((f) => !f.text.trim() || f.text.includes('\0')))
      throw Error('Choose nonempty plain text or Markdown files.')
    setFiles(next)
    setRun(null)
    warn('')
  }
  async function upload(e) {
    const batch = Array.from(e.target.files)
    e.target.value = ''
    busy(true)
    try {
      if (
        batch.some((f) => !/[.](md|txt)$/i.test(f.name)) ||
        batch.reduce((n, f) => n + f.size, 0) > 500000 ||
        files.length + batch.length > 20
      )
        throw Error('Choose up to 20 .md or .txt files, 500 KB total.')
      add(await Promise.all(batch.map(async (f) => ({ title: f.name, text: await f.text() }))))
    } catch (err) {
      warn(err.message)
    } finally {
      busy(false)
    }
  }
  function search(e) {
    e.preventDefault()
    if (!active.length || !question.trim()) return
    const result = retrieve(buildIndex(active, config), question.trim(), config)
    setRun({ result, config, question: question.trim() })
    requestAnimationFrame(() => viewport.current?.scrollIntoView({ block: 'nearest' }))
  }
  function download() {
    const url = URL.createObjectURL(
      new Blob([makeTool(engine, agent, config)], { type: 'text/javascript' }),
    )
    const a = document.createElement('a')
    a.href = url
    a.download = 'chalkmile-search.mjs'
    a.click()
    setTimeout(() => URL.revokeObjectURL(url), 10000)
  }
  return (
    <div className="ragGrid">
      <div className="workpanel task sandbox">
        <div className="eyebrow">
          <FlaskConical />
          Playground
        </div>
        <h2>Ask your documents</h2>
        <p>
          Run the complete pipeline here. Documents and questions stay in this tab until you choose
          to share them. Reloading clears them.
        </p>
        <div className="switcher">
          {[true, false].map((v) => (
            <button
              key={String(v)}
              aria-pressed={sample === v}
              onClick={() => {
                if (v !== sample) {
                  selectSample(v)
                  ask(v ? missions[4].question : '')
                  setRun(null)
                  warn('')
                }
              }}
            >
              {v ? 'Pine Drive samples' : 'My files'}
            </button>
          ))}
        </div>
        {!sample && (
          <div className="stack uploader">
            <label>
              Choose text or Markdown files
              <input type="file" accept=".txt,.md" multiple onChange={upload} disabled={loading} />
            </label>
            <small>Up to 20 files · 500 KB total</small>
            <details open={!files.length}>
              <summary>
                <FilePlus2 /> Paste a note
                <ChevronDown />
              </summary>
              <input
                type="text"
                aria-label="Note title"
                placeholder="Note title (optional)"
                value={title}
                maxLength={90}
                onChange={(e) => name(e.target.value)}
              />
              <textarea
                aria-label="Note text"
                placeholder="Paste some text to search…"
                rows={4}
                value={text}
                maxLength={500000}
                onChange={(e) => write(e.target.value)}
              />
              <button
                disabled={loading || !text.trim()}
                onClick={() => {
                  try {
                    add([{ title: title.trim() || 'Note ' + (files.length + 1), text }])
                    write('')
                    name('')
                  } catch (e) {
                    warn(e.message)
                  }
                }}
              >
                Add note
              </button>
            </details>
            {warning && <p role="alert">{warning}</p>}
            {files.map((f, i) => (
              <div key={i} className="spread">
                <span>{f.title}</span>
                <button
                  className="textlink"
                  disabled={loading}
                  aria-label={'Remove ' + f.title}
                  onClick={() => {
                    setFiles(files.filter((_, j) => i !== j))
                    setRun(null)
                  }}
                >
                  <X />
                </button>
              </div>
            ))}
          </div>
        )}
        <form onSubmit={search}>
          <label>
            Question
            <input
              type="text"
              value={question}
              onChange={(e) => {
                ask(e.target.value)
                setRun(null)
              }}
              placeholder="Ask something the files could answer…"
              maxLength={500}
            />
          </label>
          <details className="tune">
            <summary>
              Retrieval settings · {custom ? 'Custom' : assembled ? 'My build' : 'Working recipe'}
              <ChevronDown />
            </summary>
            <p>
              Start with the working recipe, or bring in your current build to compare. Word counts
              and a small dictionary drive this search.
            </p>
            <div className="row">
              <button
                type="button"
                onClick={() => {
                  configure(reference)
                  setRun(null)
                }}
              >
                Working recipe
              </button>
              <button
                type="button"
                onClick={() => {
                  configure({ ...state.input, source: 1 })
                  setRun(null)
                }}
              >
                My settings
              </button>
            </div>
            <div className="pair">
              {[
                ['size', 'Sentence count', 5],
                ['overlap', 'Overlap', config.size - 1],
                ['limit', 'Top k', 5],
              ].map(([key, label, max]) => (
                <label key={key}>
                  {label}
                  <select
                    value={config[key]}
                    onChange={(e) => {
                      const v = Number(e.target.value)
                      update(
                        key === 'size'
                          ? { size: v, overlap: Math.min(config.overlap, v - 1) }
                          : { [key]: v },
                      )
                    }}
                  >
                    {Array.from(
                      { length: max + (key === 'overlap' ? 1 : 0) },
                      (_, i) => i + (key === 'overlap' ? 0 : 1),
                    ).map((n) => (
                      <option key={n}>{n}</option>
                    ))}
                  </select>
                </label>
              ))}
              <label>
                Ranking
                <select
                  value={config.cosine ? 'cosine' : 'raw'}
                  onChange={(e) => update({ cosine: e.target.value === 'cosine' })}
                >
                  <option value="cosine">Cosine</option>
                  <option value="raw">Raw count</option>
                </select>
              </label>
            </div>
            <label className="slider">
              <span>
                Minimum coverage <b>{percent(config.threshold)}</b>
              </span>
              <input
                type="range"
                min="0"
                max="100"
                step="5"
                value={config.threshold * 100}
                onChange={(e) => update({ threshold: Number(e.target.value) / 100 })}
              />
            </label>
            <label>
              <input
                type="checkbox"
                checked={!!Object.keys(config.aliases).length}
                onChange={(e) => update({ aliases: e.target.checked ? reference.aliases : {} })}
              />{' '}
              Use Pine Drive word mappings
            </label>
          </details>
          <button className="primary" disabled={!active.length || !question.trim() || loading}>
            <Play />
            Run agent
          </button>
        </form>
      </div>
      <div className="previewColumn" ref={viewport}>
        {run && (
          <>
            <Preview result={run.result} config={run.config} question={run.question} />
            <div className="workpanel handoff stack">
              <h3>Generate with your AI</h3>
              <p>
                Review the question and passages below before pasting them into your AI chat. The
                model will receive this text.
              </p>
              <details>
                <summary>
                  Review prompt
                  <ChevronDown />
                </summary>
                <textarea
                  aria-label="Grounded prompt"
                  readOnly
                  rows={8}
                  value={groundedPrompt(run.question, run.result)}
                />
              </details>
              <CopyButton text={groundedPrompt(run.question, run.result)}>
                Copy answer prompt
              </CopyButton>
            </div>
          </>
        )}
        <div className="workpanel handoff stack">
          <div className="eyebrow">Agent tool</div>
          <h2>Take your search engine with you</h2>
          <p>
            Download the retriever with the current settings and fictional examples. Connect it to
            your AI client as a local MCP tool to generate answers with citations.
          </p>
          <p>
            The download excludes your files and questions. You choose which files to give the tool
            when you start it.
          </p>
          <button onClick={download}>
            <Download /> Download search tool
          </button>
          <details>
            <summary>
              Connect to your agent <ChevronDown />
            </summary>
            <p>
              Save the script, then paste this setup prompt into your coding agent. Node.js runs the
              script. MCP mode also needs the MCP SDK.
            </p>
            <textarea aria-label="Agent setup prompt" readOnly rows={8} value={setup} />
            <CopyButton text={setup}>Copy setup prompt</CopyButton>
          </details>
        </div>
      </div>
    </div>
  )
}
