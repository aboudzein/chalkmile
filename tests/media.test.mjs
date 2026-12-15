import { test } from 'node:test'
import assert from 'node:assert/strict'
import worker from '../media/_worker.js'

const url = 'https://media.example/films/play-it-twice.mp4'
const data = '0123456789'
const meta = {
  size: data.length,
  etag: 'latest',
  httpEtag: '"latest"',
  uploaded: new Date('2026-12-15T00:00:00Z'),
}
const bucket = {
  head: async () => meta,
  get: async (key, { range, onlyIf }) => {
    assert.equal(onlyIf.etagMatches, meta.etag)
    const bytes = range ? data.slice(range.offset, range.offset + range.length) : data
    return { body: new Response(bytes).body }
  },
}
function fetchFilm(headers = {}, method = 'GET', file = url, films = bucket) {
  return worker.fetch(new Request(file, { method, headers }), { FILMS: films })
}
test('video service exposes only published films and cannot change objects', async () => {
  for (const path of [
    '/',
    '/films/',
    '/films/private.mp4',
    '/films/by-the-door.mp4.bak',
    '/_worker.js',
  ]) {
    const response = await fetchFilm({}, 'GET', new URL(path, url), {})
    assert.equal(response.status, 404)
  }
  for (const method of ['DELETE', 'PUT', 'POST']) {
    assert.equal((await fetchFilm({}, method, url, {})).status, 405)
  }
  assert.equal((await fetchFilm({}, 'GET', url, null)).status, 503)
  assert.equal((await fetchFilm({}, 'GET', url, { head: async () => null })).status, 404)
  assert.equal((await fetchFilm({}, 'GET', url, { ...bucket, get: async () => meta })).status, 503)
  assert.equal((await fetchFilm({ Origin: 'https://chalkmile.wiki' }, 'OPTIONS')).status, 204)
})
test('films serve metadata and validators without transferring video', async () => {
  const head = await fetchFilm({}, 'HEAD', url, { head: bucket.head })
  assert.equal(head.status, 200)
  assert.equal(head.headers.get('Content-Type'), 'video/mp4')
  assert.equal(head.headers.get('Content-Length'), '10')
  assert.equal(head.headers.get('Access-Control-Allow-Origin'), '*')
  assert.equal(head.headers.get('Accept-Ranges'), 'bytes')
  assert.equal(await head.text(), '')
  const cached = await fetchFilm({ 'If-None-Match': head.headers.get('ETag') })
  assert.equal(cached.status, 304)
  assert.equal(await cached.text(), '')
  assert.equal(await (await fetchFilm()).text(), data)
})
test('opening, seeking and suffix reads return the right byte slices', async () => {
  for (const [range, slice, contentRange] of [
    ['0-1', '01', '0-1'],
    ['0-', data, '0-9'],
    ['6-', '6789', '6-9'],
    ['-3', '789', '7-9'],
    ['8-100', '89', '8-9'],
    ['-100', data, '0-9'],
  ]) {
    const r = await fetchFilm({ Range: 'bytes=' + range, 'If-Range': meta.httpEtag })
    assert.equal(r.status, 206)
    assert.equal(r.headers.get('Content-Range'), 'bytes ' + contentRange + '/10')
    assert.equal(r.headers.get('Content-Length'), String(slice.length))
    assert.equal(await r.text(), slice)
  }
  for (const range of ['10-', '9-2', '-0']) {
    const r = await fetchFilm({ Range: 'bytes=' + range })
    assert.equal(r.status, 416)
    assert.equal(r.headers.get('Content-Range'), 'bytes */10')
  }
  const updated = await fetchFilm({ Range: 'bytes=1-2', 'If-Range': '"older"' })
  assert.equal(updated.status, 200)
  assert.equal(await updated.text(), data)
})
