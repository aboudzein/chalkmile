import { dev } from 'astro'
process.env.PUBLIC_SUPABASE_URL = 'https://chalkmile-test.invalid'
process.env.PUBLIC_SUPABASE_KEY = 'sb_publishable_test'
// Keep regression coverage for the archived workshop, outside the learner site.
const archive = {
  name: 'archived-workshop',
  hooks: {
    'astro:config:setup'({ injectRoute }) {
      injectRoute({ pattern: '/fixtures/workshop/', entrypoint: './tests/fixtures/workshop.astro' })
    },
  },
}
await dev({ integrations: [archive], base: '/', server: { host: '127.0.0.1', port: 4348 } })
