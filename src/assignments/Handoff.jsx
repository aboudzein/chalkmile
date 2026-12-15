import React, { useEffect, useRef, useState } from 'react'
import { ArrowRight, Check, Copy, MessagesSquare, Plug, NotebookPen } from 'lucide-react'
import { db } from '../client'
import { chatPrompt, connectedPrompt, recapRequest } from './coach.mjs'
import {
  advance,
  assignment,
  importText,
  skills,
} from '../../supabase/functions/learn/assignments/journal.mjs'
import { Note } from './Notes'
import { payNotice } from './payFormat.mjs'

function Clipboard({ text, label, setup, done, remember }) {
  const [status, update] = useState('')
  const field = useRef()
  const disclosure = useRef()
  async function copy() {
    try {
      await navigator.clipboard.writeText(text)
      update('copied')
      remember()
    } catch {
      update('manual')
      disclosure.current.open = true
      field.current.focus()
      field.current.select()
    }
  }
  return (
    <>
      <button className="primary handoff-copy" onClick={copy}>
        {status === 'copied' ? (
          <>
            <Check />
            Prompt copied
          </>
        ) : (
          <>
            <Copy />
            {label}
          </>
        )}
      </button>
      <div aria-live="polite" className="copy-status">
        {status === 'copied' &&
          (setup
            ? 'Paste it into your agent. It will check the connection and open the brief.'
            : done
              ? 'Paste it into your AI to discuss what you learned.'
              : 'Paste it into your AI and send it as a new message.')}
        {status === 'manual' && 'Select and copy the text below, then paste it into your AI.'}
      </div>
      <details ref={disclosure} className="review-prompt">
        <summary>Review the prompt{!setup && !done ? ' · Contains story spoilers' : ''}</summary>
        <textarea
          readOnly
          rows={8}
          ref={field}
          value={text}
          aria-label="Prompt for your AI"
          onFocus={(e) => e.target.select()}
        />
      </details>
    </>
  )
}

export function Handoff({ name, detail, journal, journalApi, open }) {
  const topic = typeof detail === 'string' ? detail : undefined
  const contact = journal.history.length === 0 ? detail?.contact : undefined
  const person = assignment.people[contact]
  const { channel, ready, error } = journalApi
  const [agent, select] = useState(() => {
    if (name === 'connect') return true
    try {
      return !!channel?.url && localStorage.getItem('chalkmile:handoff') === 'agent'
    } catch {
      return false
    }
  })
  const since = useRef(ready ? journal.revision : null)
  useEffect(() => {
    if (ready && since.current === null) since.current = journal.revision
  }, [ready, journal.revision])
  const fresh =
    since.current !== null &&
    journal.revision > since.current &&
    journal.history.at(-1)?.source === 'mcp'
  const local = channel?.mode === 'preview'
  const done = journal.position === assignment.scenes.length
  const returning = journal.history.length > 0
  const paused = journal.history.at(-1)?.status === 'paused'
  function remember() {
    try {
      localStorage.setItem('chalkmile:handoff', agent ? 'agent' : 'chat')
    } catch {}
  }
  return (
    <>
      <h2>
        {person
          ? 'Talk to ' + person.name.split(' ')[0] + ' in your AI'
          : done
            ? 'Debrief with your AI'
            : returning
              ? 'Pick up in your AI'
              : 'Take the brief into your AI'}
      </h2>
      {person && (
        <div className="focus-question">
          <span className="case-kicker">
            {person.name} · {person.title}
          </span>
          <p>
            Your AI will play {person.name.split(' ')[0]}. Ask what you need to know, then follow
            the story in the same chat.
          </p>
        </div>
      )}
      {fresh && (
        <div className="handoff-note" role="status">
          <b>Your AI just added a note</b>
          <p>{journal.history.at(-1).summary}</p>
          <button className="link" onClick={() => open('journal')}>
            Read journal <ArrowRight />
          </button>
        </div>
      )}
      {(topic || paused) && (
        <div className="focus-question">
          <span className="case-kicker">{topic ? skills[topic].title : 'Your open question'}</span>
          <p>{topic ? skills[topic].bridge : journal.history.at(-1)?.next_question}</p>
        </div>
      )}
      <div className="handoff-modes" role="group" aria-label="How you’ll work">
        <button aria-pressed={!agent} onClick={() => select(false)}>
          <MessagesSquare />
          Any chat
        </button>
        <button aria-pressed={agent} onClick={() => select(true)}>
          <Plug />
          Connected agent
        </button>
      </div>
      {!ready ? (
        <p role="status">Opening your journal…</p>
      ) : error ? (
        <>
          <p role="alert">{error}</p>
          <button onClick={journalApi.refresh}>Retry</button>
        </>
      ) : agent ? (
        channel.url ? (
          <>
            <p>
              Paste the setup prompt into an agent like Claude Code or Codex. It can read the
              current brief and{' '}
              {done
                ? 'your journal for the debrief.'
                : 'save short notes to your journal as you go.'}
            </p>
            <div className="handoff-note">
              <b>{local ? 'Local preview' : 'Connect your account'}</b>
              <p>
                {local
                  ? 'Use a trusted agent on this computer and keep the preview running. The prompt contains a private link to your local journal.'
                  : 'Approve access in your browser. Your agent will use your Chalkmile account through MCP.'}
              </p>
            </div>
            <Clipboard
              key="agent"
              text={connectedPrompt(channel.url, local, topic, contact)}
              label="Copy setup prompt"
              setup
              remember={remember}
            />
          </>
        ) : (
          <>
            <p>
              {db
                ? 'Sign in to let your agent read the assignment and save notes to your account. Your guest journal stays on this device.'
                : 'This build works with a regular AI chat. Use a local preview or a signed-in Chalkmile account for automatic updates.'}
            </p>
            {db ? (
              <button className="primary" onClick={() => open('account')}>
                Sign in to connect <ArrowRight />
              </button>
            ) : (
              <button onClick={() => select(false)}>Use any chat</button>
            )}
          </>
        )
      ) : (
        <>
          <p>
            Paste the prompt into ChatGPT, Claude or your preferred AI. It includes{' '}
            {returning
              ? 'your saved notes, the case files and guidance for your mentor.'
              : 'the company messages, case files and guidance for your mentor.'}
          </p>
          {!done && (
            <div className="handoff-note">
              <b>When you pause</b>
              <p>
                Ask your AI for a “Chalkmile recap”. Bring that short note back to your journal to
                save your place.
              </p>
            </div>
          )}
          <Clipboard
            key={'chat' + journal.revision}
            text={chatPrompt(journal, topic, contact)}
            label={
              done
                ? 'Copy debrief prompt'
                : returning
                  ? 'Copy resume prompt'
                  : 'Copy assignment prompt'
            }
            done={done}
            remember={remember}
          />
        </>
      )}
      {!agent && !done && (
        <button className="link recap-link" onClick={() => open('import')}>
          <NotebookPen />I have a recap <ArrowRight />
        </button>
      )}
    </>
  )
}

