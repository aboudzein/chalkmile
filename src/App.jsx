import React, { useEffect, useState, useRef } from 'react'
import {
  BookOpen,
  ArrowRight,
  ArrowLeft,
  ArrowUpRight,
  Map,
  Flag,
  Check,
  ChevronDown,
  ChevronRight,
  Plug,
  UserRound,
  X,
  History,
  CloudCheck,
  Monitor,
  Lightbulb,
  SlidersHorizontal,
  Search,
  CheckCircle2,
  Circle,
  Layers,
  Route,
  NotebookPen,
} from 'lucide-react'
import Landscape from './Landscape'
import { Logo, useUser, Account, Tutor } from './Account'
import { signInReturn, base } from './client'
import { useRecords } from './records'
import courses from '../supabase/functions/learn/catalog.json'
import { pathFor, finished, context } from '../supabase/functions/learn/learning.mjs'

const outcomes = {
  started: 'Session started',
  summary: 'Session summary',
  guided: 'With help',
  independent: 'Independent success',
  self_checked: 'Self-checked',
  incorrect: 'Needs practice',
  reopen: 'Reopened',
}
const first = Object.keys(courses)[0]
function Modal({ close, children }) {
  const ref = useRef(null)
  useEffect(() => {
    ref.current.showModal()
  }, [])
  return (
    <dialog
      ref={ref}
      onCancel={close}
      onClick={(e) => {
        if (e.target === ref.current) close()
      }}
      aria-label="Chalkmile settings"
    >
      <div className="stack modal">
        <button aria-label="Close" className="icon close" onClick={close}>
          <X />
        </button>
        {children}
      </div>
    </dialog>
  )
}
function Practice({ lesson, id, save, progress, blocked }) {
  const [show, toggle] = useState(false),
    [answer, write] = useState(''),
    [note, annotate] = useState('')
  return (
    <div className="practice">
      <div className="eyebrow">
        <NotebookPen />
        {lesson.level === 'challenge' ? 'Final challenge' : 'Quick check'}
      </div>
      <p className="question">{lesson.question}</p>
      <textarea
        aria-label="Your answer"
        value={answer}
        onChange={(e) => write(e.target.value)}
        placeholder="Work it out here, or use your notebook…"
        rows={2}
      />
      {!show ? (
        <button disabled={blocked} className="reveal" onClick={() => toggle(true)}>
          Reveal answer <ChevronDown />
        </button>
      ) : (
        <>
          <p className="solution">
            <strong>Answer</strong> {lesson.answer}
          </p>
          <p className="micro">
            Your working above stays private and clears when you leave. Only your rating and
            optional note are saved.
          </p>
          <label>
            Note for next time{' '}
            <input
              maxLength={1200}
              placeholder="Optional · What tripped you up?"
              value={note}
              onChange={(e) => annotate(e.target.value)}
            />
          </label>
          <div className="row">
            {finished(progress) ? (
              <button disabled={blocked} onClick={() => save(id, 'reopen', note)}>
                Reopen lesson
              </button>
            ) : (
              <>
                <button disabled={blocked} onClick={() => save(id, 'incorrect', note)}>
                  Try again
                </button>
                <button disabled={blocked} onClick={() => save(id, 'guided', note)}>
                  Needed help
                </button>
                <button
                  disabled={blocked}
                  className="primary"
                  onClick={() => save(id, 'self_checked', note)}
                >
                  <Check />I got it
                </button>
              </>
            )}
          </div>
        </>
      )}
    </div>
  )
}
function Lesson({ course, id, go, ids, records, connect }) {
  const { progress, saving, record, ready } = records
  const all = course.lessons,
    l = all[id],
    row = progress[id],
    i = ids.indexOf(id)
  const uses = Object.values(all).flatMap((t) =>
    (t.sections || [])
      .filter((s) => s.required.includes(id) || s.extended.includes(id))
      .map((s) => ({ ...s, name: t.title })),
  )
  const [outcome, set] = useState('')
  const save = async (...args) => {
    await record(...args)
    set(args[1])
  }
  return (
    <section className="box lesson">
      <div className="spread">
        <div className="eyebrow">
          {l.level === 'challenge' ? <Flag /> : <BookOpen />}
          {id} <span> / </span> {l.level}
        </div>
        {row && (
          <span className="status">
            {row.status === 'completed'
              ? 'Tutor completed'
              : row.status === 'self_checked'
                ? 'Self-checked'
                : row.status === 'practicing'
                  ? 'Practicing'
                  : 'Learning'}
          </span>
        )}
      </div>
      <h2>{l.title}</h2>
      <p className="goal">{l.goal}</p>
      {l.url && (
        <a className="source" target="_blank" rel="noreferrer" href={l.url}>
          Read the source note <ArrowUpRight />
        </a>
      )}
      {l.prerequisites.length > 0 && (
        <details>
          <summary>
            Prerequisites · {l.prerequisites.filter((x) => finished(progress[x])).length} of{' '}
            {l.prerequisites.length} done
          </summary>
          <div className="row deps">
            {l.prerequisites.map((k) => (
              <button key={k} onClick={() => go(k)}>
                {finished(progress[k]) && <Check />}
                {all[k].title}
              </button>
            ))}
          </div>
        </details>
      )}
      {row?.last_note && (
        <p className="callout">
          <Lightbulb /> {row.last_note}
        </p>
      )}
      {row?.attempts > 0 && (
        <p className="micro">
          {row.attempts} recorded practice attempts · {Math.min(2, row.streak || 0)} / 2 consecutive
          unaided successes
        </p>
      )}
      <Practice lesson={l} id={id} progress={row} blocked={saving || !ready} save={save} />
      {outcome && !records.error && (
        <p role="status" className="callout">
          {outcomes[outcome]} ·{' '}
          {outcome === 'self_checked'
            ? 'Counted toward your path. Tutor results are tracked separately.'
            : outcome === 'reopen'
              ? 'Back on your study list.'
              : 'Practice this idea again with a fresh example.'}
        </p>
      )}
      {(l.sections || uses.length > 0) && (
        <details>
          <summary>
            {l.sections ? 'Section guide' : 'Where this is used'} · {(l.sections || uses).length}
          </summary>
          {(l.sections || uses).map((s, index) => (
            <a className="source" href={s.url} key={index} target="_blank" rel="noreferrer">
              {s.name && s.name + ' · '}
              {s.goal}
              <ArrowUpRight />
            </a>
          ))}
        </details>
      )}
      <div className="spread bottom">
        <button className="link" onClick={connect}>
          <Plug /> Study with AI
        </button>
        <div className="row">
          <button
            aria-label="Previous lesson"
            className="icon"
            disabled={!i}
            onClick={() => go(ids[i - 1])}
          >
            <ArrowLeft />
          </button>
          {i < ids.length - 1 ? (
            <button className="primary" onClick={() => go(ids[i + 1])}>
              Next lesson <ArrowRight />
            </button>
          ) : (
            <button onClick={() => go(ids.find((k) => !finished(progress[k])) || ids[0])}>
              Review path
            </button>
          )}
        </div>
      </div>
    </section>
  )
}
function Outline({ course, ids, id, progress, go }) {
  const [query, set] = useState('')
  const chapters = [...Object.keys(course.chapters), null]
  const group = (k) => course.lessons[k].chapter || null
  const [open, expand] = useState(group(id))
  useEffect(() => {
    expand(group(id))
  }, [id])
  return (
    <aside className="box outline">
      <div className="spread">
        <h3>Course outline</h3>
        <Layers />
      </div>
      <div className="search">
        <Search />
        <input
          aria-label="Find a lesson"
          placeholder="Find a lesson"
          value={query}
          onChange={(e) => set(e.target.value)}
        />
        {query && (
          <button className="icon" aria-label="Clear search" onClick={() => set('')}>
            <X />
          </button>
        )}
      </div>
      {chapters.map((ch, n) => {
        const items = ids.filter(
          (k) =>
            group(k) === ch &&
            (k + ' ' + course.lessons[k].title).toLowerCase().includes(query.trim().toLowerCase()),
        )
        if (!items.length) return null
        const expanded = query.length > 0 || open === ch
        return (
          <div className="chapter" key={ch ?? 'end'}>
            <button
              aria-expanded={expanded}
              className="unit"
              onClick={() => {
                expand(expanded ? false : ch)
                set('')
              }}
            >
              <span className="index">{ch ? String(n + 1).padStart(2, '0') : <Flag />}</span>
              <span>{ch ? course.chapters[ch].title : 'Note challenges'}</span>
              <small>
                {items.filter((k) => finished(progress[k])).length}/{items.length}
              </small>
              {expanded ? <ChevronDown /> : <ChevronRight />}
            </button>
            {expanded && (
              <div className="units">
                {items.map((k) => (
                  <button
                    key={k}
                    aria-current={k === id ? 'step' : undefined}
                    onClick={() => {
                      go(k)
                      set('')
                      expand(ch)
                    }}
                  >
                    {finished(progress[k]) ? (
                      <CheckCircle2 className="checked" />
                    ) : k === id ? (
                      <span className="activeDot" />
                    ) : (
                      <Circle />
                    )}
                    {course.lessons[k].title}
                  </button>
                ))}
              </div>
            )}
          </div>
        )
      })}
      {!ids.some((k) =>
        (k + ' ' + course.lessons[k].title).toLowerCase().includes(query.trim().toLowerCase()),
      ) && <p>No matches on this path.</p>}
    </aside>
  )
}
function Activity({ course, records, go }) {
  const { progress: p, history } = records
  const done = Object.values(p).filter(finished)
  return (
    <section className="box lesson">
      <div className="eyebrow">
        <History /> Study history
      </div>
      <h2>Your activity</h2>
      <p>
        {done.filter((r) => r.status === 'self_checked').length} self-checked ·{' '}
        {done.filter((r) => r.status === 'completed').length} tutor completed
      </p>
      <p className="micro">
        The latest 50 events for this course. Two consecutive correct answers without hints earn
        tutor completion. You can reopen a finished lesson for a fresh start.
      </p>
      {!history.length && (
        <p className="callout">
          Rate your first quick check or start a tutor session to see it here.
        </p>
      )}
      {history.map((e, i) => (
        <div className="event" key={i}>
          <div className="spread">
            <button className="link" onClick={() => go(e.lesson_id)}>
              {course.lessons[e.lesson_id]?.title || e.lesson_id}
            </button>
            <small>{new Date(e.created_at).toLocaleString()}</small>
          </div>
          <p>
            {outcomes[e.outcome]} · {e.source === 'mcp' ? 'MCP tutor' : 'Website'}
          </p>
          {e.note && <p className="micro">{e.note}</p>}
        </div>
      ))}
    </section>
  )
}
export default function App() {
  const user = useUser()
  const [chosen, choose] = useState(first),
    [target, route] = useState(''),
    [extended, depth] = useState(false),
    [focus, select] = useState(''),
    [tab, view] = useState('study'),
    [modal, show] = useState(''),
    [browse, open] = useState(false)
  const course = courses[chosen],
    records = useRecords(course, user),
    { identity, progress, error, ready } = records
  const ids = pathFor(course, target, extended),
    state = context(course, progress, target, extended)
  const id = ids.includes(focus) ? focus : state.next || ids[0]
  const challenges = Object.entries(course.lessons).filter(([, l]) => l.level === 'challenge')
  const percent = Math.round((state.completed * 100) / state.total)
  const work = useRef()
  const [loginFailed, setLoginFailed] = useState(false)
  const returned = useRef(false)
  useEffect(() => {
    if (!signInReturn || user === undefined || returned.current) return
    returned.current = true
    const { destination, authorizationId } = signInReturn
    if (destination === 'consent' && /^[a-zA-Z0-9_-]{8,128}$/.test(authorizationId || '')) {
      location.replace(
        base + 'oauth/consent/?authorization_id=' + encodeURIComponent(authorizationId),
      )
      return
    }
    if (!user) {
      history.replaceState(null, '', base)
      setLoginFailed(true)
      show(destination === 'tutor' ? 'tutor-login' : 'account')
    } else if (destination === 'tutor') show('tutor')
  }, [user])
  useEffect(() => {
    try {
      const o = JSON.parse(localStorage.getItem('chalkmile:settings') || '{}')
      if (Object.hasOwn(courses, o.chosen)) {
        choose(o.chosen)
        if (courses[o.chosen].lessons[o.target]?.level === 'challenge') route(o.target)
        depth(o.extended === true)
      }
    } catch {}
  }, [])
  useEffect(() => {
    try {
      localStorage.setItem('chalkmile:settings', JSON.stringify({ chosen, target, extended }))
    } catch {}
  }, [chosen, target, extended])
  useEffect(() => {
    select('')
  }, [identity, target, extended])
  useEffect(() => {
    if (ready && !focus) select(id)
  }, [id, focus, ready])
  const go = (k) => {
    if (!ids.includes(k)) {
      route('')
      depth(true)
    }
    select(k)
    view('study')
    open(false)
    requestAnimationFrame(() => {
      if (work.current.getBoundingClientRect().top < 0 || window.innerWidth < 780)
        work.current.scrollIntoView({ block: 'start' })
    })
  }
  const close = () => {
    setLoginFailed(false)
    show('')
  }
  return (
    <>
      <header inert={user === undefined}>
        <div className="wrap top">
          <Logo />
          <nav>
            {[
              ['study', 'Learn', BookOpen],
              ['activity', 'Activity', History],
            ].map(([value, name, Icon]) => (
              <button
                key={value}
                aria-current={tab === value ? 'page' : undefined}
                onClick={() => {
                  view(value)
                  open(false)
                }}
              >
                <Icon />
                {name}
              </button>
            ))}
          </nav>
          <div className="row actions">
            <button onClick={() => show('tutor')}>
              <Plug />
              Connect tutor
            </button>
            <button className="primary" onClick={() => show('account')}>
              <UserRound />
              {user ? 'Account' : 'Sign in'}
            </button>
          </div>
        </div>
      </header>
      <main className="wrap" inert={user === undefined}>
        <div className="hero">
          <Landscape />
          <div className="story">
            <div className="eyebrow">
              <Route /> Learning path
            </div>
            <h1>{course.title}</h1>
            <p>
              {target
                ? course.lessons[target].title + ' · ' + course.lessons[target].goal
                : course.description}
            </p>
            <div className="progress">
              <div className="spread">
                <span>
                  {state.completed} of {state.total} steps complete
                </span>
                <b>{percent}%</b>
              </div>
              <progress
                value={state.completed}
                max={state.total}
                aria-label="Learning path completion"
              />
            </div>
          </div>
        </div>
        <div className="spread filters">
          <div className="row">
            <button onClick={() => show('path')}>
              <SlidersHorizontal /> {target ? course.lessons[target].title : 'Full course'}{' '}
              <ChevronDown />
            </button>
            <label className="toggle">
              <input type="checkbox" checked={extended} onChange={(e) => depth(e.target.checked)} />{' '}
              Include extended
            </label>
          </div>
          <div className="row">
            <span className="sync">
              {user ? (
                <>
                  <CloudCheck /> Account sync
                </>
              ) : (
                <>
                  <Monitor /> This device
                </>
              )}
            </span>
            <button className="link" onClick={() => go(state.next || ids[0])}>
              {state.next ? 'Resume' : 'Review'} <ArrowRight />
            </button>
          </div>
        </div>
        {error && (
          <div className="callout" role="alert">
            {error}
          </div>
        )}
        {tab === 'study' && (
          <button className="mobile" aria-expanded={browse} onClick={() => open(!browse)}>
            <Map /> Course outline <ChevronDown />
          </button>
        )}
        <div className={'study ' + (browse ? 'browsing' : '')} ref={work}>
          <Outline key={chosen} course={course} ids={ids} id={id} progress={progress} go={go} />
          <div className="reading">
            {tab === 'activity' ? (
              <Activity course={course} records={records} go={go} />
            ) : (
              <Lesson
                key={identity + id}
                course={course}
                records={records}
                id={id}
                ids={ids}
                go={go}
                connect={() => show('tutor')}
              />
            )}
          </div>
        </div>
        <footer className="spread">
          <span>Chalkmile · Open-source learning</span>
          <a href={base + 'privacy/'}>Privacy policy</a>
          <a target="_blank" rel="noreferrer" href="https://github.com/aboudzein/chalkmile">
            Source on GitHub ↗
          </a>
        </footer>
      </main>
      {modal && (
        <Modal close={close}>
          {modal === 'tutor' ? (
            <Tutor
              user={user}
              course={course}
              lesson={id}
              target={target}
              extended={extended}
              onLogin={() => show('tutor-login')}
            />
          ) : modal === 'account' || modal === 'tutor-login' ? (
            <Account
              user={user}
              failed={loginFailed}
              tutor={modal === 'tutor-login'}
              close={modal === 'tutor-login' ? () => show('tutor') : close}
            />
          ) : (
            <>
              <div className="eyebrow">
                <Map />
                Learning path
              </div>
              <h2>Choose a path</h2>
              <label>
                Course
                <select
                  value={chosen}
                  onChange={(e) => {
                    choose(e.target.value)
                    route('')
                  }}
                >
                  {Object.values(courses).map((c) => (
                    <option key={c.id} value={c.id}>
                      {c.title}
                    </option>
                  ))}
                </select>
              </label>
              <p>
                Choose a note to study only its prerequisites and final challenge. Progress carries
                across paths in this course.
              </p>
              <div className="paths">
                {[['', { title: 'Full course' }], ...challenges].map(([k, l]) => {
                  const { completed, total } = context(course, progress, k, extended)
                  return (
                    <button
                      key={k}
                      aria-pressed={target === k}
                      onClick={() => {
                        route(k)
                        close()
                        view('study')
                        open(false)
                      }}
                    >
                      {target === k ? <CheckCircle2 /> : <Circle />}
                      <span>{l.title}</span>
                      <small>
                        {completed} / {total}
                      </small>
                    </button>
                  )
                })}
              </div>
            </>
          )}
        </Modal>
      )}
    </>
  )
}
