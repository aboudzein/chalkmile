# Adding a course

Add one JSON file in courses/. The filename must equal the stable course ID plus .json. The site and MCP server share the same compiled catalog. No database migration or new UI is needed. For example, save the following as courses/writing.json.

```json
{
  "id": "writing",
  "title": "Writing clearly",
  "version": "1",
  "description": "Practice one edit at a time.",
  "chapters": {
    "basics": { "title": "Sentences", "goal": "Identify actions." }
  },
  "lessons": {
    "verbs": {
      "chapter": "basics",
      "title": "Action verbs",
      "level": "required",
      "goal": "Identify what someone does.",
      "prerequisites": [],
      "guide": {
        "steps": [
          { "title": "Find the actor", "body": "In ‘The dog runs’, the dog does something." },
          { "title": "Name the action", "body": "Ask what the dog does.", "example": "The dog runs. The action is ‘runs’." }
        ],
        "checkpoint": {
          "question": "Which word describes an action in ‘Ana reads’?",
          "choices": ["Ana", "reads"],
          "correct": 1,
          "explanation": "Ana is the person. Reading is what she does."
        }
      },
      "question": "In 'Maya sings', which word describes the action?",
      "answer": "Sings. It tells us what Maya does."
    },
    "rewrite": {
      "title": "Find the actor",
      "chapter": "basics",
      "level": "extended",
      "goal": "Make responsibility clear.",
      "prerequisites": ["verbs"],
      "question": "Rewrite 'The test was run by Maya' in active voice.",
      "answer": "Maya ran the test."
    }
  }
}
```

Each optional `guide` needs at least two steps and a checkpoint. Write an example with different inputs from the final question so learners can practice independently. The checkpoint uses a zero-based `correct` index and shows the explanation after a choice. To illustrate a step, put an SVG in `public/figures/` and add `"figure": {"file": "unit-circle", "alt": "A circle of radius one centered at the origin."}` to the step, omitting the extension. Each chapter is a subject that appears in the Levels table. Each subject needs at least one core lesson.

For a changing example, add an optional `trace` to the guide. Give at least two frames. The zero-based `active` index highlights the relevant cell. Explain each frame in words so the learner can follow without color. Moving through frames does not change progress.

```json
"trace": [
  { "cells": ["2", "+ 3"], "active": 0, "caption": "Start at two. Predict the result." },
  { "cells": ["2", "5"], "active": 1, "caption": "Add three to get five." }
]
```

Preview a course at `/?course=computer-science` or its levels at `/?course=computer-science#map`, substituting its ID.

1. Keep IDs stable across releases. Change version when content changes. Events retain the version at practice time. Changing an ID creates a new progress record.
2. List prerequisites before dependents in the JSON object. Use nonnumeric IDs to preserve order. Every lesson belongs to a chapter. Core lessons (`required`) can depend only on earlier core lessons. Optional lessons (`extended`) can use either type.
3. Keep chapter IDs stable. A subject path includes every eligible lesson in the chosen chapter plus all of their prerequisites. The same path is available to tutors by passing the chapter ID as `target`. Keep lessons together by chapter in study order.
4. Run `npm test`, `npm run check:mcp` and `npm run build`. Preview the new path, check one rating, and confirm the prerequisites.
5. Submit only original or appropriately licensed material. Keep all user data, private URLs, secrets and local backups out of commits.

Maintainers should publish both the website and the Edge Function after changing a course. The generated catalog is ignored by Git. Use `npm run deploy:mcp` to regenerate it before deploying.

## Writing an assignment

Use [Northstar](supabase/functions/learn/assignments/northstar.mjs) as a worked example. The current release has one assignment. Its narrative, progression rules and course links are shared by the browser and the MCP service.

1. Begin with a specific cost to a person. Give a company contact, evidence and constraints that leave multiple approaches open. Write down what the contact actually knows if the learner asks follow-up questions.
2. Let the learner use their AI for implementation. Write later messages that challenge an assumption and require a decision. Label fictional traces and samples. Never claim an unobserved failure in the learner’s work.
3. Keep the mentor’s private notes separate from the message. Specify what evidence is enough to continue, how a good alternative could work and what new fact might change the recommendation. Model a pause as an open question.
4. In [journal.mjs](supabase/functions/learn/assignments/journal.mjs), connect each skill to a stable lesson and a question it helps answer. Keep prerequisites optional. Never award course credit for assignment work.
5. Preserve stable message and skill IDs for saved journals. A change to the version, order, or meaning of stored entries needs a compatible reader or an explicit migration. The current database bounds each recap at five entries.
6. Keep the [sample conversation](src/assignments/example.mjs) fictional and isolated. Exercise both handoff modes, an interrupted session, duplicate writes and a second learner profile. The old workshop is mounted only by the browser test server.

Each message has an `episode` with a title, a concrete goal, an achievement for resolving the issue and a fixed amount of fictional pay in whole euros. Give the next character a line connecting the new issue to the last decision. Before changing amounts, account for existing journals. Their earnings are calculated from the episode schedule and the number of resolved issues. A pause may carry evidence without changing pay.

Keep shared quantities and chat diagrams in [facts.mjs](supabase/functions/learn/assignments/facts.mjs). Link the illustrated evidence to the appropriate case file. These are company examples. Building, testing and interviewing characters happen in the learner’s own AI.

If a new story replaces a different scenario at the same URL, give it a distinct assignment ID. Existing learners’ decisions and earnings belong to the story they played. Check the [film sources](film/the-last-bus/README.md) when changing a line or a record shown on screen. Keep the critical evidence in the case files so learners can skip playback.
