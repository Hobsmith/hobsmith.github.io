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
status: done
evidence:
- commit: 238c185a4036
- criterion:
  - A1
  - A2
  - A3
  - A5
  path: repo:site/content/how-it-works.md
- criterion: A1
  path: repo:material/manual.md
- criterion: A4
  path: repo:facts/facts.toml
- criterion: A5
  path: repo:site/templates/base.html
- criterion: A6
  path: repo:hobsmith/checks/pages.py
---

Write and design the how-it-works page, site/content/how-it-works.md. Its job is the strategy's: show the machine. The workflow is a drawing the reader can read and change: who does what, what is checked, how often something may be tried again, when a person is asked. Draw it as a real figure - an inline SVG the designer draws that matches material/manual.md - not as decoration and not as a picture of some other tool's workflow. Work from the strategy, the register of facts and the look of the site, and from the start page already written (made by the items before this one). Sources: material/manual.md (search it), the real run in material/demo/ (history-1.txt and history-2.txt give every step of two items with its time; results.txt gives the merged messages with the evidence and the review), and the factory of this very site, hobsmith/kinds.toml and hobsmith/profiles.toml, read-only - the page may describe the workflow the reader can see in this repository. Say plainly that no result counts because an agent says so: commands check it, another session judges it, and every step is recorded, with a real example from the demo close to the claim. Say why checks that a computer can make come before a review, and that author and reviewer can be different models, which Hobsmith recommends. The site is made with Zola: the words are Markdown in site/content/, the form is in site/templates/ and site/static/ (the skill `zola`). The navigation comes from the pages themselves: this page has `[extra] nav` and a `weight`, and nothing is added to other pages. Every number (a retry count, a time, a step count) carries its fact to a fact whose quote stands in material/ word for word. Show with a real example from material/ how the memory (Syscribe) and the process (Hobsmith) work together when something is changed later: the brief, "Why it is needed". Show the two loops: the inner one is a session of an agent such as OpenCode or Claude Code, the outer one is Hobsmith (the brief, "Where it stands beside the tools that people have"). The code of Hobsmith is not public yet (the brief, "In this order"): no link to it, and nothing that a reader could only do with it. From the art director's review of the look: on a phone of 390 pixels the words in this page's figure, and in that of the specimen, come out at 14.7 pixels; they are to be no smaller than the caption, 16. Run python3 hobsmith/checks/pages.py yourself before you finish.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 5).
Waits on the owner's approval of the plan: PI-HS-001#Q1.


## What is left to mend (24 December 2026)

The order of the page, the excerpt of the workflow, the log with its loop and the facts are good and stay. Left are the figure and four places of the text.

**The figure "The path of one work item"** is too narrow: its words touch, and the points "person" and "arbiter" stand in the arc. Draw it over the full width of the text, in a viewBox of 608 by 250, all strokes 3 wide:

- one line at y = 90 from x = 70 to 538, with filled points at 70 (author, your agent), 235 (gate, your checks), 400 (review, another session) and a larger one at 538 (merged); the names in bold at y = 40, what they are at y = 62, each centred over its point;
- the red arc: `M388 98C370 158 300 168 235 168C170 168 100 158 82 98`, with "sent back" under it at (235, 192);
- two ways off the path, straight down from author and review to hollow points at y = 194: "you, when it asks" and "an arbiter, after 3 rounds", each centred at y = 226;
- no text below 15 pixels; upright for less than 600 pixels, as the figure of the start page does it.

The caption then needs one sentence and explains no colours.

**The text:**

1. "No result counts because an agent says so" stands in the heading and again as the first sentence. The section begins with the gate.
2. The last section, "The memory and the process", has to be read twice. Tell it in the order in which it happened, in short sentences, with one name at a time: the first item was merged, though its review had left one remark open; Hobsmith wrote a second item for it; another session took that, and knew nothing of the first; it did not have to, as the item said what was found and which requirement it belongs to. Then one sentence on what that shows: Syscribe is the memory, Hobsmith the process.
3. The paragraph on the reviewer in the demonstration is for somebody who tests software. Keep one thing of it: the tests of the first result would have passed with a program that crashes, and the review saw that.
4. "The red loop is bounded: a loop is always bounded by a limit" says it twice.
