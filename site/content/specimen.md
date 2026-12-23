+++
title = "Every part of a page"
description = "A page of the site that shows every part with real words: text, headings, links, buttons, commands, logs, tables, figures, notes and a procedure."
weight = 99
[extra]
+++

This page is a page of the site. It follows every rule the other pages follow, and it exists so that the parts can be seen in one place, with real words.

## Text and headings

Running text is set for reading: one column, a short measure, left-aligned. Headings are a serif with a voice; the text is a sans that disappears while you read.

### A smaller heading

A paragraph after a heading begins close to it, because the space above a heading is twice the space below it. What belongs together is close; between groups, at least double.

Links are ink with an underline. A link that acts — a button — is a solid ink block.

{{< button href="@/_index.md" text="The start page" /> }} [About](@/about.md) [the repository of this site](https://github.com/Hobsmith/hobsmith.github.io)

## Commands

A command in running text is monospace, a little smaller than the text around it, because monospace faces look larger: run <code>hobsmith check</code> after every edit.

A command on its own line, or a piece of output, is a block:

```
hobsmith init
hobsmith check
hobsmith run PI-DM-002
```

## Logs

A run is a sequence in time, so it is shown as lines, in the same monospace, with the numbers aligned. Where the text tells that work was sent back, the line on the margin goes back in a loop and then goes on, and the red means that and nothing else.

{{< logline text="PI-DM-002: reviewer 1 with reviewer (llamacpp/qwen4-35b)" /> }}
{{< logline text="PI-DM-002: reviewer verdict `revise` with 1 finding(s)" /> }}
{{< logline text="PI-DM-002: the review sent the result back (round 1)" back={true} /> }}
{{< logline text="PI-DM-002: reviewer 2 with reviewer (llamacpp/qwen4-35b)" /> }}
{{< logline text="PI-DM-002: reviewer verdict `pass` with 0 finding(s)" /> }}

The whole run took {{< fact id="F-049" text="563 seconds" /> }} and ended with two merged results; the log above is a piece of it, word for word.

## Tables

A table compares; it is not a card and not a list. Numbers in a table align.

| Program | What it is | What it keeps |
|---|---|---|
| Syscribe | a program of its own | requirements, decisions, architecture, tests and work, as plain text in a git repository |
| Hobsmith | the process around it | who does what, what is checked, how often a thing may be tried again, when a person is asked |

## Figures

A figure explains one thing and says so in its caption. Labels sit directly on the drawing; there is no legend.

<figure>
  <svg viewBox="0 0 358 118" role="img" aria-labelledby="sf">
    <title id="sf">The path of one work item, with the send-back looping back</title>
    <g fill="none" stroke-width="2" stroke-linecap="round">
      <path d="M20 40 H112" stroke="var(--ink)"/>
      <path d="M128 40 H220" stroke="var(--ink)"/>
      <path d="M236 40 H318" stroke="var(--ink)"/>
      <path d="M222 47 C200 96 142 96 126 47" stroke="var(--back)"/>
    </g>
    <g fill="var(--ink)">
      <circle cx="120" cy="40" r="4.5"/><circle cx="228" cy="40" r="4.5"/>
      <circle cx="326" cy="40" r="6"/>
    </g>
    <circle cx="12" cy="40" r="6.5" fill="none" stroke="var(--ink)" stroke-width="2"/>
    <g font-family="Alegreya Sans, sans-serif" font-size="18" fill="var(--quiet)">
      <text x="4" y="20">you</text>
      <text x="120" y="20" text-anchor="middle">run</text>
      <text x="228" y="20" text-anchor="middle">gate, review</text><text x="326" y="20" text-anchor="middle">merged</text>
      <text x="170" y="112" text-anchor="middle" fill="var(--back)">sent back — tried again</text>
    </g>
  </svg>
  <figcaption>One work item's path, drawn as one line. The send-back is the only thing in the red; a loop is always bounded by a limit, and an arbiter decides.</figcaption>
</figure>

## Notes

A note stands beside the text, not in it: something true that a reader would want to know but that would break the line of reading.

{% <note title="Why the log is not a table"> %}
A log is read in order, top to bottom, because a run is a sequence in time. A table rearranges; a log does not.
{% </note> %}

## A step of a procedure

A procedure is a list of steps, numbered in the monospace face, each step a short instruction.

<ol class="steps">
<li><p>Write the work item as plain text in the model, with its acceptance criteria.</p></li>
<li><p>Run <code>hobsmith check</code>, and read what it says.</p></li>
<li><p>Give the item to the workflow, and come back to finished work or to a clear question.</p></li>
</ol>

## What is never here

No script, no picture loaded from elsewhere, no effect that has to be explained. If a part could be removed and nobody would read worse, it would not be here.
