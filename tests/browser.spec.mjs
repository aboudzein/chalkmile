import { test, expect } from '@playwright/test'
test('practice, reload, open a shorter path and configure a tutor', async ({ page }) => {
  await page.goto('/')
  const button = (name) => page.getByRole('button', { name, exact: true })
  await button('Reveal answer').click()
  await button('I got it').click()
  await expect(page.getByText('1 of 88 steps complete')).toBeVisible()
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Ordering and differences' })).toBeVisible()
  await button('Full course').click()
  await page.getByRole('button', { name: /Bunyan \/ Wake/ }).click()
  await expect(page.getByText('1 of 36 steps complete')).toBeVisible()
  await page.getByLabel('Include extended').check()
  await expect(page.getByText('1 of 48 steps complete')).toBeVisible()
  await button('Connect tutor').click()
  await expect(page.getByRole('dialog')).toContainText('bunyan/wake')
  await button('Close').click()
  await button('Activity').click()
  await expect(page.getByText('Self-checked · Website')).toBeVisible()
  await expect(page.getByRole('button', { name: 'Counting and zero' }).last()).toBeVisible()
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(
    page.viewportSize().width,
  )
})
