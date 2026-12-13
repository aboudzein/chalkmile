import React, { useState, useEffect } from 'react'
import { db, base, endpoint } from './client'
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
export function Account({ user, close = () => {}, consent = false }) {
  const [signup, set] = useState(false),
    [message, tell] = useState(''),
    [busy, toggle] = useState(false),
    [grants, update] = useState([])
  useEffect(() => {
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
      {signup && import.meta.env.PUBLIC_TEAM_ONLY === 'true' && (
        <small>
          Email confirmation on this installation is limited to the project team. Anyone can study
          in guest mode.
        </small>
      )}
    </>
  )
}
export function Snippet({ text }) {
  const [state, set] = useState('')
  return (
    <div className="snippet">
      <code>{text}</code>
      <button
        aria-label="Copy text"
        onClick={async () => {
          try {
            await navigator.clipboard.writeText(text)
            set('Copied')
            setTimeout(() => set(''), 2100)
          } catch {
            set('Select text to copy')
          }
        }}
      >
        {state === 'Copied' ? <Check /> : <Copy />}
        {state}
      </button>
    </div>
  )
}
export function Tutor({ user, onLogin, course, lesson, target, extended }) {
  return (
    <>
      <div className="eyebrow">
        <Plug /> Remote MCP
      </div>
      <h2>Connect your tutor</h2>
      <p>
        Give your preferred AI tutor access to your course, attempts and progress. Your AI
        subscription handles the teaching.
      </p>
      {!endpoint ? (
        <p>Enable Supabase to connect an MCP client.</p>
      ) : (
        <>
          {!user && (
            <button className="primary" onClick={onLogin}>
              Sign in for sync <ArrowRight />
            </button>
          )}
          <h3>1. Add Chalkmile</h3>
          <p>
            Run this command in your terminal for Claude Code, then enter <code>/mcp</code> to
            authenticate.
          </p>
          <Snippet text={'claude mcp add --transport http --scope user chalkmile ' + endpoint} />
          <p>
            In Codex, use this command, then run <code>codex mcp login chalkmile</code>.
          </p>
          <Snippet text={'codex mcp add chalkmile --url ' + endpoint} />
          <p>Other clients with HTTP and OAuth can use the endpoint directly.</p>
          <Snippet text={endpoint} />
          <h3>2. Approve the connection</h3>
          <p>
            Sign in with the same account, check the client and approve access. Only connect a tutor
            you trust. You can revoke it in your account.
          </p>
        </>
      )}
      <h3>{endpoint ? '3. ' : ''}Start studying</h3>
      <Snippet
        text={
          'Use Chalkmile get_learning_context for course_id ' +
          course.id +
          (target ? ', target ' + target : '') +
          (extended ? ', extended true' : '') +
          '. Teach me lesson ' +
          lesson +
          ' from first principles, one question at a time. Record my actual attempts using submit_attempt and save a short end_session summary when I stop.'
        }
      />
      <small>
        Two consecutive correct attempts without help earn tutor completion. Website self-checks are
        labeled separately.
      </small>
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
              Allow this client to read your courses, history and tutor notes and record learning
              activity as {user.email}.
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
