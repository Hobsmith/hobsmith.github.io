---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at strategy/strategy.md:278 is closed, or the note says why it stays
id: PI-HS-022
itemType: task
metadata:
- kind: page
  type: Hobsmith::WorkItem
  writes:
  - site/content/**
  - site/templates/**
  - site/static/**
  - facts/**
name: Close the open findings of the review of PI-HS-017
parent: PI-HS-001
status: todo
claimedBy: hobsmith
claimedAt: 2026-12-24T03:27:53Z
---

The review of PI-HS-017 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] strategy/strategy.md:278: The strategy still describes the old About and footer (F-058, F-059, F-065 and 'made by a local model'). Because: The retired facts are still cited there, so the next writer may be led back to the old claim. Check: grep -n 'F-058\|F-062\|F-065' strategy/strategy.md.

Follow-up of the review of PI-HS-017, by Hobsmith's workflow.

