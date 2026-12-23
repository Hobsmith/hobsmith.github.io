---
type: PlanningItem
acceptance:
- id: A1
  text: The first screen answers in ten seconds what Hobsmith is, is it for me and what the visitor gets; the headline is at most ten words and could not stand above another product.
- id: A2
  text: 'The page carries the brief''s four takeaways: not a chat and not an editor; the workflow a drawing you can read and change; no result counts because an agent says so; it runs on your machine, also with a local model.'
- id: A3
  text: The page says this site was made that way, by Hobsmith, with one local model.
- id: A4
  text: The page promises nothing that has no fact; what one needs to run Hobsmith is said when the code is there.
- id: A5
  text: Real proof stands close to each claim it proves - real output or a real picture from the material, copied into the site, with a caption; nothing is invented.
- id: A6
  text: Every number and doubtful claim element carries its fact to a fact in facts/ whose quote stands in material/ word for word.
- id: A7
  text: The line that goes with the name appears on this page if and only if the strategy places it here, and then once.
- id: A8
  text: The page carries the shared navigation and footer, and every link on it resolves.
- id: A9
  text: python3 hobsmith/checks/pages.py passes.
id: PI-HS-004
itemType: task
metadata:
- kind: page
  makes:
  - site/content/_index.md
  - facts/facts.toml
  type: Hobsmith::WorkItem
  writes:
  - site/content/_index.md
  - site/templates/**
  - site/static/**
  - facts/**
name: The start page
parent: PI-HS-001
status: done
claimedBy: hobsmith
claimedAt: 2026-12-23T13:16:55Z
evidence:
- commit: 5e2ebc32bd44
- criterion:
  - A1
  - A2
  - A3
  - A4
  - A5
  - A7
  path: repo:site/content/_index.md
- criterion: A5
  path: repo:material/demo/drive.log
- criterion: A5
  path: repo:hobsmith/kinds.toml
- criterion: A6
  path: repo:facts/facts.toml
- criterion: A7
  path: repo:strategy/strategy.md
- criterion: A8
  path: repo:site/templates/base.html
- criterion: A9
  path: repo:hobsmith/checks/pages.py
---

Write and design the start page, site/content/_index.md. Its job is the strategy's: a stranger who has never heard of Hobsmith understands what it is, whom it is for and what to do next. The first screen answers three questions in ten seconds - what is it, is it for me, what do I get: a headline of at most ten words that could not stand above another product, a line below in words the reader has already, then the one thing to do next and a proof. Carry the brief's takeaways: it is not a chat and not an editor; the workflow is a drawing you can read and change; no result counts because an agent says so - commands check it, another session judges it, and every step is recorded; it runs on your machine, also with a local model. Say plainly that this site was made that way, by Hobsmith, with one local model. What one needs for it stands in one line before the button to start. No list of weaknesses (the brief, "Confident and true"). Show rather than say: real output from material/demo/drive.log or a real picture from material/screens/, copied to site/static/img/, with a caption saying what to look at; never make up output, a quotation, a user, a number or a comparison. The line that goes with the name stands once on the whole site, where the strategy says. Work from the strategy, the register of facts and the look of the site (style sheet, mark and rules), all made by the items before this one. Use site/static/style.css and the mark; the words are Markdown and the form comes from the templates. The site is made with Zola: the words are Markdown in site/content/, the form is in site/templates/ and site/static/ (the skill `zola`). The navigation comes from the pages themselves: this page has `[extra] nav` and a `weight`, and nothing is added to other pages. Near the top stands why this is needed (the brief, "Why it is needed"; it came after the strategy was written and goes before it): to make something in one go is easy, to keep it going needs a memory and a process, and these are Syscribe and Hobsmith. Right after why it is needed stands that Hobsmith replaces no agent: it is the outer loop around the one you have (the brief, "Where it stands beside the tools that people have"). The code of Hobsmith is not public yet: at the end stands what the brief says for this time under "In this order", and no link to the code or to a page for getting started. site/content/getting-started.md, a draft of the design, is deleted. Run python3 hobsmith/checks/pages.py yourself before you finish.

**The owner has seen the first text and design of this page (23 December 2026, 17:15) and wants three things mended.** The rest is good and stays: the headline, the log with the loop on the first screen, the headings that tell the story, the calm end.

1. **"You keep the agent you like" is one block of six long sentences**, and it is one of the two most important messages of the page. The writer cuts it to a few short sentences, one thought in each. The designer shows the two loops side by side, or one inside the other: the inner one, a session of your agent (OpenCode, Claude Code), which reads, writes, runs and tries again until it
   thinks that it is done; the outer one, Hobsmith, which says what is next, whether it holds, whether it goes back, when it is merged, when you are asked. A figure in the hand of the line in the margin, or a small table; it has to work at 390 pixels and be understood without the text. Red means "sent back" in it too, and nothing else.
2. **The second half is text only**, seven sections of the same shape. Give it one more thing to look at that proves something, where it helps most: a few lines of the workflow file as it is (`hobsmith/kinds.toml` of this repository or `material/manual.md`), at "A drawing you can read and change"; or a finding of a review, word for word, from `record/`, at "No result counts because an agent says so".
   And make it shorter: what "How it works", "The run" and "About" tell anyway is one sentence here with a link. Sections that say nearly the same become one. Two minutes are enough for the whole page.
3. **The first screen is crowded.** The line on Linux, Rust and a model server goes, as nobody can install Hobsmith yet.

A source may also be a file of `hobsmith/` or `record/` for a fact, if its words are quoted.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 5).
Waits on the owner's approval of the plan: PI-HS-001#Q1.

