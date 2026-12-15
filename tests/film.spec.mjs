import { randomUUID } from 'node:crypto'
import { Client } from '@modelcontextprotocol/sdk/client/index.js'
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js'
import { test, expect } from '@playwright/test'
import { assignment } from '../supabase/functions/learn/assignments/journal.mjs'
import { draft } from '../supabase/functions/learn/assignments/facts.mjs'
import chapters from '../film/the-last-bus/chapters.json' with { type: 'json' }
import transcript from '../film/the-last-bus/transcript.json' with { type: 'json' }

const path = '/assignments/northstar/'
const btn = (page, name) => page.getByRole('button', { name, exact: typeof name === 'string' })
const start = async (page, query = '') => {
  await page.goto(path + query)
  await expect(page.locator('main:not([inert])')).toBeVisible()
  await page.evaluate(() => document.fonts.ready)
}
const fits = async (page) => {
  const fits = await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)
  expect(fits).toBe(true)
}
const empty = async (page) => {
  await expect(btn(page, 'Your simulated pay · €0')).toBeVisible()
  await expect(page.getByRole('heading', { name: assignment.scenes[0].subject })).toBeVisible()
  await expect(page.getByText(assignment.scenes[1].episode.title)).toHaveCount(0)
  await expect(page.locator('video[src*="by-the-door"]')).toHaveCount(0)
}
const begin = async (page, button) => {
  const video = page.locator('video')
  test.skip(
    !(await video.evaluate((el) => el.canPlayType('video/mp4; codecs="avc1.640028"'))),
    'No native H.264 decoder in this browser',
  )
  await btn(page, button).click()
  await expect(video).toBeVisible()
  await expect.poll(() => video.evaluate((el) => el.currentTime)).toBeGreaterThan(0)
  return video
}

test('the cover is quiet and the complete text alternative leaves progress alone', async ({
  page,
}) => {
  const requests = []
  page.on('request', (r) => {
    if (r.url().endsWith('.mp4')) requests.push(r.url())
  })
  await start(page)
  await expect(btn(page, /Play both films/)).toContainText('2:02')
  const suggestion = page.getByLabel('Unsent draft from Northstar AI')
  await expect(suggestion).toContainText('Draft · Not sent')
  await expect(suggestion).toContainText(draft)
  await expect(page.locator('video')).toHaveAttribute('preload', 'none')
  expect(await page.locator('video').evaluate((el) => el.paused)).toBe(true)
  await btn(page, 'Read transcript').click()
  const story = page.getByRole('region', { name: 'Film transcript' })
  for (const [, line] of transcript) await expect(story).toContainText(line)
  for (const { title } of chapters)
    await expect(story.getByRole('heading', { name: title, exact: true })).toBeVisible()
  await expect(story).toContainText('Held for')
  await expect(story).toContainText(assignment.scenes[0].opener.split('. ').at(-1))
  await btn(page, 'Review the records').click()
  await expect(page.getByRole('article')).toBeFocused()
  await empty(page)
  expect(requests).toEqual([])
  await fits(page)
})

test('watch, pause, resume with captions, decide, and replay without credit', async ({ page }) => {
  await start(page)
  const v = await begin(page, /Play both films/)
  const width = page.viewportSize().width <= 720 ? 1152 : 1600
  expect(
    await v.evaluate((el) => [
      el.duration,
      el.videoWidth,
      el.videoHeight,
      el.controls,
      el.playsInline,
    ]),
  ).toEqual([chapters.at(-1).end, width, width / 2, true, true])
  await v.evaluate((el) => {
    el.textTracks[0].mode = 'showing'
  })
  await expect.poll(() => v.evaluate((el) => el.textTracks[0].cues?.length)).toBe(64)
  await btn(page, 'Return to the cover').click()
  expect(await v.evaluate((el) => el.paused)).toBe(true)
  const at = await v.evaluate((el) => el.currentTime)
  const size = page.viewportSize()
  const source = await v.getAttribute('src')
  await page.setViewportSize({ width: size.width > 720 ? 390 : 1024, height: size.height })
  await btn(page, /Resume film/).click()
  await expect(v).toHaveAttribute('src', source)
  await page.setViewportSize(size)
  await expect.poll(() => v.evaluate((el) => el.currentTime)).toBeGreaterThan(at)
  for (const [time, cue] of [
    [0.61, 'I found three beds'],
    [38.11, 'on hold'],
    [51.29, 'Northstar AI: Yes.'],
    [53.41, 'Northstar AI: Get on the bus.'],
    [61.79, 'I asked our AI'],
    [69.03, 'Mark: Hey, Evan.'],
    [88.15, 'Evan: Did you send that?'],
    [96.03, 'Evan: Four minutes apart.'],
    [97.68, 'Evan: Did it see both?'],
    [108.65, 'Can you fix it?'],
    [112.71, 'Another call rings in'],
  ]) {
    await v.evaluate((el, time) => {
      el.currentTime = time
    }, time)
    await expect.poll(() => v.evaluate((el) => el.textTracks[0].activeCues[0]?.text)).toContain(cue)
  }
  await fits(page)
  await v.evaluate((el) => {
    el.currentTime = el.duration - 0.25
  })
  await expect(btn(page, 'Review the records')).toBeVisible()
  await expect(page.locator('.film-end')).toContainText(assignment.intro)
  await btn(page, 'Answer Maya in your AI').click()
  await expect(page.getByRole('dialog')).toContainText('Maya')
  await btn(page, 'Close').click()
  await btn(page, 'Replay both films').click()
  await expect.poll(() => v.evaluate((el) => el.currentTime)).toBeLessThan(4)
  await empty(page)
  await fits(page)
})

