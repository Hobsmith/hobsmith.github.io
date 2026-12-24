# The brief

From the owner of Hobsmith, for everyone who works on the public pages and texts.

## What it is about

Hobsmith is going to be published as open source, under the Apache License 2.0. It needs public pages at https://hobsmith.work and texts for other places.
Nothing goes online from the workflow by itself: each publication waits until the owner allows it, or an agent does so on their behalf.

**The code is public (the owner, 23 December 2026, in the evening: "go public").** The order was: the site first, with everything in its repository, and the code of Hobsmith later. Until then the start page was to say: "names what they can do now: read the run, look into the repository of this site, https://github.com/Hobsmith/hobsmith.github.io, which shows a whole project driven by Hobsmith, and try Syscribe, which is there: https://github.com/sjames/syscribe" That is over; both are there now:

- Hobsmith can be installed and used by everybody: https://github.com/Hobsmith/hobsmith, under the Apache License 2.0. Pages link to it, and a reader may be told to install and run it.
- **Hobsmith is a download**, and so is the Syscribe that it needs: `material/readme.md` has the commands. The version now is 0.4.0 (24 December 2026); texts say "the newest" and link to the releases, as a number gets old. No compiler. Pages give this way first. It can still be built from its source: `cargo install --locked --git https://github.com/Hobsmith/hobsmith hobsmith`. `hobsmith guide setup` says what to set, and is written so that a coding agent can do it with the reader.
- The first thing that every page and text asks a reader to do is https://hobsmith.work/getting-started/, the way to a first merged result; the second is to read the run, https://hobsmith.work/demo/.
- The repository of this site, https://github.com/Hobsmith/hobsmith.github.io, shows a whole project driven by Hobsmith. Syscribe is at https://github.com/sjames/syscribe.
- No promise of a release and no date.

## The name

A *hob* is a household spirit of English folklore. It lives by the hearth and does the work at night while the house sleeps. A *smith* makes things. The line that goes with
the name: **"Syscribe writes it down. Hobsmith builds it while you sleep."** Use it once, where it counts.

## The two programs

- **Syscribe** keeps requirements, decisions, architecture, tests and work items as plain text files in a git repository, and checks how they hang together. It is a program of
  its own, by the same author, useful without Hobsmith. It stays at https://github.com/sjames/syscribe.
- **Hobsmith** takes the work items from such a model, has AI agents do them, checks and reviews every result, and merges what passes. It needs Syscribe.
  It is at https://github.com/Hobsmith/hobsmith.

## Where it stands beside the tools that people have

In the owner's words: "We don't want to replace harnesses that are good at what they do. For example OpenCode, Pi, Claude, etc. We are forming the outer loop."

- **The inner loop** is one session: a coding agent such as OpenCode or Claude Code reads, writes, runs and tries again until it thinks that it is done. These tools are good at that and get better every month. Hobsmith does not do it over again: it starts them.
- **The outer loop** is Hobsmith: which work is next, who does it, whether the result holds, whether it goes back, when it is merged, when a person is asked; and then the next work.
- So nobody has to give up a tool. One keeps the agent one likes, and can give another one, or another model, to each step. What the tool learns to do better, the outer loop gets as well.

This is said early on the start page, right after why it is needed, as it answers the first question of everybody who has an agent already: "Do I have to switch?" It goes with the line in the margin, which goes back in a loop and then carries on: that is the outer loop, and a page may say so once, in passing.
OpenCode and Claude Code are named as those that work today. Of others, Pi among them, say only that a tool is joined by an adapter, and that more can be added.

## Whom we want to reach

Start from these, in this order, and correct them if the material says otherwise:

1. **People who have a model running on their own machine** and now want to give it real work. Many of them try a personal assistant such as OpenClaw first. A small model makes mistakes, and that is what a workflow with checks, a second look and
   a limited number of tries is for.
2. Developers who use a coding agent every day and are tired of watching over it.
3. Engineers in fields where one has to show why the code is as it is: which requirement, which decision, which test.

**The picture for the first group**: a computer with a good graphics card that stands in the house and is there for AI work alone. By day it is idle for much of the time. In the evening one gives it work; in the morning there is a list of what was done, what was
sent back and what needs an answer. The hob of the tale lives in the house in just this way. The owner has such a computer. We recommend one: agents run commands, and a computer that holds nothing else of value is a good place for that. It is not a sandbox, and we do
not say that it makes the agents safe.

## Why it is needed

In the owner's words: "Creating one-shotted HTML pages or applications is one thing, but creating and maintaining applications needs a process and guidelines, checks and balances. The combination of Hobsmith and Syscribe gives us that."

This is the reason for everything else, and it stands near the top of the start page. A model makes a page or a small application in one go, and that is a fine thing. What comes after is another kind of work: the twentieth change, by a session that knows nothing
of the first. It has to know what was decided and why, what must not break, and somebody has to check it.
- **Syscribe is the memory**: requirements, decisions, tests and work, and how they hang together, in files beside the code.
- **Hobsmith is the process**: who does what, what is checked, how often it may be tried again, when a person is asked.

Say it as something that the reader knows from their own evenings, without a word against those who make things in one go, and without numbers that we do not have.

## What the visitor should take away

- It is not a chat and not an editor: you write down what you want, and come back to finished, reviewed work, or to a clear question.
- Hobsmith decides little by itself. The workflow is a drawing that you can read and change: who does what, what is checked, how often something may be tried again, when a person is asked.
- No result counts because an agent says so. Commands check it, another session judges it, and every step is recorded.
- **The site does not dwell on models** (the owner, 24 December 2026: "Let's not harp on the models that we used. This will keep changing anyway"). The footer says in a short line that the site is made with Hobsmith, with a link to how. "About" tells how: roles, a workflow, checks by programs, reviews by a session that did not write, a publication that waits to be allowed. It names no model, no maker of one and no graphics card,
  and claims nothing about them either: not that one model or a local one made everything. What stays: lines of a real log, which name what ran; and that each step of a workflow names its model, a local or a hosted one, which is what the program can do.
