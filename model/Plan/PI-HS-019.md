---
type: PlanningItem
id: PI-HS-019
name: "The run plays, when one asks it to"
status: todo
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-024]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**", "design/system.md"]
acceptance:
- id: A1
  text: "A click plays the log on the start page line by line in about 20 seconds; at the line that is sent back the red loop in the margin draws itself; at the end the log stands as it does now"
- id: A2
  text: "It never starts by itself, can be stopped and played again, and works with the keyboard; whoever has asked for less motion gets the finished log at once"
- id: A3
  text: "It says that it is a real run, and that 563 seconds are shown in about 20"
- id: A4
  text: "Without a script the page is as it is now"
claimedBy: hobsmith
claimedAt: 2026-12-24T05:38:20Z
---

A visitor should see within seconds what Hobsmith does: an agent works, a review judges, it goes back, it is mended, it is merged. The log on the start page has all of it and is read by few.

The owner agreed to this on 24 December 2026, and to the first movement on the site with it ("Go with your suggestion"). The rule that nothing here is a gimmick stays: it moves only when asked, and it shows what happened. The times between the lines are those of `material/demo/drive.log` or `history-2.txt`, shortened evenly, so that the long work of the author feels longer than the verdict; if the material has no times for a
line, all steps are of one length and the page does not claim more. No bouncing, no typing of single letters, no sound. The line in the margin and its loop are what the site is remembered by: draw it as a pen would.

Pictures do not show movement. Give the page a way to be shown at a moment, such as `?at=4`, and look at five of them; say in `design/system.md` how it is done.
