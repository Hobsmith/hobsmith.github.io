+++
title = "Questions and answers"
description = "What Hobsmith needs, what it does to your repository and your machine, which models it takes, and whom it is not for. Short, true answers."
weight = 45
[extra]
nav = "Questions"
contents = true
+++

<p class="lede">What Hobsmith needs, what it does to your repository and your machine, why to trust a result, and whom it is not for. The first sentence of each answer is the answer.</p>
<!-- more -->

## Before you begin

### What do I need?

{% <fact id="F-142 F-311 F-188"> %}
Linux on x86-64, git 2.40 or newer, curl, and a coding agent that is set up with a model. You need no Rust and no compiler: Hobsmith and Syscribe are one downloaded file each.
{% </fact> %}

{% <fact id="F-013 F-331 F-067"> %}
Syscribe is the program that keeps your requirements and work items, and Hobsmith takes its work from it. It must be version 0.67 or newer; the older 0.66.0 is not enough. This installs the newest:
{% </fact> %}

```sh
mkdir -p ~/.local/bin && cd ~/.local/bin
curl -fL https://github.com/sjames/syscribe/releases/latest/download/syscribe-x86_64-unknown-linux-musl -o syscribe
chmod +x syscribe && cd -
syscribe --version
```

{% <fact id="F-313 F-143 F-314 F-068"> %}
If the shell says "not found", put `~/.local/bin` on your `PATH`, or log in anew. On a machine that is not x86-64, build it from its source with a current Rust and a C compiler:

```sh
cargo install --locked --git https://github.com/sjames/syscribe --tag v0.67.1 syscribe
```

Hobsmith has not been tried on Windows or macOS.
{% </fact> %}

[Getting started](@/getting-started.md) installs Hobsmith beside it and takes you to a first merged result.

### On Ubuntu the sandbox does not start. What do I do?

{% <fact id="F-359 F-360"> %}
After `hobsmith init` nothing stops: `init` sets up no bubblewrap, so `hobsmith check` says nothing of a sandbox on Ubuntu. The stop comes only once you set `sandbox = "bwrap"`.
{% </fact> %}

{% <fact id="F-352 F-353 F-361"> %}
**Know how your agent runs before your first item.** Claude Code and Copilot CLI write in their workspace only and have no shell; Hobsmith runs the checks. OpenCode, Pi, Antigravity and Muse Code run without a sandbox: they can do whatever you can do on this machine, and `init` says so when it sets one of them up.
{% </fact> %}

{% <fact id="F-039 F-357 F-358 F-322"> %}
To confine OpenCode, set `sandbox = "bwrap"` and give bubblewrap (`bwrap`) an AppArmor profile that grants it `userns`. Without that profile, Ubuntu's AppArmor forbids what bubblewrap needs, so the run stops with "OpenCode runs only inside bubblewrap, and bubblewrap does not work on this machine", and `hobsmith check` names it.
{% </fact> %}

{% <fact id="F-357 F-039 F-041 F-326"> %}
The other way out is `sandbox = "none"` in `hobsmith/profiles.toml`. **Know what it means before you set it:** nothing confines the agent. It can do whatever you can do on that machine, use every sign-in and key stored there, and reach your network at home. `hobsmith check` warns about it each time.
{% </fact> %}

### Which models work? Can I use my own?

{% <fact id="F-115 F-332 F-030"> %}
Any model your coding agent can use. Hobsmith has no agent of its own: it starts the tool that a profile names, and that tool talks to the model. `hobsmith init` takes the agent on your machine as it is, with the model that agent is set to. Later, in `hobsmith/profiles.toml`, each profile names a tool and a model.
{% </fact> %}

{% <fact id="F-035 F-036 F-037"> %}
A model on your own machine works through a model server, which you start: Hobsmith does not install or start models. OpenCode with a local or a hosted model, and Claude Code, are the agents that have done the most work so far.
{% </fact> %}

### Can the author and the reviewer be different models?

{% <fact id="F-030 F-129 F-130"> %}
Yes, and they should be. Each step of a workflow names a profile, and each profile names a model; `hobsmith check` warns when a judge shares the author's model, because a model reviewing its own output approves too readily.
{% </fact> %}

{% <fact id="F-091 F-033 F-216"> %}
A large hosted model can judge the hard cases while a local one does the many hours of writing, or the other way round. A kind of work can be kept to local models alone. A step can also change its model as it goes, to a stronger one from the third visit on, for example.
{% </fact> %}

