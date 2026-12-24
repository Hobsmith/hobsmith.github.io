---
type: PlanningItem
acceptance:
- id: A1
  text: The page tells the name in the brief's words - the hob and the smith - and invents nothing about folklore.
- id: A2
  text: No name of a person and no other private detail stands on this page.
- id: A3
  text: The page says how this site was made - by Hobsmith with one local model, a person wrote the brief and publishes the result, the roles, workflow and checks are in the repository - and points to the real files.
- id: A4
  text: 'The page says how to take part from material/contributing.md: the small clear issue, the issue before a bigger change, cargo test and clippy, written with an AI is fine and you answer for it, Apache 2.0.'
- id: A5
  text: The line that goes with the name appears on this page if and only if the strategy names this page for it, and never twice on the whole site.
- id: A6
  text: Every number and doubtful claim carries its fact to a fact in facts/.
- id: A7
  text: This page's link stands in the navigation of every page already written, and the page carries the shared navigation and footer itself.
- id: A8
  text: python3 hobsmith/checks/pages.py passes.
id: PI-HS-009
itemType: task
metadata:
- kind: page
  makes:
  - site/content/about.md
  - facts/facts.toml
  type: Hobsmith::WorkItem
  writes:
  - site/content/about.md
  - site/content/_index.md
  - site/templates/**
  - site/static/**
  - facts/**
name: About
parent: PI-HS-001
status: done
evidence:
- commit: dfa9650bcd0b
- criterion:
  - A1
  - A2
  - A3
  - A4
  - A5
  - A6
  - A7
  path: repo:site/content/about.md
- criterion:
  - A1
  - A3
  - A4
  - A6
  path: repo:facts/facts.toml
- criterion:
  - A1
  - A3
  path: repo:material/brief.md
- criterion: A4
  path: repo:material/contributing.md
- criterion: A5
  path: repo:strategy/strategy.md
- criterion: A7
  path: repo:site/templates/base.html
- criterion: A8
  path: repo:hobsmith/checks/pages.py
---

Write and design the about page, site/content/about.md. Its job is the strategy's: the name, how this site was made, and how to take part. Work from the strategy, the register of facts, the look of the site and the pages already written (made by the items before this one). Tell the name in the brief's words - the hob, the household spirit of English folklore that does the work at night while the house sleeps, and the smith that makes things - and invent nothing about folklore. The line that goes with the name stands here if and only if the strategy names this page for it; never twice on the whole site. No name of a person stands on the page (the brief). Say how this site was made: written and designed by Hobsmith itself with one local model; a person wrote the brief, gave the material and publishes the result; the roles, their workflow and the checks are in this site's own repository - point to the real files (hobsmith/, model/, material/) so the reader can look. Say how to take part from material/contributing.md: a small, clear issue helps most; a bigger change starts with an issue, since decisions are recorded in model/Decisions; code must pass cargo test and cargo clippy --all-targets -- -D warnings; written with an AI is fine and you answer for what you send; contributions are under the Apache License 2.0. Every number and doubtful claim carries its fact. The site is made with Zola: the words are Markdown in site/content/, the form is in site/templates/ and site/static/ (the skill `zola`). The navigation comes from the pages themselves: this page has `[extra] nav` and a `weight`, and nothing is added to other pages. The code of Hobsmith is not public yet (the brief, "In this order"): no link to it, and nothing that a reader could only do with it. Run python3 hobsmith/checks/pages.py yourself before you finish. This is the eighth and last item of this planning pass: the cap of eight items per proposal, against the thirteen the goal needs, is why the 404 page, the press texts and the closing read-the-whole-site item are planned in the next pass instead - not left out.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 5).
Waits on the owner's approval of the plan: PI-HS-001#Q1.

