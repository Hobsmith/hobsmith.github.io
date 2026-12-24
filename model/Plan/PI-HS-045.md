---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at press/demo-script.md:41 is closed, or the note says why it stays
- id: A2
  text: The finding at press/demo-script.md:37 is closed, or the note says why it stays
id: PI-HS-045
itemType: task
metadata:
- kind: press
  makes:
  - press/demo-script.md
  type: Hobsmith::WorkItem
  writes:
  - press/demo-script.md
  - facts/**
name: Close the open findings of the review of PI-HS-042
parent: PI-HS-001
status: todo
---

The review of PI-HS-042 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] press/demo-script.md:41: Shot 9 shows the clock 10:08:33, but the crop of technical-dark.png (18,716,1150,144) also holds the two rows above it, gate #2 and author #2 at 12-23 10:09, which come after it. Because: A viewer who reads the rows sees the second try already finished while the voice says the first result is just sent back. Check: Crop from y=795 so that only the row of review #1 and the older rows show, or accept the order.
- [minor] press/demo-script.md:37: The spoken lines of shot 6 (22 words, about 9.6 s) and shot 1 (15 words, about 6.5 s) leave almost no air in 10 and 7 seconds. Because: The script's own rule is that each line ends before its shot does; at 2.3 words a second these two only just do. Check: Cut a few words from each, for example 'to see the tests notice' in shot 6.

Follow-up of the review of PI-HS-042, by Hobsmith's workflow.

