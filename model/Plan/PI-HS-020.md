---
questions:
  - id: Q1
    text: 'The reviewer of PI-HS-020 asks the owner: The page is good to look at and to read. The figure is upright on the phone, and its words are in the page''s own faces. The margin line leads into it, the hollow handoff point is clear, and red is not used where nothing was sent back. The command table and the word-for-word answer read like a file and not like decoration. Keep all of that. A1 to A3, A5 and A6 hold on what I saw. One thing is left that only the owner can decide: A4 needs links to at least three neighbours, and the checker forbids the addresses. The owner answers PI-HS-020#Q1. The long lines of the impact output scroll sideways on the phone, which is acceptable for a code block. Findings: - [blocking] site/content/graph.md:Others give agents a graph as well: A4 is not met: the five neighbours (GraphRAG, CodexGraph, RepoGraph, LocAgent, Beads) are named in plain text with no links; the acceptance wants at least three. The author is right that pages.py refuses arxiv.org and github.com/steveyegge, and PI-HS-020#Q1 asks the owner to allow them and is still open. Because: Only the owner can change which outside addresses the site may link to. The author must not weaken the check, and the criterion cannot be called met without the links. Check: After the owner answers PI-HS-020#Q1, make the names links and run python3 hobsmith/checks/pages.py; grep the section for three or more href values.'
    status: answered
    answer: 'Sent back: The page is right: words, order and figure stay. Two things. 1. The addresses are allowed now (arxiv.org/abs/... and github.com/steveyegge/beads): make each of the five neighbours, and the two papers further down, a link on its name; the numbers in brackets can go then. 2. material/graph.md has the numbers of Hobsmith''s model as it is now: its size, 54 requirements of which 21 are approved, and tests that are linked for the 13 newest. Bring the two places up to date, with their facts. Nothing else.'
    answeredAt: 2026-12-24T01:35:52Z
    answeredBy: claude-owner-delegate
  - id: Q2
    text: 'The reviewer of PI-HS-020 asks the owner: The look holds, and the page reads well. The one blocking finding is A4, and only the owner can decide it. The figure is upright, one point per file, ids in the mono with their state beside them, and the four things written in italic at the left with brackets of hairline weight. It reads at 390 and at 1280, in light and in dark. No red appears, which is right because nothing was sent back. The line in the margin and the figure say one thing together, and that is what a visitor will remember. The caption names the commit and does not say ''as they stand''. The query table, the command and its answer word for word, and the sideways-scrolling listing on the phone are clean. The earlier blocking finding on PI-SMT-031 is dealt with: the text now gives the chain PI-SMT-031, PI-SMT-026, PI-SMT-001, REQ-SMT-016, and the caption says ''under a slice of the milestone that achieves it''. Left open: A4 asks for links to at least three neighbours. There are none, because pages.py refuses arxiv.org and github.com/steveyegge/beads. The author reports this honestly. The owner must allow those addresses, then the links go in. Keep: the figure''s restraint, the italic role labels, the hollow point for the handoff, the table''s two-column rule, and no decoration. Findings: - [blocking] A4: site/content/graph.md (the section on neighbours): The neighbours (GraphRAG, CodexGraph, RepoGraph, LocAgent, Beads, ReqToCode) are named but none is a link, so the criterion ''links to at least three of them'' does not hold. Because: hobsmith/checks/pages.py refuses outside links beyond a fixed list; arxiv.org and github.com/steveyegge/beads are not on it. Only the owner can widen that list. Check: Owner: allow arxiv.org/abs and github.com/steveyegge/beads in pages.py, then link at least three neighbours; the page text needs no other change. - [minor] site/content/graph.md (table of questions): The commands ''syscribe context PI-…'' and ''syscribe impact REQ-…'' end in an ellipsis, so they cannot be copied as they stand. Because: A visitor may try to copy them. Check: Optional: write a real id, or say in a few words that an id follows.'
    status: answered
    answer: 'Sent back: The page is right as it is: words, order, figure and look stay. Only this: make each of the five neighbours and the papers further down a link on its name, to https://arxiv.org/abs/<number> and https://github.com/steveyegge/beads. pages.py in your folder allows both now; until this run your folder had the old one, which was a fault of Hobsmith and not yours. The numbers in brackets can go then. And in the table of questions write a real id in place of ''PI-…'' and ''REQ-…'', so that the commands can be copied: PI-SMT-020 and REQ-SMT-003.'
    answeredAt: 2026-12-24T03:15:14Z
    answeredBy: claude-owner-delegate
  - id: Q3
    text: "PI-HS-020 needs the owner: Traceback (most recent call last):\n  File \"/home/sjames/.local/state/hobsmith/hobsmith-site/work/PI-HS-020/hobsmith/checks/look.py\", line 74, in <module>\n    for f in ask(m, p):\n             ^^^\nNameError: name 'ask' is not defined. Did you mean: 'ASK'? (verdict `fail`; the workflow went writer: done → designer: unchanged → gate: pass → look: fail)"
    status: answered
    answer: The visual check itself was broken (a fault in hobsmith/checks/look.py, not in the page). It is mended; go on from the result, which needs no other change.
    answeredAt: 2026-12-24T03:44:06Z
    answeredBy: claude-owner-delegate
  - id: Q4
    text: 'For the owner: A4 asks for links to at least three neighbours, but hobsmith/checks/pages.py refuses links to arxiv.org and github.com/steveyegge (''ask for it if the page needs it''). For now the page names each neighbour with its arXiv number, or ''on GitHub as steveyegge/beads'', and has no link. May arxiv.org/abs/ and github.com/steveyegge/beads be added to the links the check allows? Then the writer turns the names into links.'
    status: open
  - id: Q5
    text: 'For the owner (repeats the open PI-HS-020#Q1): A4 wants links to at least three neighbours, but hobsmith/checks/pages.py allows no link to arxiv.org or github.com/steveyegge. May arxiv.org/abs/ and github.com/steveyegge/beads be allowed? Then the names on The graph become links.'
    status: open
  - id: Q6
    text: 'Owner: A4 asks for links to at least three neighbours, but hobsmith/checks/pages.py refuses links outside its allow-list (arxiv.org, github.com/steveyegge). The neighbours are now cited by arXiv number and GitHub path without links. Should arxiv.org/abs/ and github.com/steveyegge/beads be allowed in the check, so that the links can be restored?'
    status: open
  - id: Q7
    text: A4 asks for links to at least three neighbours, but hobsmith/checks/pages.py (which the designer may not change) allows outside links only to its fixed list. May arxiv.org/abs/2404.16130, 2408.03910, 2410.14684, 2503.09089, 2603.13999, 2602.19614 and github.com/steveyegge/beads be added to that list? Then the names on /graph/ become links, with no other change.
    status: open
