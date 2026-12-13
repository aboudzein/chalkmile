import { createClient } from '@supabase/supabase-js'
export const url = import.meta.env.PUBLIC_SUPABASE_URL?.replace(/\/$/, '')
const key = import.meta.env.PUBLIC_SUPABASE_KEY
export const base = import.meta.env.BASE_URL.replace(/\/$/, '') + '/'
export const db = typeof window !== 'undefined' && url && key ? createClient(url, key) : null
export const endpoint = url ? url + '/functions/v1/learn' : ''
