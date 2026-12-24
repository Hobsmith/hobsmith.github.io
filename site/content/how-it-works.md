+++
title = "How it works"
description = "What becomes of a work item: the workflow you can read and change, the checks and the review, the bounded loops, and the record."
weight = 20
[extra]
nav = "How it works"
+++

{% <fact id="F-012 F-002"> %}
A work item begins as plain text in a Syscribe model: a git repository of requirements, decisions, architecture, tests and work, with the links between them checked. Hobsmith reads the plan, runs agents on work items, checks their results and merges them.
{% </fact> %}

This page walks one work item through the machine: the workflow is a graph you write, the checks are commands, the review is a session of its own, and every step is recorded.

## The path of one work item

<figure class="loops">
{% <fact id="F-005 F-009 F-131"> %}
<svg class="wide" viewBox="0 0 608 250" role="img" aria-labelledby="hiw">
  <title id="hiw">The path of one work item: your agent authors it, your checks and another session judge it, and it is merged. The red arc is the send-back: a result that does not hold goes back to the author. The hollow points are the ways off the path: you, when it asks, and an arbiter, after 3 rounds.</title>
  <path d="M70 90 V194" fill="none" stroke="var(--quiet)" stroke-width="3"/>
  <path d="M400 90 V194" fill="none" stroke="var(--quiet)" stroke-width="3"/>
  <path d="M70 90 H538" fill="none" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/>
  <path d="M388 98 C370 158 300 168 235 168 C170 168 100 158 82 98" fill="none" stroke="var(--back)" stroke-width="3" stroke-linecap="round"/>
  <g fill="var(--ink)">
    <circle cx="70" cy="90" r="7"/>
    <circle cx="235" cy="90" r="7"/>
    <circle cx="400" cy="90" r="7"/>
    <circle cx="538" cy="90" r="10"/>
  </g>
  <g fill="var(--paper)" stroke="var(--ink)" stroke-width="3">
    <circle cx="70" cy="194" r="6"/>
    <circle cx="400" cy="194" r="6"/>
  </g>
  <g font-size="16">
    <g font-weight="700" text-anchor="middle">
      <text x="70" y="40">author</text>
      <text x="235" y="40">gate</text>
      <text x="400" y="40">review</text>
      <text x="538" y="40">merged</text>
    </g>
    <g text-anchor="middle">
      <text x="70" y="62">your agent</text>
      <text x="235" y="62">your checks</text>
      <text x="400" y="62">another session</text>
    </g>
    <text class="back" x="235" y="192" text-anchor="middle" font-weight="700">sent back</text>
    <g text-anchor="middle">
      <text x="70" y="226">you, when it asks</text>
      <text x="400" y="226">an arbiter, after 3 rounds</text>
    </g>
  </g>
</svg>
<svg class="tall" viewBox="0 0 320 590" role="img" aria-labelledby="hit">
  <title id="hit">The path of one work item, upright: your agent authors it at the top, your checks and another session judge it, and it is merged at the bottom. The red arc at the left is the send-back: a result that does not hold goes back to the author. The hollow points are the ways off the path: you, when it asks, and an arbiter, after 3 rounds.</title>
  <path d="M160 44 V554" fill="none" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/>
  <path d="M160 51 V76 H230" fill="none" stroke="var(--quiet)" stroke-width="3"/>
  <path d="M160 391 V416 H230" fill="none" stroke="var(--quiet)" stroke-width="3"/>
  <path d="M152 392 C108 374 100 298 100 214 C100 130 108 54 152 36" fill="none" stroke="var(--back)" stroke-width="3" stroke-linecap="round"/>
  <g fill="var(--ink)">
    <circle cx="160" cy="44" r="7"/>
    <circle cx="160" cy="214" r="7"/>
    <circle cx="160" cy="384" r="7"/>
    <circle cx="160" cy="554" r="10"/>
  </g>
  <g fill="var(--paper)" stroke="var(--ink)" stroke-width="3">
    <circle cx="236" cy="76" r="6"/>
    <circle cx="236" cy="416" r="6"/>
  </g>
  <g font-size="16">
    <g font-weight="700">
      <text x="176" y="40">author</text>
      <text x="176" y="210">gate</text>
      <text x="176" y="380">review</text>
      <text x="176" y="550">merged</text>
    </g>
    <g>
      <text x="176" y="62">your agent</text>
      <text x="176" y="232">your checks</text>
      <text x="176" y="402">another session</text>
    </g>
    <text class="back" x="48" y="219" text-anchor="middle" font-weight="700">sent back</text>
    <g text-anchor="middle">
      <text x="236" y="108">you, when it asks</text>
      <text x="236" y="448">an arbiter,</text>
      <text x="236" y="470">after 3 rounds</text>
    </g>
  </g>
