import { useEffect, useState, useCallback, useRef } from 'react'
import { db, base, endpoint } from '../client'
import { accountStore } from '../../supabase/functions/learn/assignments/store.mjs'
import {
  emptyJournal,
  fromRows,
  appendOnce,
  assignment,
} from '../../supabase/functions/learn/assignments/journal.mjs'

const key = 'chalkmile:assignments:' + assignment.id
const local =
  import.meta.env.DEV &&
  !db &&
  typeof window !== 'undefined' &&
  ['127.0.0.1', 'localhost'].includes(location.hostname)

// A dev-only MCP transport lets a local agent and browser see the same journal without a deployed project.
async function call(url, name, args) {
  const r = await fetch(url, {
    method: 'POST',
    headers: {
      'x-chalkmile': 'dashboard',
      'content-type': 'application/json',
      accept: 'application/json, text/event-stream',
    },
    body: JSON.stringify({
      jsonrpc: '2.0',
      id: 1,
      method: 'tools/call',
      params: { name, arguments: args },
    }),
    signal: AbortSignal.timeout(8000),
  })
  if (!r.ok)
    throw Error('The local assignment connection is unavailable. Keep the preview server running.')
  const text = await r.text()
  const data = text.split(/\r?\n/).find((s) => s.startsWith('data:'))
  const message = JSON.parse(data ? data.slice(5) : text)
  if (message.error || message.result?.isError)
    throw Error(message.result?.content?.[0]?.text || 'Cannot sync your preview.')
  return JSON.parse(message.result.content[0].text)
}
function connect(user) {
  if (local) {
    const device = localStorage.getItem(key + ':device') || crypto.randomUUID()
    localStorage.setItem(key + ':device', device)
    const url = location.origin + base + '_chalkmile/' + device
    return {
      url,
      mode: 'preview',
      read: () => call(url, 'get_assignment', { assignment_id: assignment.id, view: 'journal' }),
      append: (recap) => call(url, 'import_recap', recap),
    }
  }
  const store = user
    ? accountStore(db)
    : {
        list: async () => JSON.parse(localStorage.getItem(key) || '[]'),
        async append(row) {
          const rows = JSON.parse(localStorage.getItem(key) || '[]')
          if (rows.length !== row.revision - 1)
            throw Error('The journal has changed. Reload and try again.')
          const data = { ...row, created_at: new Date().toISOString() }
          localStorage.setItem(key, JSON.stringify([...rows, data]))
          return data
        },
      }
  return {
    url: user ? endpoint : '',
    mode: user ? 'account' : 'browser',
    read: async () => fromRows(await store.list()),
    append: (recap) => {
      const commit = () => appendOnce(store, recap, 'recap')
      return !user && navigator.locks ? navigator.locks.request(key, commit) : commit()
    },
  }
}
export function useJournal(user) {
  const ref = useRef()
  const [current, set] = useState(null)
  const id = user?.id || 'guest'
  useEffect(() => {
    if (user === undefined) return
    let live = true,
      busy = false
    let channel
    const update = (value) => {
      if (!live) return
      set((prev) => {
        if (prev?.id === id && prev.journal.revision > value.revision) return prev
        if (
          prev?.id === id &&
          prev.journal.revision === value.revision &&
          !prev.error &&
          prev.channel === channel
        )
          return prev
        return { id, channel, journal: value, error: '' }
      })
    }
    async function refresh() {
      if (!live || busy) return
      busy = true
      try {
        channel ??= connect(user)
        update(await channel.read())
      } catch {
        if (live)
          set((prev) => ({
            id,
            channel,
            journal: prev?.id === id ? prev.journal : emptyJournal(),
            error: 'Couldn’t refresh the journal. Reconnect before saving a recap.',
          }))
      } finally {
        busy = false
      }
    }
    ref.current = {
      refresh,
      save: async (recap) => {
        const next = await channel.append(recap)
        update(next)
      },
    }
    refresh()
    const retry = () => {
      if (!document.hidden) refresh()
    }
    const updates = user
      ? db
          .channel('assignments:' + id)
          .on(
            'postgres_changes',
            {
              event: 'INSERT',
              schema: 'public',
              table: 'assignment_journal',
              filter: 'user_id=eq.' + id,
            },
            refresh,
          )
          .subscribe((status) => {
            if (status === 'SUBSCRIBED') refresh()
          })
      : null
    const interval = local || user ? setInterval(retry, local ? 3500 : 45000) : null
    window.addEventListener('focus', retry)
    window.addEventListener('storage', retry)
    document.addEventListener('visibilitychange', retry)
    return () => {
      live = false
      if (updates) db.removeChannel(updates)
      clearInterval(interval)
      window.removeEventListener('focus', retry)
      window.removeEventListener('storage', retry)
      document.removeEventListener('visibilitychange', retry)
    }
  }, [id, user === undefined])
  const active = current?.id === id && user !== undefined ? current : null
  const save = useCallback((recap) => ref.current.save(recap), [])
  return {
    ...active,
    journal: active?.journal ?? emptyJournal(),
    ready: !!active,
    save,
    refresh: () => ref.current?.refresh(),
  }
}
