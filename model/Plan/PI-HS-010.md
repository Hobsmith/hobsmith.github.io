---
type: PlanningItem
id: PI-HS-010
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
name: "The strategy: why it is needed, and the outer loop"
parent: PI-HS-001
status: done
priority: high
blockedBy:
- PI-HS-003
acceptance:
- id: A1
  text: "Section 2 begins with why it is needed, as material/brief.md has it under that heading, with a sentence that can stand on a page and one that we never use"
- id: A2
  text: "The objections in section 5 are those that a reader has about the work, and each answer begins with what the reader gains"
- id: A3
  text: "strategy/ and facts/ can be read by anybody"
- id: A4
  text: "The rest is as it was"
evidence:
- commit: b662dad84dcd
- criterion:
  - A1
  - A2
  - A3
  - A4
  path: repo:strategy/strategy.md
- criterion:
  - A3
  - A4
  path: repo:facts/facts.toml
---

The strategy was taken over before the owner's last words were in it. Bring in these and leave the rest as it is:

- **Why it is needed** (`material/brief.md`, under that heading): to make something in one go is easy, to keep it going needs a memory and a process, and these are Syscribe and Hobsmith. It comes before the one line in section 2, the start page is built on it, and one of the objections in section 5 becomes "My agent
  makes an app in one go. Why would I need this?" with a true and confident answer.
- **The outer loop** (`material/brief.md`, "Where it stands beside the tools that people have"): it comes right after that as the second message of section 2, before the workflow, with a sentence for the page and one that we never use. Objection 5 is answered from it.
- Objection 4 makes room for that one. Objections 2 and 3 begin with what the reader gains.
- **This repository becomes public**, with the strategy and the register in it (the owner, 23 December 2026). So `strategy/` is written for a reader from outside as well: what we say, to whom and why. Facts that a reader needs (Linux, the sandbox, the version of Syscribe, that a small model makes mistakes) stay as they are.

Follow-up of the review of PI-HS-002, by Hobsmith's workflow.
