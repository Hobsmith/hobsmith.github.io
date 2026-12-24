---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at press/announcement.md:20 is closed, or the note says why it stays
id: PI-HS-046
itemType: task
metadata:
- kind: page
  type: Hobsmith::WorkItem
  writes:
  - site/**
  - facts/**
name: Close the open findings of the review of PI-HS-043
parent: PI-HS-001
status: todo
---

The review of PI-HS-043 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] press/announcement.md:20: The press texts (announcement.md:20, ten-questions.md:29) still say 'beside the code'. The FAQ now says 'beside the work' on the strength of F-299. Because: One thing is said in two ways across site and press. The press texts were outside the designer's paths, so the record should name this as left open and not as none found. Check: grep -rn 'beside the' site/content press.

Follow-up of the review of PI-HS-043, by Hobsmith's workflow.

