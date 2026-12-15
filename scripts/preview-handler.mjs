// Local preview only. The public static site connects to the signed-in Supabase MCP instead.
import { createHash, randomUUID } from 'node:crypto'
import { mkdir, readFile, writeFile, link, unlink } from 'node:fs/promises'
import { homedir } from 'node:os'
import { join } from 'node:path'
import { createMcpHandler, McpServer } from '@modelcontextprotocol/server'
import {
  assignmentGuidance,
  registerAssignments,
} from '../supabase/functions/learn/assignments/tools.mjs'
import {
  appendOnce,
  updateSchema,
  assignment,
} from '../supabase/functions/learn/assignments/journal.mjs'

const journalRoot =
  process.env.CHALKMILE_PREVIEW_DIR || join(homedir(), '.local', 'share', 'chalkmile', 'preview')

export function localStore(token, root = journalRoot) {
  const id = createHash('sha256').update(token).digest('hex')
  const directory = join(root, id, assignment.id)
  return {
    async list() {
      const rows = []
      for (let i = 1; ; i++) {
        try {
          rows.push(JSON.parse(await readFile(join(directory, i + '.json'), 'utf8')))
        } catch (e) {
          if (e.code === 'ENOENT') return rows
          throw e
        }
      }
    },
    async append(row) {
      const next = { ...row, created_at: new Date().toISOString() }
      await mkdir(directory, { recursive: true, mode: 0o700 })
      const temp = join(directory, randomUUID())
      await writeFile(temp, JSON.stringify(next), { mode: 0o600, flag: 'wx' })
      try {
        // Link an already complete record, and never overwrite a racing client.
        await link(temp, join(directory, next.revision + '.json'))
      } catch {
        throw Error('Refresh your journal. Another note may have arrived.')
      } finally {
        await unlink(temp)
      }
      return next
    },
  }
}

export function previewHandler(store, catalog, dashboard = false) {
  return createMcpHandler(() => {
    const server = new McpServer(
      { name: 'chalkmile-preview', version: '1.0.0' },
      { instructions: assignmentGuidance },
    )
    const register = (name, description, inputSchema, run, write = false) => {
      server.registerTool(
        name,
        {
          description,
          inputSchema,
          annotations: {
            readOnlyHint: !write,
            destructiveHint: false,
            idempotentHint: true,
            openWorldHint: false,
          },
        },
        async (args) => {
          try {
            return { content: [{ type: 'text', text: JSON.stringify(await run(args)) }] }
          } catch (e) {
            return {
              isError: true,
              content: [
                { type: 'text', text: e?.code ? 'Cannot load the local journal.' : e.message },
              ],
            }
          }
        },
      )
    }
    registerAssignments(register, store, catalog)
    if (dashboard)
      register(
        'import_recap',
        'For the dashboard only. Import a learner-reviewed plain-chat recap. Coaches should use record_assignment.',
        updateSchema,
        (args) => appendOnce(store, args, 'recap'),
        true,
      )
    return server
  })
}
