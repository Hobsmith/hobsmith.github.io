+++
title = "A graph you write, and a program reads"
description = "An agent starts every session with nothing. Syscribe keeps the project as a graph of files that a program reads: guidelines, path, handoff and trace."
weight = 30
[extra]
nav = "The graph"
+++

{% <fact id="F-150"> %}
An agent begins every session with nothing. What was decided and why, what must hold and what is still open: all of it has to stand outside the agent, where the next session can read it and a program can check it.
{% </fact> %}

{% <fact id="F-151 F-181"> %}
Syscribe keeps it in the repository, as Markdown files with a few fields at the top: requirements, decisions, architecture, tests and work items. Each file names the others it belongs to. A work item names the requirement it serves, and its result names the evidence. Files that point at each other make a graph, and a program reads it.
{% </fact> %}

## Others give agents a graph as well

{% <fact id="F-152 F-153 F-154 F-155 F-156 F-157"> %}
An agent does better with the structure of a thing than with a heap of its text. Several tools and papers build on that:

- [GraphRAG](https://arxiv.org/abs/2404.16130), Microsoft Research, 2024: a model derives a knowledge graph from a set of documents.
- [CodexGraph](https://arxiv.org/abs/2408.03910), 2024: agents query a graph database extracted from a code repository.
- [RepoGraph](https://arxiv.org/abs/2410.14684), 2024: a structure of the whole repository, as a module for AI software engineering.
- [LocAgent](https://arxiv.org/abs/2503.09089), 2025: a codebase parsed into a graph, so that agents find where a change has to be made.
- [Beads](https://github.com/steveyegge/beads): an issue tracker for agents that keeps the work as a graph of what depends on what.
{% </fact> %}

## This graph is written, so it can say what is wanted

{% <fact id="F-158 F-159"> %}
The graphs of GraphRAG, CodexGraph and LocAgent are derived, by a model from texts or by a parser from code, so they say what is there; the graph of a Syscribe model is written, by people and agents, and says what is wanted, why it was decided so, what is to be done and what proves it. Code alone cannot say that. Beads is written too, and holds the work; a Syscribe model holds the requirements, decisions, architecture and tests beside it.
{% </fact> %}

## A program answers, and no model is asked

{% <fact id="F-160 F-163"> %}
What follows from the graph is computed. The same question gets the same answer, costs no tokens, and takes milliseconds.

| You ask | The command |
|---|---|
| What may I do next, and why not the rest? | `syscribe next` |
| What do I need to know for this item? | `syscribe context PI-SMT-020` |
| What depends on this requirement? | `syscribe impact REQ-SMT-003` |
| Does everything still hold together? | `syscribe validate` |
| Is every requirement verified? | `syscribe matrix` |
| What is due again? | `syscribe due` |
{% </fact> %}

One question, asked of Hobsmith's own model [as it was at one commit](https://github.com/Hobsmith/hobsmith/tree/7d8f5dc3c663dcb43471e1459b91c604de8722e6/model) of {{ <fact id="F-161" text="24 December 2026" /> }}: what depends on the requirement "A result shall pass only on checks that its author cannot influence"?

```
syscribe impact REQ-SMT-003
```

```
REQ-SMT-003 [Requirement, approved]
├── REQ-SMT-013 [Requirement, review] via derivedChildren
│   ├── Architecture::DiffInspector [PartDef] via satisfiedBy
│   │   └── Architecture::HobsmithSystem [PartDef] via typedUsages
│   │       └── Architecture::hobsmith [Part] via typedUsages
│   └── TC-SMT-013 [TestCase, review] via verifiedBy
├── REQ-SMT-014 [Requirement, review] via derivedChildren
│   ├── Architecture::WorkspaceProvider [PartDef] via satisfiedBy
│   └── TC-SMT-014 [TestCase, review] via verifiedBy
├── REQ-SMT-015 [Requirement, review] via derivedChildren
│   ├── Architecture::Sandbox [PartDef] via satisfiedBy
│   └── TC-SMT-015 [TestCase, review] via verifiedBy
├── REQ-SMT-016 [Requirement, review] via derivedChildren
│   ├── Architecture::CheckRunner [PartDef] via satisfiedBy
│   └── TC-SMT-016 [TestCase, review] via verifiedBy
├── REQ-SMT-017 [Requirement, review] via derivedChildren
│   └── TC-SMT-017 [TestCase, review] via verifiedBy
├── REQ-SMT-018 [Requirement, review] via derivedChildren
│   ├── Architecture::TaskKindRegistry [PartDef] via satisfiedBy
│   └── TC-SMT-018 [TestCase, review] via verifiedBy
└── TC-SMT-003 [TestCase, review] via verifiedBy

20 element(s) reachable
```

{{ <fact id="F-164" text="The answer, word for word." /> }} Read it from the top: the requirements derived from this one, the part of the design that satisfies each, and the test case that verifies it.

{% <fact id="F-161 F-162 F-165"> %}
For scale: on 24 December 2026, Hobsmith's model held 270 elements at one point. Measured once on that model, on a desktop computer: saying what depends on one requirement took 0.015 seconds, and checking all of the model 0.16 seconds. That is the division of work: the model writes and judges; the program finds the way and keeps the books.
{% </fact> %}

## The same files guide, order, hand over and trace

The line down the margin of these pages is the path of a work item. Here is what it runs through: a piece of Hobsmith's own model, from a requirement to the commit that did the work.

<figure class="loops graph">
<svg viewBox="0 22 340 694" role="img" aria-labelledby="g-title">
  <title id="g-title">A piece of Hobsmith's own graph, upright. From the top: the requirement REQ-SMT-003, approved, "A result shall pass only on checks that its author cannot influence"; the decision ADR-SMT-010, accepted, "Checks are declared by the project: commands, checking agents and people; agents may write them"; the requirement derived from both, REQ-SMT-016, "A task's checks shall have passed on the base commit before the agent starts"; its test case TC-SMT-016, "Verify the baseline check on the base commit"; the work item PI-SMT-031, done, "Slice 1: workspace, diff scope, command checks and the review branch", which reaches REQ-SMT-016 through its parents PI-SMT-026 and the milestone PI-SMT-001; and its evidence, commit 1f01f56. The first three are the guidelines; the work item is on the path; the line from the requirement to the commit is the trace. A hollow point after the commit is the handoff: PI-SMT-020, "Milestone 2: protected judging and containment", which takes up what PI-SMT-031 left open, and waits.</title>
  <g fill="none" stroke-width="3" stroke-linecap="round">
    <path d="M124 40 V568" stroke="var(--ink)"/>
    <path d="M124 568 V650" stroke="var(--quiet)"/>
  </g>
  <g fill="none" stroke="var(--quiet)" stroke-width="1.5">
    <path d="M28 40 H22 V568 H28"/>
    <path d="M102 40 H108 V246 H102"/>
  </g>
  <g fill="var(--ink)">
    <circle cx="124" cy="40" r="7"/>
    <circle cx="124" cy="152" r="7"/>
    <circle cx="124" cy="246" r="7"/>
    <circle cx="124" cy="360" r="7"/>
    <circle cx="124" cy="454" r="7"/>
    <circle cx="124" cy="568" r="10"/>
  </g>
  <circle cx="124" cy="650" r="7" fill="var(--paper)" stroke="var(--ink)" stroke-width="3"/>
  <g class="role">
    <text x="96" y="148" text-anchor="end">guidelines</text>
    <text x="108" y="459" text-anchor="end">path</text>
    <text x="106" y="655" text-anchor="end">handoff</text>
    <text x="0" y="0" text-anchor="middle" transform="translate(16 304) rotate(-90)">trace, and back</text>
  </g>
  <g class="id">
    <text x="140" y="45">REQ-SMT-003 <tspan>approved</tspan></text>
    <text x="140" y="157">ADR-SMT-010 <tspan>accepted</tspan></text>
    <text x="140" y="251">REQ-SMT-016 <tspan>review</tspan></text>
    <text x="140" y="365">TC-SMT-016 <tspan>review</tspan></text>
    <text x="140" y="459">PI-SMT-031 <tspan>done</tspan></text>
    <text x="140" y="573">commit 1f01f56</text>
    <text x="140" y="655">PI-SMT-020 <tspan>waits</tspan></text>
  </g>
  <g>
    <text x="140" y="69">A result shall pass only on</text>
    <text x="140" y="90">checks that its author</text>
    <text x="140" y="111">cannot influence</text>
    <text x="140" y="181">Checks are declared by</text>
    <text x="140" y="202">the project: …</text>
    <text x="140" y="275">A task’s checks shall have</text>
    <text x="140" y="296">passed on the base commit</text>
    <text x="140" y="317">before the agent starts</text>
    <text x="140" y="389">Verify the baseline check</text>
    <text x="140" y="410">on the base commit</text>
    <text x="140" y="483">Slice 1: workspace, diff</text>
    <text x="140" y="504">scope, command checks and</text>
    <text x="140" y="525">the review branch</text>
    <text x="140" y="597">its evidence</text>
    <text x="140" y="679">Milestone 2: protected</text>
    <text x="140" y="700">judging and containment</text>
  </g>
</svg>
<figcaption>Six files of <a href="https://github.com/Hobsmith/hobsmith/tree/7d8f5dc3c663dcb43471e1459b91c604de8722e6/model">Hobsmith’s model</a> as they were at one commit of <span data-fact="F-161">24 December 2026</span>, and a commit. The links are fields in those files: <code>REQ-SMT-016</code> is derived from <code>REQ-SMT-003</code> by the decision <code>ADR-SMT-010</code>, <code>TC-SMT-016</code> verifies it, and <code>PI-SMT-031</code> did the work, under a slice of the milestone that achieves it, with the commit as its evidence. The hollow point is where the next session starts.</figcaption>
</figure>

### The guidelines: what must hold

{% <fact id="F-166"> %}
Requirements and accepted decisions say what must hold. An agent gets those that belong to its item, and not a wall of rules.
{% </fact> %}

In the figure, `PI-SMT-031` reaches its requirement through its parents: it is a slice of `PI-SMT-026`, which belongs to the milestone `PI-SMT-001`, and that milestone achieves `REQ-SMT-016`. Each link is a line in [those files](https://github.com/Hobsmith/hobsmith/tree/7d8f5dc3c663dcb43471e1459b91c604de8722e6/model/Plan).

### The path: what comes next

{% <fact id="F-167 F-170"> %}
Items name what they wait for and how pressing they are, and the program computes what comes next; `syscribe next` says why the rest must wait. Since Syscribe 0.67.0, work can also come back: an item with `recurs: monthly` is due again each month, Hobsmith does it on the day, and the item stays open for the next time.
{% </fact> %}

### The handoff: where the next session starts

{% <fact id="F-168"> %}
A session ends, and another begins, perhaps of another model. `PI-SMT-031` ends by saying what it left: the clean mirror, the check sandbox and the coverage gate belong to milestone 2. The session that takes up `PI-SMT-020` starts from there. Nothing is handed on by word of mouth.
{% </fact> %}

### The trace: from the requirement to the commit, and back

{% <fact id="F-169 F-171"> %}
Every link in the figure is a field in a file, so a program can follow it in both directions. Since Syscribe 0.67.0, an item says what counts as done before the work starts: each acceptance criterion needs its evidence, and an item set to done with a criterion unmet is an error.
{% </fact> %}

{% <fact id="F-172"> %}
The program also keeps the books when nobody looks. On 24 December 2026, before Hobsmith 0.1.0 went out, its branch was brought up to date, and a commit got another number. The finished item `PI-SMT-103` still named the old one as its proof. The build and all tests passed. Syscribe stopped the release:

```
PlanningItem evidence `commit` '0ffb44008cee' is unknown
```

[The run of that check is public](https://github.com/Hobsmith/hobsmith/actions/runs/51453663228).
{% </fact> %}

## Where a trace is asked for, it comes with the work

{% <fact id="F-173"> %}
In regulated work, such as software for cars, the trace from requirement to test and back is asked for, and it has to be kept up to date. It is usually made afterwards, by hand. Here it comes about as the work goes along the graph: an item names its requirement, a result its evidence, a review its findings, and each is a commit.
{% </fact> %}

{% <fact id="F-180 F-179"> %}
Others work on the same problem. [ReqToCode](https://arxiv.org/abs/2603.13999) (2026) observes that "traces degrade silently as requirements, code, and tests evolve independently". [Cheng and others](https://arxiv.org/abs/2602.19614) (2026) carry changed requirements into SysML v2 models and check them by compilation and static analysis.
{% </fact> %}

{% <fact id="F-174 F-175"> %}
Syscribe checks links, levels of integrity and coverage, and its repository has a demonstration of an engine control unit after ISO 26262, in [`model_auto/`](https://github.com/sjames/syscribe). It has a qualification package of its own, and [says](https://sjames.github.io/syscribe) that it targets tool confidence level TCL2 of ISO 26262.
{% </fact> %}

{% <fact id="F-176 F-186 F-185"> %}
What is not claimed: Hobsmith itself has no qualification, and nothing made with it is certified, compliant or safe because of it. A trace shows what was asked, what was done and what was checked; whether that is enough is judged by people. Hobsmith's own model is no such record yet. In the morning of 24 December 2026 the owner had approved 8 of its 41 requirements, and no test case was linked with a real test. Later that day the owner had approved 21 of 54, and the 13 newest were linked with the tests that run at every change; the rest is still to be reviewed.
{% </fact> %}

## For a small project, it is too much

{% <fact id="F-178 F-073 F-012"> %}
A model like this has to be written, and small projects do well without it. A page made in one go, or a quick change with somebody watching, needs a chat with a coding agent and no graph. The graph pays when the work outlives the session that began it. Syscribe is a program of its own and useful without Hobsmith: [try it on your project](https://github.com/sjames/syscribe).
{% </fact> %}
