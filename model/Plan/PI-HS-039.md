---
type: PlanningItem
acceptance:
- id: A1
  text: press/hackernews-sheet.md holds facts and likely questions only, no text to post, and says on top that HN's rules forbid generated text and that the owner writes that post alone.
- id: A2
  text: press/ten-questions.md answers ten questions, each answer short, honest, and carried by fact ids from facts/facts.toml, and any new fact follows the register rules (fresh number, source file, quote word for word).
id: PI-HS-039
itemType: task
metadata:
- kind: press
  makes:
  - press/hackernews-sheet.md
  - press/ten-questions.md
  type: Hobsmith::WorkItem
  writes:
  - press/hackernews-sheet.md
  - press/ten-questions.md
  - facts/**
name: 'Hacker News: the sheet of facts and the ten hardest questions'
parent: PI-HS-001
status: done
evidence:
- commit: f60c5f42436a
- criterion: A1
  path: repo:press/hackernews-sheet.md
- criterion: A2
  path: repo:press/ten-questions.md
- criterion: A2
  path: repo:facts/facts.toml
---

Write the two texts that belong together for Hacker News. press/hackernews-sheet.md is a sheet of facts and likely questions and no text to post, because HN's rules forbid generated text and the owner writes that post alone; the sheet says this on top. press/ten-questions.md answers the ten hardest questions that will be asked there: the five hardest objections of strategy/strategy.md section 5 are the start, five more come from material/ (for example about OpenClaw, about the sandbox on Ubuntu, about who allows a publication, about local models, about what it is not for). Each answer is honest, short, and backed by fact ids from facts/facts.toml (existing ones where they cover the claim; where a claim has no fact, add one following the register rules at the head of facts/facts.toml: a fresh number, the source file, the quote word for word). The texts lead to the site pages and do not tell them over again; no text names the model that made the site; what only the owner can say stays open as [owner: …]. Checked by hobsmith/checks/pages.py over press/ and facts/.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 6).
Waits on the owner's approval of the plan: PI-HS-001#Q2.

**Note of sjames, 2026-12-24:** Good texts; keep them. Two places in press/ten-questions.md tell a weakness that the question did not ask for, which the brief does not want: in answer 5 the last sentence (that so far it was Claude that set up projects, and others were not tried enough) goes; in answer 9 'makes mistakes that the reviews do not always find' becomes what the brief says: a small model makes mistakes, and that is what checks, a second look and a limited number of tries are for. In answer 2 'and the material says it' is a word of our office and goes. A reviewer sends the text back while one of these stands.
