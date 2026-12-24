---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at site/content/faq.md:129 is closed, or the note says why it stays
id: PI-HS-035
itemType: task
metadata:
- kind: page
  makes:
  - site/content/faq.md
  - facts/facts.toml
  type: Hobsmith::WorkItem
  writes:
  - site/content/faq.md
  - site/content/_index.md
  - site/templates/**
  - site/static/**
  - facts/**
name: Close the open findings of the review of PI-HS-008
parent: PI-HS-001
status: done
evidence:
- commit: 92c2477f358a
- criterion: A1
  path: repo:site/content/faq.md
- criterion: A1
  path: repo:facts/facts.toml
- criterion: A1
  path: repo:material/brief.md
---

The review of PI-HS-008 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] site/content/faq.md:129: 'We recommend a computer that holds nothing else of value' is the page's own recommendation, not in the material in that form. Because: material/state.md:38 says only that a computer for AI work alone limits what an unconfined agent can reach, and that you should keep only what the work needs there. Check: grep -n -i 'recommend' site/content/faq.md material/state.md.

Follow-up of the review of PI-HS-008, by Hobsmith's workflow.

