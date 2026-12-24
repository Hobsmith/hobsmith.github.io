---
type: PlanningItem
id: PI-HS-038
name: "About: who allows a publication"
status: done
itemType: task
parent: PI-HS-001
priority: urgent
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "facts/**"]
acceptance:
- id: A1
  text: "About does not say that a person wrote the brief or that a person decides what is published"
- id: A2
  text: "About says that a person said what the site is for and how it should be, that nothing goes online from the workflow by itself, and that each publication waits until the owner allows it or an agent does so on their behalf"
- id: A3
  text: "No model or vendor is named for it"
- id: A4
  text: "No other page says otherwise, and nothing else is changed"
evidence:
- commit: 0edc71c01b49
- criterion:
  - A1
  - A2
  - A3
  path: repo:site/content/about.md
- criterion: A2
  path: repo:facts/facts.toml
- criterion: A4
  path: repo:site/content/extending.md
- criterion: A4
  path: repo:site/content/graph.md
---

`site/content/about.md` says that a person wrote the brief "and decides what is published". That is not so: the brief was written down by an agent from what the owner said, and publications are allowed by an agent on the owner's behalf. The site claims nothing false, least of all on the page that tells how it was made. `material/state.md`, `material/brief.md` and the facts F-061 and F-094 are corrected already; the paragraph on the page is left. Two or three plain sentences are enough, with the link to the brief kept.
