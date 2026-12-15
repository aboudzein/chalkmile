import { test, expect } from '@playwright/test'
import { sample } from '../src/assignments/example.mjs'
import { assignment } from '../supabase/functions/learn/assignments/journal.mjs'

const button = (page, name) => page.getByRole('button', { name, exact: typeof name === 'string' })
const packet = (revision, ...entries) =>
  JSON.stringify({ assignment_id: assignment.id, version: 1, revision, entries })
const paused = {
  message: 'brief',
  status: 'paused',
  summary: 'Asked for the original log.',
  next_question: 'Who can identify the holder?',
}
const journalKey = 'chalkmile:assignments:' + assignment.id
async function copyStub(page) {
  await page.addInitScript(() =>
    Object.defineProperty(navigator, 'clipboard', {
      value: { writeText: async (text) => (window.lastPrompt = text) },
    }),
  )
}
async function start(page, url = '/') {
  await page.goto(url)
  await expect(
    page.locator('main:not([inert])').getByRole('heading', { name: 'The Last Bus' }),
  ).toBeVisible()
}
async function inBounds(page) {
  const result = await page.evaluate(() =>
    [document.documentElement, ...document.querySelectorAll('dialog[open]')].every(
      (el) => el.scrollWidth <= el.clientWidth,
    ),
  )
  expect(result).toBe(true)
}
async function inputRecap(page, text) {
  await button(page, 'Bring back a recap').click()
  await page.getByLabel('Recap from your AI').fill(text)
  await button(page, 'Review recap').click()
}

