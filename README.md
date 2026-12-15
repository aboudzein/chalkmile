# Chalkmile

[Open Chalkmile](https://chalkmile.wiki/) · [Course files](courses) · [Add a course](CONTRIBUTING.md)

Take a company request into the AI you already use. Build, test and discuss the hard parts there. Chalkmile supplies the story, shows the evidence behind each skill and remembers where the conversation stopped. The site uses static Astro pages, Supabase Postgres and a remote MCP Edge Function. No model API key is required.

## Meet Evan

[Play It Twice](https://chalkmile.wiki/prologue/) introduces Evan, the engineer you play across assignments. Watch the prologue or go directly to [Case 01](https://chalkmile.wiki/assignments/northstar/). Both have English captions and a transcript.

## The Last Bus

Five nights after a flood, Nadia and her two children are waiting for the last bus. Northstar AI has drafted a confident reply. Maya, their caseworker, stops just before sending it and calls you. What can she tell Nadia right now? Why was the AI so sure?

Open the home page or `/assignments/northstar/`. Watch both opening films, jump to **On Call** or read the transcript. In **The Last Bus**, Nadia needs an answer before she wakes her daughter. In **On Call**, you play Evan, the engineer whose team built the search tool every desk uses. Continue the call with Maya in your own AI, or ask Nadia, Lea or Mark a question. The second episode includes a short follow-up film. Watching a film leaves the journal and simulated pay unchanged. The [editable animation and sound](film/the-last-bus/README.md) are included.

- **Start in your AI → Any chat** copies the brief, facilitator guidance and relevant notes. The full text includes later developments, so reviewing it may spoil the story. Ask your AI for a **Chalkmile recap** when you pause. Paste the recap into **Bring back a recap**, review the proposed notes and save. Say “recap saved” in the same conversation or use a fresh resume prompt in another chat.
- **Connect AI → Connected agent** copies a setup prompt for an MCP client. The agent can read the current message and earlier material, request a relevant teaching example and save a decision or an open question. It can continue without sending you back to the browser.
- **Simulated pay** opens a fictional payslip. Each of the five issues has a fixed reward. Resolving an issue unlocks the next episode and adds one payment. Pausing, rereading, retrying a save or opening the sample never creates a payment. The salary has no cash value.
- **Knowledge** connects a question to a relevant mathematical or computing idea. **Mastery** distinguishes use, understanding, diagnosis and design with observations from the learner’s work. These records are separate from course completion. You can download your journal as text.
- **Preview a learner’s journey** opens Nora’s fictional, read-only example. Use `?example=nora&view=mastery` for evidence by skill or episode and `?example=nora&view=pay` for her payslip. The example never adds notes to your own record.

## Independent courses

Open **Knowledge → Reference courses** or use `/?course=mathematics` and `/?course=computer-science`. Use **Courses** to switch between programs. Each course remembers its own subject, extension setting and progress.

| Course | Subjects | Core | Extended |
| --- | ---: | ---: | ---: |
| [Mathematics from zero](courses/mathematics.json) | 15 | 96 | 56 |
| [Computer science from zero](courses/computer-science.json) | 15 | 75 | 30 |

Start with **Full course** or select a subject such as Geometry or Searching and sorting. A subject path includes its prerequisites. Enable **Include extended** for deeper study. Each lesson counts once across paths.

Computer science uses pseudocode you can trace on paper. Start with inputs and outputs, then explore how data is represented, how programs run and how to choose algorithms. In **Step through the example**, predict what changes before selecting **Next**. Finish by designing and testing a study planner. No programming tools are needed.

- Open **Levels** to see your progress by topic. Select a topic to see all its lessons or use the arrow to jump to the next unfinished lesson. The highlighted row shows where to resume.
- **Step by step** walks through a worked example. **Try it** gives immediate feedback without recording an attempt. Use **Jump to practice** to go straight to the separate quick check.
- Guest progress stays in the current browser. Sign in before starting to sync work between devices. Guest data stays separate.
- A browser self-check records your own judgment. Your scratch answer is never uploaded. Your optional note is saved and visible to connected tutors.
- A tutor submits guided, incorrect or independent attempts. Two consecutive independent successes on the same lesson earn completion. A guided or incorrect attempt breaks the streak. Reopen a completed lesson to start again. The tutor judges correctness. This is a practice record, not a proctored credential.
- The activity view shows the last 50 events. A tutor can retrieve the last eight and the latest note for each lesson. Store only learning feedback you want to share.
- The hosted preview uses Supabase's default email provider. Confirmation emails are restricted to project team addresses until a custom SMTP service is configured. Guest study is public.

## Connect a tutor for a course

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
| list_assignments, get_assignment | Discover a brief or resume the current company message |
| get_assignment_concept | Get a relevant example from an existing course |
| record_assignment | Save an observed decision or a paused conversation with its next question |
| list_courses, get_curriculum | Discover courses, lessons and prerequisites |
| get_learning_context, get_progress | Resume using recent feedback and see progress by subject |
| get_lesson, get_next_exercise | Obtain a teaching reference or a practice question |
| start_session, submit_attempt, end_session | Log lesson activity, attempts and a handoff summary |

For assignments, pass the `id` returned by `list_assignments` as `assignment_id`. The Last Bus uses `northstar-last-bus`. Send the current `version` and `revision` from `get_assignment` and one entry for the current message. An identical retry is safe. For a conflicting revision, read the journal again before saving. A saved pause keeps the same message open. The coaching response includes the current episode, characters, a compact evidence diagram, earned achievements and simulated pay. Pay is derived from the saved position. Omit pay fields from recaps.

For course attempts, use a new UUID for each write. Reuse the same UUID and payload on network retries. The client can use the ID from get_next_exercise. The course IDs are `mathematics` and `computer-science`. For a focused path use a chapter key from `get_curriculum`, for example `{"course_id":"mathematics","target":"geometry","extended":false}`. Use `{"course_id":"computer-science","target":"search","extended":false}` for searching and sorting. Omit the target for the full course. The same lesson IDs work in every path. Tutor clients must support Streamable HTTP, OAuth and the authorization server’s client registration flow.

## Develop

Use Node 24 and npm. A clean checkout runs without credentials in guest mode.

```sh
npm ci
npm test
npm run check:mcp
npm run dev
```

When the two public Supabase settings are empty, `npm run dev` offers an assignment-only MCP connection on the loopback interface. Keep the server running and use a trusted agent on the same device. Each browser profile gets a private URL that grants access to its local journal. Do not share the URL or setup prompt. Notes are stored in `~/.local/share/chalkmile/preview/` outside the site. Set `CHALKMILE_PREVIEW_DIR` to change the storage directory. Clearing browser data removes your browser’s reference to those notes. Static guest builds instead use browser storage and the regular chat recap. The local MCP transport is excluded from the static output.

To run Supabase locally, use a local Docker daemon and `npx supabase start`. Copy `.env.example` to `.env.local` and populate the two public values from `npx supabase status`. Start the site on http://localhost:4321 and run `npx supabase functions serve learn` in another terminal. Use the local mail inbox for confirmations. For hosted setup and the domain checklist see [Supabase deployment](supabase/README.md).

## Hosting the films

The site loads MP4s from [Chalkmile’s media project](https://chalkmile-media.pages.dev/films/play-it-twice.mp4) when you choose to play them. The artwork, caption tracks and transcripts are part of the static build. Video files stay out of Git. During development, a [local render](film/the-last-bus/README.md#render-locally) in `public/films/` takes precedence after restarting the dev server.

To serve different copies, set `PUBLIC_FILM_BASE` to the public MP4 directory, such as `https://media.example.org/films`. To host videos alongside a static build, put the files in `public/films/` before building and set the variable to `/films` or the equivalent path under your site. Only use public URLs here.

For the R2 setup, upload the five MP4s with their original names under `films/` in a private bucket. Deploy the contents of [media](media/) as a separate Cloudflare Pages project. Bind the bucket as `FILMS` in production and redeploy the media project to activate changes. The [handler](media/_worker.js) only reads the listed films. It supports seeking, metadata and cache validation. Add each new published cut there explicitly. Keep bucket credentials out of the website.

## Privacy and limits

The course catalog and the fictional assignment content are public. Signed-in reads use row-level security. An authenticated database function records course work. Assignment notes use an append-only table with a user ID derived from auth.uid(). No tutor tool accepts another learner's ID or arbitrary SQL. The course schema is enforced at build time and tool inputs are checked in the Edge Function. Learners control their own records and can submit their own ratings. Do not use this for high-stakes grading. The Supabase project administrator can access hosted data. Connected clients can read and update progress for the account you authorize. Revoke them under **Account**. Previously issued access tokens may continue until expiry.

## License

The original code and course materials are available under either [MIT](LICENSE-MIT) or [Apache 2.0](LICENSE-APACHE). Third-party fonts are distributed with their own licenses in public/. Linked notes remain under their authors’ terms.