function AskForRecap({ journal }) {
  const [status, show] = useState('')
  const field = useRef()
  async function copy() {
    try {
      await navigator.clipboard.writeText(recapRequest(journal))
      show('copied')
    } catch {
      show('manual')
    }
  }
  useEffect(() => {
    if (status === 'manual') field.current?.select()
  }, [status])
  return (
    <div className="ask-recap">
      <button className="link" onClick={copy}>
        {status === 'copied' ? (
          <>
            <Check />
            Request copied
          </>
        ) : (
          <>
            <Copy />
            Copy recap request
          </>
        )}
      </button>
      {status === 'copied' && (
        <small role="status">Paste it into the chat where you worked on the assignment.</small>
      )}
      {status === 'manual' && (
        <textarea
          ref={field}
          aria-label="Request for your AI"
          readOnly
          rows={4}
          value={recapRequest(journal)}
          onFocus={(e) => e.target.select()}
        />
      )}
    </div>
  )
}

export function Recap({ journal, journalApi, choose, open, notify }) {
  const [text, edit] = useState('')
  const [preview, show] = useState(null)
  const [message, warn] = useState('')
  const [saving, wait] = useState(false)
  const review = useRef()
  const changed = preview && preview.revision !== journal.revision
  useEffect(() => {
    review.current?.focus()
  }, [preview])
  function check() {
    warn('')
    try {
      const update = importText(text)
      advance(journal, update)
      show(update)
    } catch (e) {
      warn(e.message)
    }
  }
  async function save() {
    if (saving || changed) return
    wait(true)
    try {
      const next = advance(journal, preview).position
      await journalApi.save(preview)
      choose(null)
      notify({
        message: 'Recap saved to your journal.',
        payment: payNotice(journal.position, next),
      })
    } catch (e) {
      warn(e.message || 'Couldn’t save this recap. Please try again.')
      journalApi.refresh()
    } finally {
      wait(false)
    }
  }
  return (
    <>
      <h2 tabIndex={-1} ref={review}>
        {preview ? 'Review your recap' : 'Bring back a recap'}
      </h2>
      {preview ? (
        <>
          <p>
            Check that these notes describe your own decisions. Only the notes below will be saved{' '}
            {journalApi.channel?.mode === 'account' ? 'to your account' : 'on this device'}.
          </p>
          {preview.entries.map((entry, i) => (
            <Note key={i} record={entry} />
          ))}
          {changed && (
            <p role="alert">
              Another note just arrived. Resume from the latest journal before adding more.
            </p>
          )}
        </>
      ) : (
        <>
          <p>
            Ask your AI for a “Chalkmile recap” using the original prompt. Paste just the recap
            here. Leave out code, private data and the rest of your conversation.
          </p>
          <AskForRecap key={journal.revision} journal={journal} />
          <label htmlFor="recap-text">Recap from your AI</label>
          <textarea
            id="recap-text"
            value={text}
            rows={6}
            autoComplete="off"
            spellCheck={false}
            maxLength={40000}
            placeholder="Paste the recap here…"
            onChange={(e) => {
              edit(e.target.value)
              warn('')
            }}
          />
        </>
      )}
      {(message || journalApi.error) && <p role="alert">{message || journalApi.error}</p>}
      {preview ? (
        <div className="review-actions">
          <button
            disabled={saving}
            onClick={() => {
              show(null)
              warn('')
            }}
          >
            Back
          </button>
          <button
            className="primary"
            disabled={saving || !!journalApi.error || !!changed}
            onClick={save}
          >
            {saving ? 'Saving…' : 'Save to journal'} <Check />
          </button>
        </div>
      ) : (
        <>
          <button className="primary" disabled={!text.trim() || !!journalApi.error} onClick={check}>
            Review recap <ArrowRight />
          </button>
          <button className="link" onClick={() => open('start')}>
            Get the prompt for your AI
          </button>
        </>
      )}
    </>
  )
}
