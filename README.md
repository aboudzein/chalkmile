# Chalkmile

[Open Chalkmile](https://chalkmile.wiki/) · [Course files](courses) · [Add a course](CONTRIBUTING.md)

Bring your own tutor. Practice in the browser or in an MCP client and keep a shared record of what you learned. Chalkmile runs a static Astro site, a Supabase Postgres database and a remote MCP Edge Function. There are no model API keys to configure.

## Study

Start at **Full course** or choose a specific note to see only that path. Mathematics from zero includes 73 required lessons, 15 applied challenges based on [Craftnotes](https://craftnotes.dev/), and 25 optional extensions. A step counts once across paths. Enable extended study to include deeper derivations.

- Guest progress stays in the current browser. Sign in before starting to sync work between devices. Guest data stays separate.
- A browser self-check records your own judgment. Your scratch answer is never uploaded. Your optional note is saved and visible to connected tutors.
- A tutor submits guided, incorrect or independent attempts. Two consecutive independent successes on the same lesson earn completion. A guided or incorrect attempt breaks the streak. Reopen a completed lesson to start again. The tutor judges correctness. This is a practice record, not a proctored credential.
- The activity view shows the last 50 events. A tutor can retrieve the last eight and the latest note for each lesson. Store only learning feedback you want to share.
- The hosted preview uses Supabase's default email provider. Confirmation emails are restricted to project team addresses until a custom SMTP service is configured. Guest study is public.

## Connect an AI tutor

Choose **Connect tutor** → **Copy setup prompt**. Paste it into your AI app. It asks the agent to set up Chalkmile, verify access and teach the selected lesson. If the agent cannot change its own settings, it will guide you through setup. Sign in to the same Chalkmile account when prompted. Only approve a connection you recognize. You can review the prompt before copying and revoke access under **Account**.

### Manual setup for developers

For Claude Code, run the following and then use `/mcp` to authenticate.

```sh
claude mcp add --transport http --scope user chalkmile https://tjywjnkpkvecroozpfyj.supabase.co/functions/v1/learn
```

For Codex, run the following.

```sh
codex mcp add chalkmile --url https://tjywjnkpkvecroozpfyj.supabase.co/functions/v1/learn
codex mcp login chalkmile
```

Try this in a new chat.

> Use Chalkmile to resume mathematics. Get my learning context first. Teach one idea and ask one question at a time. Record my actual attempts and whether I needed help. Give me a new application problem before marking my second success. Save a brief summary before we stop.

| Tools | Purpose |
| --- | --- |
| list_courses, get_curriculum | Discover courses, lessons and prerequisites |
| get_learning_context, get_progress | Resume using recent feedback and inspect challenge readiness |
| get_lesson, get_next_exercise | Obtain a teaching reference or a practice question |
| start_session, submit_attempt, end_session | Log lesson activity, attempts and a handoff summary |

Use a new UUID for each write. Reuse the same UUID and payload on network retries. The client can use the ID from get_next_exercise. The course ID for the included course is `mathematics`. For shorter paths pass a challenge ID such as `bunyan/wake` as the target, and select extended study with `extended: true`. Tutor clients must support Streamable HTTP, OAuth and the authorization server’s client registration flow.

## Develop

Use Node 24 and npm. A clean checkout runs without credentials in guest mode.

```sh
npm ci
npm test
npm run check:mcp
npm run dev
```

To run Supabase locally, use a local Docker daemon and `npx supabase start`. Copy `.env.example` to `.env.local` and populate the two public values from `npx supabase status`. Start the site on http://localhost:4321 and run `npx supabase functions serve learn` in another terminal. Use the local mail inbox for confirmations. For hosted setup and the domain checklist see [Supabase deployment](supabase/README.md).

## Privacy and limits

The course catalog is public. Signed-in reads use row-level security, writes use an authenticated database function that derives the learner from auth.uid(). No tutor tool accepts another learner's ID or arbitrary SQL. The course schema is enforced at build time and tool inputs are checked in the Edge Function. Learners control their own records and can submit their own ratings. Do not use this for high-stakes grading. The Supabase project administrator can access hosted data. Connected clients can read and update progress for the account you authorize. Revoke them under **Account**. Previously issued access tokens may continue until expiry.

## License

The original code and course materials are available under either [MIT](LICENSE-MIT) or [Apache 2.0](LICENSE-APACHE). Third-party fonts are distributed with their own licenses in public/. Linked notes remain under their authors’ terms.
