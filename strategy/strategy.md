# Strategy — the public pages and texts of Hobsmith

PI-HS-002. Every later item of this goal reads this file before it writes a word, and the register
of facts in `facts/facts.toml`. A number, or any claim a reader may doubt, carries the id of its
fact: `data-fact="F-001"` on an HTML element, `<!-- F-001 -->` in a Markdown paragraph. If a fact a
page needs is not in the register, add it there first; never change a claim that pages use, add
another. A result from one run is told as that: "in this run, on this computer". It is not what a
reader will get.

## 1. Whom we speak to

The brief names three groups, in this order. The material corrects the second and puts a boundary
round all three. Each group: their situation, what keeps them awake, what they use today, why they
would not believe us, and the one thing that would change their mind.

### 1.1 The one with a machine at home

**Situation.** A computer with a good graphics card stands in the house, for AI work alone; by day
idle for much of the time, in the evening given work, and in the morning a list of what was done,
what was sent back and what needs an answer (F-092). Many of them try a personal assistant such as
OpenClaw first; a small model makes mistakes, and that is what a workflow with checks, a second
look and a limited number of tries is for (F-106).

**What keeps them awake.** The model that was told to fix the tests and quietly broke something
else; hours of agent output they dare not merge unread; a frontier API bill for work a local model
could do (F-029).

**What they use today.** A chat with an assistant or a coding agent; a script around one; doing it
by hand; or not at all.

**Why they would not believe us.** Every week a new repository claims agents that check themselves;
here the checks are text files you can read (F-069), and `hobsmith history <item>` shows every
attempt, check and verdict (F-011).

**What would change their mind.** The real log of the demonstration: a review that sent a result
back, a work item no person wrote, and a reviewer that deleted the author's code on a copy to prove
the tests fail (F-050, F-051, F-052).

### 1.2 The one tired of watching — corrected

**Situation.** Uses a coding agent every day and knows the drill: give a task, catch the confident
mistake. The material puts a boundary here: Hobsmith is not a tool for quick changes with a person
watching — a chat with a coding agent is better for that (F-073). So we reach this group with work
that may take the night (F-071), not with their whole day, and we say so on the page. That sentence
is what makes an agent user nod.

**What keeps them awake.** The review backlog of agent-made changes nobody watched closely enough;
the "it is done" that is not done.

**What they use today.** A chat with a coding agent in the terminal; CI; their own scripts; or more
careful prompting.

**Why they would not believe us.** An LLM reviewing an LLM is a coin flip with more steps, and the
author and the reviewer may be the same model (F-070).

**What would change their mind.** The gate: their own tests and commands, run by a computer, before
any review (F-004); and a history that shows every attempt, check and verdict (F-011).

### 1.3 The one who must show why

**Situation.** A field where one has to show which requirement, which decision, which test the code
hangs on. The product's model already holds requirements, decisions, architecture and tests as plain
text in a git repository (F-012); what Hobsmith adds is the record: who did what, when, and what
judged it (F-010).

**What keeps them awake.** The question "why is this code here?", and a decision made in a chat six
months ago that nobody can find.

**What they use today.** A ticket system; a wiki; decisions written by hand and never updated; or
nothing.

**Why they would not believe us.** An AI writing into the model of record can make the trail worse,
not better.

**What would change their mind.** That Hobsmith never accepts a decision or approves a plan for the
owner unless the owner delegated it (F-008), and that a merged result carries the evidence for each
of its acceptance criteria (F-099).

### 1.4 Not for — say it, so that person nods

- You want an assistant to talk to all day. OpenClaw and the like do that; one can use both (F-087).
- You change code in small steps, hand on the keyboard. A chat with a coding agent is better (F-073).
- You are on Windows or macOS. Not tried there (F-068).
- You want a file to download and double-click. There is none: it is built from the source, with
  Rust (F-023).
- You need a certificate of safety or quality. It is not a proof of safety or quality, and no
  replacement for the judgement of an engineer (F-074).

## 2. What we say

**Why it is needed — the first message; the start page is built on it** (F-110, F-012, F-013):

