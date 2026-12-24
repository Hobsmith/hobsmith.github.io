---
questions:
  - id: Q1
    text: "PI-HS-007 needs the owner: Traceback (most recent call last):\n  File \"~/.local/state/hobsmith/hobsmith-site/work/PI-HS-007/hobsmith/checks/look.py\", line 74, in <module>\n    for f in ask(m, p):\n             ^^^\nNameError: name 'ask' is not defined. Did you mean: 'ASK'? (verdict `fail`; the workflow went writer: done → designer: done → gate: pass → look: fail)"
    status: answered
    answer: The visual check itself was broken (a fault in hobsmith/checks/look.py, not in the page). It is mended; go on from the result.
    answeredAt: 2026-12-24T03:44:05Z
    answeredBy: claude-owner-delegate
  - id: Q2
    text: 'For the owner, on A5: the item asks the page to say that this site was made ''with one local model'', but material/brief.md (the owner, 24 December 2026) now says the site names no model and claims neither that one model nor a local one made everything. The page follows the brief: it says the site went through the same kind of workflow, driven by Hobsmith, and links to About; it does not say ''one local model''. Should it say more?'
    status: answered
    answer: 'Right as you did it: the brief wins, and the page names no model as the maker of the site.'
    answeredAt: 2026-12-24T09:01:46Z
    answeredBy: claude-owner-delegate
  - id: Q3
    text: 'For the owner: the item says the code of Hobsmith is not public, but the brief now says it is. The page puts no link to the code either way (the footer already has one). Is that what you want here?'
    status: open
type: PlanningItem
acceptance:
- id: A1
  text: 'The page tells the real run of 23 December 2026 from the material only: what the person wrote, what the local model did alone, the 563 seconds and two merged results, the work item made from a review remark, the result sent back and done again, the 11 tests passing.'
- id: A2
  text: Every number and claim a reader may doubt carries its fact to a fact whose quote stands in material/ word for word.
- id: A3
  text: Real pieces of the run stand on the page - drive log, histories, merged result messages, the agent's code, the screenshots - copied into the site where used, with captions and alt text; no output is invented.
- id: A4
  text: The failed starts are told too, as the material tells them; the page does not pretend a smooth run.
- id: A5
  text: The page says the pages the visitor reads were made the same way, by Hobsmith, with one local model.
- id: A6
  text: This page's link stands in the navigation of every page already written, and the page carries the shared navigation and footer itself.
- id: A7
  text: python3 hobsmith/checks/pages.py passes.
id: PI-HS-007
itemType: task
metadata:
- kind: page
  makes:
  - site/content/demo.md
  - facts/facts.toml
  type: Hobsmith::WorkItem
  writes:
  - site/content/demo.md
  - site/content/_index.md
  - site/templates/**
  - site/static/**
  - facts/**
name: The demonstration page
parent: PI-HS-001
status: done
evidence:
  - commit: 60a7c8eda650
  - criterion:
    - A1
    - A3
    - A4
    - A6
    path: repo:site/content/demo.md
  - criterion: A1
    path: repo:material/demo/drive.log
  - criterion: A2
    path: repo:facts/facts.toml
  - criterion:
    - A2
    - A7
    path: repo:hobsmith/checks/pages.py
  - criterion: A3
    path: repo:site/static/img/run-web-light.png
  - criterion: A4
    path: repo:material/demo/history-1.txt
  - criterion: A6
    path: repo:site/templates/base.html
  - commit: 60a7c8eda650
    criterion: A5
    rationale: The page says the site was made the same way, by Hobsmith, but does not say 'with one local model', because material/brief.md now says the site names no model. This waits on the owner's answer to PI-HS-007#Q2.
---

Write and design the demonstration page, site/content/demo.md. Its job is the strategy's: the real run of 23 December 2026, told from the material only. Work from the strategy, the register of facts, the look of the site and the pages already written (made by the items before this one). What a person wrote (REQ-DM-001.md and PI-DM-001.md) and what came after, done without them by one local model, qwen4-35b, on a desktop computer with two graphics cards of 16 GB each: 563 seconds, two merged results (material/demo/drive.log). The work item no person wrote, PI-DM-002.md, made by the workflow of a remark the first review left open; its first result was sent back by the review, the second was merged. The code the agent wrote, count.py and test_count.py, with all 11 tests passing, one of them standing there before. Tell the failed starts too, as material/README.md and history-1.txt tell them: the sandbox did not work on this Ubuntu, and then the test had hidden the settings of OpenCode. Real pieces of the run stand on the page - excerpts of the drive log, the histories, the merged result messages with their evidence, the screenshots from material/screens/ - copied to site/static/img/ where used, each with a caption saying what to look at and alt text; never make up output. Say that the pages the visitor is reading were made the same way, by Hobsmith, with one local model. Every number and claim a reader may doubt carries its fact to a fact quoting material/ word for word; private paths stay out. The site is made with Zola: the words are Markdown in site/content/, the form is in site/templates/ and site/static/ (the skill `zola`). The navigation comes from the pages themselves: this page has `[extra] nav` and a `weight`, and nothing is added to other pages. The code of Hobsmith is not public yet (the brief, "In this order"): no link to it, and nothing that a reader could only do with it. Run python3 hobsmith/checks/pages.py yourself before you finish.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 5).
Waits on the owner's approval of the plan: PI-HS-001#Q1.
