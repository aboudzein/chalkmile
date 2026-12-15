import test from 'node:test'
import assert from 'node:assert/strict'
import { mkdtemp, readFile, writeFile, rm } from 'node:fs/promises'
import { join, resolve } from 'node:path'
import { Client } from '@modelcontextprotocol/sdk/client/index.js'
import { StdioClientTransport } from '@modelcontextprotocol/sdk/client/stdio.js'
import { makeTool } from '../src/rag/export.mjs'
import {
  docs,
  missions,
  defaults,
  reference,
  pipeline,
  verdict,
  quotes,
  evaluate,
} from '../src/rag/project.mjs'
import { chunks, tokens, buildIndex, retrieve, groundedPrompt } from '../src/rag/engine.mjs'

test('every mission starts with a real failing case and accepts a working repair', () => {
  for (const [i, m] of missions.entries()) {
    assert.equal(verdict(i, defaults, pipeline(i, defaults)).pass, false, m.name)
    const r = pipeline(i, reference)
    assert.equal(verdict(i, reference, r).pass, true, m.name)
    for (const q of quotes(r, r.config)) assert.ok(r.hits[q.number - 1].text.includes(q.text))
  }
  assert.equal(pipeline(3, defaults).hits[0].title, 'Team handbook')
  assert.equal(pipeline(3, reference).hits[0].title, 'Files & folders')
  assert.equal(new Set(pipeline(4, reference).hits.map((h) => h.title)).size, 2)
  assert.ok(evaluate(reference).every((r) => r.ok))
  for (const threshold of [0, 0.5, 0.7, 1])
    assert.ok(evaluate({ ...reference, threshold }).some((r) => !r.ok))
})
test('chunk boundaries, unicode, missing evidence and cutoff are honored', () => {
  assert.equal(chunks(docs[1], 2, 1).length, 4)
  assert.equal(chunks(docs[1], 2, 1)[1].start, 2)
  assert.deepEqual(tokens('A file... ملف'), ['file', 'ملف'])
  const index = buildIndex([{ title: 'Example', text: 'Rain. Snow.' }], reference)
  const unsupported = retrieve(index, 'Rain bicycles', reference)
  assert.equal(unsupported.accepted, false)
  assert.ok(!groundedPrompt('Rain bicycles', unsupported).includes('Snow'))
  assert.equal(retrieve(index, 'Rain bicycles', { ...reference, threshold: 0.5 }).accepted, true)
  assert.equal(retrieve(index, 'the', reference).accepted, false)
})
test('exported tool serves only explicit local files over MCP stdio', async () => {
  const dir = await mkdtemp(resolve('test-rag-'))
  const script = join(dir, 'chalkmile-search.mjs')
  const source = join(dir, 'guide.md')
  const client = new Client({ name: 'workshop-check', version: '1.0.0' })
  try {
    const code = makeTool(
      await readFile('src/rag/engine.mjs', 'utf8'),
      await readFile('src/rag/agent.mjs', 'utf8'),
      reference,
    )
    await writeFile(script, code)
    await writeFile(source, 'Project Robin launches on Tuesday.')
    await writeFile(join(dir, 'unselected.txt'), 'Project Robin launches on Friday.')
    await client.connect(
      new StdioClientTransport({ command: process.execPath, args: [script, '--mcp', source] }),
    )
    const { tools } = await client.listTools()
    assert.deepEqual(
      tools.map((t) => t.name),
      ['search_documents'],
    )
    const ask = async (question) =>
      JSON.parse(
        (await client.callTool({ name: tools[0].name, arguments: { question } })).content[0].text,
      )
    const answer = await ask('When is the Project Robin launch?')
    assert.equal(answer.passages.length, 1)
    assert.equal(answer.passages[0].source, 'guide.md')
    assert.match(answer.passages[0].text, /Tuesday/)
    assert.equal((await ask('Can I restore a trashed document?')).passages.length, 0)
  } finally {
    await client.close()
    await rm(dir, { recursive: true, force: true })
  }
})