- It runs on your machine, also with a local model. The roles of this office, their workflow and the checks are in the site's own repository, for everyone to read.

- **Local and frontier models work side by side.** Each step of a workflow names who does it. A large model can plan or judge the hard cases, and the local one does the many hours of writing and testing, or the other way round. A kind of work can
  be kept to local models only. What this saves depends on the work: we have not measured it, so we name no saving.

- **You need not learn the settings first: your coding agent can.** `hobsmith guide` prints the whole manual as plain text, and `hobsmith guide setup` is written for a language model that helps a person: what to look for, what to ask, what to write, how to try it, which mistakes
  to avoid. Tell Claude, or whichever agent you use, to run it and to set up your project with you. On the page for getting started this is the first way, and doing it by hand the second. The office that made this site is the example.

## Confident and true

Say what Hobsmith does, plainly and with its proof. The pages speak of the work and not of us.

- **Everything we claim is so and has its fact.** No "production-ready", "mature", "proven" or "trusted by"; no users, quotations, numbers or outputs that are invented; never that it certifies or proves something.
- **What a reader needs in order to succeed is told where they need it, as an instruction**: that it runs on Linux; the command that installs the right Syscribe; what to do on Ubuntu for the sandbox.
- **What could do the reader harm is always said**, before the step: an agent that runs without a sandbox can do whatever the reader can do on that computer. That is for their safety.
- A direct question gets a true answer, short.
- Say whom and what it is for. Quick changes with somebody watching are what a chat with an agent is for, and one can say so in half a sentence.
- **OpenClaw** may be named, in one fair answer among the questions ("How is this different from OpenClaw?"): that is an assistant you talk to, for many small things; this is a workshop you give work to, that has to be right. One can use both. Hobsmith is
  not "the alternative to OpenClaw", as someone who looks for an assistant would be disappointed. Say "more control over the work", and never "more secure": see the sandbox in `material/state.md`.
- Do not run down other tools, and do not claim to be better than one. Say whom it is not for.
- Never invent a user, a quotation, a number or an output.

## Voice

Plain, exact, a little dry; one developer to another. Simple English, as many readers are not native speakers. No name of a person and no other private detail stands on the site or in the texts,
except where the owner signs a post of their own.

## Quality

The owner wants high quality in everything: the design, the type, the writing, the drawings. Better one page less than one that is like all the others. Visitors will judge the program by its pages, and they will know that
the program made them.

**The design**, in the owner's words: "All the AI pages have such a predictable design. I want something simple and unique. The goal is readability and remembrance. Nothing gimmicky."

So, in this order: it is a pleasure to read; it is simple; a visitor would know it again a week later. It is remembered for how well it is made and for one quiet decision that is carried through, and not for an effect, a theme or a joke. The tale of the hob
explains the name. It is no costume for the pages: no fireplaces, no fairy-tale look, no night scenery.

**Decided by the owner on 23 December 2026**, and not open any more: the lettering (Alegreya, Alegreya Sans, Commit Mono); the line that runs down the margin of every page and goes back in a loop where work was sent back; and the colours, "blue ink, corrected in red": everything written is ink blue, and red means "sent back" and nothing else.

Free fonts that may be used on the pages are in `material/fonts/`, each with its licence.

## What is needed

- **The site**: a start page; how it works; getting started, from nothing to the first merged result; a page on the demonstration with the real log; questions and answers; about,
  with the name, how this site was made, and how to take part.
- **A page that is shown when an address does not exist** (`site/templates/404.html`).
- The site is made with **Zola**, with templates of our own and no theme. More will come later: the manual, news.
- **The logo** (the owner, 23 December 2026: "lets finish it like this! pass it on to the press room!"): the hob, in `material/logo/`, with its README. It takes the place of the mark that this office drew. It is the one drawing on the pages with a red that is no
  send-back; its red loop is where that sign comes from. It is used sparingly: one hob on a page is enough. The site stays a page to read. Nothing on it jokes, and nothing moves unless the reader asks it to (the owner, 24 December 2026). The pages say nothing of who drew it.
- **Pictures**: a small mark for the browser tab, and a picture for links that are shared (as SVG; a person turns it into PNG).
- **Other texts**, in `press/`: the start page of the organisation on GitHub; an announcement of about 600 words for a blog; one post each for Reddit (r/LocalLLaMA) and LinkedIn;
  for Hacker News a sheet of facts and likely questions and no text to post, as its rules forbid generated text and the owner writes that post alone; answers to the ten hardest questions that will be asked there; the script of a demonstration of 90 seconds, shot by shot.

**For the texts in `press/`** (24 December 2026):
They are drafts and are not in this repository (the owner, 24 December 2026): `press/` is a folder on the owner's computer, which git leaves out.

- The site is there: a text leads to a page and does not tell it over again.
- **Models.** No text says which model made the site or the texts. The run of the demonstration is another thing: which model it was, on what computer and how long it took are facts of that run, in `material/demo/`. Whoever reads r/LocalLLaMA wants to know them, so that post names them, once. The others need not.
- A post is a draft for the owner, who changes it, signs it and posts it, or does not. What only the owner can say stays open as `[owner: …]`. Where a place has rules on generated text, the sheet says so on top.
- No weakness of ours is told unasked. What a reader needs for their safety is always told: OpenCode, Pi, Antigravity and Muse Code run without a sandbox after `hobsmith init`.
- Hobsmith is not for code alone: this site was made with it. One sentence is enough.
