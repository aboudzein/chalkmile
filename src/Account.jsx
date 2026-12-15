import React, { useState, useEffect, useRef } from 'react'
import { db, base, endpoint, providers, socialSignIn } from './client'
import { Copy, Check, ArrowRight, BookOpen, Plug, ShieldCheck } from 'lucide-react'

export function Logo() {
  return (
    <a className="logo" href={base}>
      <img src={base + 'mark.svg'} width="37" height="37" alt="" />
      Chalkmile
    </a>
  )
}
export function useUser() {
  const [user, set] = useState(undefined)
  useEffect(() => {
    if (!db) {
      set(null)
      return
    }
    const { data } = db.auth.onAuthStateChange((_, s) => set(s?.user || null))
    return () => data.subscription.unsubscribe()
  }, [])
  return user
}
export function Account({
  user,
  close = () => {},
  consent = false,
  tutor = false,
  failed = false,
  destination,
}) {
  const [signup, set] = useState(false),
    [message, tell] = useState(failed ? 'Sign-in didn’t finish. Try again or use email.' : ''),
    [available, setAvailable] = useState([]),
    [busy, toggle] = useState(false),
    [grants, update] = useState([])
  useEffect(() => {
    if (db && user === null) {
      const controller = new AbortController()
      providers(controller.signal)
        .then(setAvailable)
        .catch(() => {})
      return () => controller.abort()
    }
    if (user) db.auth.oauth.listGrants().then(({ data }) => update(data || []))
  }, [user])
  if (!db)
    return (
      <>
        <h2>Local study</h2>
        <p>
          This build has no Supabase configuration. Your progress stays in this browser. See the
          setup guide to enable sync and remote tutors.
        </p>
      </>
    )
  if (user)
    return (
      <>
        <h2>Your account</h2>
        <p>{user.email}</p>
        <p>
          Progress and short tutor notes sync to your account. Sign out to return to the separate
          study record on this device.
        </p>
        {grants.length > 0 && (
          <>
            <h3>Connected tutors</h3>
            {grants.map((g) => (
              <div key={g.client.id} className="spread">
                <span>{g.client.name}</span>
                <button
                  onClick={async () => {
                    const { error } = await db.auth.oauth.revokeGrant({ clientId: g.client.id })
                    if (error) return tell(error.message)
                    update(grants.filter((x) => x !== g))
                    tell(
                      'Grant revoked. Existing access tokens can remain valid until they expire.',
                    )
                  }}
                >
                  Revoke
                </button>
              </div>
            ))}
          </>
        )}
        <p role="status">{message}</p>
        <button
          onClick={async () => {
            const { error } = await db.auth.signOut({ scope: 'local' })
            if (error) return tell(error.message)
            close()
          }}
        >
          Sign out
        </button>
      </>
    )
  async function submit(e) {
    e.preventDefault()
    toggle(true)
    tell('')
    const { email, password } = Object.fromEntries(new FormData(e.currentTarget))
    try {
      const { data, error } = signup
        ? await db.auth.signUp({
            email,
            password,
            options: { emailRedirectTo: location.origin + base },
          })
        : await db.auth.signInWithPassword({ email, password })
      if (error) throw error
      if (!data.session)
        tell('Check your inbox to confirm your address, then return here to sign in.')
      else close()
    } catch (e) {
      tell(e.message)
    } finally {
      toggle(false)
    }
  }
  return (
    <>
      <h2>{signup ? 'Create an account' : 'Sign in to Chalkmile'}</h2>
      <p>
        {consent
          ? 'Sign in to review the tutor connection request.'
          : 'Keep your learning history in sync across browsers and AI tutors. Guest work stays separate on this device.'}
      </p>
      {available.length > 0 && (
        <div className="social">
          {available.map((provider) => (
            <button
              key={provider}
              disabled={busy}
              onClick={async () => {
                toggle(true)
                tell('')
                try {
                  await socialSignIn(
                    provider,
                    destination ?? (consent ? 'consent' : tutor ? 'tutor' : 'account'),
                  )
                } catch {
                  tell('Could not start sign-in. Please try again or use email.')
                  toggle(false)
                }
              }}
            >
              Continue with {provider === 'github' ? 'GitHub' : 'Google'}
            </button>
          ))}
          <small>or use email</small>
        </div>
      )}
      <form onSubmit={submit}>
        <label>
          Email
          <input type="email" name="email" required autoComplete="email" />
        </label>
        <label>
          Password
          <input
            type="password"
            name="password"
            minLength={8}
            autoComplete={signup ? 'new-password' : 'current-password'}
            required
          />
        </label>
        <button className="primary" disabled={busy}>
          {busy ? 'Please wait…' : signup ? 'Create account' : 'Sign in'} <ArrowRight />
        </button>
      </form>
      <div role="status">{message}</div>
      <button
        className="link"
        onClick={() => {
          set(!signup)
          tell('')
        }}
      >
        {signup ? 'Already registered? Sign in' : 'Create an account'}
      </button>
      <small>
        <a href={base + 'privacy/'} target="_blank" rel="noreferrer">
          Privacy policy
        </a>
      </small>
      {signup && import.meta.env.PUBLIC_TEAM_ONLY === 'true' && (
        <small>
          Email confirmation on this installation is limited to the project team. Anyone can study
          in guest mode.
        </small>
      )}
    </>
  )
}
function Prompt({ text, setup }) {
  const [state, set] = useState('')
  const preview = useRef(null)
  useEffect(() => {
    if (state !== 'copied') return
    const timer = setTimeout(() => set(''), 3200)
    return () => clearTimeout(timer)
  }, [state])
  async function copy() {
    try {
      await navigator.clipboard.writeText(text)
      set('copied')
    } catch {
      preview.current.open = true
      const field = preview.current.querySelector('textarea')
      field.focus()
      field.select()
      set('manual')
    }
  }
  return (
    <div className="prompt">
      <button className="primary" onClick={copy}>
        {state === 'copied' ? <Check /> : <Copy />}
        <span aria-live="polite">
          {state === 'copied'
            ? 'Copied! Paste into your AI chat'
            : setup
              ? 'Copy setup prompt'
              : 'Copy study prompt'}
        </span>
      </button>
      <details ref={preview}>
        <summary>View prompt</summary>
        {state === 'manual' && (
          <p role="status">Copy the selected text, then paste it into your AI chat.</p>
        )}
        <textarea readOnly aria-label="Tutor prompt" rows={7} value={text} />
      </details>
    </div>
  )
}
export function Tutor({ user, onLogin, course, lesson, target, extended }) {
  const title = course.lessons[lesson].title
  const scope = JSON.stringify({ course_id: course.id, target: target || undefined, extended })
  const prompt = endpoint
    ? [
        'Connect this app to Chalkmile so you can tutor me. Reuse the connection if it already points to the server below. Otherwise, add a remote MCP server named chalkmile for my account using Streamable HTTP and OAuth. Keep my other settings unchanged.',
        endpoint,
        'Guide me through sign-in and let me approve access in the browser. Never ask for passwords or tokens in chat. If you cannot set this up directly, walk me through the app settings one click at a time. Tell me if I need to reopen the chat.',
        'Verify the connection by calling get_learning_context with ' +
          scope +
          '. Only report success if it works. If it fails, explain what I should do next and stop.',
        'Then use get_lesson for lesson_id ' +
          lesson +
          ' in that course. Check prerequisites and teach me from first principles, one question at a time. Wait for my answer. Record only my actual attempts using submit_attempt. Save a short end_session summary when I stop.',
      ].join('\n\n')
    : 'Teach me ' +
      title +
      ' from ' +
      course.title +
      '. Start with a worked example, then ask me one question at a time and wait for my answer.'
  return (
    <>
      <div className="eyebrow">
        <Plug /> AI tutor
      </div>
      <h2>{endpoint ? 'Connect your tutor' : 'Study with a tutor'}</h2>
      <p>
        {endpoint
          ? 'Copy the prompt and paste it into Claude Code, Codex, or another AI app that supports MCP.'
          : 'This site runs locally. You can study with your AI app, but progress won’t sync.'}
      </p>
      <div className="tutor-card">
        <div className="row">
          <BookOpen />
          <div>
            <small>{course.title}</small>
            <h3>{title}</h3>
          </div>
        </div>
        <Prompt setup={!!endpoint} text={prompt} />
      </div>
      {endpoint && (
        <>
          <h3>When your browser opens</h3>
          <p>
            Sign in with your Chalkmile account. Check the app name and select{' '}
            <strong>Allow access</strong> to let your tutor read and update your progress.
          </p>
          {!user && (
            <button onClick={onLogin}>
              Sign in to Chalkmile <ArrowRight />
            </button>
          )}
          <small>You can disconnect a tutor anytime from your account.</small>
        </>
      )}
    </>
  )
}
export function Consent() {
  const user = useUser(),
    [auth, set] = useState(null),
    [msg, tell] = useState(''),
    [busy, toggle] = useState(false)
  useEffect(() => {
    if (!user) return
    const id = new URLSearchParams(location.search).get('authorization_id')
    if (!id || !/^[a-zA-Z0-9_-]{8,128}$/.test(id))
      return tell('Missing or invalid request. Start a new connection in your tutor.')
    if (window.top !== window.self) return tell('Open this request in its own window.')
    let active = true
    db.auth.oauth.getAuthorizationDetails(id).then(({ data, error }) => {
      if (!active) return
      if (error) return tell(error.message)
      if (data.redirect_url) return location.replace(data.redirect_url)
      set(data)
    })
    return () => {
      active = false
    }
  }, [user?.id])
  async function decide(yes) {
    toggle(true)
    const { data, error } = await db.auth.oauth[yes ? 'approveAuthorization' : 'denyAuthorization'](
      auth.authorization_id,
      { skipBrowserRedirect: true },
    )
    if (error) {
      tell(error.message)
      toggle(false)
    } else location.replace(data.redirect_url)
  }
  return (
    <main className="consent">
      <Logo />
      <section className="box stack">
        {user === undefined ? (
          <p>Checking sign-in…</p>
        ) : !user ? (
          <Account user={user} consent />
        ) : auth ? (
          <>
            <div className="eyebrow">
              <ShieldCheck /> Account access
            </div>
            <h2>Connect {auth.client.name}?</h2>
            <p>
              Allow this client to read your courses, history, tutor notes and assignment journal,
              and to record learning activity and new journal entries as {user.email}.
            </p>
            <div>
              Requested scopes <code>{auth.scope}</code>
            </div>
            <div>
              Return address <code>{auth.redirect_uri}</code>
            </div>
            <small>
              Only approve if you started this request and recognize the client and return address.
              The client name is supplied by the app.
            </small>
            <div className="row">
              <button disabled={busy} onClick={() => decide(false)}>
                Deny
              </button>
              <button className="primary" disabled={busy} onClick={() => decide(true)}>
                Allow access
              </button>
            </div>
          </>
        ) : !msg ? (
          <p>Checking request…</p>
        ) : null}
        <div role="alert">{msg}</div>
      </section>
    </main>
  )
}
