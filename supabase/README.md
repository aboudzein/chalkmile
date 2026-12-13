# Hosting Chalkmile

Use a dedicated Supabase project with Auth, Postgres, Data API, Realtime and Edge Functions. The repository's config.jsonc targets local development. Do not push the localhost settings to production.

1. Run `npm ci`, `npx supabase login`, `npx supabase link --project-ref YOUR_REF` and `npx supabase db push` after checking the target and migrations.
2. In Supabase Auth, configure the site URL to the frontend origin plus any subpath, without the trailing slash. Allow the exact frontend URL ending in a slash for email redirects. Enable email/password authentication and confirmation. Set up [custom SMTP](https://supabase.com/docs/guides/auth/auth-smtp) for delivery outside your project team.
3. Enable [OAuth Server](https://supabase.com/docs/guides/auth/oauth-server/mcp-authentication) and dynamic client registration. Set the authorization path to `/oauth/consent/`. The deployed consent page uses the authenticated user's session to approve or deny a specific request.
4. Deploy with `npm run deploy:mcp`. Gateway JWT checks are disabled **only for learn** to allow OAuth discovery. The function wraps all tools in user authentication. An unauthenticated POST must return 401 with WWW-Authenticate. GET the endpoint with /oauth-protected-resource appended to check metadata.
5. Provide PUBLIC_SUPABASE_URL and PUBLIC_SUPABASE_KEY as GitHub Actions repository variables, using only the project URL and publishable key. Set PUBLIC_TEAM_ONLY=true when using the default mail provider. Never put service credentials in the site, the repository or build variables. Enable Pages with GitHub Actions. Set BASE_PATH to your repository path with a leading slash. It defaults to /chalkmile. Push main or dispatch the Pages workflow.
6. Test sign-in and consent. Start with list_courses, submit one attempt twice with the same UUID and payload, and confirm a single event. Check that a second account sees no records from the first.

## Switching to a custom domain

Verify ownership in GitHub first. Configure DNS and Pages using [GitHub’s instructions](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site). Switch BASE_PATH to / and rebuild. Update the Supabase Auth site URL and exact redirect allow list. Confirm HTTPS and test the consent route again. The MCP endpoint can stay on the Supabase origin. Browser storage is per origin, so account-based records carry over and guest data stays at the old origin.
