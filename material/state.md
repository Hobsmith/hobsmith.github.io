# What to know about Hobsmith, 23 December 2026

Checked by hand on the day, for those who write about it.

## What was tried on this day, as a stranger would

- A build from the source, with everything it needs already downloaded, took 33 seconds on the owner's desktop computer.
- `hobsmith init --name Demo --prefix DM` wrote 31 files: the configuration, the templates, the skills and an empty model.
- `hobsmith check` then said what was missing: the names of the models that may be used.
- A first work item was done by one local model, `qwen4-35b`, on a computer with two graphics cards of 16 GB each. The whole of it is in `material/demo/`.

## How this site was made

- Every page, every text in `press/` and the design were made by Qwen (`Qwen4 35B-A3B`, quantised to 4 bits, Q4_K_M, in the variant that can see pictures, with a context of 256K tokens), in OpenCode, driven by Hobsmith. No page was written or mended by hand.
- It ran on the owner's own desktop computer with two GeForce RTX 5070 Ti cards of 16 GB each, served by llama.cpp. The model fills most of both cards: 14.2 and 13.2 GB. One request at a time.
- The same model wrote and judged, in separate sessions. The checks for facts, links and private names are programs and no model.
- **Since 24 December 2026 two models make this site.** Claude Opus 5.5, a hosted model of Anthropic, writes and designs, in Claude Code. Qwen, on the owner's own computer, judges every result: the look, the facts, the newcomer's view, the whole. Hobsmith drives both. So the one that judges is never the one that wrote.
  The pages before that, up to "How it works", were written and designed by Qwen alone. The lines above and the sentence on "the local model alone" further down speak of that time.
- What was not made by it: a person said what the site is for and how it should be. The owner approves each publication, or has it approved on their behalf. Since 24 December 2026 it is done on their behalf, by the agent that also prepared this office: it looks at the pages first. The brief was written down by that agent too, from what the owner said. The office itself (the roles, their skills, the workflow, the checks) and the material were prepared with Claude, a hosted model of Anthropic, on the owner's
  instructions. Say this where the page tells how the site was made: whoever reads "made by a local model" has a right to know it.

## Local and frontier models together

- In the one large project so far, the history of the repository has 67 results with the name of the model that wrote them: 12 were written by Claude Opus, through Claude Code, and 55 by `qwen4-35b` on the owner's own computer.
- Both were steps of the same kind of workflow, chosen in a text file: a profile names the tool and the model, and each step of a workflow names a profile.
- Since 20 December 2026 the local model does everything there, the reviews too. That was the owner's choice.
- It was not measured what the mixture saves, or how much better a review by a larger model is.
- What goes to a hosted model leaves the machine. A kind of work can be restricted to local models, with `containment = ["local"]`.
- The demonstration in `material/demo/` and this site were made with the local model alone.

## What to know before one begins

