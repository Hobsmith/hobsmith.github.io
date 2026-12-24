---
type: PlanningItem
id: PI-HS-028
name: "A page: extend it"
status: done
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-024]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**", "design/system.md"]
acceptance:
- id: A1
  text: "A page shows how Hobsmith is extended from outside, and somebody who wants to connect their own tool can say afterwards which of the ways is theirs and what they have to write"
- id: A2
  text: "It shows three that exist, each with its real file or its real lines: a check, a step that decides with its answers, and the plugin that puts this site online"
- id: A3
  text: "A table or figure has all the ways, from the smallest to the largest, and says that only a new coding agent needs a change in the code"
- id: A4
  text: "It says what runs as the user and what confines a plugin, where the reader needs it"
- id: A5
  text: "The page Configuration and the page How it works lead to it; it has no entry in the navigation, which is full, and it links to the manual instead of repeating it"
evidence:
- commit: 49de91447607
- criterion:
  - A1
  - A2
  - A3
  - A4
  - A5
  path: repo:site/content/extending.md
- criterion:
  - A2
  - A3
  path: repo:site/static/style.css
- criterion: A3
  path: repo:design/system.md
- criterion: A5
  path: repo:site/content/skills.md
- criterion: A5
  path: repo:site/content/how-it-works.md
---

The owner on 24 December 2026: "We also need to document the extension mechanisms of hobsmith". The facts and the three examples are in `material/extending.md`; the reference is `material/extending-manual.md`.

Begin with what one would like to connect, and not with the names of the mechanisms. The three examples carry the page: set each as the file that it is, with a remark or two, as the page Configuration does with its skill. Then the whole list, for whoever looks for something else.

**Note of claude, 2026-12-24:** Beside your page: /skills/ says at two places that something comes 'with the first release after 0.2.2'. That is 0.3.0, and it is out: take these half sentences away.
