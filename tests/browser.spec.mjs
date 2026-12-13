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
  const dialog = page.getByRole('dialog')
  await expect(dialog).not.toContainText(/terminal|mcp add/)
  await page.evaluate(() =>
    Object.defineProperty(navigator, 'clipboard', {
      value: { writeText: async (text) => (window.copied = text) },
    }),
  )
  await button('Copy setup prompt').click()
  await expect(button('Copied! Paste into your AI chat')).toBeVisible()
  const prompt = await page.evaluate(() => window.copied)
  expect(prompt).toContain('/functions/v1/learn')
  expect(prompt).toContain('get_learning_context')
  expect(prompt).toContain('"target":"bunyan/wake"')
  expect(prompt).toContain('"extended":true')
  expect(prompt).not.toContain('sb_publishable')
  await dialog.getByText('View prompt').click()
  await expect(dialog.getByLabel('Tutor prompt')).toHaveValue(prompt)
  expect(await dialog.evaluate((d) => d.scrollWidth <= d.clientWidth)).toBe(true)
  await button('Close').click()
  await button('Activity').click()
  await expect(page.getByText('Self-checked · Website')).toBeVisible()
  await expect(page.getByRole('button', { name: 'Counting and zero' }).last()).toBeVisible()
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(
    page.viewportSize().width,
  )
})
test('blocked clipboard reveals selectable text', async ({ page }) => {
  await page.goto('/')
  await page.evaluate(() => Object.defineProperty(navigator, 'clipboard', { value: undefined }))
  await page.getByRole('button', { name: 'Connect tutor' }).click()
  await page.getByRole('button', { name: 'Copy setup prompt' }).click()
  const text = page.getByLabel('Tutor prompt')
  await expect(text).toBeVisible()
  expect(await text.evaluate((t) => t.selectionEnd - t.selectionStart === t.value.length)).toBe(
    true,
  )
})
test('social sign-in uses PKCE and recovers from cancellation', async ({ page }) => {
  await page.route('**/auth/v1/settings', (r) =>
    r.fulfill({ json: { external: { google: true, github: true } } }),
  )
  await page.route('**/auth/v1/authorize?**', (r) =>
    r.fulfill({ contentType: 'text/html', body: 'Provider sign-in' }),
  )
  await page.goto('/')
  await page.getByRole('button', { name: 'Connect tutor' }).click()
  await page.getByRole('button', { name: 'Sign in to Chalkmile' }).click()
  await expect(page.getByRole('button', { name: 'Continue with Google' })).toBeVisible()
  await page.getByRole('button', { name: 'Continue with GitHub' }).click()
  await page.waitForURL('**/auth/v1/authorize?**')
  const params = new URL(page.url()).searchParams
  expect(params.get('provider')).toBe('github')
  expect(params.get('redirect_to')).toBe('http://127.0.0.1:4348/')
  expect(params.get('code_challenge_method')).toMatch(/^s256$/i)
  await page.goto('/?error=access_denied')
  await expect(page.getByText(/Sign-in didn’t finish/)).toBeVisible()
  await expect(page.getByLabel('Password')).toBeVisible()
})
test('approval page keeps its request ID in the browser and hides disabled providers', async ({
  page,
}) => {
  await page.route('**/auth/v1/settings', (r) =>
    r.fulfill({ json: { external: { google: true, github: false } } }),
  )
  await page.route('**/auth/v1/authorize?**', (r) =>
    r.fulfill({ contentType: 'text/html', body: 'Provider sign-in' }),
  )
  await page.goto('/oauth/consent/?authorization_id=test-request-123')
  const google = page.getByRole('button', { name: 'Continue with Google' })
  await expect(google).toBeVisible()
  await expect(page.getByRole('button', { name: 'Continue with GitHub' })).toHaveCount(0)
  await google.click()
  await page.waitForURL('**/auth/v1/authorize?**')
  expect(page.url()).not.toContain('test-request-123')
  expect(new URL(page.url()).searchParams.get('provider')).toBe('google')
  await page.goto('/?error=access_denied')
  await expect(page).toHaveURL(/consent\/?\?authorization_id=test-request-123/)
})
test('successful social sign-in resumes tutor setup with an authenticated session', async ({
  page,
}) => {
  await page.route('**/auth/v1/settings', (r) =>
    r.fulfill({ json: { external: { github: true } } }),
  )
  await page.route('**/auth/v1/authorize?**', (r) =>
    r.fulfill({ contentType: 'text/html', body: 'Provider' }),
  )
  await page.route('**/rest/v1/**', (r) => r.fulfill({ json: [] }))
  let exchanged = false
  await page.route('**/auth/v1/token?grant_type=pkce', (r) => {
    const body = r.request().postDataJSON()
    exchanged = body.auth_code === 'sample-code' && !!body.code_verifier
    return r.fulfill({
      json: {
        access_token: 'mock-session',
        refresh_token: 'mock-refresh',
        token_type: 'bearer',
        expires_in: 3600,
        user: {
          id: 'demo',
          email: 'learner@example.org',
          role: 'authenticated',
          app_metadata: { provider: 'github' },
          user_metadata: {},
        },
      },
    })
  })
  await page.goto('/')
  await page.getByRole('button', { name: 'Connect tutor' }).click()
  await page.getByRole('button', { name: 'Sign in to Chalkmile' }).click()
  await page.getByRole('button', { name: 'Continue with GitHub' }).click()
  await page.waitForURL('**/auth/v1/authorize?**')
  await page.goto('/?code=sample-code')
  await expect(page.getByRole('button', { name: 'Copy setup prompt' })).toBeVisible()
  expect(exchanged).toBe(true)
  await expect(page.getByRole('button', { name: 'Sign in to Chalkmile' })).toHaveCount(0)
  await expect(page).toHaveURL('http://127.0.0.1:4348/')
})
