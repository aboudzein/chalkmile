import { test, expect } from '@playwright/test'
import { assignment } from '../supabase/functions/learn/assignments/journal.mjs'
import { sample } from '../src/assignments/example.mjs'
import { conceptSketches, pilot, rollout } from '../supabase/functions/learn/assignments/facts.mjs'

const path = '/assignments/northstar/'
const btn = (target, name) => target.getByRole('button', { name, exact: typeof name === 'string' })
async function launch(page, query = '') {
  page.on('pageerror', (error) => {
    throw error
  })
  await page.goto(path + query)
  await expect(page.locator('main:not([inert])')).toBeVisible()
  if (query.includes('example=nora')) await expect(page.getByText(/Nora’s example ·/)).toBeVisible()
}
async function fits(page) {
  const overflow = await page.evaluate(() =>
    [document.documentElement, ...document.querySelectorAll('dialog[open]')].some(
      (element) => element.scrollWidth > element.clientWidth,
    ),
  )
  expect(overflow).toBe(false)
}
async function save(page, revision, ...entries) {
  await btn(page, 'Bring back a recap').click()
  await page
    .getByLabel('Recap from your AI')
    .fill(JSON.stringify({ assignment_id: assignment.id, version: 1, revision, entries }))
  await btn(page, 'Review recap').click()
  await expect(btn(page, 'Save to journal')).toBeEnabled()
  await btn(page, 'Save to journal').click()
  await expect(page.getByRole('dialog')).toHaveCount(0)
}

test('each character hands their interview to the learner’s own AI and looking around earns nothing', async ({
  page,
}) => {
  await page.addInitScript(() =>
    Object.defineProperty(navigator, 'clipboard', {
      value: {
        writeText: async (text) => {
          window.copied = text
        },
      },
    }),
  )
  await launch(page, '?message=change')
  await expect(page.getByRole('heading', { name: 'Should Nadia wake her daughter?' })).toBeVisible()
  await expect(page.locator('main')).not.toContainText('Fifteen calls')
  for (const person of Object.values(assignment.people)) {
    const short = person.name.split(' ')[0]
    const button = btn(page, person.name + ' · ' + person.title)
    await button.click()
    await expect(button).toHaveAttribute('aria-pressed', 'true')
    await expect(page.getByText(person.quote, { exact: true })).toBeVisible()
    await btn(page, 'Talk to ' + short + ' in your AI').click()
    await btn(page, 'Copy assignment prompt').click()
    const prompt = await page.evaluate(() => window.copied)
    expect(prompt).toContain('I chose to speak with ' + person.name)
    expect(prompt).toContain(person.greeting)
    await fits(page)
    await btn(page, 'Close').click()
  }
  await btn(page, 'Start in your AI').click()
  await btn(page, 'Copy assignment prompt').click()
  expect(await page.evaluate(() => window.copied)).toContain('I chose to speak with Mark Bennett')
  await btn(page, 'Close').click()
  await btn(page, 'Your simulated pay · €0').click()
  await expect(page.getByRole('heading', { name: 'Your first payment' })).toBeVisible()
  await expect(page.getByRole('main')).toContainText('€200')
  await expect(page.getByRole('main')).not.toContainText('A pair of red shoes')
  await fits(page)
})

test('the two records and the call notes highlight the evidence from the film', async ({
  page,
}) => {
  await launch(page)
  for (const [trigger, line] of [
    ['Room list 19:42 · Available · View source', 'Available'],
    ['Night desk 19:46 · On hold · View source', 'Held for · —'],
    ['Read the notes from North Pier', 'route 12'],
  ]) {
    await btn(page, trigger).click()
    await expect(page.getByRole('dialog').locator('.source-line')).toHaveCount(1)
    await expect(page.getByRole('dialog').locator('.source-line')).toContainText(line)
    await fits(page)
    await btn(page, 'Back to message').click()
  }
  await btn(page, 'Knowledge').click()
  await expect(page.getByRole('img', { name: conceptSketches.framing })).toBeVisible()
})

test('earlier episodes leave later plot and salary hidden in the read-only story', async ({
  page,
}) => {
  await launch(page, '?example=nora')
  const amounts = ['€200', '€600', '€1,200', '€2,000', '€2,000']
  for (const [i, episode] of assignment.scenes.entries()) {
    await expect(btn(page, 'Nora’s simulated pay · ' + amounts[i])).toBeVisible()
    await expect(page.getByRole('heading', { name: episode.subject })).toBeVisible()
    await expect(page.getByRole('img', { name: 'Episode ' + (i + 1) + ' of 5' })).toBeVisible()
    if (i < 4) {
      await expect(page.locator('main')).not.toContainText(assignment.scenes[i + 1].episode.title)
      await btn(page, 'Next episode').click()
    }
  }
  await btn(page, 'Nora’s simulated pay · €2,000').click()
  await expect(page.locator('.pay-statement details')).toHaveCount(4)
  await expect(page.locator('.salary-next')).toContainText('€1,000')
  await page.locator('.pay-statement summary').first().click()
  await expect(page.getByText(sample[0].summary)).toBeVisible()
  await fits(page)
  await btn(page, 'Revisit episode 1').click()
  await expect(btn(page, 'Nora’s simulated pay · €200')).toBeVisible()
  await btn(page, 'My assignment').click()
  await expect(btn(page, 'Your simulated pay · €0')).toBeVisible()
})

