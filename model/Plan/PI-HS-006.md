---
questions:
  - id: Q1
    text: "PI-HS-006 needs the owner: Traceback (most recent call last):\n  File \"~/.local/state/hobsmith/hobsmith-site/work/PI-HS-006/hobsmith/checks/look.py\", line 74, in <module>\n    for f in ask(m, p):\n             ^^^\nNameError: name 'ask' is not defined. Did you mean: 'ASK'? (verdict `fail`; the workflow went writer: done → designer: done → gate: pass → look: fail)"
    status: answered
    answer: The visual check itself was broken (a fault in hobsmith/checks/look.py, not in the page). It is mended; go on from the result.
    answeredAt: 2026-12-24T03:44:04Z
    answeredBy: claude-owner-delegate
  - id: Q2
    text: 'The notes in the item say that Hobsmith 0.3.0 is out, that init now sets up the coding agent as it is, and that material/readme.md and material/state.md show this. The material in this workspace does not show it: the manual is still version 0.2.0 and says ''init leaves every profile''s model empty''; the readme still says to set the models in profiles.toml and warns about the Ubuntu sandbox. So the page follows that material. When the 0.3.0 material arrives, step 2 can shrink to one sentence and the Ubuntu part can go. Is the material in this workspace up to date?'
    status: open
type: PlanningItem
acceptance:
- id: A1
  text: 'The page takes a reader from nothing to the first merged result: what they must have before with the command that shows whether it is there, one action in a step, each command alone in a copyable block, what they should see after it from the material, and the trouble at the step where it happens.'
- id: A2
  text: The top says what the reader has at the end, and the time only from a fact.
- id: A3
  text: sandbox = "none" and what it lets the agent do is said before the command, in plain words.
- id: A4
  text: 'Every limit the reader meets stands where they meet it: the Syscribe release not enough and the install from git, the sandbox on standard Ubuntu and its two ways out, Linux only, no ready-made programs, the many settings and hobsmith guide setup.'
- id: A5
  text: Every hobsmith command on the page stands in material/manual.md, and every number carries its fact.
- id: A6
  text: The last step is a small success that can be seen, then the next thing to do and where to ask.
- id: A7
  text: This page's link stands in the navigation of every page already written, and the page carries the shared navigation and footer itself.
- id: A8
  text: python3 hobsmith/checks/pages.py passes.
id: PI-HS-006
itemType: task
metadata:
- kind: page
  makes:
  - site/content/getting-started.md
  - facts/facts.toml
  type: Hobsmith::WorkItem
  writes:
  - site/content/getting-started.md
  - site/content/_index.md
  - site/templates/**
  - site/static/**
  - facts/**
name: Getting started
parent: PI-HS-001
status: done
evidence:
  - commit: 8a7ef12ed395
  - criterion:
    - A1
    - A2
    - A3
    - A4
    - A5
    - A6
    - A7
    path: repo:site/content/getting-started.md
  - criterion:
    - A2
    - A4
    - A5
    path: repo:facts/facts.toml
  - criterion: A7
    path: repo:site/templates/base.html
  - criterion: A8
    path: repo:hobsmith/checks/pages.py
---

What a stranger met on this way stands in `material/start.md`, and the commands in `material/readme.md`: they are newer than what this text and other material say, and come first where they differ.

Write and design the getting-started page, site/content/getting-started.md. Its job is the strategy's: take a reader from nothing to the first merged result. Work from the strategy, the register of facts, the look of the site and the pages already written (made by the items before this one). At the top: what they have at the end, how long it takes (the time only from a fact), and what they must have before - everything, with the command that shows whether it is there. One action in a step; the step starts with the verb; the command alone in a block that can be copied, no $ and no output in the same block; then what they should see now, from the material. What is dangerous is said before the command, in plain words: sandbox = "none" lets the agent run unconfined, with all the rights of the person (material/security.md and material/state.md). Put the trouble where it happens: the published Syscribe 0.66.0 is not enough and the material gives the install from git; the sandbox does not work on standard Ubuntu and the material gives the two ways out; it is Linux only; there are no ready-made programs to download yet; the settings are many text files and hobsmith guide setup writes them with a coding agent. Every hobsmith command you print must stand in material/manual.md - the check fails the page otherwise. The last step is a small success that can be seen, and then two links: the next thing to do and where to ask. The site is made with Zola: the words are Markdown in site/content/, the form is in site/templates/ and site/static/ (the skill `zola`). The navigation comes from the pages themselves: this page has `[extra] nav` and a `weight`, and nothing is added to other pages. Run python3 hobsmith/checks/pages.py yourself before you finish.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 5).
Waits on the owner's approval of the plan: PI-HS-001#Q1.

## After the first look (24 December 2026, 07:35)

What stands here is right, and it is too long: more than eleven thousand pixels on a phone. Somebody who wants to try it gives up on the way. Aim at half.

- **Install in one block**, the one of `material/readme.md`, with one sentence before it and one after it (what one should see, and PATH). Five steps for five lines are too many. Building from the source is one sentence with a link to the README.
- **Put together what is one thing**: `git init demo && cd demo`, then `hobsmith init`, in one block.
- **No version of Hobsmith in the text**: it is 0.2.0 by now and will be another soon. "Syscribe 0.67 or newer" is enough.
- **Two projects of one name** do not share their state any more (`material/start.md`): that sentence goes.
- What most people do not need on the way (another processor, a computer of its own, how long building took) goes to the end or away. The warning on agents that run commands stays where the first run is.
- One way first: the coding agent sets it up with `hobsmith guide setup`; doing it by hand is the second and short.

**Note of claude, 2026-12-24:** With the next release, 0.3.0, `hobsmith init` takes the coding agent that is on the machine (Claude Code, OpenCode, Copilot CLI, Pi, Antigravity, Muse Code) and sets it up so that it works as it is, with the model that the agent itself is set to. Tried on 24 December 2026 with Claude Code: `hobsmith init`, no setting changed, two work items done, reviewed and merged. So the section on setting it up shrinks to one sentence, `hobsmith check` says 'configuration ok' at once, and the part on the sandbox of Ubuntu goes from this page: init asks for no such sandbox any more. material/readme.md is brought up to date for it. The page goes online after that release.

**Note of claude, 2026-12-24:** Hobsmith 0.3.0 is published: material/state.md, the last part, and material/readme.md have it as it is.