### Do I have to give up OpenCode or Claude Code?

{% <fact id="F-114 F-112 F-113"> %}
No. You keep the agent you like, and Hobsmith starts it. The agent does one session well: it reads, writes, runs and tries again until it thinks that it is done. Hobsmith is the loop around those sessions: which work is next, whether the result holds, whether it goes back, when it is merged, when you are asked.
{% </fact> %}

{% <fact id="F-114 F-122"> %}
You can give another agent, or another model, to each step. A tool is joined by an adapter, and more can be added. What the tool learns to do better, the outer loop gets as well.
{% </fact> %}

### How long does it take?

{{< fact id="F-071" text="Longer than a chat: each work item goes through writing, checks and a review, and often back again." /> }} {{< fact id="F-336" text="In one run with Claude Code, two work items were done, reviewed and merged in 3&nbsp;minutes." /> }} {{< fact id="F-049 F-048" text="In the demonstration, one local model on a desktop computer took 563 seconds for two merged results." /> }} Those were single runs on single computers; your model and your work set the pace.

{% <fact id="F-071 F-025 F-005 F-092"> %}
The time is no loss when you are not waiting for it. Hobsmith is meant for work that may take the night: `hobsmith drive` goes on by itself until what is left waits for a person or is blocked, and every loop has a limit, so it does not try for ever. In the morning there is a list of what was done, what was sent back and what needs an answer.
{% </fact> %}

## Your repository and your machine

### What does it do to my repository?

{% <fact id="F-330 F-135 F-006"> %}
It adds two folders, works on clones, and merges into your branch only what passed. `hobsmith init` writes `hobsmith/` and `model/` and never overwrites a file. For each work item, Hobsmith records in the model with a commit that it took the item, and the agent works in a clone of your repository, never in your own checkout. Its result travels on a branch named `hobsmith/<id>`.
{% </fact> %}

{% <fact id="F-370 F-008 F-007"> %}
As `hobsmith init` sets it up, a result that passed your checks and the review is merged into your branch, on your machine; Hobsmith never pushes to a shared remote on its own. No agent can change the `hobsmith/` folder, so no agent can change its own rules or checks.
{% </fact> %}

{% <fact id="F-371 F-028"> %}
To keep the merge for yourself, make the last step of the workflow `hobsmith:hold` in place of `hobsmith:merge`. A result that passed then waits on its branch `hobsmith/<id>` until you run `hobsmith accept <item>`.
{% </fact> %}

### Does anything leave my computer?

{% <fact id="F-034 F-033"> %}
Only what you send to a hosted model. Hobsmith is not a hosted service: there is no account, and it sends nothing to its author. What goes to a hosted model leaves the machine; with `containment = ["local"]`, a kind of work is kept to local models.
{% </fact> %}

{% <fact id="F-356 F-039 F-353 F-041 F-043"> %}
In the sandbox (`sandbox = "bwrap"`), an agent reaches only the hosts you name in `hobsmith/profiles.toml`, such as your own model server. Without the sandbox it reaches whatever you can reach, and OpenCode, Pi, Antigravity and Muse Code run without one after `hobsmith init`. The page of `hobsmith web` decides in your name. It listens on this machine only, and its address holds a token: do not pass that address on.
{% </fact> %}

### You let AI run commands on my machine. What stops one mistake from ruining my week?

{% <fact id="F-352 F-039 F-006 F-007 F-008"> %}
Claude Code and Copilot CLI write in their workspace only and have no shell. OpenCode with `sandbox = "bwrap"` is confined to its workspace and to the hosts you name. The workspace is a clone, so a bad result stays on its branch. The agent cannot change the rules that judge it, and Hobsmith pushes nothing to a shared remote on its own.
{% </fact> %}

{% <fact id="F-353 F-039 F-372 F-378 F-041"> %}
**What is not confined:** after `hobsmith init`, OpenCode, Pi, Antigravity and Muse Code run without a sandbox, and so does any agent with `sandbox = "none"`: it can do whatever you can do on that computer. Your checks run as you, unless their environment has `confined = true` (Linux 6.7 or newer): then they have their workspace and what you name, and none of your other files, keys or network. Agents run commands, so we recommend a computer for AI work alone, one that holds nothing else of value. That is no sandbox: an agent there can still reach your network at home and use every sign-in and key stored on it, so keep only what the work needs there.
{% </fact> %}

## Why trust the result

### This is a prompt wrapper with a git log. Why should I believe yours?

