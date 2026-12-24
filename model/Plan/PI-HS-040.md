---
type: PlanningItem
acceptance:
- id: A1
  text: 'press/announcement.md is a draft of about 600 words that names no model that made the site, leaves what only the owner can say as [owner: …], and leads the reader to the start page of Hobsmith on GitHub and to hobsmith.work.'
- id: A2
  text: 'press/organisation.md is the start page of the organisation: it names the two programs and their repositories, says the licence, and leads to the site''s pages instead of telling them over again.'
id: PI-HS-040
itemType: task
metadata:
- kind: press
  makes:
  - press/announcement.md
  - press/organisation.md
  type: Hobsmith::WorkItem
  writes:
  - press/announcement.md
  - press/organisation.md
  - facts/**
name: The announcement and the start page of the organisation
parent: PI-HS-001
status: done
questions:
  - id: Q1
    text: 'For the owner: the material gives no licence for Syscribe or for the site''s repository, so press/organisation.md names only Hobsmith''s (Apache License 2.0). Should the organisation page state the others?'
    status: open
evidence:
- commit: 67a552f6e458
- criterion: A1
  path: repo:press/announcement.md
- criterion:
  - A1
  - A2
  path: repo:facts/facts.toml
- criterion: A2
  path: repo:press/organisation.md
---

Write the two texts that belong together. press/announcement.md is a draft of about 600 words for a blog: what Hobsmith is, whom it is for, why it is needed in the owner's words, the inner and outer loop, how it stands beside the tools people have, and where to begin (https://hobsmith.work/getting-started/ first, then the run at /demo/). It is a draft for the owner, who changes it, signs it and posts it, or does not; what only the owner can say stays open as [owner: …]. No text says which model made the site. press/organisation.md is the start page of the GitHub organisation (https://github.com/Hobsmith): what the organisation holds, the two programs and their repositories, the licence, and a lead to the site — a text leads to a page and does not tell it over again. Both follow the register of facts: every claim a reader may doubt carries a fact id (existing ones where they cover it; a new fact follows the register rules at the head of facts/facts.toml). Checked by hobsmith/checks/pages.py over press/ and facts/.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 6).
Waits on the owner's approval of the plan: PI-HS-001#Q2.

