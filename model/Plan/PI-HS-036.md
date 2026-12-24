---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at site/content/about.md:20 is closed, or the note says why it stays
- id: A2
  text: The finding at strategy/strategy.md:276 is closed, or the note says why it stays
id: PI-HS-036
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
name: Close the open findings of the review of PI-HS-009
parent: PI-HS-001
status: done
evidence:
  - path: repo:site/content/about.md
    criterion: A1
  - path: repo:strategy/strategy.md
    criterion: A2
---

The review of PI-HS-009 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] site/content/about.md:20: The sentence 'The program keeps the same hours...' is a small flourish that goes slightly beyond the quoted lore. It is carried by F-092 and is not folklore, so it is not blocking. Because: The brief asks for no more about folklore than the quoted words. Check: Keep it if the owner likes it; cut it if the page should be shorter.
- [minor] strategy/strategy.md:276: Strategy 4.6 and section 6 still say Qwen and two RTX 5070 Ti cards, which the brief now retires. Because: The page and the strategy disagree, and the strategy is out of date. Check: Update the strategy in a later item.

Follow-up of the review of PI-HS-009, by Hobsmith's workflow.

## How the findings are closed

The sentence on the hours stays, as F-092 carries it. The strategy names no model and no graphics card any more.
