---
type: PlanningItem
id: PI-HS-021
name: "A page: what was sent back"
status: done
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-019]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**", "design/system.md"]
acceptance:
- id: A1
  text: "A page `sent-back.md` in the navigation shows three or four real cases of material/sentback/README.md: what was made, what the reviewer said in its own words, shortened but not changed, and what became of it"
- id: A2
  text: "The case of the ten tests comes first; the case of the figure has both pictures and says that a sketch came from outside"
- id: A3
  text: "It says that the one who judges is a session that did not write, and that a review does not find everything; it names no model"
- id: A4
  text: "The start page leads to it from the section No result counts because an agent says so"
evidence:
- commit: b71bb43c658a
- criterion:
  - A1
  - A2
  - A3
  path: repo:site/content/sent-back.md
- criterion: A1
  path: repo:site/templates/base.html
- criterion: A2
  path: repo:site/static/img/sent-back-figure-before.png
- criterion: A2
  path: repo:site/static/img/sent-back-figure-after.png
- criterion: A4
  path: repo:site/content/_index.md
---

Nobody else shows this: the work that did not pass. It is the proof for the red loop, and the page that a visitor tells a colleague about. The owner agreed to it on 24 December 2026.

Each case is short: a heading that says what was wrong in plain words, what stood there, one or two sentences of the finding as a quotation, and the outcome. The line in the margin has its loop at every case. The pictures go into `site/static/img/` as they are, light, in a frame that also suits the dark page, with a text for those who do not see them. Link each case to its record in the repository of this site, once `record/` has it.