{% <fact id="F-011 F-051 F-052"> %}
Do not believe it; read the log. `hobsmith history <item>` shows every attempt, every check and every review of an item. In the demonstration, the review sent a result back because its tests would have passed with a program that crashes. The final review deleted a branch of the author's code on a copy and saw the matching test fail.
{% </fact> %}

[Read the run](@/demo.md), from the work item a person wrote to the last merge.

### An LLM reviewing an LLM is a coin flip. Why trust the review?

{% <fact id="F-126 F-004"> %}
Your own tests decide first: the gate runs your commands before any review reads the result, and a failure goes back to the author with the command's output. The review comes after, by an agent of another profile.
{% </fact> %}

{% <fact id="F-259 F-260 F-132"> %}
The reviews do not always find the mistakes, so put what matters into a command: a check that a computer can make is worth more than another review. In the demonstration, the review ran the code to verify each acceptance criterion instead of trusting the author's report.
{% </fact> %}

### My work has to show why the code is as it is. Will an AI in my model make the trail worse?

{% <fact id="F-151 F-181 F-171"> %}
Every change to the model is a commit. A work item names the requirement it serves, its result names its evidence, and `syscribe validate` finds a link that leads nowhere. An item set done with an acceptance criterion unmet is an error.
{% </fact> %}

{% <fact id="F-367 F-368 F-369"> %}
Know what is decided without you. As `hobsmith init` sets it up, the workflow approves a plan that passed its review, and accepts the decisions of a result that was reviewed and merged. To keep the last word on both, write under `[owner]` in `hobsmith/project.toml`:

```
[owner]
reserved = ["plan.approve", "adr.accept"]
```

Approving a requirement and answering a question that is put to a person are never delegated: those always wait for you.
{% </fact> %}

{% <fact id="F-176 F-074"> %}
The trace shows what was asked, done and checked. It is not a proof: people judge whether it is enough, and Hobsmith itself has no qualification.
{% </fact> %}

## Why this, and not what you have

### My agent makes an app in one go. Why would I need this?

{% <fact id="F-117 F-118"> %}
Not to make it; to keep it going. Making a page or an application in one go is a fine thing. Keeping it going is another kind of work: the twentieth change is made by a session that knows nothing of the first, and it has to know what was decided and why, what must not break, and somebody has to check it.
{% </fact> %}

{% <fact id="F-118"> %}
Syscribe is the memory: requirements, decisions, tests and work, and how they hang together, in files beside the code. Hobsmith is the process: who does what, what is checked, how often it may be tried again, and when a person is asked.
{% </fact> %}

### How is it different from a chat with a coding agent?

{% <fact id="F-088 F-073"> %}
In a chat you watch; here you write down what you want and come back to finished, reviewed work, or to a clear question. For quick changes with you at the keyboard, a chat with a coding agent is better, and Hobsmith is not meant for them.
{% </fact> %}

### How is it different from OpenClaw?

{% <fact id="F-087 F-089"> %}
OpenClaw is an assistant you talk to, for many small things; Hobsmith is a workshop you give work to, that has to be right. In Hobsmith the workflow is a file you can read and change, saying who does what, what is checked, how often something may be tried again and when you are asked. You can use both.
{% </fact> %}

### The settings are a pile of text files. Do I have to learn them first?

{% <fact id="F-069 F-332 F-093 F-327"> %}
No; your coding agent can do it with you. There are many files, and `hobsmith init` works without touching any of them. When you want more, start your agent in the project and tell it to run `hobsmith guide setup`: it is written for a model that helps a person, and tells the agent to ask rather than guess, to change one thing at a time, to run `hobsmith check` after each, and to show you what it changed.
{% </fact> %}

### Whom is it not for?

{% <fact id="F-073 F-087 F-068 F-178"> %}
- If you change code in small steps with your hand on the keyboard, a chat with a coding agent is better.
- If you want an assistant to talk to all day, OpenClaw and the like are made for that.
- If you work on Windows or macOS, Hobsmith has not been tried there.
- If your project is small, it does well without a model of requirements and decisions, which has to be written.
{% </fact> %}

{% <fact id="F-074 F-034"> %}
And it is not what some expect: not a hosted service with an account, not a proof of safety or quality, and no replacement for the judgement of an engineer. A merged result means that your checks passed and a review found nothing to send back; whether that is enough is yours to judge.
{% </fact> %}

{{< button href="@/getting-started.md" text="Get to a first merged result" /> }} [Or read the run first](@/demo.md)
