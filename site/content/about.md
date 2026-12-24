+++
title = "About"
description = "Where the name comes from, how this site was made by roles, checks and reviews, and how to take part in Hobsmith."
weight = 50
[extra]
nav = "About"
+++

## The name is a household spirit and a maker

<picture class="hob-about">
<source srcset="/img/hob.svg" media="(prefers-color-scheme: light)">
<img src="/img/hob-dark.svg" alt="" width="180" height="194">
</picture>

{% <fact id="F-080"> %}
A hob is a household spirit of English folklore. It lives by the hearth and does the work at night while the house sleeps. A smith makes things.
{% </fact> %}

The program keeps the same hours: you give it work in the evening, and in the morning there is {{ <fact id="F-092" text="a list of what was done, what was sent back and what needs an answer" /> }}.

## How this site was made

{% <fact id="F-134 F-149 F-120 F-148 F-144"> %}
This site is made with Hobsmith, by roles in a workflow. A writer writes the words, and a designer gives them their form without changing what they say. Then the gate runs the checks, which are programs: each fact must stand word for word in its source, and every link must lead somewhere.
{% </fact> %}

{% <fact id="F-146 F-147 F-121 F-145"> %}
After that, sessions that did not write judge the page: an art director, a fact-checker, a newcomer and the chief editor. Each can send it back, and none of them changes it.
{% </fact> %}

{% <fact id="F-061 F-375 F-094"> %}
A person said what the site is for and how it should be, and an agent wrote it down as [the brief](https://github.com/Hobsmith/hobsmith.github.io/blob/main/material/brief.md). Nothing goes online from the workflow by itself: each publication waits until the owner allows it, or an agent does so on their behalf.
{% </fact> %}

## You can read every part of it

{% <fact id="F-064 F-125"> %}
The roles of this office, their workflow and the checks are in the site's own repository, for everyone to read. Three folders hold the most:
{% </fact> %}

<dl class="folders">
<dt><a href="https://github.com/Hobsmith/hobsmith.github.io/tree/main/hobsmith"><code>hobsmith/</code></a></dt>
<dd>the roles, their skills, the workflow in <code>kinds.toml</code> and the checks in <code>checks/</code>.</dd>
<dt><a href="https://github.com/Hobsmith/hobsmith.github.io/tree/main/model"><code>model/</code></a></dt>
<dd>the requirements, the decisions and the work items of this site, among them the one that made this page, <code>PI-HS-009</code>.</dd>
<dt><a href="https://github.com/Hobsmith/hobsmith.github.io/tree/main/material"><code>material/</code></a></dt>
<dd>what the roles were given to work from, starting with the brief.</dd>
</dl>

The page you are reading went through those checks and reviews. [How it works](@/how-it-works.md) tells the same workflow for your own project.

## How to take part

Open an issue in [the repository of Hobsmith](https://github.com/Hobsmith/hobsmith). {{ <fact id="F-077" text="A small, clear issue helps most" /> }}: {{ <fact id="F-329" text="what you did, what you expected and what happened" /> }}, with private paths and names taken out of any log.

{% <fact id="F-362"> %}
For a bigger change, open an issue first. Decisions are recorded in `model/Decisions`, and a change that goes against one needs a new decision.
{% </fact> %}

{% <fact id="F-363 F-364"> %}
Code you send must pass both of these. The tests need `git` and `syscribe` on the PATH, and use no model or network. Write a test for what you change.
{% </fact> %}

```sh
cargo test
cargo clippy --all-targets -- -D warnings
```

{% <fact id="F-365 F-366"> %}
Written with an AI? Fine; Hobsmith is too. You answer for what you send. Contributions are under the Apache License 2.0.
{% </fact> %}
