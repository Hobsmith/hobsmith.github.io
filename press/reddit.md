<!--
Where it goes: a text post on r/LocalLLaMA, under the owner's own account. It is a draft: change it, sign it and post it, or do not.
What the owner checks first:
- Read the rules of r/LocalLLaMA on the day you post, including what they say about generated text and about posting your own project. They change. If they forbid generated text, write the post in your own words and use this one as notes only.
- https://hobsmith.work/getting-started/ leads, on a clean Linux machine, to a first merged result with the newest release; https://hobsmith.work/demo/ and https://github.com/Hobsmith/hobsmith open.
- Fill in or cut each [owner: …]. This subreddit will ask for the quantisation, the context size and the graphics card; only you know them.
- This is the one text that names the model of the demonstration run (once, with the computer and the time). Keep it at that: nothing here says which model made the site or the texts.
- The facts behind each paragraph are named in comments like <!- - F-012 - ->; they stand in facts/facts.toml. Take the comments out before posting.
-->

**Title:** A local model alone on two work items: what the checks and the second review sent back

Hobsmith is a program that takes work items from plain text files in your git repository, has a coding agent do each one, runs your checks and a review by a second session on the result, and merges only what passes. It does not replace the agent you already use (OpenCode, Claude Code): it starts it, and each step of the workflow names its own model, local or hosted. <!-- F-013 F-004 F-115 F-091 -->

[owner: one or two sentences on why you built it, in your own words.] Here is one real run, from its log, with nothing changed but private paths and a name. <!-- F-047 -->

Two files were written by hand: one requirement and one work item for a small Python tool that counts the lines, words and characters of a file. Everything after that was done by one local model, `qwen4-35b`, as both author and reviewer, on a desktop computer. The whole drive took 563 seconds and ended with two merged results. [owner: quantisation, context size and graphics card of that run.] <!-- F-048 F-387 F-388 F-049 -->

What went wrong, and what caught it:

1. The first result named its tests as Python names (`tests.test_count.CountTest...`), and the evidence for an acceptance criterion must be a file or an element of the model. Hobsmith's own check sent it back before any review. The next attempt went on in the same session and named the files. <!-- F-056 F-349 F-350 -->
2. The reviewer ran all 9 tests itself and broke copies of the code on purpose; the tests caught every change to the core behaviour. It passed the result, with one finding that did not block it: two error branches had no tests. <!-- F-343 F-344 F-342 -->
3. The workflow turned that finding into a new work item; no person wrote it. Its first result was sent back by the review: the new tests asserted only exit code 1, non-empty stderr and empty stdout, and a Python traceback satisfies all three. The second result was merged, with all 11 tests passing. <!-- F-050 F-051 F-109 -->

```
PI-DM-002: reviewer verdict `revise` with 1 finding(s)
PI-DM-002: the review sent the result back (round 1)
PI-DM-002: reviewer verdict `pass` with 0 finding(s)
```

A small model makes mistakes. What it needs around it is checks by commands, a second look by a session that did not write the code, and a limited number of tries; every loop in the workflow has a limit. You can also give the planning or the hard reviews to a bigger model and keep the hours of writing and testing local, or the other way round. <!-- F-106 F-005 F-091 -->

It runs on Linux. After `hobsmith init`, OpenCode, Pi, Antigravity and Muse Code run without a sandbox: they can do whatever you can do on that machine. A computer kept for AI work alone limits what they reach, but they can still reach your home network and use every sign-in and key stored on it. Keep only what the work needs there. <!-- F-142 F-353 F-041 -->

Start at https://hobsmith.work/getting-started/; your coding agent can do the setup with you (`hobsmith guide setup` is written for it). The whole run, with its log, is at https://hobsmith.work/demo/. The code is at https://github.com/Hobsmith/hobsmith, under the Apache License 2.0. <!-- F-093 F-123 -->

If you run agents on a local model: which step would you keep local, and which would you hand to a bigger one? [owner: keep this question or put your own.]

[owner: your name, if you sign posts here.]