To make something in one go is easy, and a fine thing. To keep it going needs a memory and a
process: the twentieth change is made by a session that knows nothing of the first, and it has to
know what was decided and why, what must not break, and somebody has to check it. Syscribe is the
memory — requirements, decisions, tests and work, and how they hang together, in files beside the
code. Hobsmith is the process — who does what, what is checked, how often it may be tried again,
when a person is asked. The owner's words stand behind it (F-110): "Creating one-shotted HTML pages
or applications is one thing, but creating and maintaining applications needs a process and
guidelines, checks and balances. The combination of Hobsmith and Syscribe gives us that."

Page sentence: "A model makes a page or a small application in one go, and that is a fine thing.
What comes after is another kind of work: the twentieth change, by a session that knows nothing of
the first. It has to know what was decided and why, what must not break, and somebody has to check
it. Syscribe is the memory — requirements, decisions, tests and work, in files beside the code.
Hobsmith is the process — who does what, what is checked, and when you are asked."

It stands near the top of the start page. Say it as something the reader knows from their own
evenings, without a word against those who make things in one go, and without numbers that we do
not have.

> Never: "One-shot AI dies in production. Hobsmith is the complete lifecycle solution."

**The outer loop — the second message, right after the first and before the workflow** (F-111,
F-112, F-113, F-114, F-036, F-115):

The owner's words (F-111): "We don't want to replace harnesses that are good at what they do. For
example OpenCode, Pi, Claude, etc. We are forming the outer loop." The inner loop is one session: a
coding agent such as OpenCode or Claude Code reads, writes, runs and tries again until it thinks
that it is done; those tools are good at that and get better every month, and Hobsmith does not do
it over again — it starts them (F-112). The outer loop is Hobsmith: which work is next, who does
it, whether the result holds, whether it goes back, when it is merged, when a person is asked; and
then the next work (F-113). So nobody has to give up a tool, and what the tool learns to do better,
the outer loop gets as well (F-114).

Page sentence: "You keep the agent you like. Hobsmith does not do its work over again: it starts
the coding tools that work today, OpenCode and Claude Code among them, and forms the outer loop
around them — which work is next, whether the result holds, when it is merged, when you are asked.
What the tool learns to do better, the outer loop gets as well."

It answers the first question of everybody who has an agent already: "Do I have to switch?" It
stands on the start page, right after why it is needed. Name OpenCode and Claude Code as the tools
that work today (F-036); of others, Pi among them, say only that a tool is joined by an adapter,
and that more can be added (F-115). The line in the margin goes back in a loop and then carries
on — that is the outer loop — and a page may say so once, in passing.

> Never: "Not another coding agent — the outer loop that makes every agent you own ten times better."

**The one line that must stay if the reader reads only one line** — the start page, first paragraph
(F-088, F-090, F-004, F-013):

You write down what you want; Hobsmith has agents do it, checks every result with your own tests and
a second look, and merges only what passes.

> Never: "The autonomous AI workforce that runs your business while you sleep."

**Supporting 1 — the workflow is yours.** A drawing you can read and change; Hobsmith decides
little by itself (F-089, F-003, F-030).

Page sentence: "The workflow is a file you can read and change: who does what, what is checked, how
often a thing may be tried again, and when you are asked. Hobsmith walks it and decides nothing
itself."

> Never: "An intelligent workflow engine that adapts seamlessly to how your team works."

**Supporting 2 — no result counts because an agent says so.** Commands check it, another session
judges it, every step is recorded (F-090, F-004, F-011). The proof from the run: the review sent a
result back because the tests were weak, and the reviewer proved the fix by breaking the code on a
copy (F-051, F-052).

Page sentence: "A result passes because your tests pass and another session judged it — not because
an agent says it is done. Every step is in the history."

> Never: "Guaranteed, bug-free results, certified by AI."

**Supporting 3 — it runs on your machine, with the models you choose.** (F-037, F-034, F-091,
F-033.)

Page sentence: "Hobsmith runs on your own machine. Each step names its model: a local one for the
many hours, a hosted one for the hard cases, or a kind of work kept to local models alone. There is
no account, and nothing is sent to its author."

> Never: "The most secure platform for enterprise AI — your code never leaves the building."

