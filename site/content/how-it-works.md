+++
title = "How it works"
description = "What becomes of a work item, step by step: the model, the workflow, the gate, the review, and the record."
weight = 2
[extra]
nav = "How it works"
+++

You write a work item as plain text in a Syscribe model: requirements, decisions, architecture, tests and work, and how they hang together. Hobsmith reads the plan, runs agents on the work items, checks their results and merges them.

The workflow is a graph of nodes the product writes for each kind. Hobsmith walks it and decides nothing itself: who does what, what is checked, how often a thing may be tried again, and when you are asked, are all written in files you can read and change.

An item is claimed in the model, run in a workspace of its own, and judged by the gate — your tests and commands, run by a computer — and then by a review of another profile. A result is judged by something other than its author. A loop is always bounded by a limit, and when a review keeps failing an arbiter node decides.

Every step is saved, with its result, its review findings and its counts. <code>hobsmith history</code> shows an item's runs: the nodes walked, the attempts, the checks and the reviews. And the <code>hobsmith/</code> folder is protected: an agent cannot change it, so an agent cannot change its own rules, checks or skills.

<figure>
  <svg viewBox="0 0 364 156" role="img" aria-labelledby="hi">
    <title id="hi">The path of one work item: you write it down, a model authors it, your tests and a second look judge it, and it is merged; a send-back goes back up to a limit and an arbiter decides</title>
    <g fill="none" stroke-width="2">
      <path d="M19 56 H81 M95 56 H161 M175 56 H241 M255 56 H325" stroke="var(--ink)"/>
      <path d="M246 63 C228 122 106 122 90 63" stroke="var(--back)"/>
    </g>
    <g fill="var(--ink)">
      <circle cx="88" cy="56" r="5"/><circle cx="168" cy="56" r="5"/><circle cx="248" cy="56" r="5"/>
      <circle cx="332" cy="56" r="6.5"/>
    </g>
    <circle cx="12" cy="56" r="5.5" fill="none" stroke="var(--ink)" stroke-width="2"/>
    <g font-family="Alegreya Sans, sans-serif" font-size="16" fill="var(--quiet)">
      <text x="4" y="20">you</text>
      <text x="88" y="20" text-anchor="middle">author</text>
      <text x="168" y="20" text-anchor="middle">gate</text>
      <text x="248" y="20" text-anchor="middle">review</text>
      <text x="332" y="20" text-anchor="middle">merged</text>
      <text x="88" y="42" text-anchor="middle">a model</text>
      <text x="168" y="42" text-anchor="middle">your tests</text>
      <text x="248" y="42" text-anchor="middle">second look</text>
      <text x="170" y="148" text-anchor="middle" fill="var(--back)">sent back — tried again, up to a limit</text>
    </g>
  </svg>
  <figcaption>The path of one work item: who does each step and what is checked. The send-back is the only thing in the red; a loop is always bounded by a limit, and an arbiter decides when a review keeps failing.</figcaption>
</figure>

{{< button href="@/demo.md" text="Watch the run" /> }}
