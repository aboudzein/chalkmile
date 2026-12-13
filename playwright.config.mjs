import { defineConfig } from '@playwright/test'
export default defineConfig({
  testDir: 'tests',
  testMatch: '*.spec.mjs',
  use: { baseURL: 'http://127.0.0.1:4348', channel: process.env.CHROME_CHANNEL || undefined },
  projects: [
    { name: 'desktop', use: { viewport: { width: 1280, height: 850 } } },
    { name: 'mobile', use: { viewport: { width: 375, height: 810 } } },
  ],
  webServer: {
    command: 'npm run prepare:catalog && node tests/serve.mjs',
    url: 'http://127.0.0.1:4348',
    timeout: 30000,
  },
})
