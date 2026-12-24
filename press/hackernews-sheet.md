# Hacker News: a sheet of facts and likely questions

**This is not a text to post.** The guidelines of Hacker News say: "Don't post generated text or AI-edited text. HN is for conversation between humans." So this office writes no post and no comments for HN. The owner writes the post alone, in their own words, and answers in the thread themselves. This sheet holds only facts with their sources, the questions that will probably come, and what must work before posting. Copy no sentence of it into the post. <!-- F-379 F-380 -->

- **Where it goes:** nowhere. It is a sheet for the owner, who writes a "Show HN" post of their own.
- **What the owner checks first:** the list "Before you post" at the end. Every item there must hold on the day.
- **What the owner fills in:** nothing here. What only you can say (why you made it, what you want to hear back) goes straight into your own post: [owner: your reason for making Hobsmith, in your words] and [owner: the one question you want the thread to answer].

## What the rules ask

From the guidelines, as this office's skill for launch posts sums them up: something that people can try, your own work, being there to talk, no asking for votes, and a title that starts with "Show HN" and has no praise in it. Read the guidelines and the Show HN rules again on the day; they are the authority, not this sheet. <!-- F-381 -->

- Something people can try: both programs are downloads and the code is public; Hobsmith is under the Apache License 2.0. <!-- F-123 F-141 -->
- Your own work: Syscribe and Hobsmith are by the same author. <!-- F-012 -->
- Being there to talk: plan a few hours in the thread after posting. [owner: when you can be there]
- No asking for votes, anywhere: not in the post, not in a chat, not on another site.
- No date and no promise of a release, in the post or in the thread. <!-- F-382 -->

## Facts that may be worth telling

Each line is a fact of `facts/facts.toml`, with its id; the source and the exact quote stand there. Pick what fits your own story; you do not need all of it.

What it is

- Hobsmith takes the work items from a Syscribe model, has AI agents do them, checks and reviews every result, and merges what passes. <!-- F-013 -->
- Syscribe keeps requirements, decisions, architecture, tests and work items as plain text files in a git repository, and checks how they hang together. It is useful without Hobsmith. <!-- F-012 -->
- It forms the outer loop: which work is next, who does it, whether the result holds, whether it goes back, when it is merged, when a person is asked. It does not replace the coding agent; it starts it. <!-- F-111 F-113 F-115 -->
- The workflow is a graph in `kinds.toml`, written by the project; Hobsmith walks it and decides nothing itself. Every loop has a limit, and an arbiter decides when a review keeps failing. <!-- F-003 F-005 F-137 -->
- A result is judged by something other than its author: the gate's commands first, then an agent of another profile. <!-- F-004 F-126 -->
- It is not for code alone: this site was made with it. <!-- F-295 -->

What it needs

- Linux on x86-64, git 2.40 or newer, curl, and a coding agent that is set up with a model. No Rust and no compiler for the downloads. Not tried on Windows or macOS. <!-- F-142 F-188 F-311 F-068 -->
- `hobsmith init` takes the coding agent on the machine as it is: Claude Code, OpenCode, Copilot CLI, Pi, Antigravity or Muse Code. <!-- F-332 -->
- Not a hosted service: no account, and Hobsmith sends nothing to its author. What goes to a hosted model leaves the machine. <!-- F-034 F-033 -->

Safety: say this unasked, early in the thread if not in the post

- After `hobsmith init`, OpenCode, Pi, Antigravity and Muse Code run without a sandbox and can do whatever you can do on that machine. Claude Code and Copilot CLI write in their workspace only and have no shell. <!-- F-353 F-352 -->

The run in `material/demo/` (a fact of that run, on that computer, not what a reader will get)

- One person wrote two files; everything after was done by one local model on a desktop computer, in 563 seconds, with two merged results. <!-- F-048 F-049 -->
- The review sent the first result of `PI-DM-002` back: its tests would have passed with a program that crashes. The final review deleted a branch of the code on a copy and saw the test fail. <!-- F-051 F-052 -->
- `PI-DM-002` itself was written by no person: the workflow made it of a remark the first review had left open. <!-- F-050 -->
- If someone asks which model and which computer: `qwen4-35b`, on a computer with two graphics cards of 16 GB each. Name it only when asked; the site does not dwell on models. <!-- F-048 F-055 -->

Where things are

- Getting started, to a first merged result: https://hobsmith.work/getting-started/
- The run, with its log: https://hobsmith.work/demo/
- Four results of this site that were sent back, and why: https://hobsmith.work/sent-back/
- Questions and answers: https://hobsmith.work/faq/
- Hobsmith: https://github.com/Hobsmith/hobsmith. Syscribe: https://github.com/sjames/syscribe. A whole project driven by Hobsmith, this site: https://github.com/Hobsmith/hobsmith.github.io <!-- F-014 F-015 F-125 -->

## Questions that will probably come

The ten hardest have short answers, with their facts, in `press/ten-questions.md`. Read those before posting; answer in your own words. The others:

| Question | Where the answer stands |
|---|---|
| What do I need to try it? | https://hobsmith.work/faq/#what-do-i-need |
| Does anything leave my machine? | https://hobsmith.work/faq/#does-anything-leave-my-computer |
| What does it do to my repository? Does it push? | https://hobsmith.work/faq/#what-does-it-do-to-my-repository |
| How long does an item take? | https://hobsmith.work/faq/#how-long-does-it-take |
| Can the author and the reviewer be different models? | https://hobsmith.work/faq/#can-the-author-and-the-reviewer-be-different-models |
| My field needs a trace from requirement to code. Does this help? | https://hobsmith.work/faq/#my-work-has-to-show-why-the-code-is-as-it-is-will-an-ai-in-my-model-make-the-trail-worse |
| Was this site written by AI? Which model? | Yes, with Hobsmith: https://hobsmith.work/about/#how-this-site-was-made. Which model: [owner: whether and how you answer this; the site names none] |
| How do I add my own checks, or another agent? | https://hobsmith.work/extending/ |
| How do I report a security problem? | "Report a vulnerability" on the Security tab of the repository, not in an issue. <!-- F-045 --> |

## Before you post

- [ ] On a clean Linux machine, the download commands of https://hobsmith.work/getting-started/ install both programs, and the page leads to a first merged result. [owner: done on …]
- [ ] The newest release on https://github.com/Hobsmith/hobsmith/releases is the one the pages install.
- [ ] Every link in this sheet and on the start page opens, the three repositories are public, and issues are open on them.
- [ ] `material/demo/` and https://hobsmith.work/demo/ still tell the same run.
- [ ] You can be in the thread for the next hours.
- [ ] Your post says, in your own words, what runs without a sandbox after `hobsmith init`.
