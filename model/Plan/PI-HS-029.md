---
type: PlanningItem
id: PI-HS-029
name: "The pages speak of other work than code too"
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
  text: "Somebody who does not write software sees on the start page within the first two screens that Hobsmith is for other work as well, and somebody who does write it is not put off"
- id: A2
  text: "A short section says what a check is when the work is no program, with this site as the real case: which programs and which judges a page goes past"
- id: A3
  text: "What is an example and what has been done are told apart"
- id: A4
  text: "The start page is not longer than before by more than half a screen; what is more belongs to How it works"
- id: A5
  text: "No page says any more that the work is code where it can be any"
evidence:
- commit: ae91cab5bd06
- criterion:
  - A1
  - A4
  - A5
  path: repo:site/content/_index.md
- criterion:
  - A2
  - A3
  - A5
  path: repo:site/content/how-it-works.md
---

The owner on 24 December 2026: "But wait we may not only use this for coding how does that work then?" So the pages do not answer that, and a reader who is no developer leaves. The facts and the case are in `material/not-only-code.md`.

The strongest thing to say is what the reader is looking at: this page went past two programs and four judges before it was online, and none of it is code. One sentence of that high up, where the start page now says what Hobsmith is; the rest further down or on How it works.

Do not turn the pages round: software stays the first use, and the words for developers stay exact.
