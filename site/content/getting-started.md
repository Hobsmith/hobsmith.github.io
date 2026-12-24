+++
title = "Getting started: your first merged result"
description = "Install Hobsmith and Syscribe on Linux, make one project with the coding agent you already have, and watch a first work item get done, reviewed and merged."
weight = 3
[extra]
nav = "Getting started"
+++

<p class="lede">{{< fact id="F-320" text="At the end you have a git repository where an agent did one work item, it was checked and reviewed, and Hobsmith merged it." /> }} {{< fact id="F-310" text="Installing took ten seconds in a clean Ubuntu." /> }} {{< fact id="F-336" text="In one run with Claude Code, two work items were done, reviewed and merged in 3&nbsp;minutes, with no setting changed;" /> }} your model sets the pace.</p>

## What you need before you begin

{% <fact id="F-142 F-311 F-068"> %}
Hobsmith runs on Linux only; it has not been tried on Windows or macOS.

<div class="checklist">

- Linux on x86-64: `uname -sm` prints `Linux x86_64`.
- git 2.40 or newer: `git --version` prints 2.40 or higher.
- curl: `curl --version` prints a version, not "not found".
- A coding agent, set up with a model. `claude --version` (or the same for your agent) prints a version when it is installed; it is set up when it answers you in a terminal.

</div>
{% </fact> %}

## Install the two programs

{{< fact id="F-141" text="Hobsmith takes its work from a Syscribe model, so you install both, one file each, into `~/.local/bin`:" /> }}

```sh
mkdir -p ~/.local/bin && cd ~/.local/bin
curl -fL https://github.com/sjames/syscribe/releases/latest/download/syscribe-x86_64-unknown-linux-musl -o syscribe
curl -fL https://github.com/Hobsmith/hobsmith/releases/latest/download/hobsmith-x86_64-unknown-linux-musl.tar.gz | tar xz --strip-components=1 hobsmith-x86_64-unknown-linux-musl/hobsmith
chmod +x syscribe && cd -
syscribe --version && hobsmith --version
```

{% <fact id="F-331 F-067 F-313"> %}
The last line prints both versions. Syscribe must be 0.67 or newer; the older 0.66.0 is not enough. "not found" means `~/.local/bin` is not on your `PATH` yet: add it, or log in anew.
{% </fact> %}

{{< fact id="F-141 F-143" text="There are downloads for x86-64 only; on other machines, build both from their source with a current Rust and a C compiler," /> }} as the [README](https://github.com/Hobsmith/hobsmith#install) shows.

## Make a project

<ol class="steps">
<li id="init">

Create a git repository and Hobsmith's layout in it.

```sh
git init demo && cd demo
hobsmith init --name Demo --prefix DM
```

{% <fact id="F-330 F-332 F-333"> %}
`hobsmith init` writes `hobsmith/` and `model/`, and never overwrites a file. It takes the coding agent on your machine (Claude Code, OpenCode, Copilot CLI, Pi, Antigravity or Muse Code) with the model that agent is set to, and tells you how the agent is confined.
{% </fact> %}

</li>
<li id="check">

Check the settings.

```sh
hobsmith check
```

{{< fact id="F-334" text="It says “configuration ok”, or what is missing." /> }}

{% <fact id="F-337 F-317 F-039"> %}
On Ubuntu it may name the sandbox: Ubuntu's AppArmor keeps `bwrap` from confining the agent. There are two ways out. One is an AppArmor profile that grants `userns` to `/usr/bin/bwrap`, so the agent stays confined. The other is `sandbox = "none"` in `hobsmith/profiles.toml`: then nothing confines the agent, and it can do whatever you can do on this machine. Run `hobsmith check` again until it says "configuration ok".
{% </fact> %}

{% <fact id="F-069 F-335 F-093"> %}
Everything else that can be set lives in text files, and there are many. You need none of them now. When you do, start your coding agent in `demo` and tell it to run `hobsmith guide setup` and set up the project with you; doing it by hand means reading the same text and writing the files yourself.
{% </fact> %}

</li>
</ol>

## Give it one piece of work

A requirement says what you want; a work item, what is to be done for it.

<ol class="steps cont" start="3">
<li id="requirement">

Write the requirement.

```sh
cat > model/Requirements/REQ-DM-001.md <<'END'
---
type: Requirement
id: REQ-DM-001
name: "Counting a text file"
status: draft
reqDomain: software
---

The program shall count the lines, the words and the characters of a text file.
END
```

</li>
<li id="work-item">

Write the work item.

<pre><code data-lang="sh">cat &gt; model/Plan/PI-DM-001.md &lt;&lt;'END'
---
type: PlanningItem
id: PI-DM-001
name: "Say exactly what is counted"
status: to<wbr>do
itemType: task
achieves: [REQ-DM-001]
acceptance:
  - id: A1
    text: "Requirements say what is printed, what a word is, and what happens when the file does not exist"
metadata:
  - type: Hobsmith::WorkItem
    kind: model-work
---

Break REQ-DM-001 down into three or four requirements that can be tested.
END
</code></pre>

{{< fact id="F-319" text="A work item without a parent needs `achieves`, the requirement it serves." /> }}

</li>
<li id="commit">

Commit both.

```sh
git add -A && git commit -m "Begin"
```

{{< fact id="F-318" text="Agents begin from a commit; without one, `hobsmith drive` refuses the repository." /> }}

</li>
</ol>

## Let it run

{% <fact id="F-006 F-013 F-333"> %}
From here on, agents write files and run commands, confined as `hobsmith/profiles.toml` says. Each works in a workspace, never in your own checkout, and Hobsmith merges only a result that passed your checks and the review.
{% </fact> %}

{% <fact id="F-039 F-041 F-326"> %}
**Read this first.** If `hobsmith/profiles.toml` says `sandbox = "none"`, nothing confines the agent: it can do whatever you can do on this machine, use every sign-in and key stored here, and reach your network at home. `hobsmith check` warns about it.
{% </fact> %}

<ol class="steps cont" start="6">
<li id="drive">

Start the drive.

```sh
hobsmith drive
```

{{< fact id="F-320" text="It works until everything is done or waits for you. For this item it ends with the line:" /> }}

{{< logline text="PI-DM-001: passed; result on branch hobsmith/PI-DM-001 (every gate check passed, and the review passed; merged by the workflow)" /> }}

</li>
<li id="merged">

See the merge in your history.

```sh
git log --oneline
```

{{< fact id="F-320" text="Among the newest lines stands “Merge hobsmith/PI-DM-001 (Hobsmith, by the workflow)”: the agent's requirements are in `model/Requirements`." /> }}

</li>
</ol>

## Next

{{< fact id="F-323" text="Give it work on your code: add a kind with your build and your tests, as step 3 of `hobsmith guide setup` says, and write one small work item of that kind." /> }} To see what happened to your item on its way, read [how a work item goes through the workflow](@/how-it-works.md).

{{< fact id="F-329" text="Stuck? Open an issue with what you did, what you expected and what happened; take private paths and names out of logs first." /> }} [Ask in an issue](https://github.com/Hobsmith/hobsmith/issues).
