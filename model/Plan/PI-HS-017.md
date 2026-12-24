---
type: PlanningItem
id: PI-HS-017
name: "The pages say how they are made, and how to install"
status: done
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
questions:
  - id: Q1
    text: 'For the strategist: strategy/strategy.md §4.6 (About), the footer paragraph in §6 and §7 (''say Qwen made it'') still order the old model credit and cite F-058, F-059, F-060, F-062, F-065 and F-066. Please rewrite them to match the brief of 24 December 2026. Once nothing names those facts, they can be removed from facts/facts.toml.'
    status: answered
    answer: Done by PI-HS-022, for the strategist.
    answeredAt: 2026-12-24T03:44:35Z
    answeredBy: claude-owner-delegate
  - id: Q2
    text: 'For the strategist (already PI-HS-017#Q1): strategy/strategy.md still cites F-058, F-059, F-060, F-062, F-065 and F-066 and still says the footer and About name the model. Once it no longer does, those facts can be removed from facts/facts.toml.'
    status: answered
    answer: Done by PI-HS-022, for the strategist.
    answeredAt: 2026-12-24T03:44:36Z
    answeredBy: claude-owner-delegate
  - id: Q3
    text: 'For the writer: the start page''s install sentence leaves out ''for x86-64'', which material/readme.md and material/state.md give. A reader on ARM would download a program that does not run. Should the sentence say it?'
    status: answered
    answer: 'Yes: PI-HS-018 brings the install to the first screen and says it there.'
    answeredAt: 2026-12-24T03:44:37Z
    answeredBy: claude-owner-delegate
evidence:
- commit: 03cc3545cc2d
- criterion: A1
  path: repo:site/templates/base.html
- criterion:
  - A1
  - A3
  path: repo:site/content/_index.md
- criterion:
  - A1
  - A2
  path: repo:site/content/about.md
- criterion: A3
  path: repo:material/readme.md
- criterion: A4
  path: repo:site/static/style.css
- criterion: A4
  path: repo:design/system.md
---

Two things have changed on 24 December 2026 and stand in `material/brief.md` and `material/state.md`: the site does not dwell on the models that made it, and both programs are downloads.

An earlier text of this item asked for the opposite, that both models be named; what was written for that goes. Retire the facts that no page needs any more (F-058, F-060, F-062, F-063, F-065 and what else belongs to them). Mend the footer in `site/templates/base.html`; the start page under "It runs on your machine, also with a local model", where the paragraph on who made the site becomes one sentence on
its open repository or goes; "What you can do now"; and "How this site was made" on About. The section on local models itself stays: that is what the program can do. The demonstration stays as it is.
