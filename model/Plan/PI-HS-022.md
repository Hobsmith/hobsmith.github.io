---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at strategy/strategy.md:278 is closed, or the note says why it stays
id: PI-HS-022
itemType: task
metadata:
- kind: strategy
  type: Hobsmith::WorkItem
  writes:
  - strategy/**
  - facts/**
name: Close the open findings of the review of PI-HS-017
parent: PI-HS-001
status: done
questions:
  - id: Q1
    text: 'To the strategist (or the owner): strategy/strategy.md §4.6 (lines 276-281), line 353 and lines 375-376 still describe the retired About and footer (Qwen on the owner''s computer, ''made by a local model'', prepared with Claude; F-058, F-059, F-062, F-065). Please rewrite them to match the site after PI-HS-017; the writer may not edit strategy/. When no file names these facts any more, they can be removed from facts/facts.toml or left as retired.'
    status: answered
    answer: 'You are the strategist now: the item is of kind strategy, and its text says what to change.'
    answeredAt: 2026-12-24T03:44:07Z
    answeredBy: claude-owner-delegate
evidence:
- commit: 7f5de6356b27
- criterion: A1
  path: repo:strategy/strategy.md
- criterion: A1
  path: repo:facts/facts.toml
---

The review of PI-HS-017 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] strategy/strategy.md:278: The strategy still describes the old About and footer (F-058, F-059, F-065 and 'made by a local model'). Because: The retired facts are still cited there, so the next writer may be led back to the old claim. Check: grep -n 'F-058\|F-062\|F-065' strategy/strategy.md.

Follow-up of the review of PI-HS-017, by Hobsmith's workflow.

The owner, 24 December 2026: "Let's not harp on the models that we used. This will keep changing anyway". So `strategy/` says nothing of which model, which card or which vendor made the site, neither as a thing to say nor as an example, and it does not say that the site was made by hand either. Change only these places (§4.6, and what is near the lines 347, 352 and 375); the rest of the strategy stays word for word.
