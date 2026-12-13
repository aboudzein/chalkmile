# Adding a course

Add one JSON file in courses/. The filename must equal the stable course ID plus .json. The site and MCP server share the same compiled catalog. No database migration or new UI is needed. For example, save the following as courses/writing.json.

```json
{
  "id": "writing",
  "title": "Writing clearly",
  "version": "1",
  "description": "Practice one edit at a time.",
  "chapters": {
    "basics": { "title": "Sentences", "goal": "Identify actions.", "level": "required" }
  },
  "lessons": {
    "verbs": {
      "chapter": "basics",
      "title": "Action verbs",
      "level": "required",
      "goal": "Identify what someone does.",
      "prerequisites": [],
      "question": "In 'Maya sings', which word describes the action?",
      "answer": "Sings. It tells us what Maya does."
    },
    "rewrite": {
      "title": "Find the actor",
      "level": "challenge",
      "goal": "Make responsibility clear.",
      "prerequisites": ["verbs"],
      "question": "Rewrite 'The test was run by Maya' in active voice.",
      "answer": "Maya ran the test."
    }
  }
}
```

1. Keep IDs stable across releases. Change version when content changes. Events retain the version at practice time. Changing an ID creates a new progress record.
2. List prerequisites before dependents in the JSON object. Use nonnumeric IDs to preserve order. Every required or extended lesson belongs to a chapter of the same level. Extended lessons may build on earlier required lessons. Required lessons and challenges must never require extended lessons.
3. A challenge provides a selectable path through its prerequisites. Set its optional additionalPath array to include further study on that path. Add an optional HTTPS url for the source and sections with url, goal, required and extended lesson ID arrays. See the mathematics file.
4. Run `npm test`, `npm run check:mcp` and `npm run build`. Preview the new path, check one rating, and confirm the prerequisites.
5. Submit only original or appropriately licensed material. Keep all user data, private URLs, secrets and local backups out of commits.

Maintainers should publish both the website and the Edge Function after changing a course. The generated catalog is ignored by Git. Use `npm run deploy:mcp` to regenerate it before deploying.
