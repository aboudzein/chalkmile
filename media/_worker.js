// Only these published videos are reachable from the public site. Keep other
// objects private even if someone later uploads drafts to the same R2 bucket.
const published = new Set([
  'films/by-the-door.mp4',
  'films/play-it-twice.mp4',
  'films/play-it-twice-mobile.mp4',
  'films/the-last-bus.mp4',
  'films/the-last-bus-mobile.mp4',
])

const common = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Expose-Headers': 'Content-Range, Accept-Ranges, ETag',
  'X-Content-Type-Options': 'nosniff',
  'X-Robots-Tag': 'noindex',
}

function empty(status, extra) {
  return new Response(null, { status, headers: { ...common, ...extra } })
}

// Video players request a single byte range to seek. Unknown units and
// multi-range requests can be answered with the complete representation.
function byteRange(value, size) {
  const parts = /^bytes=(\d*)-(\d*)$/i.exec(value.trim())
  if (!parts || (!parts[1] && !parts[2])) return undefined
  const start = parts[1] ? Number(parts[1]) : Math.max(0, size - Number(parts[2]))
  const end = parts[1] && parts[2] ? Math.min(Number(parts[2]), size - 1) : size - 1
  if (start > end || start >= size) return null
  return { offset: start, length: end - start + 1 }
}

export default {
  async fetch(request, env) {
    const key = new URL(request.url).pathname.slice(1)
    if (!published.has(key)) return empty(404)
    const methods = 'GET, HEAD, OPTIONS'
    if (request.method === 'OPTIONS') {
      return empty(204, {
        'Access-Control-Allow-Methods': methods,
        'Access-Control-Allow-Headers': 'Range, If-Range, If-None-Match',
        'Access-Control-Max-Age': '86400',
      })
    }
    const head = request.method === 'HEAD'
    if (!head && request.method !== 'GET') return empty(405, { Allow: methods })
    if (!env.FILMS) return empty(503, { 'Cache-Control': 'no-store' })

    const meta = await env.FILMS.head(key)
    if (!meta) return empty(404)
    const headers = {
      ...common,
      'Content-Type': 'video/mp4',
      'Accept-Ranges': 'bytes',
      'Cache-Control': 'public, max-age=3600, no-transform',
      'Last-Modified': meta.uploaded.toUTCString(),
      ETag: meta.httpEtag,
    }
    const validators = request.headers.get('If-None-Match')?.split(/\s*,\s*/)
    if (validators?.some((tag) => tag === '*' || tag.replace(/^W\//, '') === meta.httpEtag)) {
      return empty(304, headers)
    }
    const ifRange = request.headers.get('If-Range')
    const seek = request.headers.get('Range')
    let range
    if (
      !head &&
      seek &&
      (!ifRange || ifRange === meta.httpEtag || ifRange === headers['Last-Modified'])
    ) {
      range = byteRange(seek, meta.size)
      if (range === null) return empty(416, { 'Content-Range': 'bytes */' + meta.size })
    }
    headers['Content-Length'] = String(range?.length ?? meta.size)
    if (head) return empty(200, headers)

    // Never send stale range metadata if a new cut replaced this object.
    const file = await env.FILMS.get(key, { range, onlyIf: { etagMatches: meta.etag } })
    if (!file) return empty(404)
    if (!file.body) return empty(503, { 'Cache-Control': 'no-store', 'Retry-After': '1' })
    if (range) {
      const end = range.offset + range.length - 1
      headers['Content-Range'] = 'bytes ' + range.offset + '-' + end + '/' + meta.size
    }
    return new Response(file.body, { status: range ? 206 : 200, headers })
  },
}
