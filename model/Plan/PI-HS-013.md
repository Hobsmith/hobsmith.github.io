---
type: PlanningItem
id: PI-HS-013
name: "The start page, read by those who had not read it yet"
status: done
itemType: task
parent: PI-HS-001
priority: high
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/_index.md", "site/templates/**", "site/static/**", "facts/**"]
acceptance:
- id: A1
  text: "Every statement of the start page holds against its fact, and a stranger understands in a minute what Hobsmith is and what they can do now"
- id: A2
  text: "The look, the order and the figure of the two loops are as they were"
evidence:
- commit: bb9ce160ceaa
- criterion:
  - A1
  - A2
  path: repo:site/content/_index.md
- criterion: A1
  path: repo:hobsmith/checks/pages.py
- criterion: A2
  path: repo:hobsmith/checks/look.py
---

The start page went online on 23 December 2026 at the owner's word, before the fact checker, the newcomer and the chief editor had read it. The writer reads it once with their eyes, against `strategy/` and `facts/`, and mends only what is wrong, unclear or longer than it has to be; a sentence that is good stays. If nothing has to be changed, say so.
