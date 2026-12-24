---
type: PlanningItem
id: PI-HS-030
name: "The start page: a short word beside the button"
status: done
itemType: task
parent: PI-HS-001
priority: urgent
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/_index.md", "site/static/style.css", "site/static/copy.js", "facts/**"]
acceptance:
- id: A1
  text: "The words beside the button Play the run are one short sentence of at most 14 words that says it is a real run and how long it was and plays; what they say is true"
- id: A2
  text: "On a computer they stand in one line or two beside the button, and on a phone in at most two lines below it"
- id: A3
  text: "How the pauses are shortened stands in the caption under the log, in half a sentence, or nowhere"
- id: A4
  text: "Nothing else on the page is changed"
evidence:
- commit: dec5f3873baa
- criterion:
  - A1
  - A2
  - A3
  - A4
  path: repo:site/content/_index.md
- criterion: A2
  path: repo:site/static/style.css
- criterion: A4
  path: repo:design/system.md
---

The button Play the run came with five lines on how the pauses between the lines of the log are shortened. On the first screen of the site that is a hurdle: a visitor wants to press the button and not to read its manual. Something like "A real run: these five minutes play in 20 seconds." says all of it. The lines were printed from 10:05:47 to 10:10:46, which is 299 seconds.

The words that a screen reader hears stay as they are.
