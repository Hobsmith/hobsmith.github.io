---
type: PlanningItem
acceptance:
- id: A1
  text: Every question is one a real visitor arrives with - from the strategy's objections and the audiences' doubts - and each is answered in its first sentence; no question is invented to be easy.
- id: A2
  text: What a reader needs in order to succeed, and what could do them harm, stands in the answer where it belongs.
- id: A3
  text: The page says whom Hobsmith is not for and what is better there, without running down any other tool.
- id: A4
  text: 'The page says what Hobsmith is not: not a hosted service with an account, not a proof of safety or quality, no replacement for the judgement of an engineer.'
- id: A5
  text: 'The answers are confident and true, as the brief says, and no claim stands without a fact.'
- id: A6
  text: Every number and doubtful claim carries its fact to a fact in facts/.
- id: A7
  text: This page's link stands in the navigation of every page already written, and the page carries the shared navigation and footer itself.
- id: A8
  text: python3 hobsmith/checks/pages.py passes.
id: PI-HS-008
itemType: task
metadata:
- kind: page
  makes:
  - site/content/faq.md
  - facts/facts.toml
  type: Hobsmith::WorkItem
  writes:
  - site/content/faq.md
  - site/content/_index.md
  - site/templates/**
  - site/static/**
  - facts/**
name: Questions and answers
parent: PI-HS-001
status: done
evidence:
- commit: 90431035fc28
- criterion:
  - A1
  - A2
  - A3
  - A4
  - A5
  - A7
  path: repo:site/content/faq.md
- criterion:
  - A2
  - A5
  - A6
  path: repo:facts/facts.toml
- criterion: A8
  path: repo:hobsmith/checks/pages.py
---

Write and design the questions-and-answers page, site/content/faq.md. Its job is the strategy's: answer the questions a stranger really arrives with, and give them what they need to begin. Work from the strategy, the register of facts, the look of the site and the pages already written (made by the items before this one). Take the questions from the strategy's five hardest objections and from the doubts of the three audiences; answer each in its first sentence, then the detail; invent no question to make it easy. Among them: what do I need (Linux, git, Rust, Syscribe with the command that installs the right one); how do I use the sandbox on Ubuntu, and what sandbox = "none" lets an agent do; which models work, and can I use my own; can author and reviewer be different models; how long does it take, and why is that no loss at night; what does it do to my repository; does anything leave my computer; how is it different from a chat with an agent, and from OpenClaw (the brief has the answer). Be confident and true, as the brief says under "Confident and true": every claim has its fact, and never that it certifies or proves something. How a weakness is reported follows material/security.md if the strategy places it here. Every number and doubtful claim carries its fact. The site is made with Zola: the words are Markdown in site/content/, the form is in site/templates/ and site/static/ (the skill `zola`). The navigation comes from the pages themselves: this page has `[extra] nav` and a `weight`, and nothing is added to other pages. One of the questions is "My agent makes an app in one go. Why would I need this?" The brief has the answer under "Why it is needed". One of the questions is "Do I have to give up OpenCode or Claude Code?" The brief has the answer under "Where it stands beside the tools that people have". The code of Hobsmith is not public yet (the brief, "In this order"): no link to it, and nothing that a reader could only do with it. Run python3 hobsmith/checks/pages.py yourself before you finish.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 5).
Waits on the owner's approval of the plan: PI-HS-001#Q1.

