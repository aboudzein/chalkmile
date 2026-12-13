import { useEffect, useState, useRef } from 'react'
import { db } from './client'

export function useRecords(course, user) {
  const identity = (user?.id || 'guest') + ':' + course.id
  const [store, set] = useState(null),
    [error, tell] = useState(''),
    [saving, busy] = useState(false)
  const current = useRef(null)
  const key = 'chalkmile:guest:' + course.id
  useEffect(() => {
    if (user === undefined) return
    let active = true,
      seq = 0
    tell('')
    if (!user) {
      try {
        const records = JSON.parse(localStorage.getItem(key) || '{}')
        set({ identity, progress: records.progress || {}, history: records.history || [] })
      } catch {
        tell('Local storage unavailable. Changes cannot be saved.')
        set({ identity, progress: {}, history: [] })
      }
      return
    }
    async function load() {
      const n = ++seq
      try {
        const [state, events] = await Promise.all([
          db.from('study_progress').select('*').eq('user_id', user.id).eq('course_id', course.id),
          db
            .from('study_events')
            .select('lesson_id,created_at,outcome,source,note')
            .eq('user_id', user.id)
            .eq('course_id', course.id)
            .order('created_at', { ascending: false })
            .limit(50),
        ])
        if (!active || n !== seq) return
        if (state.error || events.error) throw Error('Sync failed')
        set({
          identity,
          progress: Object.fromEntries(state.data.map((r) => [r.lesson_id, r])),
          history: events.data,
        })
        tell('')
      } catch {
        if (active) tell('Could not refresh progress. Check your connection and reload.')
      }
    }
    current.current = load
    load()
    const channel = db
      .channel('lessons:' + identity)
      .on(
        'postgres_changes',
        { event: '*', schema: 'public', table: 'study_progress', filter: 'user_id=eq.' + user.id },
        load,
      )
      .subscribe((status) => {
        if (status === 'SUBSCRIBED') load()
      })
    const timer = setInterval(() => {
      if (!document.hidden) load()
    }, 45000)
    window.addEventListener('focus', load)
    return () => {
      active = false
      clearInterval(timer)
      current.current = null
      db.removeChannel(channel)
      window.removeEventListener('focus', load)
    }
  }, [identity, user === undefined])
  const ready = store?.identity === identity && user !== undefined
  async function record(id, outcome, note = '') {
    if (!ready || saving) return
    busy(true)
    try {
      if (user) {
        const { error } = await db.rpc('record_study', {
          p_event: crypto.randomUUID(),
          p_course: course.id,
          p_lesson: id,
          p_version: course.version,
          p_source: 'web',
          p_outcome: outcome,
          p_note: note,
        })
        if (error) throw error
        await current.current?.()
      } else {
        const time = new Date().toISOString(),
          prev = store.progress[id] || {}
        const row = {
          ...prev,
          updated_at: time,
          status:
            outcome === 'self_checked'
              ? 'self_checked'
              : outcome === 'reopen'
                ? 'learning'
                : 'practicing',
          attempts: (prev.attempts || 0) + Number(['guided', 'incorrect'].includes(outcome)),
          last_note: note || prev.last_note || '',
        }
        const obj = {
          progress: { ...store.progress, [id]: row },
          history: [
            { lesson_id: id, outcome, source: 'web', note, created_at: time },
            ...store.history,
          ].slice(0, 50),
        }
        localStorage.setItem(key, JSON.stringify(obj))
        set({ ...obj, identity })
        tell('')
      }
    } catch {
      tell('Progress could not be saved. Check your connection or browser storage and try again.')
    } finally {
      busy(false)
    }
  }
  return {
    progress: ready ? store.progress : {},
    history: ready ? store.history : [],
    error,
    saving,
    record,
    ready,
    identity,
  }
}