- **Since 24 December 2026 both programs are downloads** for Linux on x86-64, one file each: Hobsmith 0.1.0 (https://github.com/Hobsmith/hobsmith/releases) and Syscribe 0.67.1. Hobsmith needs Syscribe 0.67.0 or newer. No compiler is needed. What is said next, of 0.66.0, was so before.
- **The published version 0.66.0 of Syscribe is not enough.** Hobsmith needs priorities and acceptance criteria, which Syscribe has on its main branch and not yet in a release. Until there is one:
  `cargo install --locked --git https://github.com/sjames/syscribe syscribe`.
- **The sandbox does not work on a standard Ubuntu.** Hobsmith confines OpenCode with bubblewrap, and Ubuntu's AppArmor forbids what bubblewrap needs. Hobsmith says so and does not start. A person then either allows it to
  bubblewrap in AppArmor, or sets `sandbox = "none"` and lets the agent run unconfined, with all the rights of the person.
- **A computer for AI work alone** limits what an agent without a sandbox can reach, but not all: it can still reach the network at home and use every sign-in and key that is stored on that computer. Keep only what the work needs there.
- **Several projects** work on one computer, each with its own folder of settings, which can be a copy of another project's, its own process and its own page. The simplest way is one after the other: `hobsmith drive` ends when there is
  nothing left to do, and the next one can start. Two at once are possible and take turns at the model server; there is no common list and no order between them, and how much slower they get was not measured. Hobsmith does not install or
  start models; a model server does that.
- **Linux only.** It has not been tried on Windows or macOS.
- **Agents:** OpenCode, with a local or a hosted model, and Claude Code have been used. GitHub Copilot is built in and has hardly been tried.
  Hobsmith has no coding agent of its own: it starts the tool that a profile names, in a workspace of its own, and reads the result. Each tool is joined by an adapter, a small piece of Hobsmith's code. There is none for Pi, Codex or others yet.
- **There are no ready-made programs to download yet.** It is built from the source, with Rust.
- **Settings are text files**, and there are many. The manual is made to be read by a language model too: `hobsmith guide setup` is a procedure for one that helps a person, and any agent that can run a command can read it. So far it was Claude that set up projects with it; how well
  others do, a small local model among them, was not tried enough to say.
- **A small local model makes mistakes that the reviews do not always find.** The author and the reviewer may be the same model; Hobsmith warns about that. Checks that a computer can make are worth more than another review.
- **It is not quick.** An item goes through writing, checks and review, and often back again. It is meant for work that may take the night.
- **The formats may still change.**

## What it is not for

- Not a tool for quick changes with a person watching. A chat with a coding agent is better for that.
- Not a hosted service. There is no account, and Hobsmith sends nothing to its author.
- Not a proof of safety or quality, and no replacement for the judgement of an engineer.

## Hobsmith 0.3.0 is out (24 December 2026, 12:02)

- The downloads are of 0.3.0 now. What other files here call "the first release after 0.2.2" is this one: `hobsmith brief`, one skill for two readers, shared parts, `{{facts.name}}`, `hobsmith skills`, checks that a skill brings, the template and the kind for texts.
- **`hobsmith init` needs no settings**: it takes the coding agent that is on the machine and sets it up with the model that the agent itself is set to. Tried on 24 December 2026 with Claude Code and the published program: two work items done, reviewed and merged in 3 minutes, nothing filled in.
- It can take Claude Code, OpenCode, Copilot CLI, Pi, Antigravity and Muse Code.

## How the agent is confined after `hobsmith init` (0.3.0 and 0.4.0)

- `hobsmith init` asks for no bubblewrap any more, so `hobsmith check` says nothing of a sandbox on Ubuntu after a fresh start. That comes up only for whoever sets `sandbox = "bwrap"`.
- Claude Code and Copilot CLI: they write in their workspace only and have no shell; Hobsmith runs the checks.
- OpenCode, Pi, Antigravity and Muse Code run without a sandbox: they can do whatever you can do on this machine. `init` says so when it sets one up.
- OpenCode can be confined with a model on the same machine; the manual says how (`hobsmith guide files`).

## Hobsmith 0.4.0 (24 December 2026)

- `workspace = "clone"`, `"worktree"` or `"tree"`: where the work is done. The workspace of a finished item is removed.
- A check is stopped after an hour, or after its `timeout`.
- `hobsmith status --usage` shows time, tokens and cost.

## What was so before and is not so now (checked against the program of 0.4.0)

Where another file here says it differently, this holds.

- **Decisions and plans.** `hobsmith init` writes `reserved = []` under `[owner]` in `hobsmith/project.toml`: from the start, the workflow approves a plan that passed its review, and accepts the decisions of a result that was reviewed and merged. Whoever wants the last word writes `reserved = ["plan.approve", "adr.accept"]`. Approving a requirement and answering a question that is put to a person are never delegated.
- **Merging by hand.** `hobsmith run <item>` does one item and goes by the workflow, as `hobsmith drive` does; as `init` sets it up, a result that passed is merged into your branch. To merge by hand, let the last step be `hobsmith:hold` in place of `hobsmith:merge`: then the result waits on its branch for `hobsmith accept <item>`.
- **Checks in a sandbox.** Your checks run as you, unless the environment has `confined = true` (Linux 6.7 or newer): then they have their workspace and what you name, and none of your other files, keys or network.
- **The page on the run** no longer tells of the two starts that failed; one sentence links to the log.
