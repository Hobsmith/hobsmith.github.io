+++
title = "A workshop you give work to"
description = "You write down what you want; Hobsmith has agents do it, runs your own checks and a second look on every result, and merges only what passes."
weight = 1
sort_by = "weight"

[extra]
nav = "Start"
+++

<p class="lede">{{< fact id="F-013 F-004" text="You write down what you want; Hobsmith has agents do it, runs your own checks and a second look on every result, and merges only what passes." /> }} {{< fact id="F-088" text="It is not a chat and not an editor: you come back to finished, reviewed work, or to a clear question." /> }}</p>

<p class="name-line">Syscribe writes it down. Hobsmith builds it while you sleep.</p>

The work need not be software: {{< fact id="F-295 F-296 F-297 F-298" text="this page went past two programs and four judges before it was online, and none of it is code" /> }}. [See what each one checks](@/how-it-works.md#when-the-work-is-not-code).

{{< button href="@/getting-started.md" text="Get your first merged result" /> }} {{< button href="@/demo.md" text="Read the run" /> }} [How it works](@/how-it-works.md)

<div class="install">
<details id="install">
<summary><span class="install-what">{{< fact id="F-189" text="Install Hobsmith and Syscribe, no compiler needed" /> }}</span> <span class="install-for">{{< fact id="F-188" text="for Linux on x86-64" /> }}</span></summary>

{% <fact id="F-141 F-142 F-190 F-013"> %}
You need git 2.40 or newer, curl, and one of the agents, set up with a model. Hobsmith and [Syscribe](https://github.com/sjames/syscribe), which it needs, are one file each:

```sh
mkdir -p ~/.local/bin && cd ~/.local/bin
curl -fL https://github.com/sjames/syscribe/releases/latest/download/syscribe-x86_64-unknown-linux-musl -o syscribe
curl -fL https://github.com/Hobsmith/hobsmith/releases/latest/download/hobsmith-x86_64-unknown-linux-musl.tar.gz | tar xz --strip-components=1 hobsmith-x86_64-unknown-linux-musl/hobsmith
chmod +x syscribe && cd -
syscribe --version && hobsmith --version
```

"Not found"? Put `~/.local/bin` on your PATH, or log in anew.
{% </fact> %}

{% <fact id="F-143"> %}
To build both from their source instead, with a current Rust and a C compiler, follow [the README](https://github.com/Hobsmith/hobsmith#install).
{% </fact> %}
</details>
</div>

<figure class="run">
<div class="play" hidden data-playing="Playing the run." data-stopped="Stopped; the whole log stands below." data-ended="Played to the end.">
<button type="button" class="play-button" data-play="Play the run" data-stop="Stop" data-again="Play again">Play the run</button>
<p class="play-note">{{< fact id="F-047" text="A real run:" /> }} {{< fact id="F-239 F-233 F-238" text="these five minutes" /> }} play in <time datetime="PT20S">about 20 seconds</time>.</p>
<span class="play-said" role="status"></span>
</div>
{{< logline text="PI-DM-002: attempt 1 with author (llamacpp/qwen4-35b)" /> }}
{{< logline text="PI-DM-002: reviewer 1 with reviewer (llamacpp/qwen4-35b)" /> }}
{{< logline text="PI-DM-002: reviewer verdict `revise` with 1 finding(s)" /> }}
{{< logline text="PI-DM-002: the review sent the result back (round 1)" back={true} /> }}
{{< logline text="PI-DM-002: attempt 2 with author (llamacpp/qwen4-35b)" /> }}
{{< logline text="PI-DM-002: reviewer 2 with reviewer (llamacpp/qwen4-35b)" /> }}
{{< logline text="PI-DM-002: reviewer verdict `pass` with 0 finding(s)" /> }}
{{< logline text="PI-DM-002: passed; result on branch hobsmith/PI-DM-002 (every gate check passed, and the review passed; merged by the workflow)" /> }}
<figcaption>This piece of the log of the run is word for word from {{< fact id="F-047" text="a real run of 23 December 2026, nothing changed but private paths and the name of a person" /> }}: the review sent the first result back, and the second attempt passed and was merged. The model named in the brackets is {{< fact id="F-048" text="one local model, on a desktop computer" /> }}.</figcaption>
</figure>

## The work after the first page

{% <fact id="F-117"> %}
A model makes a page or a small application in one go, and that is a fine thing. What comes after is another kind of work: the twentieth change, by a session that knows nothing of the first. It has to know what was decided and why, what must not break, and somebody has to check it.
{% </fact> %}

{% <fact id="F-118 F-299"> %}
Syscribe is the memory: requirements, decisions, tests and work, and how they hang together, in files beside the work. Hobsmith is the process: who does what, what is checked, how often it may be tried again, when a person is asked.
{% </fact> %}

{% <fact id="F-151 F-160"> %}
The memory is a graph: files that name each other, and a program that reads them, so that the same question always gets the same answer. [The graph](@/graph.md) shows a piece of Hobsmith's own, from a requirement to the commit that did the work.
{% </fact> %}

## You keep the agent you like

{% <fact id="F-111 F-112 F-036 F-114 F-115 F-122"> %}
Hobsmith replaces no agent. It starts the coding tools that work today, OpenCode and Claude Code among them, and others can be joined. It forms the outer loop around them. Nobody has to give up a tool.
{% </fact> %}

<figure class="loops">
{% <fact id="F-112 F-113 F-114"> %}
<svg class="wide" viewBox="0 0 620 250" role="img"><title>The page's line drawn sideways: what is next at the open point; the line curls once around itself, upwards — the inner loop, your agent, which reads, writes, runs and tries again; then a filled point, whether the result holds; then a larger point, merged. The red arc is the outer loop, Hobsmith: from whether it holds, it swings under the line back before the curl — it goes back.</title><path d="M50 120 H150" fill="none" stroke="var(--ink)" stroke-width="3"/><path d="M150 120 C205 120 250 112 250 82 C250 62 234 50 210 50 C186 50 170 62 170 82 C170 112 215 120 270 120" fill="none" stroke="var(--ink)" stroke-width="3"/><path d="M270 120 H560" fill="none" stroke="var(--ink)" stroke-width="3"/><circle cx="50" cy="120" r="7" fill="var(--paper)" stroke="var(--ink)" stroke-width="3"/><circle cx="410" cy="120" r="7" fill="var(--ink)"/><circle cx="560" cy="120" r="10" fill="var(--ink)"/><path d="M410 128 C400 190 330 205 280 205 C230 205 160 190 150 128" fill="none" stroke="var(--back)" stroke-width="3" stroke-linecap="round"/><text x="210" y="34" text-anchor="middle" font-size="16" font-weight="700">the inner loop — your agent</text><text x="272" y="150" text-anchor="middle" font-size="16">reads, writes,</text><text x="272" y="172" text-anchor="middle" font-size="16">runs and tries again</text><text x="50" y="152" text-anchor="middle" font-size="16">what is next</text><text x="410" y="98" text-anchor="middle" font-size="16">does it hold?</text><text x="560" y="152" text-anchor="middle" font-size="16">merged</text><text class="back" x="300" y="234" text-anchor="middle" font-size="16" font-weight="700">it goes back</text><text x="478" y="234" text-anchor="middle" font-size="16">the outer loop — Hobsmith</text></svg>
<svg class="tall" viewBox="0 0 350 560" role="img"><title>The page's line drawn upright: what is next at the open point; the line curls once around itself — the inner loop, your agent, which reads, writes, runs and tries again; then a filled point, whether the result holds; then a larger point, merged. The red arc at the right is the outer loop, Hobsmith: from whether it holds, it swings back before the curl — it goes back.</title><path d="M160 40 V150" fill="none" stroke="var(--ink)" stroke-width="3"/><path d="M160 150 C160 205 152 250 122 250 C102 250 90 234 90 210 C90 186 102 170 122 170 C152 170 160 215 160 270" fill="none" stroke="var(--ink)" stroke-width="3"/><path d="M160 270 V400" fill="none" stroke="var(--ink)" stroke-width="3"/><path d="M160 400 V520" fill="none" stroke="var(--ink)" stroke-width="3"/><circle cx="160" cy="40" r="7" fill="var(--paper)" stroke="var(--ink)" stroke-width="3"/><circle cx="160" cy="400" r="7" fill="var(--ink)"/><circle cx="160" cy="520" r="10" fill="var(--ink)"/><path d="M168 400 C208 390 220 320 220 270 C220 220 208 150 168 140" fill="none" stroke="var(--back)" stroke-width="3" stroke-linecap="round"/><text x="182" y="46" font-size="16">what is next</text><text x="150" y="104" text-anchor="end" font-size="16">inner loop</text><text x="150" y="126" text-anchor="end" font-size="16" font-weight="700">your agent</text><text x="6" y="300" font-size="16">reads, writes,</text><text x="6" y="322" font-size="16">runs and tries again</text><text x="150" y="392" text-anchor="end" font-size="16">does it hold?</text><text x="182" y="526" font-size="16">merged</text><text class="back" x="232" y="275" font-size="16" font-weight="700">it goes back</text><text x="232" y="305" font-size="16">the outer loop</text><text x="232" y="327" font-size="16">Hobsmith</text></svg>
{% </fact> %}
<figcaption>The page's own line: the inner loop is your agent, which curls the work around itself until it is done; the outer loop is Hobsmith, which merges what holds and, in red, sends back what does not.</figcaption>
</figure>

{% <fact id="F-071 F-073"> %}
It is meant for work that may take the night; for quick changes with somebody watching, a chat with a coding agent is better.
{% </fact> %}

## A drawing you can read and change

{% <fact id="F-089"> %}
Hobsmith decides little by itself. The workflow is a drawing that you can read and change: who does what, what is checked, how often something may be tried again, when a person is asked.
{% </fact> %}

<figure>
{% <fact id="F-120 F-121"> %}
```
[kind.page.workflow.node.gate]
all = ["model-valid", "pages", "known-mistakes"]
on = { pass = "look", fail = "designer" }
[kind.page.workflow.node.editor]
role = "chief-editor"
profile = "editor"
template = "templates/edit.md"
changes = false
on = { pass = "land", revise = "writer", owner = "hold" }
limit = { visits = 3, on = "arbiter" }
```
{% </fact> %}
<figcaption>{{< fact id="F-064 F-120 F-121" text="Two nodes of the workflow that made this page, word for word from hobsmith/kinds.toml in the site's own repository. The gate runs the checks; on a failure the page goes back to the designer. The editor judges the result: it lets it land, sends it back to the writer, or holds it for a person." /> }}</figcaption>
</figure>

[How it works](@/how-it-works.md) shows the whole graph, node by node.

## No result counts because an agent says so

{% <fact id="F-090"> %}
Commands check it, another session judges it, and every step is recorded.
{% </fact> %}

{% <fact id="F-126 F-127"> %}
Tests are one kind of check, not the only one: every result must pass the command checks its project names at the gate, and a failure returns to the author with the check's output.
{% </fact> %}

{% <fact id="F-049 F-050"> %}
The run in the log took 563 seconds and ended with two merged results. [Read the whole run](@/demo.md): the review that sent its first result back, the work item no person wrote, and the steps in between.
{% </fact> %}

{% <fact id="F-145"> %}
The one that judges is never the one that wrote, and it does send work back. [See what was sent back](@/sent-back.md) while this site was made, in the reviewers' own words.
{% </fact> %}

## It runs on your machine, also with a local model

{% <fact id="F-091 F-033 F-034"> %}
Each step of the workflow names the model that does it: a local one for the many hours of writing and testing, a large one for the hard cases, or the other way round. What goes to a hosted model leaves the machine; a kind of work can be kept to local models alone. There is no account, and Hobsmith sends nothing to its author.
{% </fact> %}

## What you can do now

{% <fact id="F-049"> %}
Read [the run](@/demo.md): what `hobsmith drive` printed, from the start to the end.
{% </fact> %}

{% <fact id="F-123"> %}
Read the code at [github.com/<wbr>Hobsmith/<wbr>hobsmith](https://github.com/Hobsmith/hobsmith), under the Apache License 2.0.
{% </fact> %}

{% <fact id="F-125 F-064"> %}
Look into [the repository of this site](https://github.com/Hobsmith/hobsmith.github.io), which shows a whole project driven by Hobsmith: the roles of this office, their workflow and the checks, for everyone to read.
{% </fact> %}