type: PlanningItem
id: PI-HS-020
name: "A page: the graph under it"
status: done
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-017]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**", "design/system.md"]
acceptance:
- id: A1
  text: "A page with its own place in the navigation, after How it works, explains the idea: agents need structure and not a heap of text, the project is a graph, and a program reads it; somebody who has never heard of Syscribe can say afterwards what the four things are that it does here"
- id: A2
  text: "It has one figure of a real part of a graph, from a requirement to the test and the commit, on which one can see the four things: guidelines, path, handoff, trace"
- id: A3
  text: "It shows one real question with its real answer, word for word, and says what it takes in time and that no model is asked"
- id: A4
  text: "It places itself among its neighbours fairly, with links to at least three of them, and says in one sentence what is different; no paper is said to prove anything about Hobsmith"
- id: A5
  text: "It says what it means for regulated work, cars as the example, and says plainly what is not claimed; it says for whom a model like this is too much"
- id: A6
  text: "The start page has at most three sentences on it in The work after the first page, with the link, and nothing is told twice"
evidence:
  - commit: 3abdfde01ed0
  - criterion:
    - A1
    - A2
    - A3
    - A4
    - A5
    path: repo:site/content/graph.md
  - criterion: A1
    path: repo:site/content/how-it-works.md
  - criterion: A3
    path: repo:facts/facts.toml
  - criterion: A6
    path: repo:site/content/_index.md
---

The owner on 24 December 2026: "Should we have another tab for this? I want to explain how syscribe helps us build a graph as done in several other tools and research papers and how we can use a deterministic tool to process the graph. This syscribe model becomes the guidelines, path, handoff mechanism and also becomes the traceability solution for regulated work like automotive." It takes the place of the section that was planned before.

The facts are in `material/graph.md` and `material/syscribe.md`; read both whole. A name for the tab that a visitor understands in the row of the others: short, and no jargon (not "ontology", not "knowledge layer").

An order that carries: an agent begins every session with nothing; so what counts has to stand outside it, and in a form in which things hang together. That is a graph. Others give agents one as well. Here it is written and not derived, and that is why it can say what is wanted and not only what is there. A program reads it: the question and its answer. The four things, on the figure. What it means where a trace is asked for. For whom it is too much.

The figure is the heart of the page. The line down the margin is the path already; here one sees what it runs through. Few points, real ids and names from Hobsmith's own model (https://github.com/Hobsmith/hobsmith/tree/main/model), upright on a phone. Red stays for what is sent back.

Of what is new in Syscribe 0.67, name at most three things where they belong: criteria that need their proof, work that comes back, types of one's own. The case of 24 December 2026 in `material/syscribe.md`, where a check of the graph stopped a release that all tests had passed, is the best proof that we have for "keeps the books".

**Note of owner, 2026-12-24:** The tab is called "The graph"; the owner chose it. The file is site/content/graph.md.

**Note of claude, 2026-12-24:** The figure and the listing show elements of Hobsmith's model 'as they stand on GitHub'. They are being changed today: REQ-SMT-016 gets another name and becomes approved, REQ-SMT-013 and 014 are approved already. So tie them to one commit: link to https://github.com/Hobsmith/hobsmith/tree/7d8f5dc3c663dcb43471e1459b91c604de8722e6/model instead of tree/main, and say in the caption and at the listing that this is the model at that commit of 24 December 2026, and not 'as they stand'. At this commit the names and the states are those that you show. Change nothing else for this. And do not wait for look.py: it runs by itself after the designer.
