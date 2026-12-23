---
type: PlanningItem
id: PI-HS-014
name: "The pages say where the code is"
status: todo
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-013]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**"]
acceptance:
- id: A1
  text: "No page and no fact says that the code comes later; the start page links to https://github.com/Hobsmith/hobsmith and says in a sentence or two how to install it"
- id: A2
  text: "How to take part, on the page About, names the repository of the code too"
- id: A3
  text: "The look, the order and everything else are as they were"
---

The code of Hobsmith is public since the evening of 23 December 2026 (`material/brief.md`, near its top). The start page still says that it comes later, under "What you can do now", with the facts F-116 and F-119. Replace those facts by ones that are true now, with their quotes from the brief, and mend that section and what else depends on it. It is a small change: the first screen, the figure of the two loops and the other sections stay word for word. The page for getting started is an item of its own and is not linked to yet.
