---
type: PlanningItem
id: PI-HS-025
name: "The graph: the paragraph on what is not claimed"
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
  text: "The page The graph says what is not claimed (no qualification, nothing certified or safe because of it, people judge whether a trace is enough) and nothing of how far Hobsmith's own model is approved or linked"
- id: A2
  text: "Nothing else on the page is changed, and no other page says such numbers of Hobsmith's own model"
evidence:
- commit: f55d9de09b26
- criterion:
  - A1
  - A2
  path: repo:site/content/graph.md
- criterion: A2
  path: repo:facts/facts.toml
---

In `site/content/graph.md`, near the end, take out the sentences from "Hobsmith's own model is no such record yet." to "the rest is still to be reviewed." with their facts, if no other page uses them. The two sentences before them stay word for word.

Why: the brief, "Confident and true": we list no weaknesses of our own accord; and these numbers are out of date within hours. What could mislead a reader about safety stays, and it does stand in the two sentences before.

This is a small change. The designer has nothing to do for it.
