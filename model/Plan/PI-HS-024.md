---
type: PlanningItem
id: PI-HS-024
name: "A page: how you tell it to work"
status: done
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-018]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**", "design/system.md"]
acceptance:
- id: A1
  text: "A page with its own place in the navigation shows that how a team works is a folder of text files here, and somebody who has never written a skill can say afterwards what is in one and how an agent gets it"
- id: A2
  text: "It takes a real skill of this site apart: the head that a program reads, the four parts that an agent reads, and a lesson that was kept, each said in a few words beside the place it stands at"
- id: A3
  text: "It has one figure of how a brief is put together from the template, the skills that fit and what has happened so far; one sees that the same step gets another brief after it was sent back"
- id: A4
  text: "What is said of templates and of skills is exact: conditions work in both, placeholders only in templates"
- id: A5
  text: "It says that no agent can change these files by itself, how a lesson gets in all the same, and that a set to begin with is there"
- id: A6
  text: "It is no second manual: it links to it, and lists no key for its own sake"
evidence:
- commit: 376328e0b128
- criterion:
  - A1
  - A2
  - A3
  - A4
  - A5
  - A6
  path: repo:site/content/skills.md
- criterion:
  - A2
  - A3
  path: repo:design/system.md
- criterion:
  - A4
  - A5
  path: repo:facts/facts.toml
---

The owner on 24 December 2026: "We should have another page that talks about the config system, especially how the skills can be templates and also structured". The facts and the examples are in `material/configuration.md`.

The heart of the page is the skill, taken apart. Take a short one, such as `voice.md` or `reading-as-a-newcomer.md`, and set it as the file that it is, with the remarks in the margin or between the parts, so that one reads the file and not a text about it. On a phone the remarks stand between the parts.

Then the brief: the one drawing of the page. Then what the owner may like best to hear: it learns, and only what a reviewer has kept.

"How it works" has the workflow already; this page does not tell it again and links there.
