---
type: PlanningItem
id: PI-HS-023
name: "The navigation holds what is coming"
status: done
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-020]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/templates/**", "site/static/**", "site/zola.toml", "design/system.md", "facts/**"]
acceptance:
- id: A1
  text: "With eight entries the navigation is one quiet row on a computer, and on a phone it takes no more room than now and hides none of them"
- id: A2
  text: "It works without a script, with the keyboard and with a screen reader, and shows where one is"
questions:
  - id: Q1
    text: 'To the owner: the design takes these names and this order for the coming pages: Getting started (weight 15), How it works, The graph, Configuration (35), The run, Sent back (42), Questions (45), About. Is ''Configuration'' the name you want for the page on the configuration, and should Getting started come first?'
    status: open
evidence:
- commit: 150660d9757a
- criterion:
  - A1
  - A2
  path: repo:site/static/style.css
- criterion:
  - A1
  - A2
  path: repo:site/templates/base.html
- criterion: A1
  path: repo:design/system.md
---

With "Getting started" the navigation breaks into a second row on a phone, and "The graph", a page on the configuration, "Questions" and "Sent back" are still to come. That pushes the first screen down on every page. Find the form for eight entries before they are there: try it with all of them, among others a row that scrolls sideways with the present entry in sight, or shorter names. The names that the owner chose stay ("The graph").
