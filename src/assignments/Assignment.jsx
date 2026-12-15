import React, { useState, useEffect, useRef } from 'react'
import {
  ArrowLeft,
  ArrowRight,
  BookOpen,
  BriefcaseBusiness,
  ChartNoAxesColumn,
  Check,
  ChevronRight,
  FileText,
  MessagesSquare,
  Monitor,
  NotebookPen,
  Paperclip,
  Plug,
  Building2,
  Sparkles,
  UserRound,
  Eye,
} from 'lucide-react'
import { base, db, signInReturn } from '../client'
import { Logo, useUser } from '../Account'
import {
  assignment,
  mastery,
  simulatedPay,
} from '../../supabase/functions/learn/assignments/journal.mjs'
import { exampleJournals, conversation } from './example.mjs'
import { useJournal } from './journal'
import { Coin } from './Pay.jsx'
import { money, payNotice } from './payFormat.mjs'
import { StoryHeader, StoryProgress } from './Story'
import { Portrait } from './CastArt'
import Panels from './Panels'
import { CaseVisual } from './CaseVisual'
import { VectorView } from './Diagrams'
import { RecordPage, recordPages } from './Notes'
import './records.css'
import './assignment.css'
import './story.css'

const { scenes, people } = assignment
const iconFor = (file) =>
  file.id === 'listing' ? Building2 : file.kind === 'Team chat' ? MessagesSquare : FileText

function Mail({ index, active, records, open, sample, finished, choose, obscured }) {
  const item = scenes[index],
    author = people[item.author],
    last = records.at(-1)
  return (
    <article className="letter" id="case-message" tabIndex={-1}>
      <div className="episode-meta">
        <div className="case-kicker episode-label">
          {index === 0 ? (
            <>
              Episode 1 <i /> {item.episode.title}
            </>
          ) : (
            <>
              <span className="northmark">✦</span>Northstar <i />{' '}
              {last?.status === 'resolved'
                ? 'Resolved'
                : last?.status === 'paused'
                  ? 'Paused'
                  : 'New request'}
            </>
          )}
        </div>
        <button
          className="episode-pay"
          onClick={() => open('pay')}
          aria-label={
            'View payslip · ' +
            money(item.episode.pay) +
            ' simulated pay for episode ' +
            (index + 1)
          }
        >
          <Coin />
          {last?.status === 'resolved' ? (
            money(item.episode.pay) + ' earned'
          ) : (
            <>
              <span>Shift pay </span>+{money(item.episode.pay)}
            </>
          )}
        </button>
      </div>
      <div className="from">
        <Portrait person={item.author} />
        <div>
          <strong>{author.name}</strong>
          <small>{author.title} · Northstar</small>
        </div>
        <time>{item.when}</time>
      </div>
      <h2>{item.subject}</h2>
      <CaseVisual key={'visual-' + item.id} item={item} open={open} obscured={obscured} />
      {sample && (
        <details key={item.id} className="excerpt" open>
          <summary>
            <MessagesSquare />
            Inside Nora’s AI conversation
            <ChevronRight />
          </summary>
          {conversation[index].map(([speaker, line], i) => (
            <div className={speaker === 'Nora' ? 'nora-turn' : 'mentor-turn'} key={i}>
              <b>{speaker}</b>
              <p>{line}</p>
              {item.id === 'incident' && i === 1 && <VectorView />}
            </div>
          ))}
        </details>
      )}
      {last && (
        <div className="last-note">
          <span className="case-kicker">
            <NotebookPen />
            {last.status === 'resolved' ? (
              <>
                {item.episode.achievement}{' '}
                <span className="salary-earned">
                  <Coin />+{money(item.episode.pay)}
                </span>
              </>
            ) : sample ? (
              'Nora’s notes'
            ) : (
              'Where you left off'
            )}
          </span>
          <p>{last.summary}</p>
          {last.status === 'paused' && (
            <>
              <b>Next question</b>
              <p>{last.next_question}</p>
            </>
          )}
        </div>
      )}
      {sample && (
        <div className="takeaway">
          <button onClick={() => (index < active ? choose(index + 1) : open('mastery'))}>
            {index < active ? 'Next episode' : 'See Nora’s mastery'}
            <ArrowRight />
          </button>
        </div>
      )}
      {!sample && (
        <div className="takeaway">
          {index !== active ? (
            <button onClick={() => open('latest')}>
              <ArrowLeft />
              Return to the current episode
            </button>
          ) : (
            <>
              <button className="primary" onClick={() => open('start')}>
                <Sparkles />
                {finished
                  ? 'Debrief with your AI'
                  : records.length || index
                    ? 'Continue in your AI'
                    : 'Start in your AI'}
                <ArrowRight />
              </button>
              <button className="link" onClick={() => open('about')}>
                How it works
              </button>
            </>
          )}
        </div>
      )}
    </article>
  )
}

