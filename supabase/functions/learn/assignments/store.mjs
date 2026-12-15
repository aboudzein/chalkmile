import { assignment } from './journal.mjs'

// The client carries the learner's Supabase session. Access is scoped by row-level policies.
export function accountStore(db) {
  const fields = 'revision,version,entries,created_at,source'
  return {
    async list() {
      const rows = []
      for (;;) {
        const { data, error } = await db
          .from('assignment_journal')
          .select(fields)
          .eq('assignment_id', assignment.id)
          .order('revision')
          .range(rows.length, rows.length + 99)
        if (error)
          throw Error(
            'The assignment journal is unavailable. Check your sign-in and database configuration.',
          )
        rows.push(...data)
        if (data.length < 100) return rows
      }
    },
    async append(row) {
      const { data, error } = await db
        .from('assignment_journal')
        .insert(row)
        .select(fields)
        .single()
      if (error)
        throw Error(
          error.code === '23505'
            ? 'A new note arrived. Refresh before continuing.'
            : 'Could not save the handoff. Check your connection and retry.',
        )
      return data
    },
  }
}
