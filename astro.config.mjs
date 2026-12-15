import { defineConfig } from 'astro/config'
import { readdirSync } from 'node:fs'
import react from '@astrojs/react'
import { previewMcp } from './scripts/preview-mcp.mjs'
export default defineConfig({
  base: process.env.BASE_PATH || '/',
  integrations: [react()],
  // Only the development server installs the local assignment connection.
  vite: {
    plugins: [previewMcp()],
    define: {
      __LOCAL_FILMS__: JSON.stringify(
        readdirSync(new URL('./public/films/', import.meta.url)).filter((name) =>
          name.endsWith('.mp4'),
        ),
      ),
    },
  },
  output: 'static',
  devToolbar: { enabled: false },
})
