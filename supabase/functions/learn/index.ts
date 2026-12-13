import { withOAuthProtectedResource, withSupabase } from '@supabase/server'
import { handler } from './tools.ts'

// The gateway must allow unauthenticated metadata requests. Verify user tokens here.
Deno.serve(
  withOAuthProtectedResource(
    withSupabase({ auth: 'user' }, (req, { supabase }) => handler(supabase).fetch(req)),
  ),
)
