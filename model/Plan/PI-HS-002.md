---
type: PlanningItem
acceptance:
- id: A1
  text: 'strategy/strategy.md names the readers: the brief''s three groups, corrected where the material says otherwise, each described by their situation, what keeps them awake and what they use today instead.'
- id: A2
  text: 'The messages are ordered: one sentence that must stay if the reader reads only one line, three that support it with a proof for each, and for each message a sentence that could stand on a page as it is and a ''> Never:'' sentence we would never use.'
- id: A3
  text: 'The voice is written as rules a writer can apply: plain, exact, a little dry, one developer to another, simple English, British spelling.'
- id: A4
  text: 'Each of the seven pages - start, how it works, getting started, the demonstration, questions and answers, about, and the page for addresses that do not exist - has its one job written down: who arrives, from where, with which question, what they know when they leave, and the one thing they do next.'
- id: A5
  text: What we never say is written down, as the brief has it under "Confident and true", with the rule that no user, quotation, number or output is ever invented.
- id: A6
  text: The five hardest objections stand as the reader would say them, each with a true and confident answer.
- id: A7
  text: The strategy says where the line that goes with the name - "Syscribe writes it down. Hobsmith builds it while you sleep." - stands, exactly once on the whole site, on the page the strategy names. No name of a person stands on the site.
- id: A8
  text: 'facts/facts.toml holds the register: every entry has an id F-NNN, a claim that says no more than the quote, a source that is a file of material/, and a quote that stands in that file word for word; what a reader needs in order to succeed is in it.'
- id: A9
  text: python3 hobsmith/checks/pages.py passes.
id: PI-HS-002
itemType: task
metadata:
- kind: strategy
  makes:
  - strategy/strategy.md
  - facts/facts.toml
  type: Hobsmith::WorkItem
  writes:
  - strategy/**
  - facts/**
name: Strategy and the register of facts
parent: PI-HS-001
priority: high
status: done
evidence:
- commit: 6573b2cc6be8
- criterion:
  - A1
  - A2
  - A3
  - A4
  - A5
  - A6
  - A7
  path: repo:strategy/strategy.md
- criterion: A8
  path: repo:facts/facts.toml
- criterion: A9
  path: repo:hobsmith/checks/pages.py
---

Write the strategy every later item reads before a word, and the register of facts it all uses. High priority: every other item of this goal reads this strategy and this register before it writes, and the goal puts it first. Read material/brief.md first, then material/state.md, material/manual.md (long; search it), material/security.md, material/contributing.md, material/README.md and the demo in material/demo/. Decide and write in strategy/strategy.md, short - nobody reads ten pages: whom we speak to (the brief's three groups, corrected where the material says otherwise, each described by their situation and what keeps them awake, and what they use today instead, including doing it by hand or with a chat with an agent); what we say (one message that must stay if the reader reads only one line, three that support it with a proof for each, and for each a sentence that could stand on a page as it is and a '> Never:' sentence we would never use); the voice, as rules a writer can apply; the one job of each of the seven pages - the start page, how it works, getting started, the demonstration, questions and answers, about, and the page for addresses that do not exist: who arrives, from where, with which question, what they know when they leave, the one thing they do next; and what we never say (the brief under "Confident and true": never invent a user, a quotation, a number or an output, and do not run down other tools). Write the five hardest objections as the reader would say them, angry, each with a true and confident answer - the press texts and the answers page will use them. Say where the line that goes with the name counts, once. Put every claim we may make about Hobsmith into facts/facts.toml, each entry with an id F-NNN, a claim that says no more than the quote, a source that is a file of material/ and a quote that stands in that file word for word; include what a reader needs in order to succeed (material/state.md). Run python3 hobsmith/checks/pages.py yourself before you finish.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 5).
Waits on the owner's approval of the plan: PI-HS-001#Q1.

On the number of tests: 11 is right. The eleventh, `test_start.py`, was missing in `material/demo/` and is there since 23 December, 12:09, with the count in `material/README.md`: 10 in `test_count.py` and 1 in `test_start.py`. A copy of the material that is older does not have it; that is no finding.
