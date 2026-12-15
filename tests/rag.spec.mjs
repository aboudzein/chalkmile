import { test, expect } from '@playwright/test'
import { readFile } from 'node:fs/promises'
const path = '/fixtures/workshop/'
test('build, test and resume the RAG agent without marking a course complete', async ({ page }) => {
  await page.goto(path)
  const button = (name) => page.getByRole('button', { name, exact: typeof name === 'string' })
  const run = async () => {
    await button('Run agent').click()
    await expect(page.getByRole('status')).toContainText('It works')
    await expect(
      page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
    ).resolves.toBe(true)
    await button(/^Next ·/).click()
  }
  await button(/Account settings/).click()
  await button('Run agent').click()
  await expect(page.getByRole('status')).toContainText('Try another')
  await button(/Files & folders/).click()
  await run()
  await page.getByLabel('Chunk size').selectOption('2')
  await page.getByRole('combobox', { name: /Overlap/ }).selectOption('1')
  await run()
  for (const [from, to] of [
    ['restore', 'recover'],
    ['trashed', 'deleted'],
    ['document', 'file'],
  ])
    await page.getByLabel('Match ' + from).selectOption(to)
  await run()
  await expect(page.locator('.botreply:visible')).toContainText('support ticket')
  await button(/^Cosine similarity/).click()
  await run()
  await page.getByRole('slider').press('ArrowRight')
  await run()
  await page.getByRole('slider').fill('60')
  await button('Run tests').click()
  await expect(page.getByText('5 / 5 passed')).toBeVisible()
  await expect(page.getByText('6 of 6 challenges solved')).toBeVisible()
  await page.reload()
  await expect(page.getByText('6 of 6 challenges solved')).toBeVisible()
  await expect(page.getByText('5 / 5 passed')).toBeVisible()
  await button('Progress').click()
  await expect(page.getByRole('dialog')).toContainText('0 of 6 concept checks passed')
  await button('Close').click()
  await button('Knowledge').click()
  await page
    .getByRole('dialog')
    .getByRole('button', { name: /Cosine similarity/ })
    .click()
  await expect(page.getByRole('dialog')).toContainText('Mathematics from zero')
  await button('It stays the same').click()
  await expect(page.getByRole('dialog')).toContainText('Correct.')
  await button('Close').click()
  await button('Progress').click()
  await expect(page.getByRole('dialog')).toContainText('1 of 6 concept checks passed')
  await button('Close').click()
  await button('Ask tutor').click()
  await expect(page.getByLabel('Tutor prompt')).toHaveValue(/encrypted backups/)
  await button('Close').click()
  await button('View code').click()
  await expect(page.getByRole('dialog')).toContainText('function retrieve')
  await button('Close').click()
  expect(
    await page.evaluate(() => localStorage.getItem('chalkmile:guest:computer-science')),
  ).toBeNull()
})
test('bring a note, check citations, decline a miss and export code without the note', async ({
  page,
}) => {
  const requests = []
  page.on('request', (r) => requests.push(r.url()))
  await page.goto(path)
  const button = (name) => page.getByRole('button', { name, exact: true })
  await button('Try your files').click()
  await button('My files').click()
  await page.getByLabel('Note title').fill('Design notebook')
  await page.getByLabel('Note text').fill('Saffron opens on Tuesday. Doors close at six.')
  await button('Add note').click()
  const field = page.getByRole('textbox', { name: 'Question' })
  await field.fill('When does Saffron open?')
  await button('Run agent').click()
  await expect(page.locator('.botreply:visible')).toContainText('Tuesday')
  await page.getByRole('link', { name: '[1]' }).click()
  await expect(page.locator('.citation p:visible')).toContainText('Doors close at six')
  await page.getByText('Review prompt', { exact: true }).click()
  await expect(page.getByLabel('Grounded prompt')).toHaveValue(/Saffron opens on Tuesday/)
  const downloading = page.waitForEvent('download')
  await button('Download search tool').click()
  const code = await readFile(await (await downloading).path(), 'utf8')
  expect(code).toContain('search_documents')
  expect(code).not.toContain('Saffron')
  expect(await page.evaluate(() => JSON.stringify(localStorage))).not.toContain('Saffron')
  await field.fill('Where are the elevators?')
  await button('Run agent').click()
  await expect(page.locator('.botreply:visible')).toContainText('couldn’t find')
  expect(
    requests.filter((url) => !url.startsWith('http://127.0.0.1:4348/') && !url.startsWith('blob:')),
  ).toEqual([])
  await expect(
    page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
  ).resolves.toBe(true)
})

test('read a source, prepare a grounded prompt, and switch to local Markdown', async ({ page }) => {
  await page.goto(path)
  const button = (name) => page.getByRole('button', { name, exact: true })
  await button('Read the documents').click()
  await page.locator('.readDoc').filter({ hasText: 'Files & folders' }).getByRole('button').click()
  await button('Run agent').click()
  await button('Generate with your AI').click()
  await expect(page.getByLabel('Answer prompt')).toHaveValue(/30 days/)
  await button('Close').click()
  await button('Try your files').click()
  await button('My files').click()
  await page
    .locator('input[type=file]')
    .setInputFiles({
      name: 'Guide.md',
      mimeType: 'text/markdown',
      buffer: Buffer.from('The Aurora meetup takes place on Friday.'),
    })
  await page.getByRole('textbox', { name: 'Question' }).fill('When is the Aurora meetup?')
  await button('Run agent').click()
  await expect(page.locator('.botreply:visible')).toContainText('Friday')
  await button('Remove Guide.md').click()
  await expect(button('Run agent')).toBeDisabled()
})
