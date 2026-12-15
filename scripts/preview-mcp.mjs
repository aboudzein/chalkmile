// Vite holds its configuration for the life of the preview. Load the case as
// part of the app instead so editing a scene also refreshes the learner’s MCP.
import { readFile } from 'node:fs/promises'
import { join } from 'node:path'

export function previewMcp() {
  return {
    name: 'chalkmile-local-assignment',
    apply: 'serve',
    configureServer(server) {
      const catalogFile = join(server.config.root, 'supabase/functions/learn/catalog.json')
      let catalog
      server.watcher.on('change', (file) => {
        if (file === catalogFile) catalog = undefined
      })
      const prefix = server.config.base.replace(/\/$/, '') + '/_chalkmile/'
      server.middlewares.use(async (req, res, next) => {
        if (!req.url?.startsWith(prefix)) return next()
        const token = req.url.slice(prefix.length)
        const host = req.headers.host
        const local = ['127.0.0.1', '::1', '::ffff:127.0.0.1'].includes(req.socket.remoteAddress)
        if (
          !local ||
          !/^([0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12})$/.test(token) ||
          !/^(localhost|127\.0\.0\.1)(:\d+)?$/.test(host) ||
          (req.headers.origin && req.headers.origin !== 'http://' + host)
        ) {
          res.writeHead(403)
          res.end()
          return
        }
        if (req.method !== 'POST') {
          res.writeHead(405, { Allow: 'POST' })
          res.end()
          return
        }
        try {
          let length = 0
          const parts = []
          for await (const part of req) {
            length += part.length
            if (length > 131072) {
              res.writeHead(413)
              res.end()
              return
            }
            parts.push(part)
          }
          catalog ??= JSON.parse(await readFile(catalogFile, 'utf8'))
          const dashboard = req.headers['x-chalkmile'] === 'dashboard' && !!req.headers.origin
          const { previewHandler, localStore } = await server.ssrLoadModule(
            '/scripts/preview-handler.mjs',
          )
          const handler = previewHandler(localStore(token), catalog, dashboard)
          const request = new Request('http://' + host + '/mcp', {
            method: 'POST',
            headers: req.headers,
            body: Buffer.concat(parts),
          })
          const reply = await handler.fetch(request)
          res.writeHead(reply.status, {
            'Content-Type': reply.headers.get('content-type') || 'application/json',
            'Cache-Control': 'no-store',
          })
          res.end(Buffer.from(await reply.arrayBuffer()))
        } catch {
          res.writeHead(500)
          res.end()
        }
      })
    },
  }
}
