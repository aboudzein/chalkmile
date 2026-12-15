import { expect, test } from '@playwright/test'
import script from '../film/the-last-bus/prologue/transcript.json' with { type: 'json' }

const cover = '/prologue/'
const next = '/assignments/northstar/'
const button = (page, name) => page.getByRole('button', { name, exact: true })
const link = (page, name) => page.getByRole('link', { name })
const firstCase = async (page) => {
  await expect(page).toHaveURL(new RegExp(next + '$'))
  await expect(page.locator('main:not([inert])')).toBeVisible()
  await expect(page.getByRole('heading', { name: 'The Last Bus' })).toBeVisible()
  await expect(button(page, 'Your simulated pay · €0')).toBeVisible()
  await expect(page.locator('video')).not.toHaveAttribute('src', /.+/)
}
test('the career prologue is separate from case progress and has a complete text alternative', async ({
  page,
}) => {
  const downloads = []
  page.on('request', (r) => {
    if (r.url().endsWith('.mp4')) downloads.push(r.url())
  })
  await page.goto(next)
  await firstCase(page)
  await link(page, /Prologue.*Meet Evan/i).click()
  await expect(page).toHaveURL(new RegExp(cover + '$'))
  await expect(page.getByRole('heading', { name: script.title })).toBeVisible()
  await expect(page.locator('#start')).toContainText('1:37')
  await expect(page.locator('video')).toHaveAttribute('preload', 'none')
  await link(page, 'Read transcript').click()
  const transcript = page.locator('#transcript')
  await expect(transcript.locator('h2')).toBeFocused()
  await expect(transcript.locator('p')).toHaveCount(script.rows.length + 1)
  await expect(transcript).toContainText('Quit?')
  await expect(transcript).toContainText('I said it was open.')
  await expect(transcript).toContainText('Call me.')
  await link(page, 'Back to film').click()
  await expect(page.locator('#start')).toBeFocused()
  await expect(transcript.locator('h2')).toBeHidden()
  await link(page, 'Skip to Case 01').click()
  await firstCase(page)
  expect(downloads).toEqual([])
})

test('play, close, resume and replay the film before opening the first case', async ({ page }) => {
  await page.goto(cover)
  const movie = page.locator('video')
  test.skip(
    !(await movie.evaluate((v) => v.canPlayType('video/mp4; codecs="avc1.640028"'))),
    'H.264 unavailable',
  )
  const small = page.viewportSize().width <= 720
  const start = page.locator('#start')
  await start.click()
  await expect(movie).toBeVisible()
  await expect.poll(() => movie.evaluate((v) => v.currentTime)).toBeGreaterThan(0)
  expect(
    await movie.evaluate((v) => [
      v.duration,
      v.videoWidth,
      v.videoHeight,
      v.playsInline,
      v.controls,
    ]),
  ).toEqual([script.duration, small ? 1152 : 1600, small ? 576 : 800, true, true])
  await movie.evaluate((v) => {
    v.textTracks[0].mode = 'showing'
    v.currentTime = 55.21
    v.pause()
  })
  await expect
    .poll(() => movie.evaluate((v) => v.textTracks[0].activeCues?.[0]?.text))
    .toContain('I said it was open.')
  await button(page, 'Return to the cover').click()
  await expect(start).toHaveText(/Resume prologue/)
  await expect(movie).toBeHidden()
  const before = await movie.evaluate((v) => v.currentTime)
  await start.click()
  await expect.poll(() => movie.evaluate((v) => v.currentTime)).toBeGreaterThan(before)
  expect(await movie.evaluate((v) => v.textTracks[0].mode)).toBe('showing')
  const finish = async () => {
    await movie.evaluate((v) => {
      v.currentTime = v.duration - 0.24
    })
    await expect(link(page, 'Open Case 01')).toBeVisible()
    await expect(page.locator('.next-case h2')).toBeFocused()
  }
  await finish()
  await button(page, 'Replay prologue').click()
  await expect(movie).toBeVisible()
  await expect.poll(() => movie.evaluate((v) => v.currentTime)).toBeLessThan(3)
  await finish()
  await link(page, 'Open Case 01').click()
  await firstCase(page)
})

test('film remains accessible on a blocked video download and on a narrow landscape screen', async ({
  page,
}) => {
  await page.setViewportSize({ width: 740, height: 360 })
  await page.route(/play-it-twice[^/]*\.mp4$/, (r) => r.abort('failed'))
  await page.goto(cover)
  const start = page.locator('#start')
  await expect(start).toBeInViewport({ ratio: 1 })
  await start.click()
  await expect(page.getByRole('alert')).toBeVisible()
  await link(page, 'Read transcript').click()
  await expect(page.locator('#transcript')).toContainText('You’re Evan. You’re on call.')
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true)
})
