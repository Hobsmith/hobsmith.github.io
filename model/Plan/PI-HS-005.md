---
type: PlanningItem
acceptance:
- id: A1
  text: The workflow stands as a real drawing a reader can read and change - who does what, what is checked, how often an item may be tried again, when a person is asked - and the drawing matches material/manual.md.
- id: A2
  text: The page says plainly that no result counts because an agent says so, with a real example from the demo close to the claim.
- id: A3
  text: 'The page says how a result is judged: checks that a computer can make come first, then a session of its own, which can be another model.'
- id: A4
  text: Every number on the page carries its fact to a fact quoting material/ word for word.
- id: A5
  text: This page's link stands in the navigation of site/content/_index.md and of every page already written, and the page carries the shared navigation and footer itself.
- id: A6
  text: python3 hobsmith/checks/pages.py passes.
id: PI-HS-005
itemType: task
metadata:
- kind: page
  makes:
  - site/content/how-it-works.md
  - facts/facts.toml
  type: Hobsmith::WorkItem
  writes:
  - site/content/how-it-works.md
  - site/content/_index.md
  - site/templates/**
  - site/static/**
  - facts/**
name: How it works
parent: PI-HS-001
status: todo
claimedBy: hobsmith
claimedAt: 2026-12-23T17:04:17Z
---

Write and design the how-it-works page, site/content/how-it-works.md. Its job is the strategy's: show the machine. The workflow is a drawing the reader can read and change: who does what, what is checked, how often something may be tried again, when a person is asked. Draw it as a real figure - an inline SVG the designer draws that matches material/manual.md - not as decoration and not as a picture of some other tool's workflow. Work from the strategy, the register of facts and the look of the site, and from the start page already written (made by the items before this one). Sources: material/manual.md (search it), the real run in material/demo/ (history-1.txt and history-2.txt give every step of two items with its time; results.txt gives the merged messages with the evidence and the review), and the factory of this very site, hobsmith/kinds.toml and hobsmith/profiles.toml, read-only - the page may describe the workflow the reader can see in this repository. Say plainly that no result counts because an agent says so: commands check it, another session judges it, and every step is recorded, with a real example from the demo close to the claim. Say why checks that a computer can make come before a review, and that author and reviewer can be different models, which Hobsmith recommends. The site is made with Zola: the words are Markdown in site/content/, the form is in site/templates/ and site/static/ (the skill `zola`). The navigation comes from the pages themselves: this page has `[extra] nav` and a `weight`, and nothing is added to other pages. Every number (a retry count, a time, a step count) carries its fact to a fact whose quote stands in material/ word for word. Show with a real example from material/ how the memory (Syscribe) and the process (Hobsmith) work together when something is changed later: the brief, "Why it is needed". Show the two loops: the inner one is a session of an agent such as OpenCode or Claude Code, the outer one is Hobsmith (the brief, "Where it stands beside the tools that people have"). The code of Hobsmith is not public yet (the brief, "In this order"): no link to it, and nothing that a reader could only do with it. From the art director's review of the look: on a phone of 390 pixels the words in this page's figure, and in that of the specimen, come out at 14.7 pixels; they are to be no smaller than the caption, 16. Run python3 hobsmith/checks/pages.py yourself before you finish.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 5).
Waits on the owner's approval of the plan: PI-HS-001#Q1.