</svg>
{% </fact> %}
<figcaption>The path of one work item: who does each step, what judges it, and the ways it can go back or leave the path.</figcaption>
</figure>

{% <fact id="F-135 F-006 F-008"> %}
The item is claimed in the model with a commit; the agent works in a workspace, a clone of the product, never in the product's own checkout. The result travels on a branch named after the item, and the merge stays on the machine: Hobsmith never pushes to a shared remote on its own.
{% </fact> %}

{% <fact id="F-112 F-113"> %}
Inside the author node runs the inner loop: one session of a coding agent, such as OpenCode or Claude Code, that reads, writes, runs and tries again until it thinks it is done. The outer loop is Hobsmith: which work is next, who does it, whether the result holds, whether it goes back, when it is merged, when you are asked.
{% </fact> %}

{% <fact id="F-005 F-136"> %}
The red loop is bounded by a limit: when a review keeps failing, an arbiter node decides — one more judge, with all the rounds in front of it.
{% </fact> %}

## The workflow is a drawing you can read and change

{% <fact id="F-089 F-137"> %}
Hobsmith decides little by itself. You write the workflow as a graph in `kinds.toml`; Hobsmith walks it, runs each node, reads the verdict, follows the edge for that verdict, and records every step.
{% </fact> %}

{% <fact id="F-098"> %}
`hobsmith graph <kind>` prints a kind's graph, and `hobsmith check` verifies it.
{% </fact> %}

A step of the workflow can be a command of yours, and a check any command: [Connect your own tools](@/extending.md) shows three real ones, and every other way in.

The roles of this office, their workflow and the checks are in the site's own repository, for everyone to read: [github.com/<wbr>Hobsmith/<wbr>hobsmith.github.io](https://github.com/Hobsmith/hobsmith.github.io).

<figure>
{% <fact id="F-134"> %}
```
[kind.page.workflow.node.writer]
role = "writer"
profile = "writer"
template = "templates/write.md"
on = { done = "designer", failed = "writer", breach = "restart", unchanged = "designer", nothing = "end", blocked = "person", ask = "person" }
limit = { visits = 5, on = "failing" }
```
{% </fact> %}
<figcaption>The writer node of the workflow that writes this site's pages, word for word from hobsmith/kinds.toml. When the agent is blocked or asks a question, the walk goes to person: you are asked. When the visits run out, the item goes on to failing.</figcaption>
</figure>

{% <fact id="F-030 F-033"> %}
A profile names the tool and the model, and each step of a workflow names a profile. A kind of work can be kept to local models alone.
{% </fact> %}

## No result counts because an agent says so

{% <fact id="F-126 F-070"> %}
The gate comes first: command checks that must pass before anyone reads the result, and a failure returns to the author with the check's output. The order is the point: checks that a computer can make are worth more than another review.
{% </fact> %}

{% <fact id="F-004 F-129 F-130"> %}
Then comes the review, a session of its own. A result is judged by something other than its author: by default, an agent of another profile. The reviewer can be a different model, and Hobsmith recommends it: a model reviewing its own output approves too readily, and `hobsmith check` warns when a judge shares the author's model.
{% </fact> %}

{% <fact id="F-138 F-050"> %}
On the second work item of the demonstration, the first result's tests would have passed with a program that crashes: they asserted only exit code 1, non-empty stderr and empty stdout, and a Python traceback satisfies all three. The review saw that, and sent the result back.
{% </fact> %}

