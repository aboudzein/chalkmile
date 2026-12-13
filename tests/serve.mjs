import { dev } from 'astro'
process.env.PUBLIC_SUPABASE_URL = 'https://chalkmile-test.invalid'
process.env.PUBLIC_SUPABASE_KEY = 'sb_publishable_test'
await dev({ base: '/', server: { host: '127.0.0.1', port: 4348 } })
