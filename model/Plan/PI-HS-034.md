---
type: PlanningItem
id: PI-HS-034
name: "The run without its false starts, and the first button"
status: todo
itemType: task
parent: PI-HS-001
priority: urgent
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/demo.md", "site/content/_index.md", "site/templates/**", "site/static/style.css", "facts/**"]
acceptance:
- id: A1
  text: "The page on the run has no section on the starts that failed before it; one sentence says that two starts before it did not get going, for the settings of that computer, and that the whole log has them"
- id: A2
  text: "The page on the run is shorter than before by at least a fifth, and the run itself, from the two files to the merge, is told as before"
- id: A3
  text: "The first button on the start page leads to Getting started; Read the run is the second, and How it works stays within reach"
- id: A4
  text: "Nothing else is changed on either page"
claimedBy: hobsmith
claimedAt: 2026-12-24T09:02:04Z
---

**The run.** "Two starts failed before the run began" is the longest listing on the page and stands before the first thing that Hobsmith did well. It tells of a sandbox that `hobsmith init` does not set any more since 0.3.0 and of a setting that the person who made the test had hidden. That is no part of the run, and the brief says: no weaknesses told of our own accord. To hide it would be wrong as well; so one sentence, where the whole log is linked. This takes the place of the fourth criterion of PI-HS-007, which was written before the brief said so.

**The start page.** The page Getting started is there now, and a visitor who wants to try it should not have to look for it. The brief has wanted that since it was written.
