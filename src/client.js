import { createClient } from '@supabase/supabase-js'
export const url = import.meta.env.PUBLIC_SUPABASE_URL?.replace(/\/$/, '')
const key = import.meta.env.PUBLIC_SUPABASE_KEY
export const base = import.meta.env.BASE_URL.replace(/\/$/, '') + '/'
export const endpoint = url ? url + '/functions/v1/learn' : ''
const pendingKey = 'chalkmile:signin'
function readReturn() {
  if (typeof window === 'undefined' || location.pathname !== base) return
  try {
    const pending = JSON.parse(sessionStorage.getItem(pendingKey))
    sessionStorage.removeItem(pendingKey)
    if (!pending || Date.now() - pending.time > 15 * 60 * 1000) return
    const params = new URLSearchParams(location.search)
    if (params.has('code') || params.has('error') || location.hash.includes('error='))
      return pending
  } catch {
    // Sign-in can still be used without a saved destination.
  }
}
export const signInReturn = readReturn()
export const db =
  typeof window !== 'undefined' && url && key
    ? createClient(url, key, { auth: { flowType: 'pkce' } })
    : null

export async function providers(signal) {
  const response = await fetch(url + '/auth/v1/settings', { headers: { apikey: key }, signal })
  if (!response.ok) return []
  const { external } = await response.json()
  return ['google', 'github'].filter((provider) => external?.[provider] === true)
}

export async function socialSignIn(provider, destination) {
  const authorizationId =
    destination === 'consent' ? new URLSearchParams(location.search).get('authorization_id') : null
  sessionStorage.setItem(
    pendingKey,
    JSON.stringify({ destination, authorizationId, time: Date.now() }),
  )
  const { error } = await db.auth.signInWithOAuth({
    provider,
    options: { redirectTo: location.origin + base },
  })
  if (error) {
    sessionStorage.removeItem(pendingKey)
    throw error
  }
}