test('the archive, direction graph, replay, review capacity and case branches have inspectable evidence', async ({
  page,
}) => {
  await launch(page, '?example=nora&message=incident')
  await btn(page, /N-18.*Night desk/).click()
  await expect(page.locator('dialog .source-line')).toContainText('on hold')
  await btn(page, 'Back to message').click()
  await btn(page, 'Open the original trace').click()
  const file = page.getByRole('dialog')
  await expect(file.getByText('1.00', { exact: true })).toBeVisible()
  await btn(file, 'N-18').click()
  await expect(file.getByText('0.96', { exact: true })).toBeVisible()
  await expect(file.getByText('16.3°', { exact: true })).toBeVisible()
  await fits(page)
  await btn(page, 'Back to message').click()
  await btn(page, /second “go” reply/).click()
  await expect(file.locator('.unknown')).toHaveCount(2)
  await btn(page, 'Back to message').click()
  await btn(page, 'Next episode').click()
  for (const [i, desk] of pilot.desks.entries()) {
    const grid = page.locator('.outcome-grid').nth(i)
    await expect(grid.locator('> *')).toHaveCount(pilot.requests)
    await expect(grid.locator('.wrong')).toHaveCount(desk.wrong)
  }
  await btn(page, 'Review slots').click()
  await expect(page.getByRole('figure', { name: 'Pilot outcomes for both desks' })).toContainText(
    '11 slots left',
  )
  await expect(page.getByRole('figure', { name: 'Pilot outcomes for both desks' })).toContainText(
    '8 over capacity',
  )
  await fits(page)
  await btn(page, 'Next episode').click()
  for (const rule of rollout.rules) {
    await btn(page, new RegExp(rule.group)).click()
    await expect(file.locator('.source-line')).toContainText(rule.id)
    await btn(page, 'Back to message').click()
  }
  await btn(page, 'Knowledge').click()
  await expect(page.getByRole('img', { name: conceptSketches.cost })).toBeVisible()
})

test('payslip follows saved resolutions, withholds pay on a pause and never pays a replay', async ({
  page,
}) => {
  await launch(page)
  const pause = {
    message: 'brief',
    status: 'paused',
    summary: 'I asked about the night log.',
    next_question: 'What is missing?',
  }
  await save(page, 0, pause)
  await expect(btn(page, 'Your simulated pay · €0')).toBeVisible()
  await expect(page.getByRole('status')).not.toContainText('unlocked')
  await save(page, 1, sample[0])
  await expect(page.getByRole('status')).toContainText('+€200 simulated pay. Episode 2 unlocked.')
  await btn(page, 'View payslip').click()
  await expect(page.locator('.pay-statement details')).toHaveCount(1)
  await expect(page.locator('.salary-next')).toContainText('€400')
  await page.reload()
  await expect(btn(page, 'Your simulated pay · €200')).toBeVisible()
  await btn(page, 'Go to episode 2').click()
  await save(page, 2, ...sample.slice(1))
  await expect(page.getByRole('status')).toContainText('+€1,800 simulated pay')
  await btn(page, 'Your simulated pay · €2,000').click()
  await expect(page.locator('.pay-statement details')).toHaveCount(4)
  await btn(page, 'Go to episode 5').click()
  await save(page, 3, {
    message: 'change',
    status: 'resolved',
    summary: 'I would verify the case before confirming the room.',
  })
  await expect(page.getByRole('status')).toContainText('+€1,000 simulated pay. Story complete.')
  await btn(page, 'Your simulated pay · €3,000').click()
  await expect(page.locator('.pay-statement details')).toHaveCount(5)
  await expect(page.locator('.salary-next')).toContainText('Paid in full')
  await page.locator('.pay-statement summary').first().click()
  await btn(page, 'Revisit episode 1').click()
  await expect(btn(page, 'Bring back a recap')).toHaveCount(0)
  await expect(btn(page, 'Your simulated pay · €3,000')).toBeVisible()
  await fits(page)
})

test('mastery shows observations in context, separately from earnings', async ({ page }) => {
  await launch(page, '?example=nora&view=mastery')
  await btn(page, 'By episode').click()
  await expect(page.getByRole('table', { name: 'Skill history by episode' })).toBeVisible()
  await btn(page, 'Deciding which rule applies, episode 3, Diagnose').click()
  await expect(page.locator('.episode-evidence')).toContainText(sample[2].evidence[0].observation)
  await fits(page)
  await btn(page, 'Deciding which rule applies, episode 5, Design').click()
  await expect(page.locator('.episode-evidence')).toContainText(sample[4].evidence[0].observation)
  await btn(page, 'Revisit episode 5').click()
  await expect(page.getByRole('heading', { name: assignment.scenes[4].subject })).toBeVisible()
  await expect(btn(page, 'Nora’s simulated pay · €2,000')).toBeVisible()
})