## 3. The voice — rules a writer can apply

The brief's words: plain, exact, a little dry; one developer to another; simple English, as many
readers are not native speakers (F-095).

1. The point in the first sentence. Then the reason, then the detail. No warming up, no summing up
   at the end.
2. Verbs do the work. Cut the -tion and -ment words and "is able to": "Hobsmith runs your tests"
   beats "provides automated validation".
3. One thought in a sentence. Mix lengths: after two longer sentences, a short one. If a sentence
   needs a second reading, cut it in two.
4. Concrete before general: the file, the command, the minute it happened.
5. Speak to "you", about what you do and get. "We" only where a person really speaks.
6. British spelling. Sentence case in headings. Numbers as figures.
7. Simple English: short words, no idioms that need a second language. A term explained where it
   first stands, in half a sentence, and then the same word always.
8. Dry humour about the hob at most once on a page, and the joke must also be true. No fireplaces,
   no fairy-tale look, no night scenery (F-082).
9. Every number and every claim a reader may doubt carries its fact id. No number without a fact.
10. What a reader needs in order to succeed is told where they need it, as an instruction, without
    apology (F-105). A direct question gets a true answer, short (F-104).
11. Cut a tenth before you send it. Read it as if aloud, to a colleague across the table: whatever
    you would not say there, goes.

> Never: the advertising words the check forbids — revolutionary, game-changing, cutting-edge, seamless, effortless, unleash, supercharge, next-gen, world-class, unparalleled, empower, leverage, elevate, delve, robust, certified, guaranteed, bug-free, error-free, 100 % — and the machine tells: "not just X, but Y", rows of three for the rhythm, a question as a heading answered by the next line, "Here's the thing", "simply", "just", "easily", "powerful", "modern", "truly", a bold word at the start of every line of a list, sections of the same shape, an aphorism to close a section, "whether you're a … or a …", "Say goodbye to".

## 4. The seven pages — each one job

The file names below are for the design item (PI-HS-003) and the page items (PI-HS-004 to 009).

### 4.1 The start page — `site/index.html`

- Who arrives: anyone, from a link on Hacker News, Reddit or LinkedIn, a friend, or a search. Knows
  nothing.
- The question in their head: "What is this, and why should I care?"
- What they know when they leave: it is not a chat and not an editor — you write down what you want
  and come back to finished, reviewed work, or to a clear question (F-088); it runs on your machine,
  also with a local model (F-037); no result counts because an agent says so (F-090).
- The one thing they do next: read how it works — or open the demonstration, if they are the sceptic.
- The line that goes with the name stands here, once (see 6).

### 4.2 How it works — `site/how-it-works.html`

- Who arrives, from where: the start-page reader, from the link on it. The question: "What actually
  happens to my work item, and who decides what?"
- What they know when they leave: the product is described in plain-text files, the model in
  Syscribe (F-012, F-013); the workflow is a graph you write — Hobsmith walks it and decides nothing
  itself (F-003, F-098); an item is claimed in the model, run in a workspace, judged by gate
  commands and a review of another profile, and merged on a local branch (F-006, F-004); loops are
  bounded and an arbiter decides (F-005); every step is recorded and `hobsmith history <item>`
  shows it (F-010, F-011); the `hobsmith/` folder is protected, so an agent cannot change its own
  rules or checks (F-007).
- The one thing they do next: getting started, or the demonstration.

### 4.3 Getting started — `site/getting-started.html`

- Who arrives, from where: the reader who wants to try it, from the start page or a search. The
  question: "Can I run this today, on my machine?"
- What they know when they leave what it needs, as an instruction, without apology (F-105): Linux
  (F-068); built from the source with Rust (F-023); Syscribe installed from its git with
  `cargo install --locked --git https://github.com/sjames/syscribe syscribe` (F-067, F-108); an
  agent tool and a model server, or hosted models (F-036, F-035); and a computer that holds nothing
  else of value, which the owner recommends, with what an agent can do without a sandbox said before
  the step (F-042, F-107). The first way: tell your coding agent to run `hobsmith guide setup` and
  set up your project with you (F-093, F-019, F-020); the second: by hand. Then `hobsmith init`
  (F-016, F-017), `hobsmith check` (F-024) and one small item with `hobsmith run` (F-028). The
  33-second build is told as it happened, in that run on that computer (F-022); the settings are
  named as many text files (F-069).