{{< logline text="PI-DM-002: reviewer verdict `revise` with 1 finding(s)" /> }}
{{< logline text="PI-DM-002: the review sent the result back (round 1)" back={true} /> }}
{{< logline text="PI-DM-002: reviewer verdict `pass` with 0 finding(s)" /> }}

{% <fact id="F-010 F-011 F-007"> %}
Every step is saved, with its result, its review findings and its counts; `hobsmith history <item>` shows an item's runs: the nodes walked, the attempts, the checks and the reviews. The `hobsmith/` folder is protected: an agent cannot change it, so an agent cannot change its own rules, checks or skills.
{% </fact> %}

## When the work is not code

{% <fact id="F-299 F-300"> %}
Nothing in Hobsmith is made for code alone: a kind of work says which files may change, who does it and what is looked at. A check is any command, so it can count the sections of a report or compare a translation with a glossary. What no program can decide is judged by an agent or a person.
{% </fact> %}

{% <fact id="F-295 F-303"> %}
The pages of this site are the real case. No page of this site is code in the usual sense, and Hobsmith makes them: the site's `kinds.toml` has kinds for a strategy, a design, a page and the texts for the press, and none for code. Before a page goes online, it goes past two programs and four judges:
{% </fact> %}

{% <fact id="F-296 F-297 F-298"> %}
<ol class="path" aria-label="The way of a page of this site, before it goes online">
<li><span class="stop"><code>pages</code></span> <span class="who">a program</span>
<p>Does each claim name its fact, and is the fact quoted word for word from a source? Do the links lead somewhere? Does nothing load from elsewhere?</p></li>
<li><span class="stop"><code>look</code></span> <span class="who">a program with a model that sees</span>
<p>Is a text cut off, does something overlap, on a computer and a phone, light and dark?</p></li>
<li class="judges"><span class="who">four judges, one after the other</span>
<ol>
<li><span class="stop">art director</span></li>
<li><span class="stop">fact checker</span></li>
<li><span class="stop">newcomer</span> <span class="who">reads the page for the first time</span></li>
<li><span class="stop">chief editor</span></li>
</ol>
<p>Each has a question of its own. Each can send it back.</p></li>
<li class="end"><span class="stop">online</span></li>
</ol>
{% </fact> %}

[See what the judges sent back](@/sent-back.md) while this site was made, in their own words.

{% <fact id="F-301"> %}
A kind may also do without any command check: then its judges decide alone, and they always see the whole result.
{% </fact> %}

### Work it can be set up for

{% <fact id="F-305 F-304"> %}
These are examples of how a kind could be set up, not cases that we ran.

<div class="examples">

| Work | A program can check | Judges decide |
|---|---|---|
| Requirements and models | is it valid, is everything linked | is it right, does it contradict itself |
| A translation | are all sections there, do the terms follow the glossary | tone and meaning |
| A report | do the sums add up, are the parts there that have to be | argument, what is missing |
| Answers to mail | nothing | an agent proposes, a person allows it |

</div>

An answer to a mail is no file, so it is set up as a task and not as a kind.
{% </fact> %}

## The memory and the process

{% <fact id="F-133 F-050"> %}
The demonstration's first work item was merged, though its review had left one finding open. Hobsmith wrote a second work item for that finding, and no person wrote it:
{% </fact> %}

{{< logline text="PI-DM-001: passed; result on branch hobsmith/PI-DM-001 (every gate check passed, and the review passed; merged by the workflow; its open findings are in PI-DM-002)" /> }}

{% <fact id="F-050 F-117 F-139 F-140"> %}
Another session took that item, and knew nothing of the first. It did not have to: the item said what was found and which requirement it belongs to.
{% </fact> %}

{% <fact id="F-118"> %}
That is what the demonstration shows: Syscribe is the memory, Hobsmith the process.
{% </fact> %}

{{< button href="@/demo.md" text="Read the run" /> }}