test('On Call starts at its own opening, can resume and replay without marking progress', async ({
  page,
}) => {
  await start(page)
  const play = btn(page, /Play On Call/)
  await expect(play).toContainText('0:54')
  await expect(play).toContainText('You play Evan')
  const v = await begin(page, /Play On Call/)
  const second = chapters[1]
  await expect.poll(() => v.evaluate((el) => el.currentTime)).toBeGreaterThan(second.start)
  expect(await v.evaluate((el) => el.currentTime)).toBeLessThan(second.start + 4)
  await v.evaluate((el) => {
    el.textTracks[0].mode = 'showing'
  })
  await expect
    .poll(() => v.evaluate((el) => el.textTracks[0].activeCues[0]?.text))
    .toContain('Mark:')
  // Pause on the two records. There is a clear reading beat before Evan speaks.
  const reading = second.start + 27.2
  await v.evaluate((el, at) => {
    el.pause()
    el.currentTime = at
  }, reading)
  await expect.poll(() => v.evaluate((el) => el.textTracks[0].activeCues.length)).toBe(0)
  await btn(page, 'Return to the cover').click()
  await btn(page, /Resume film/).click()
  await expect.poll(() => v.evaluate((el) => el.currentTime)).toBeGreaterThan(reading)
  await v.evaluate((el) => {
    el.currentTime = el.duration - 0.3
  })
  await expect(page.locator('.film-end .key-art')).toHaveAttribute('src', /on-call-poster/)
  await expect(page.getByRole('heading', { name: /What can I tell her for sure/ })).toBeFocused()
  await btn(page, 'Replay On Call').click()
  await expect.poll(() => v.evaluate((el) => el.currentTime)).toBeLessThan(second.start + 4)
  expect(await v.evaluate((el) => el.currentTime)).toBeGreaterThanOrEqual(second.start)
  await btn(page, 'Return to the cover').click()
  await empty(page)
  await fits(page)
})

test('the local MCP handoff picks up Maya’s call with the same unsent draft', async ({
  baseURL,
}) => {
  const agent = new Client({ name: 'film-continuity', version: '1' })
  try {
    const url = new URL('/_chalkmile/' + randomUUID(), baseURL)
    await agent.connect(new StreamableHTTPClientTransport(url))
    const result = await agent.callTool({
      name: 'get_assignment',
      arguments: { assignment_id: assignment.id },
    })
    expect(result.isError).toBeFalsy()
    const context = JSON.parse(result.content[0].text)
    expect(context.current.sketch).toContain(draft)
    expect(context.coaching).toContain('The learner plays Evan')
    expect(context.current.body.join(' ')).toContain('Evan, you’re the engineer on call')
    expect(context.current.body).toEqual(assignment.scenes[0].body)
    expect(context.resume).toBe(assignment.scenes[0].opener)
    expect(context.revision).toBe(0)
    expect(JSON.stringify(context)).not.toContain(assignment.scenes[1].subject)
  } finally {
    await agent.close()
  }
})

test('the next morning is playable in the second episode and never credits the preview', async ({
  page,
}) => {
  await start(page, '?example=nora&message=demo')
  const v = await begin(page, /Watch the next morning/)
  expect(await v.evaluate((el) => el.duration)).toBe(15)
  await btn(page, /Overnight records/).click()
  expect(await v.evaluate((el) => el.paused)).toBe(true)
  await btn(page, 'Back to message').click()
  await v.evaluate(async (el) => {
    el.currentTime = el.duration - 0.25
    await el.play()
  })
  await expect(btn(page, /Replay the next morning/)).toBeFocused()
  await expect(page.locator('.morning-film img')).toBeVisible()
  await btn(page, /Replay the next morning/).click()
  await expect.poll(() => v.evaluate((el) => el.currentTime)).toBeLessThan(4)
  await expect(btn(page, 'Nora’s simulated pay · €600')).toBeVisible()
  await btn(page, 'My assignment').click()
  await empty(page)
  await fits(page)
})

test('missing media still allows the transcript and the AI handoff', async ({ page }) => {
  await page.route('**/films/the-last-bus*.mp4', (route) => route.abort())
  await start(page)
  await btn(page, /Play both films/).click()
  await expect(page.getByRole('alert')).toContainText('Playback failed')
  await btn(page, 'Read transcript').click()
  await expect(page.getByRole('region', { name: 'Film transcript' })).toContainText(
    'sleep with them on',
  )
  await btn(page, 'Start in your AI').click()
  await expect(page.getByRole('dialog')).toBeVisible()
  await fits(page)
})

test('the next morning remains understandable when playback is unavailable', async ({ page }) => {
  await page.route('**/films/by-the-door.mp4', (route) => route.abort())
  await start(page, '?example=nora&message=demo')
  await btn(page, /Watch the next morning/).click()
  await expect(page.getByRole('alert')).toContainText('Sami’s red shoes sit by the door')
  await expect(page.locator('.morning-film img')).toBeVisible()
  await expect(btn(page, 'Nora’s simulated pay · €600')).toBeVisible()
  await fits(page)
})
