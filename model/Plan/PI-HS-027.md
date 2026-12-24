---
type: PlanningItem
id: PI-HS-027
name: "The graph: where the work items come from"
status: done
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-025]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**", "design/system.md"]
acceptance:
- id: A1
  text: "The page The graph has a section that shows where work items come from: written by you, planned from a goal, found by a query, by a scout, left by a review; and which of these need no agent"
- id: A2
  text: "It says what a program refuses in a plan before anybody judges it, and that nothing starts before the plan is approved, by you or by the workflow"
- id: A3
  text: "It tells the plan of this site as it happened: one goal, sent back, once refused by the program in its own words, then eight items; short, and as a case, not as an apology"
- id: A4
  text: "The page is not longer than before by more than a screen and a half on a computer, and says nothing twice that How it works says"
evidence:
- commit: 2cdacf71ac61
- criterion:
  - A1
  - A2
  - A3
  - A4
  path: repo:site/content/graph.md
- criterion: A1
  path: repo:site/static/style.css
- criterion: A4
  path: repo:hobsmith/checks/shoot.py
---

The owner on 24 December 2026: "About the graph, we should also write about how planning items get created". The facts and the case are in `material/planning.md`.

The thought of the section: the work goes along the graph, and much of the work comes out of it. It belongs beside "The path: what comes next", which says in what order the items are taken; this says how they get there.

Look for the form that lets one see it at a glance. The ways could be a table of three columns, or drawn as what they are: several springs that run into one line, on which the program and the review stand before the first item. If it is a drawing, it belongs to the figure that the page has, in the same hand; and the case of this site can stand in it in place of made-up names.
