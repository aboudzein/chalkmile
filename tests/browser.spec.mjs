import { test, expect } from '@playwright/test'
test('practice, reload, open a shorter path and configure a tutor', async ({ page }) => {
  await page.goto('/?course=mathematics')
  const button = (name) => page.getByRole('button', { name, exact: true })
  await button('Reveal answer').click()
  await button('I got it').click()
  await expect(page.getByText('1 of 96 steps complete')).toBeVisible()
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Ordering and differences' })).toBeVisible()
  await button('Full course').click()
  await page
    .getByRole('dialog')
    .getByRole('button', { name: /Geometry/ })
    .click()
  await expect(page.getByText('1 of 21 steps complete')).toBeVisible()
  await page.getByLabel('Include extended').check()
  await expect(page.getByText('1 of 23 steps complete')).toBeVisible()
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
  expect(prompt).toContain('"target":"geometry"')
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
  await page.goto('/?course=mathematics')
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
  await page.goto('/?course=mathematics')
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
  await page.goto('/?course=mathematics')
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

test('learn independently, then visit the levels table without losing work', async ({ page }) => {
  await page.goto('/?course=mathematics')
  const button = (name) => page.getByRole('button', { name, exact: true })
  const mini = page.getByRole('group', { name: 'Try it' })
  await mini.getByText('4', { exact: true }).click()
  await expect(mini.getByRole('status')).toContainText('Try again')
  await mini.getByText('5', { exact: true }).click()
  await expect(mini.getByRole('status')).toContainText('That’s right')
  await expect(page.getByText('0 of 96 steps complete')).toBeVisible()
  await button('Jump to practice').click()
  await expect(page.locator('#practice')).toBeFocused()
  await page.getByLabel('Your answer').fill('Count the first label too')
  await button('Levels').click()
  await expect(page.getByRole('dialog')).toHaveCount(0)
  await expect(page.locator('.levelRow')).toHaveCount(15)
  await expect(page.locator('.levelRow[aria-current]')).toContainText('Arithmetic and numbers')
  await button('Back to lesson').click()
  await expect(page.getByLabel('Your answer')).toHaveValue('Count the first label too')
  await button('Reveal answer').click()
  await button('I got it').click()
  await button('Levels').click()
  await expect(page.locator('.levelRow').first()).toContainText('1 / 8')
  await page.reload()
  await page
    .locator('.levelRow')
    .first()
    .getByRole('button', { name: 'Open Ordering and differences' })
    .click()
  await expect(page.getByRole('heading', { name: 'Ordering and differences' })).toBeVisible()
  await expect(mini.locator('[role="status"]')).toBeEmpty()
  await expect(mini.getByRole('button', { pressed: true })).toHaveCount(0)
  await page.getByLabel('Include extended').check()
  await button('Levels').click()
  await expect(page.locator('.levelRow')).toHaveCount(15)
  await page
    .locator('.levelRow')
    .last()
    .getByRole('button', { name: /^Open / })
    .click()
  await expect(page.getByRole('heading', { name: 'Complex numbers' })).toBeVisible()
  await expect(page.getByText('Extend the number system')).toBeVisible()
})

test('the levels table follows completed levels and shorter paths', async ({ page }) => {
  await page.addInitScript(() => {
    const progress = Object.fromEntries(
      Array.from({ length: 8 }, (_, i) => ['N0' + (i + 1), { status: 'self_checked' }]),
    )
    localStorage.setItem('chalkmile:guest:mathematics', JSON.stringify({ progress }))
  })
  await page.goto('/#map')
  await expect(page.locator('.levelRow[aria-current]')).toContainText('Pre-algebra')
  await expect(page.locator('.levelRow').first()).toContainText('Complete')
  await page.getByRole('button', { name: 'Back to lesson' }).click()
  await page.getByRole('button', { name: 'Full course' }).click()
  await page
    .getByRole('dialog')
    .getByRole('button', { name: /Geometry/ })
    .click()
  await page.getByRole('button', { name: 'Levels', exact: true }).click()
  await expect(page.locator('.levelRow')).toHaveCount(4)
  await page
    .locator('.levelRow')
    .last()
    .getByRole('button', { name: /^Open / })
    .click()
  await expect(page.getByRole('heading', { name: 'Lines and angles' })).toBeVisible()
  await expect(page.getByRole('group', { name: 'Try it' })).toBeVisible()
})

test('expand a topic and go directly to an individual lesson', async ({ page }) => {
  await page.goto('/#map')
  const table = page.getByRole('table', { name: 'Level progress' })
  const topic = table.getByRole('button', { name: 'Arithmetic and numbers' })
  await topic.click()
  await expect(topic).toHaveAttribute('aria-expanded', 'true')
  const lesson = table.getByRole('button', { name: 'Fractions', exact: true })
  await expect(lesson).toBeVisible()
  await expect(table.locator('.levelLessons button')).toHaveCount(8)
  await expect(table.evaluate((t) => t.scrollWidth <= t.parentElement.clientWidth)).resolves.toBe(
    true,
  )
  await topic.click()
  await expect(lesson).toBeHidden()
  await topic.click()
  await lesson.click()
  await expect(page.getByRole('heading', { name: 'Fractions', exact: true })).toBeVisible()
})

test('an old subject selection and archived results do not break resume', async ({ page }) => {
  await page.addInitScript(() => {
    localStorage.setItem(
      'chalkmile:settings',
      JSON.stringify({ chosen: 'mathematics', target: 'old/removed' }),
    )
    localStorage.setItem(
      'chalkmile:guest:mathematics',
      JSON.stringify({
        progress: { N01: { status: 'self_checked' }, 'old/removed': { status: 'completed' } },
        history: [
          {
            lesson_id: 'old/removed',
            source: 'web',
            outcome: 'self_checked',
            note: 'Saved personal reflection',
            created_at: '2026-12-01',
          },
        ],
      }),
    )
  })
  await page.goto('/?course=mathematics')
  await expect(page.getByText('1 of 96 steps complete')).toBeVisible()
  await expect(page.getByRole('heading', { name: 'Ordering and differences' })).toBeVisible()
  await page.getByRole('button', { name: 'Activity', exact: true }).click()
  await expect(page.getByText('1 self-checked · 0 tutor completed')).toBeVisible()
  await expect(page.getByText('Archived lesson')).toBeVisible()
  await expect(page.getByText('Saved personal reflection')).toBeVisible()
  await expect(page.getByText('old/removed')).toHaveCount(0)
})

test('geometry figure loads inside the worked example', async ({ page }) => {
  await page.goto('/#map')
  const table = page.getByRole('table', { name: 'Level progress' })
  await table.getByRole('button', { name: 'Geometry', exact: true }).click()
  await table.getByRole('button', { name: 'The Pythagorean theorem', exact: true }).click()
  const diagram = page.getByRole('img', { name: /Right triangle with perpendicular legs/ })
  await expect(diagram).toBeVisible()
  await expect.poll(() => diagram.evaluate((el) => el.naturalWidth)).toBeGreaterThan(0)
  await expect(
    page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
  ).resolves.toBe(true)
})

test('courses keep separate progress, focused subjects and extension settings', async ({
  page,
}) => {
  const button = (name) => page.getByRole('button', { name, exact: true })
  const change = async (name) => {
    await button('Courses').click()
    await page.getByRole('dialog').getByRole('button', { name }).click()
  }
  await page.goto('/?course=mathematics')
  await button('Full course').click()
  await page
    .getByRole('dialog')
    .getByRole('button', { name: /Geometry/ })
    .click()
  await page.getByLabel('Include extended').check()
  await change(/Computer science from zero/)
  await expect(page.getByText('0 of 75 steps complete')).toBeVisible()
  await expect(page.getByLabel('Include extended')).not.toBeChecked()
  await button('Reveal answer').click()
  await button('I got it').click()
  await expect(page.getByText('1 of 75 steps complete')).toBeVisible()
  await change(/Mathematics from zero/)
  await expect(page.getByText('0 of 23 steps complete')).toBeVisible()
  await expect(page.getByLabel('Include extended')).toBeChecked()
  await change(/Computer science from zero/)
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Writing an algorithm' })).toBeVisible()
  await expect(page.getByText('1 of 75 steps complete')).toBeVisible()
  await page.getByLabel('Include extended').check()
  await expect(page.getByText('1 of 105 steps complete')).toBeVisible()
  await button('Full course').click()
  await page
    .getByRole('dialog')
    .getByRole('button', { name: /Bits and data/ })
    .click()
  await button('Connect tutor').click()
  await expect(page.getByRole('dialog')).toContainText(
    '"course_id":"computer-science","target":"representation","extended":true',
  )
})

test('CS levels open an interactive search trace and local diagrams', async ({ page }) => {
  await page.goto('/?course=computer-science#map')
  await expect(page.getByRole('heading', { name: 'Computer science from zero' })).toBeVisible()
  const table = page.getByRole('table', { name: 'Level progress' })
  const pick = async (subject, title) => {
    await table.getByRole('button', { name: subject, exact: true }).click()
    await table.getByRole('button', { name: title, exact: true }).click()
  }
  await expect(table.locator('.levelRow')).toHaveCount(15)
  await pick('Searching and sorting', 'Binary search')
  const trace = page.getByRole('group', { name: 'Step through the example' })
  const current = trace.locator('[aria-current]')
  await expect(current).toHaveText('7')
  await trace.getByRole('button', { name: 'Next' }).click()
  await expect(current).toHaveText('9')
  await trace.getByRole('button', { name: 'Next' }).click()
  await expect(current).toHaveText('11')
  await expect(trace.getByRole('button', { name: 'Next' })).toBeDisabled()
  await trace.getByRole('button', { name: 'Back' }).click()
  await trace.getByRole('button', { name: 'Reset' }).click()
  await expect(current).toHaveText('7')
  await expect(page.getByText('0 of 75 steps complete')).toBeVisible()
  await page.getByRole('button', { name: 'Levels', exact: true }).click()
  await pick('Project · Build a study planner', 'Run and test the planner')
  const diagram = page.getByRole('img', { name: /Bits comes before Numbers/ })
  await expect(diagram).toBeVisible()
  await expect.poll(() => diagram.evaluate((el) => el.naturalWidth)).toBeGreaterThan(0)
  await expect(trace).toContainText('1 of 5')
  await expect(
    page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
  ).resolves.toBe(true)
})

test('back and forward keep the visible course in sync with the address', async ({ page }) => {
  await page.goto('/?course=computer-science')
  await expect(page.getByText('0 of 75 steps complete')).toBeVisible()
  await page.getByRole('button', { name: 'Levels', exact: true }).click()
  await page.getByRole('button', { name: 'Courses' }).click()
  await page
    .getByRole('dialog')
    .getByRole('button', { name: /Mathematics from zero/ })
    .click()
  await expect(page.getByText('0 of 96 steps complete')).toBeVisible()
  await page.goBack()
  await expect(page.getByText('0 of 75 steps complete')).toBeVisible()
  await page.goForward()
  await expect(page.getByText('0 of 96 steps complete')).toBeVisible()
})
