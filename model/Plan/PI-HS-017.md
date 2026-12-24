---
type: PlanningItem
id: PI-HS-017
name: "The pages say how they are made, and how to install"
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
  text: "Outside the lines of real logs, no page and no template names the model that made the site, its maker or the graphics cards, and none claims that one model or a local model made it; the footer says in one short line that it is made with Hobsmith, with its link"
- id: A2
  text: "About tells how the site is made by roles, workflow, checks, reviews and the person who decides, without models, and is shorter than before"
- id: A3
  text: "What you can do now on the start page gives the download of both programs, word for word from material/readme.md, and building from source at most as a second way in one sentence"
- id: A4
  text: "The look, the order and everything else are as they were, and the start page is no longer than before"
claimedBy: hobsmith
claimedAt: 2026-12-24T00:09:15Z
---

Two things have changed on 24 December 2026 and stand in `material/brief.md` and `material/state.md`: the site does not dwell on the models that made it, and both programs are downloads.

An earlier text of this item asked for the opposite, that both models be named; what was written for that goes. Retire the facts that no page needs any more (F-058, F-060, F-062, F-063, F-065 and what else belongs to them). Mend the footer in `site/templates/base.html`; the start page under "It runs on your machine, also with a local model", where the paragraph on who made the site becomes one sentence on
its open repository or goes; "What you can do now"; and "How this site was made" on About. The section on local models itself stays: that is what the program can do. The demonstration stays as it is.