- The one thing they do next: give it one small work item.

### 4.4 The demonstration — `site/demo.html`

- Who arrives, from where: the sceptic, from the start page or Hacker News. The question: "Did this
  really happen?"
- What they know when they leave: a real run of 23 December 2026, nothing changed but private paths
  and the name of a person (F-047); one person wrote the requirement and the first item, and one
  local model did everything after (F-048, F-055); 563 seconds and two merged results (F-049); an
  attempt sent back for something missing (F-056); a review that sent a result back for weak tests
  (F-051); a follow-up item no person wrote (F-050); the failed starts visible too (F-054); the real
  log and the pictures of `hobsmith web` (F-057).
- The test count: the run's 11 tests are 10 in test_count.py and 1 in test_start.py (F-053), and
  the final review verified on the checkout that they pass (F-052). The page may quote the run's
  own words — "Verified independently on the checkout (11 tests pass)" (F-052) or "all 11 tests
  pass" (F-109) — marked as the count of that run, on that checkout. A quotation stands only
  behind the fact that carries it word for word; a number never stands without its fact.
- The one thing they do next: questions and answers, or getting started.

### 4.5 Questions and answers — `site/questions.html`

- Who arrives, from where: the doubting reader, from any page or a search with a doubt. The
  question: theirs — safe? LLM judging LLM? How is this different from OpenClaw?
- What they know when they leave: a true, short answer to each question asked (F-104), with "that is
  so" where it is so; what could do the reader harm, said before the step (F-107); and whom it is
  not for (1.4, F-086).
- The one thing they do next: the demonstration log, or getting started.

### 4.6 About — `site/about.html`

- Who arrives, from where: the person checking who is behind it, from a footer link. The question:
  "Who made this, and how was this site made?"
- What they know when they leave: the name and the hob tale, no costume (F-080, F-082); no name of
  a person stands here or anywhere on the site (F-101); how this site was made: Qwen on the owner's
  computer with two GeForce RTX 5070 Ti cards, no page written
  or mended by hand (F-058, F-059, F-065), the same model wrote and judged in separate sessions and
  the checks are programs (F-060), a person decides what is published (F-061), and the office itself
  and the material were prepared with Claude — said here, because whoever reads "made by a local
  model" has a right to know it (F-062); the roles, the workflow and the checks are in the site's
  own repository (F-064); how to take part (F-077).
- The one thing they do next: take part, or start.

### 4.7 The page for addresses that do not exist — `site/404.html`

- Who arrives, from where: anyone, by a mistyped or dead address. The question: none; only mild
  confusion.
- What they know when they leave: the address does not exist, and here is the way back. One dry line
  about the hob at most; nothing else is asked of it.
- The one thing they do next: the start page.

## 5. The five hardest objections — as the reader would say them

The press texts and the answers page use these. Each answer is honest; where it is so, it says so.

1. **"This is a prompt wrapper with a git log. Every week some new repository claims agents that
   check themselves. Why should I believe yours?"**
   The ideas are not new, and we do not claim them. What is checkable: `hobsmith history <item>`
   shows every attempt, check and verdict (F-011), and in the demonstration the reviewer deleted a
   branch of the author's code on a copy and proved the tests fail (F-052). Judge the log, not the
   claim.

2. **"An LLM reviewing an LLM is a coin flip with more steps. Your second look is the same model
   that made the mistake."**
   Your own tests decide first: the gate runs your tests and commands, by a computer, before any
   review (F-004). And the second look is honest about itself — the author and the reviewer may be
   the same model, and Hobsmith warns about that (F-070). A review is one check among several,
   never the proof.

3. **"You let AI run arbitrary commands on my machine. One hallucination and you have ruined my
   week. This is not ready."**
   What the agent cannot touch is set before it runs: the `hobsmith/` folder is protected, so an
   agent cannot change its own rules, checks or skills (F-007); results travel on branches and
   merges stay local — Hobsmith never pushes to a shared remote on its own (F-008). And the risk
   is said before the step, not after: with the sandbox off, nothing confines the agent — it can do
   what you can do (F-039); on a standard Ubuntu the sandbox does not work at all (F-040). What we
   advise: a computer that holds nothing else of value (F-042) — and we do not call it a sandbox,
   and do not say it makes the agents safe.

