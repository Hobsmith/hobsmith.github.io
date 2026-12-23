---
type: PlanningItem
id: PI-HS-017
name: "The pages say who makes them now, and how to install"
status: todo
itemType: task
parent: PI-HS-001
priority: high
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**"]
acceptance:
- id: A1
  text: "No page, no template and no fact says that the site is made by Qwen or the local model alone; the footer of every page names Claude and Qwen, driven by Hobsmith, in one short line with its link"
- id: A2
  text: "About tells it in the order in which it happened: the first pages by Qwen alone, and since 24 December 2026 Claude writes and designs and Qwen judges"
- id: A3
  text: "What you can do now on the start page gives the download of both programs, word for word from material/readme.md, and building from source at most as a second way in one sentence"
- id: A4
  text: "The look, the order and everything else are as they were, and the start page is no longer than before"
claimedBy: hobsmith
claimedAt: 2026-12-23T23:39:32Z
---

Two things have changed on 24 December 2026 and stand in `material/brief.md` and `material/state.md`: two models make this site, and both programs are downloads. Retire the facts that are no longer true (F-063, F-065 and what else says so) and give new ones with their quotes; then mend the footer in `site/templates/base.html`, the start page under "It runs on your machine, also with a local model" and
under "What you can do now", and "How this site was made" on About. The demonstration was and stays a run of the local model alone: nothing changes there.

It is worth a sentence on the start page, in that section, that this is what "each step names the model that does it" looks like: here a hosted model writes and a local one judges.

The README of this repository is not yours to change.
