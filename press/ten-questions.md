# Hacker News: the ten hardest questions

- **Where it goes:** nowhere as it stands. Hacker News forbids generated text, so the owner answers in the thread in their own words; this file is what they read first, to know the true answer and the page that holds it. Copy no sentence of it into a comment. <!-- F-379 F-380 -->
- **What the owner checks first:** that each answer still holds for the newest release, and that each link opens.
- **What the owner fills in:** the places marked [owner: …].

Each question is written as the angriest reader would write it. The first sentence answers it; the ids are the facts in `facts/facts.toml` that carry the answer.

## 1. "This is a prompt wrapper with a git log. Every week some repository claims agents that check themselves. Why should I believe yours?"

Don't believe it; read the log. The ideas are not new, and we do not claim them. `hobsmith history <item>` shows every attempt, check and review of an item, and the run on the site is a real one: a review sent a result back because its tests would have passed with a program that crashes. <!-- F-011 F-051 -->

Link: https://hobsmith.work/demo/

## 2. "An LLM reviewing an LLM is a coin flip with more steps."

That is partly so: the reviews do not always find the mistakes. That is why your own commands decide first: the gate runs them before any review reads the result, and a failure goes back with the command's output. Put what matters into a check a computer makes; it is worth more than another review. `hobsmith check` warns when a judge shares the author's model. <!-- F-259 F-126 F-260 F-129 -->

Link: https://hobsmith.work/faq/#an-llm-reviewing-an-llm-is-a-coin-flip-why-trust-the-review

## 3. "You let AI run arbitrary commands on my machine. One hallucination and my week is gone."

Yes, some agents can, and you should know which before your first item. After `hobsmith init`, OpenCode, Pi, Antigravity and Muse Code run without a sandbox and can do whatever you can do on that machine; Claude Code and Copilot CLI write in their workspace only and have no shell. The agent works in a clone, its result stays on a branch, it cannot change the `hobsmith/` folder that holds its rules, and Hobsmith never pushes to a shared remote on its own. We recommend a computer that holds nothing else of value; that is no sandbox. <!-- F-353 F-352 F-006 F-007 F-008 F-378 F-041 -->

Link: https://hobsmith.work/faq/#you-let-ai-run-commands-on-my-machine-what-stops-one-mistake-from-ruining-my-week

## 4. "My agent makes an app in one go. Why would I need this?"

You don't, to make it. Keeping it going is another kind of work: the twentieth change is made by a session that knows nothing of the first, and it has to know what was decided and why, what must not break, and somebody has to check it. Syscribe keeps that in files beside the code; Hobsmith runs the process around it. <!-- F-117 F-118 -->

Link: https://hobsmith.work/how-it-works/

## 5. "Why not just talk to Claude Code? You invented a middle layer, and the configuration is a pile of text files."

Keep talking to it; Hobsmith starts it. It has no coding agent of its own and does not do the agent's session over again. It decides what comes around the session: which work is next, whether the result holds, when it is merged. And yes, the settings are many text files. `hobsmith init` works without touching any of them, and `hobsmith guide setup` is written so that your agent can set up the rest with you. <!-- F-115 F-112 F-113 F-069 F-332 F-019 -->

Link: https://hobsmith.work/faq/#the-settings-are-a-pile-of-text-files-do-i-have-to-learn-them-first

## 6. "So it's OpenClaw with extra steps?"

No. OpenClaw is an assistant you talk to, for many small things; Hobsmith is a workshop you give work to, that has to be right. What you get is more control over the work: a workflow you can read and change, with checks, a second look and a limited number of tries. You can use both. <!-- F-087 F-100 F-106 F-089 -->

Link: https://hobsmith.work/faq/#how-is-it-different-from-openclaw

## 7. "Your sandbox doesn't even start on Ubuntu."

That is so, when you turn it on: Ubuntu's AppArmor forbids what bubblewrap needs. A fresh `hobsmith init` asks for no bubblewrap, so nothing stops; the stop comes with `sandbox = "bwrap"`, and `hobsmith check` tells you. The way through is an AppArmor profile that grants `userns` to `/usr/bin/bwrap`. The other way out, `sandbox = "none"`, leaves the agent with everything you can do on that machine. <!-- F-040 F-359 F-360 F-358 F-357 F-039 -->

Link: https://hobsmith.work/faq/#on-ubuntu-the-sandbox-does-not-start-what-do-i-do

## 8. "Who signed off on this? Does your workflow post to the internet by itself?"

No. Nothing goes online from the workflow by itself: each publication waits until the owner allows it, or an agent does so on their behalf. For this site, the owner allows each publication, or has it allowed on their behalf. Know one default, though: as `hobsmith init` sets a project up, the workflow approves a plan that passed its review, and accepts the decisions of a merged result. Write `reserved = ["plan.approve", "adr.accept"]` to keep the last word. A requirement and a question put to a person always wait for you. [owner: who allowed this post, in your words] <!-- F-094 F-061 F-367 F-368 F-369 -->

Link: https://hobsmith.work/about/#how-this-site-was-made

## 9. "Does this really work with a local model, or is 'local' just on the label?"

It works; in the run on the site one local model on a desktop computer did everything after the person's two files, in 563 seconds, with two merged results. That was one run on one computer, not a promise. A small model makes mistakes, and that is what checks, a second look and a limited number of tries are for. Hobsmith does not install or start models: your model server does. A kind of work can be kept to local models alone. <!-- F-048 F-049 F-106 F-035 F-033 -->

Link: https://hobsmith.work/demo/

## 10. "What is it actually for, then? Who should not touch it?"

It is for work you hand over and check in the morning, not for watching. If you change code in small steps with your hand on the keyboard, a chat with a coding agent is better. It is not quick: an item goes through writing, checks and review, and often back again. It is not tried on Windows or macOS, small projects do well without a model of requirements, and it is no proof of safety or quality and no replacement for an engineer's judgement. <!-- F-088 F-092 F-073 F-071 F-068 F-178 F-074 -->

Link: https://hobsmith.work/faq/#whom-is-it-not-for