4. **"My agent makes an app in one go. Why would I need this?"**
   Making one is easy, and a fine thing. Keeping it going is another kind of work: the twentieth
   change is made by a session that knows nothing of the first, and it has to know what was decided
   and why, what must not break, and somebody has to check it (F-110). Syscribe is the memory —
   requirements, decisions, tests and work, and how they hang together, in files beside the code
   (F-012). Hobsmith is the process — who does what, what is checked, how often it may be tried
   again, when a person is asked (F-013).

5. **"Why not just talk to Claude Code, or use OpenClaw? You invented a middle layer, and the
   configuration is a thousand text files."**
   You keep the agent you like. Hobsmith does not do the agent's work over again: it starts the
   tools that work today and forms the outer loop — which work is next, whether the result holds,
   when it is merged (F-111, F-113). What the tool learns to do better, the outer loop gets as well
   (F-114). For quick changes with a person watching, a chat with a coding agent is better (F-073);
   an assistant is for talking, for many small things, this a workshop you give work to, that has
   to be right — one can use both (F-087). And yes, the settings are many text files (F-069); that
   is why `hobsmith guide setup` exists, for an agent to run with you (F-019) — though so far only
   Claude was tried enough to say (F-021).

## 6. The line with the name — once; and no name of a person

- **The line**: "Syscribe writes it down. Hobsmith builds it while you sleep." (F-079) stands **once
  on the whole site, on the start page** (`site/index.html`), one line of its own, near the top. No
  other page uses it; the footer does not carry it.
- **No name of a person**: no name of a person, and no other private detail, stands on the site or
  in the texts, except where the owner signs a post of their own (F-101). The About page tells who
  made the site — the owner, Qwen, Claude — without a personal name. The Syscribe repository address
  may stand where it is needed (F-015, F-108); it is the address of the program, not a name.
- The tale of the hob belongs to the About page, where the name is explained (F-080); it is no
  costume for the other pages (F-082).
- The footer of every page carries the separate line the brief orders: that this site was written
  and designed by Qwen, running on the owner's own computer with two GeForce RTX 5070 Ti cards,
  with a short link to the part of About that tells how it was done (F-065, F-066). That is not the
  "once" item; it is on every page, by order.

## 7. What we never say

- Never invent a user, a quotation, a number or an output (F-084). Every number and every claim a
  reader may doubt carries a fact id from `facts/facts.toml`.
- No "production-ready", "mature", "proven" or "trusted by", and never that it certifies or proves
  something (F-103). It is not a proof of safety or quality, and no replacement for the judgement
  of an engineer (F-074).
- A direct question gets a true answer, short (F-104).
- What a reader needs in order to succeed is told where they need it, as an instruction, without
  apology, and without a word on what is "not yet" there (F-105). What could do the reader harm is
  always said, before the step (F-107).
- Do not run down other tools, and do not claim to be better than one (F-086). Name OpenClaw once,
  fairly, in the answer "How is this different from OpenClaw?" (F-087): an assistant you talk to,
  for many small things; this is a workshop you give work to, that has to be right; one can use
  both. Compared with an assistant: say "more control over the work", never "more secure" (F-100).
- Do not call the computer for AI work alone a sandbox, and do not say it makes the agents safe
  (F-042).
- Do not name a saving from the local and frontier mixture: it was not measured (F-032, F-097).
- Say whom it is not for (1.4), in words that make that person nod (F-086).
- Do not let a page imply the site was made by hand: say Qwen made it (F-058), and that the office
  and the material were prepared with Claude (F-062). No name of a person stands on the site (F-101).
- Nothing is published by this office: the owner looks at everything and publishes it (F-094). We
  write; the owner decides.
- The advertising words and the machine tells of the voice rules (§3) never stand on a page.

> Never: "Hobsmith gives you safe, certified results — your agents can do no wrong."
