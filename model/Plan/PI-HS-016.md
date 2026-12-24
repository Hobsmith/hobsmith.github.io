---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at design/system.md:142 is closed, or the note says why it stays
id: PI-HS-016
itemType: task
metadata:
- kind: page
  type: Hobsmith::WorkItem
  writes:
  - site/content/**
  - site/templates/**
  - site/static/**
  - facts/**
  - design/**
name: Close the open findings of the review of PI-HS-015
parent: PI-HS-001
status: done
evidence:
- commit: 1e8e32172e20
- criterion: A1
  path: repo:design/system.md
---

The review of PI-HS-015 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] design/system.md:142: The closing paragraph of 'The logo' opens by saying again what the first paragraph says: 'The tip of the hob's cap runs out into a red loop' repeats 'the tip of its cap runs out into a red loop' from the section's first sentence. Because: The voice rule is to say a thing once; a last line that repeats the paragraph goes. The new part of the sentence is the second half: where the red sign comes from. Check: Cut the first clause and open with the rest: 'That loop is where the site's red sign comes from: the logo is the one drawing on the pages with a red that is no send-back.'.

Follow-up of the review of PI-HS-015, by Hobsmith's workflow.