test('home and old workshop URLs open a company message with files and a single AI handoff', async ({
  page,
}) => {
  await copyStub(page)
  await start(page, '/challenges/rag/')
  await expect(page).toHaveURL(/assignments\/northstar\//)
  await expect(page.getByRole('article')).toContainText('Available')
  await expect(page.getByRole('article')).toContainText('On hold')
  await expect(page.locator('main')).not.toContainText(/RAG|cosine|contractors|Run tests/i)
  await expect(page.locator('main textarea,input[type="file"]')).toHaveCount(0)
  await inBounds(page)
  for (const file of assignment.scenes[0].files) {
    await button(page, new RegExp(file.title)).click()
    await expect(page.getByRole('dialog')).toContainText(file.title)
    await inBounds(page)
    await button(page, 'Back to message').click()
  }
  await button(page, 'Start in your AI').click()
  await button(page, 'Copy assignment prompt').click()
  await expect(page.getByRole('dialog')).toContainText('Prompt copied')
  const prompt = await page.evaluate(() => window.lastPrompt)
  expect(prompt).toContain('engineering mentor')
  expect(prompt).toContain('Harbor House room list')
  expect(prompt).toContain('Chalkmile recap')
  expect(prompt).not.toMatch(/_chalkmile|supabase|sb_publishable/)
  await inBounds(page)
  await page.keyboard.press('Escape')
  await button(page, 'Knowledge').click()
  await expect(page.getByRole('main')).toContainText('Framing a problem')
  await expect(page.getByRole('main')).not.toContainText('similarity')
  await button(page, 'Explore with your AI').click()
  await button(page, 'Copy assignment prompt').click()
  expect(await page.evaluate(() => window.lastPrompt)).toContain(
    'I want to explore Framing a problem',
  )
  await button(page, 'Close').click()
  await page.getByRole('link', { name: 'Computer science from zero' }).click()
  await expect(page.getByRole('heading', { name: 'Computer science from zero' })).toBeVisible()
  await page.getByRole('link', { name: 'Assignments' }).click()
  await expect(page.getByRole('heading', { name: 'Should Nadia wake her daughter?' })).toBeVisible()
})

test('example journey is read only and changes neither assignments nor course progress', async ({
  page,
}) => {
  await start(page)
  await button(page, 'Preview a learner’s journey').click()
  await expect(page).toHaveURL(/example=nora/)
  for (const [i, scene] of assignment.scenes.entries()) {
    await expect(page.getByRole('heading', { name: scene.subject })).toBeVisible()
    await expect(page.getByText('Inside Nora’s AI conversation')).toBeVisible()
    await expect(page.getByText('Read only', { exact: false })).toBeVisible()
    await expect(button(page, 'Bring back a recap')).toHaveCount(0)
    await inBounds(page)
    if (i < 4) await button(page, 'Next episode').click()
  }
  await button(page, 'See Nora’s mastery').click()
  const table = page.getByRole('table', { name: 'Skill evidence' })
  await expect(table).toContainText('Design')
  await expect(table).toContainText('With help')
  await button(page, 'Deciding which rule applies').click()
  await expect(table).toContainText('Diagnose · Independent')
  await expect(table).toContainText('Design · Independent')
  await inBounds(page)
  await button(page, 'Exit preview').first().click()
  await expect(button(page, 'Start in your AI')).toBeVisible()
  await page.goBack()
  await expect(page.getByText('Nora’s example', { exact: false })).toBeVisible()
  await page.reload()
  await expect(page.getByText('Nora’s example', { exact: false })).toBeVisible()
  expect(
    await page.evaluate(() => Object.keys(localStorage).filter((k) => k.startsWith('chalkmile:'))),
  ).toEqual([])
})

test('a plain chat recap must be reviewed, persists on reload, and can resume in another chat', async ({
  page,
}) => {
  await copyStub(page)
  await start(page)
  await button(page, 'Bring back a recap').click()
  await button(page, 'Copy recap request').click()
  expect(await page.evaluate(() => window.lastPrompt)).toContain('since the last saved recap')
  await page.getByLabel('Recap from your AI').fill('my entire message')
  await button(page, 'Review recap').click()
  await expect(page.getByRole('alert')).toContainText('Copy only')
  await page.getByLabel('Recap from your AI').fill(packet(0, sample[1]))
  await button(page, 'Review recap').click()
  await expect(page.getByRole('alert')).toContainText('different company message')
  await page.getByLabel('Recap from your AI').fill('```json\n' + packet(0, paused) + '\n```')
  await button(page, 'Review recap').click()
  await expect(page.getByRole('dialog')).toContainText(paused.next_question)
  await inBounds(page)
  expect(await page.evaluate((key) => localStorage.getItem(key), journalKey)).toBeNull()
  await button(page, 'Save to journal').click()
  await expect(page.getByRole('status')).toContainText('Recap saved')
  await page.reload()
  await expect(page.getByRole('article')).toContainText(paused.next_question)
  await button(page, 'Continue in your AI').click()
  await button(page, 'Copy resume prompt').click()
  const prompt = await page.evaluate(() => window.lastPrompt)
  expect(prompt).toContain(paused.next_question)
  expect(prompt).toContain('revision 1')
  await button(page, 'Close').click()
  await inputRecap(page, packet(0, paused))
  await expect(page.getByRole('alert')).toContainText('different revision')
  await button(page, 'Close').click()
  await inputRecap(page, packet(1, ...sample))
  await button(page, 'Save to journal').click()
  await expect(page.getByRole('article')).toContainText(sample.at(-1).next_question)
  await button(page, 'Read journal').click()
  await expect(page.getByRole('main')).toContainText('Chat recap')
  const download = page.waitForEvent('download')
  await button(page, 'Download journal').click()
  expect((await download).suggestedFilename()).toMatch(/Northstar journal.txt/)
  await button(page, 'View mastery').click()
  await expect(page.getByRole('table', { name: 'Skill evidence' })).toContainText('Design')
  await button(page, 'Back to assignment').click()
  await inputRecap(
    page,
    packet(2, {
      message: 'change',
      status: 'resolved',
      summary: 'Chose a conditional answer and committed to a weekly audit.',
    }),
  )
  await button(page, 'Save to journal').click()
  await expect(page.getByText('Assignment complete')).toBeVisible()
  await expect(button(page, 'Bring back a recap')).toHaveCount(0)
  await button(page, 'Debrief with your AI').click()
  await button(page, 'Copy debrief prompt').click()
  expect(await page.evaluate(() => window.lastPrompt)).toContain('engagement is complete')
  await inBounds(page)
  expect(
    await page.evaluate(() =>
      Object.keys(localStorage).filter((key) => key.startsWith('chalkmile:guest:')),
    ),
  ).toEqual([])
})

test('a new note in another tab invalidates a pending review without overwriting it', async ({
  page,
  context,
}) => {
  const other = await context.newPage()
  await start(page)
  await start(other)
  await inputRecap(page, packet(0, paused))
  await inputRecap(other, packet(0, sample[0]))
  await button(other, 'Save to journal').click()
  await expect(other.getByRole('article')).toContainText('He finally took them off')
  await expect(page.getByRole('alert')).toContainText('Another note')
  await expect(button(page, 'Save to journal')).toBeDisabled()
  await page.keyboard.press('Escape')
  await expect(page.getByRole('article')).toContainText('He finally took them off')
  await other.close()
})

test('clipboard denial shows selectable text, and signed-out users can fall back to chat', async ({
  page,
}) => {
  await page.addInitScript(() =>
    Object.defineProperty(navigator, 'clipboard', { value: undefined }),
  )
  await start(page)
  await button(page, 'Connect AI').click()
  await expect(button(page, 'Sign in to connect')).toBeVisible()
  await button(page, 'Any chat').click()
  await button(page, 'Copy assignment prompt').click()
  const text = page.getByLabel('Prompt for your AI')
  await expect(text).toBeVisible()
  expect(await text.evaluate((el) => el.selectionEnd - el.selectionStart === el.value.length)).toBe(
    true,
  )
  await inBounds(page)
})

test('hosted sign-in returns to the assignment agent prompt, with a separate account journal', async ({
  page,
}) => {
  await copyStub(page)
  await page.route('**/auth/v1/settings', (route) =>
    route.fulfill({ json: { external: { github: true } } }),
  )
  await page.route('**/auth/v1/authorize?**', (route) =>
    route.fulfill({ contentType: 'text/html', body: 'Provider' }),
  )
  await page.route('**/auth/v1/token?grant_type=pkce', (route) =>
    route.fulfill({
      json: {
        access_token: 'mock-assignment-session',
        refresh_token: 'mock-refresh',
        token_type: 'bearer',
        expires_in: 3600,
        user: {
          id: 'assignment-test',
          email: 'student@example.org',
          role: 'authenticated',
          app_metadata: { provider: 'github' },
          user_metadata: {},
        },
      },
    }),
  )
  let post
  await page.route('**/rest/v1/assignment_journal?**', (route) => {
    if (route.request().method() === 'POST') {
      post = route.request().postDataJSON()
      return route.fulfill({ json: { ...post, created_at: '2026-12-01T00:00:00Z' } })
    }
    return route.fulfill({ json: [] })
  })
  await start(page)
  await inputRecap(page, packet(0, paused))
  await button(page, 'Save to journal').click()
  await button(page, 'Connect AI').click()
  await button(page, 'Sign in to connect').click()
  await button(page, 'Continue with GitHub').click()
  await page.waitForURL('**/auth/v1/authorize?**')
  await page.goto('/?code=assignment-code')
  await button(page, 'Copy setup prompt').click()
  const setup = await page.evaluate(() => window.lastPrompt)
  expect(setup).toContain('get_assignment')
  expect(setup).toContain('https://chalkmile-test.invalid/functions/v1/learn')
  expect(setup).not.toMatch(/mock-refresh|assignment-session|sb_publishable|_chalkmile/)
  await button(page, 'Close').click()
  await expect(page.getByRole('article')).not.toContainText(paused.next_question)
  await inputRecap(page, packet(0, sample[0]))
  await button(page, 'Save to journal').click()
  await expect(page.getByRole('article')).toContainText('He finally took them off')
  expect(post).toEqual({
    assignment_id: assignment.id,
    version: 1,
    revision: 1,
    source: 'recap',
    entries: [sample[0]],
  })
  await inBounds(page)
})
