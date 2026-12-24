<!--
Where it goes: the owner's own blog, under the owner's name. It is a draft: change it, sign it and post it, or do not.
What the owner checks first:
- https://hobsmith.work/getting-started/ leads, on a clean Linux machine, to a first merged result with the newest release.
- https://hobsmith.work/demo/ and https://github.com/Hobsmith/hobsmith open, and the repositories are public.
- Every [owner: …] is filled in or cut. Nothing in this draft says which model made the site, and it should stay so.
- The facts behind each paragraph are named in comments like <!- - F-012 - ->; they stand in facts/facts.toml. Take the comments out before posting.
-->

# Hobsmith: you write down the work, and come back to it checked

Hobsmith takes work items from a plain-text model in your git repository, has a coding agent do each one, runs your checks and a second review on the result, and merges only what passes. What is different: it does not replace the agent you already use. It runs around it. <!-- F-013 F-004 F-111 -->

## The work after the first page

[owner: one or two sentences on the evening this started for you, in your own words.]

Creating one-shotted HTML pages or applications is one thing, but creating and maintaining applications needs a process and guidelines, checks and balances. The twentieth change is made by a session that knows nothing of the first. It has to know what was decided and why, and what must not break. And somebody has to check it. <!-- F-110 F-117 -->

So there are two programs. Syscribe is the memory: requirements, decisions, tests and work items as plain text files beside the code, checked for how they hang together. Hobsmith is the process: which item is next, who does it, what is checked, how often it may be tried again, and when a person is asked. <!-- F-012 F-118 F-113 -->

## The inner loop and the outer loop

The inner loop is one session. A coding agent such as OpenCode or Claude Code reads, writes, runs and tries again until it thinks it is done. Those tools are good at that, and they get better every month. I do not want to replace them. <!-- F-112 F-111 -->

Hobsmith is the outer loop. It starts the agent that a step names and decides nothing by itself: the workflow is a graph you can read and change. Your commands check the result first, then an agent of another profile reviews it. A failure goes back to the author, every loop has a limit, and `hobsmith history` shows every attempt. <!-- F-115 F-003 F-126 F-004 F-005 F-011 -->

You keep the agent you like, and can give another agent or model to each step. More tools can be joined by an adapter. <!-- F-114 F-122 -->

## What a night looks like

From the log of a real run on one desktop computer, after a person wrote two files and left: <!-- F-047 F-048 -->

```
PI-DM-002: reviewer verdict `revise` with 1 finding(s)
PI-DM-002: the review sent the result back (round 1)
PI-DM-002: reviewer verdict `pass` with 0 finding(s)
PI-DM-002: passed; result on branch hobsmith/PI-DM-002 (every gate check passed, and the review passed; merged by the workflow)
```

No person wrote that item: the workflow made it from a remark the first review had left open. Its first result went back because the tests would also have passed for a program that crashes. In this run, on that computer, the whole drive took 563 seconds. <!-- F-050 F-051 F-049 -->

## Whom it is for

First, it is for people who have a model running on their own machine and now want to give it real work. A small model makes mistakes; checks, a second look and a limited number of tries are for that. In the evening you give the computer work; in the morning there is a list of what was done, what was sent back and what needs an answer. [owner: a sentence on your own such machine, if you want to say it.] <!-- F-383 F-106 F-092 F-386 -->

It is also for developers tired of watching over their coding agent, and for engineers who must show which requirement, decision and test the code answers to. For a quick change with you watching, a chat with your agent is better. <!-- F-384 F-385 F-073 -->

It is not for code alone: the site at hobsmith.work was made with it. <!-- F-295 -->

## Before you start

Hobsmith runs on Linux. After `hobsmith init`, OpenCode, Pi, Antigravity and Muse Code run without a sandbox, and can do whatever you can do on that machine. <!-- F-142 F-353 -->

## Where to begin

Start with https://hobsmith.work/getting-started/: it goes from nothing to a first merged result, and your coding agent can do the setup with you. Then read the run at https://hobsmith.work/demo/. The code is at https://github.com/Hobsmith/hobsmith, under the Apache License 2.0. <!-- F-093 F-123 -->

[owner: the one question you want readers to answer.]

[owner: your name.]
