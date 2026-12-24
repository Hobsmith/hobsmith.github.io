---
type: PlanningItem
acceptance:
- id: A1
  text: Every page of site/content/ and every text of press/ has been read in one pass, and the record shows for each finding — a thing said twice or in two ways, a page nobody is led to, a statement material/state.md has overtaken — the mend that follows, or that the pass found none of that kind.
- id: A2
  text: After the mends the site builds and hobsmith/checks/pages.py passes with no fault.
blockedBy:
- PI-HS-039
- PI-HS-040
- PI-HS-041
- PI-HS-042
id: PI-HS-043
itemType: task
metadata:
- kind: page
  type: Hobsmith::WorkItem
  writes:
  - site/**
  - facts/**
name: The site read as one
parent: PI-HS-001
status: blocked
---

Read the whole public site as one site and mend what does not fit together: the same thing said twice or in two ways, a page that nobody is led to, a statement that material/state.md has overtaken. Walk every page of site/content/ in turn, then the press texts of press/ (they lead to the site and must not contradict it or tell a page over again in their own words), and check that each statement a reader may doubt still stands on its fact in facts/facts.toml and on material/. Mend each finding where it stands (a page, a template, or a fact claim only where the claim itself is overtaken), keeping the design of PI-HS-003 and the voice of strategy/strategy.md. Then build the site and run hobsmith/checks/pages.py. The record of the item says, for each kind of finding — said twice or in two ways, unreachable page, overtaken statement — what was found and mended, or that the pass found none.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 6).
Waits on the owner's approval of the plan: PI-HS-001#Q2.