export default function Assignment() {
  const user = useUser()
  const journalApi = useJournal(user)
  const [modal, setModal] = useState(null)
  const [contact, selectContact] = useState(null)
  const [sample, preview] = useState(false)
  const [selected, pick] = useState(null)
  const [section, navigate] = useState('brief')
  const [notice, notify] = useState(null)
  const returned = useRef(false)
  const previous = useRef(null)
  const lastRead = useRef(null)
  const journal = sample ? exampleJournals[selected ?? 0] : journalApi.journal
  const { position, history } = journal
  const finished = position === scenes.length
  const active = sample ? exampleJournals.length - 1 : Math.min(position, scenes.length - 1),
    index = Math.min(selected ?? active, active)
  const note = scenes[index] ?? scenes[active]
  const records = history.filter((h) => h.message === note.id)
  const observed = Object.keys(mastery(history)).length
  const earnings = money(simulatedPay(position).earned)
  const close = () => setModal(null)
  function go(page, example, i) {
    const url = new URL(location.href)
    for (const [key, value] of [
      ['example', example ? 'nora' : null],
      ['view', page === 'brief' ? null : page],
      ['message', scenes[i]?.id],
    ]) {
      if (value) url.searchParams.set(key, value)
      else url.searchParams.delete(key)
    }
    if (url.href !== location.href) window.history.pushState(null, '', url)
    notify(null)
    if (sample !== example) selectContact(null)
    preview(example)
    navigate(page)
    pick(i)
    close()
    window.scrollTo(0, 0)
  }
  const choose = (i) => go('brief', sample, i)
  const changeSample = (next, page = 'brief') =>
    go(page, next, next ? (page === 'brief' ? 0 : exampleJournals.length - 1) : null)
  function open(name, detail) {
    if (name === 'latest') return choose(null)
    if (Object.hasOwn(recordPages, name)) return go(name, sample, selected)
    if (
      (name === 'start' || name === 'connect') &&
      !detail &&
      contact &&
      section === 'brief' &&
      !history.length
    )
      detail = { contact }
    setModal({ name, detail })
  }
  useEffect(() => {
    const sync = () => {
      const query = new URLSearchParams(location.search)
      const example = query.get('example') === 'nora'
      const view = query.get('view')
      const message = scenes.findIndex((s) => s.id === query.get('message'))
      selectContact(null)
      preview(example)
      navigate(Object.hasOwn(recordPages, view) ? view : 'brief')
      pick(
        message >= 0
          ? message
          : example
            ? Object.hasOwn(recordPages, view)
              ? exampleJournals.length - 1
              : 0
            : null,
      )
      close()
    }
    sync()
    window.addEventListener('popstate', sync)
    return () => window.removeEventListener('popstate', sync)
  }, [])
  useEffect(() => {
    if (user === undefined) return
    if (previous.current !== null && previous.current !== (user?.id || 'guest')) {
      pick(null)
      selectContact(null)
      close()
      notify(null)
    }
    previous.current = user?.id || 'guest'
    if (returned.current || signInReturn?.destination !== 'assignment') return
    returned.current = true
    window.history.replaceState(null, '', base + 'assignments/northstar/')
    if (!user) open('account', true)
    else open('connect')
  }, [user?.id, user === undefined])
  useEffect(() => {
    if (!journalApi.ready || sample) return
    const observer = lastRead.current
    if (
      observer &&
      observer.id === journalApi.id &&
      observer.revision < journal.revision &&
      history.at(-1)?.source === 'mcp'
    )
      notify({
        message: 'Your AI added a note to your journal.',
        payment: payNotice(observer.position, position),
      })
    lastRead.current = { id: journalApi.id, revision: journal.revision, position }
  }, [journalApi.ready, journalApi.id, sample, journal.revision])
  useEffect(() => {
    if (!notice) return
    const timer = setTimeout(() => notify(null), 8500)
    return () => clearTimeout(timer)
  }, [notice])
  return (
    <div className="assignment">
      <header>
        <div className="wrap case-top">
          <Logo />
          <nav aria-label="Main">
            <button
              aria-current={section === 'brief' || section === 'journal' ? 'page' : undefined}
              onClick={() => (section === 'brief' ? open('assignments') : choose(selected))}
            >
              <BriefcaseBusiness />
              Assignments
            </button>
            <button
              aria-current={section === 'knowledge' ? 'page' : undefined}
              onClick={() => open('knowledge')}
            >
              <BookOpen />
              Knowledge
            </button>
            <button
              aria-current={section === 'mastery' ? 'page' : undefined}
              onClick={() => open('mastery')}
            >
              <ChartNoAxesColumn />
              Mastery
            </button>
            <button
              className="pay-link"
              aria-current={section === 'pay' ? 'page' : undefined}
              onClick={() => open('pay')}
              aria-label={(sample ? 'Nora’s' : 'Your') + ' simulated pay · ' + earnings}
            >
              <Coin />
              <span>Simulated pay</span>
              <b>{earnings}</b>
            </button>
          </nav>
          <div className="case-actions">
            {db && user !== undefined && !sample ? (
              <button className="link" onClick={() => open('account')}>
                <UserRound />
                {user ? 'Account' : 'Sign in'}
              </button>
            ) : (
              !sample && (
                <span>
                  <Monitor />
                  On this device
                </span>
              )
            )}
            {sample ? (
              <button onClick={() => changeSample(false)}>
                <ArrowLeft />
                My assignment
              </button>
            ) : (
              <button onClick={() => open('connect')}>
                <Plug />
                Connect AI
              </button>
            )}
          </div>
        </div>
      </header>
      <main className="wrap case-main" inert={!journalApi.ready && !sample}>
        {notice && !sample && (
          <div role="status" className={'saved-notice ' + (notice.payment ? 'payment-notice' : '')}>
            {notice.payment ? <Coin /> : <Check />}
            <span>
              {notice.message} {notice.payment && <strong>{notice.payment}</strong>}
            </span>
            {notice.payment && section !== 'pay' && (
              <button
                className="link"
                onClick={() => {
                  notify(null)
                  open('pay')
                }}
              >
                View payslip <ArrowRight />
              </button>
            )}
          </div>
        )}
        {sample && (
          <div className="sample-flag">
            <span>
              <Eye />
              Nora’s example ·{' '}
              {section === 'brief' ? 'Episode ' + (index + 1) + ' of ' + (active + 1) + ' · ' : ''}
              Read only
            </span>
            <button className="link" onClick={() => changeSample(false)}>
              Exit preview <ArrowRight />
            </button>
          </div>
        )}
        {journalApi.error && !sample && (
          <div className="sample-flag" role="alert">
            {journalApi.error}
            <button onClick={journalApi.refresh}>Retry</button>
          </div>
        )}
        {section !== 'brief' ? (
          <RecordPage
            key={section + sample}
            {...{ section, selected, journal, sample, changeSample, choose, open }}
          />
        ) : (
          <>
            <StoryHeader
              key={note.id + sample}
              {...{ index, sample, open, position, choose, contact, selectContact }}
              fresh={!history.length}
              obscured={Boolean(modal)}
            />
            <div className="case-grid">
              <div className="message-column">
                {finished && index === active && (
                  <section className="case-finished">
                    <span className="case-kicker">
                      <Check />
                      Assignment complete
                    </span>
                    <h2>{note.episode.achievement}</h2>
                    <p>
                      Think back to Nadia at the bus stop. Ask your AI to compare your first reply
                      with your final recommendation. What could Maya promise now? What would she
                      still need to check?
                    </p>
                    <div className="row">
                      <button onClick={() => open('journal')}>
                        Read journal <ArrowRight />
                      </button>
                      <button className="link" onClick={() => open('mastery')}>
                        View mastery
                      </button>
                    </div>
                  </section>
                )}
                <Mail
                  {...{ index, active, records, open, sample, finished, choose }}
                  obscured={Boolean(modal)}
                />
              </div>
              <aside>
                <StoryProgress {...{ index, position, sample }} onPick={choose} />
                <section className="case-files">
                  <h3>
                    <Paperclip />
                    Case files <span>{note.files.length}</span>
                  </h3>
                  {note.files.map((file) => {
                    const Icon = iconFor(file)
                    return (
                      <button key={file.id} onClick={() => open('file', file)}>
                        <span className={'doc-icon ' + file.id}>
                          <Icon />
                        </span>
                        <span>
                          {file.title}
                          <small>{file.kind}</small>
                        </span>
                        <ChevronRight />
                      </button>
                    )
                  })}
                </section>
                <section className="case-journal">
                  <h3>
                    <NotebookPen />
                    {sample ? 'Nora’s journal' : 'Your journal'}
                  </h3>

                  {!history.length ? (
                    <p>
                      Work in your AI. Your decisions, discoveries and next question will live here.
                    </p>
                  ) : (
                    <p>
                      {history.length} {history.length === 1 ? 'note' : 'notes'}
                      {observed > 0 &&
                        ' · ' +
                          observed +
                          (observed === 1 ? ' skill' : ' skills') +
                          ' with evidence'}
                    </p>
                  )}
                  {history.length > 0 && !records.length && index === active && (
                    <div className="previous-note">
                      <strong>Last decision</strong>
                      <p>{history.at(-1).summary}</p>
                    </div>
                  )}
                  {history.length > 0 && (
                    <button className="link" onClick={() => open('journal')}>
                      Read journal <ArrowRight />
                    </button>
                  )}
                  {!sample && !finished && (
                    <button className="link" onClick={() => open('import')}>
                      Bring back a recap <ArrowRight />
                    </button>
                  )}
                </section>
              </aside>
            </div>
          </>
        )}
        <footer className="case-footer">
          <span>
            Chalkmile · Fictional company assignment · <a href={base + 'privacy/'}>Privacy</a>
          </span>
          {sample ? (
            <button className="link" onClick={() => changeSample(false)}>
              Exit preview
            </button>
          ) : (
            <button className="link" onClick={() => changeSample(true)}>
              <Eye />
              Preview a learner’s journey
            </button>
          )}
        </footer>
      </main>
      {modal && (
        <Panels
          key={modal.name}
          {...{
            ...modal,
            journal,
            journalApi,
            open,
            close,
            choose,
            changeSample,
            sample,
            user,
            notify,
          }}
        />
      )}
    </div>
  )
}
