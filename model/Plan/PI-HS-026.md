---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at site/templates/base.html:31 is closed, or the note says why it stays
- id: A2
  text: The finding at design/system.md:107 is closed, or the note says why it stays
- id: A3
  text: The finding at site/content/specimen.md:4 is closed, or the note says why it stays
id: PI-HS-026
itemType: task
metadata:
- kind: page
  type: Hobsmith::WorkItem
  writes:
  - site/templates/**
  - site/static/**
  - site/zola.toml
  - design/system.md
  - facts/**
name: Close the open findings of the review of PI-HS-023
parent: PI-HS-001
status: done
evidence:
- commit: b28938032589
- criterion: A1
  path: repo:site/templates/base.html
- criterion: A1
  path: repo:site/static/style.css
- criterion:
  - A1
  - A2
  - A3
  path: repo:design/system.md
- criterion: A3
  path: repo:site/content/specimen.md
---

The review of PI-HS-023 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] site/templates/base.html:31: The 46-character threshold and the 3-per-gap count are tied to the present names and a 390 px phone. A narrower phone (360) or a larger system font could leave the present entry cut at the edge. Because: The row still scrolls and focus scrolls natively, so nothing is hidden, but 'always wholly in sight' is only true at about 390 px. Check: Shoot Configuration and The graph as the present page at 360 px once the pages exist.
- [minor] design/system.md:107: The Navigation bullet has become one very long item with an over-long line, and the footer sentence is glued to the end of the nav rule. Because: The footer rule is hard to find. Move it to its own bullet. Check: Read the Navigation bullet in design/system.md.
- [minor] site/content/specimen.md:4: The specimen page has weight 99 and no nav, so it stays out of the row. This is correct, but the design's eight-entry order does not mention it. Because: A later reader might wonder if it is a ninth entry. Check: One clause in design/system.md.

Follow-up of the review of PI-HS-023, by Hobsmith's workflow.

