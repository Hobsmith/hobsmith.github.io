---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at site/content/demo.md:262 is closed, or the note says why it stays
id: PI-HS-032
itemType: task
metadata:
- kind: page
  makes:
  - site/content/demo.md
  - facts/facts.toml
  type: Hobsmith::WorkItem
  writes:
  - site/content/demo.md
  - site/content/_index.md
  - site/templates/**
  - site/static/**
  - facts/**
name: Close the open findings of the review of PI-HS-007
parent: PI-HS-001
status: todo
evidence:
  - path: repo:site/content/demo.md
    rationale: 'Looked at again and left as it is: the brief wins over A5 of PI-HS-007, answered in PI-HS-007#Q2'
  - path: repo:material/brief.md
claimedBy: hobsmith
claimedAt: 2026-12-24T10:44:16Z
---

The review of PI-HS-007 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] site/content/demo.md:262: A5 asks for 'with one local model' about the site's own pages; the section says only that the site went through the same kind of workflow. Because: material/brief.md (owner, 24 December 2026) says the site claims nothing about one or a local model having made everything; the brief wins over the item's acceptance. Check: Leave as is; the owner may amend A5 in PI-HS-007#Q2.

Follow-up of the review of PI-HS-007, by Hobsmith's workflow.

