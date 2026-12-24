+++
title = "How you tell it to work"
description = "How your team works, as a folder of text files: skills with a head and four parts, a brief put together for each step, and lessons a reviewer kept."
weight = 35
[extra]
nav = "Configuration"
+++

{% <fact id="F-191 F-220 F-007"> %}
<p class="lede">How a team works lives mostly in people's heads. With Hobsmith it lives in <code>hobsmith/</code>, a folder of text files in your repository: who does what, in which order, what is checked, what each one has to know. You read it, change it, review it and take it back like code. No agent can change it.</p>
{% </fact> %}

{% <fact id="F-219 F-192"> %}
Two parts of that folder decide what an agent is told. `templates/` holds what an agent is told at a step, and `skills/` what it has to know to do it well. The workflow, who does which step and the checks stand beside them; [How it works](@/how-it-works.md) shows that part. `hobsmith check` reads all of it and says what does not fit together, such as a skill that nobody would ever get.
{% </fact> %}

## A skill, taken apart

A skill is one Markdown file. Below is a whole one, `small-steps.md`, as it stands in the repository of this site, with a remark beside each part.

<div class="skill-apart">
<div class="part">

```
---
name: small-steps
description: Write large files in parts and end every file with a newline
for:
  kinds: ["*"]
---
```

<div class="remark" data-fact="F-193 F-194 F-217">

**The head is for Hobsmith**, which reads it and gives the skill out. `for` says to whom: here every kind of work. It can name kinds, roles or the paths an item writes to, and `when` a situation, such as a result that was sent back. Any one match is enough, so nobody has to remember to hand a skill out, and nobody gets all of them.

</div>
</div>
<div class="part">

```
## Use when

You write or rewrite a file longer than about 100 lines.
```

<div class="remark" data-fact="F-195 F-222">

**The four parts below the head are for the agent**, and every skill has these four. A fifth, `## Judge by`, stands where a judge needs other words than an author. The first says when the rest applies, so that an agent can tell whether this skill is about the work in front of it.

</div>
</div>
<div class="part">

```
## Steps

- Write the file in parts: create it with the first part, then append the next. A very large
  single write can break off and leave nothing.
- End every file with a final newline; some compilers and tools refuse a file without one.
- After each part, read the file's end to check it is whole.
```

<div class="remark">

**How to do it**, as things to do, one after the other.

</div>
</div>
<div class="part">

```
## Check before finishing

- Every file you wrote ends with a newline.
- No file holds half a sentence or an unclosed block.
```

<div class="remark">

**What the agent checks itself** before it hands in its result.

</div>
</div>
<div class="part">

```
## Lessons
- (PI-HS-010) Edit the large strategy file in one targeted edit per change, then re-read the edited sections and run pages.py before writing the result.
```

<div class="remark" data-fact="F-196 F-197 F-198">

**A lesson that was kept.** The writer of PI-HS-010 proposed it with its result, the reviewer kept it, and when the result was merged Hobsmith wrote it here, with the item it came from. Since then it stands in every brief that this skill goes into.

</div>
</div>
</div>

{% <fact id="F-199"> %}
A skill can also speak to two readers at once. What stands under `## Steps` goes only to the agent that writes, what stands under `## Judge by` only to the one that judges, and every other heading to both. So the rule by which a page is sent back is known to the one who writes it: the skill `page-copy.md` of this site has a heading "What sends a page back".
{% </fact> %}

## Each step gets a brief, put together anew

{% <fact id="F-201 F-207"> %}
An agent knows only its brief, the text it starts with. Hobsmith puts it together for each step from three things: a template, the skills whose head fits the step, and what has happened so far. There are only matches and substitutions in it, and no code. The same inputs give the same bytes, and the version of each brief is recorded with the attempt.
{% </fact> %}

{% raw %}
<figure class="brief-made" data-fact="F-201 F-202 F-204">
<svg viewBox="0 0 340 872" role="img" aria-labelledby="b-title">
  <title id="b-title">The same step, the writer's, and its brief twice. On its first visit the brief is put together from the template templates/write.md, the skills that fit (facts, page-copy and result-file) and what has happened so far: the item and its checks, and an empty digest; the section between {{#when verdict=revise}} and {{/when}} is left out. Then the review sends the result back. On the second visit the template and the skills are the same, but the digest says why it was sent back, and that section is kept.</title>
  <g fill="none" stroke-width="3" stroke-linecap="round">
    <path d="M12 28 V404 M12 516 V556" stroke="var(--ink)"/>
    <path d="M12 404 C12 454 18 486 35 486 C47 486 54 475 54 460 C54 445 47 434 35 434 C18 434 12 466 12 516" stroke="var(--back)"/>
  </g>
  <g fill="var(--ink)">
    <circle cx="12" cy="28" r="7"/>
    <circle cx="12" cy="384" r="7"/>
    <circle cx="12" cy="556" r="7"/>
  </g>
  <g class="step">
    <text x="36" y="34">The writer, first visit</text>
    <text x="36" y="390">The review</text>
    <text x="36" y="562">The writer, second visit</text>
  </g>
  <text class="back" x="68" y="466">sent back</text>
  <g class="brief">
    <rect x="36" y="50" width="300" height="290" rx="3"/>
    <rect x="36" y="578" width="300" height="290" rx="3"/>
  </g>
  <g class="rule">
    <path d="M36 116 H336 M36 180 H336 M36 644 H336 M36 708 H336"/>
  </g>
  <rect class="cond" x="48" y="268" width="276" height="58" rx="3"/>
  <rect class="cond back" x="48" y="796" width="276" height="58" rx="3"/>
  <g class="from">
    <text x="52" y="78">the template</text>
    <text x="52" y="142">the skills that fit</text>
    <text x="52" y="206">what has happened so far</text>
    <text x="52" y="606">the template</text>
    <text x="52" y="670">the skills that fit</text>
    <text x="52" y="734">what has happened so far</text>
  </g>
  <g class="mono">
    <text x="52" y="101">templates/write.md</text>
    <text x="60" y="292">{{#when verdict=revise}}</text>
    <text x="52" y="629">templates/write.md</text>
    <text class="back" x="60" y="820">{{#when verdict=revise}}</text>
  </g>
  <g>
    <text x="52" y="165">facts, page-copy, result-file</text>
    <text x="52" y="229">the item, its checks</text>
    <text x="52" y="252">the digest: empty</text>
    <text class="quiet" x="60" y="315">left out</text>
    <text x="52" y="693">facts, page-copy, result-file</text>
    <text x="52" y="757">the item, its checks</text>
    <text class="back" x="52" y="780">the digest: why it was sent back</text>
    <text class="back" x="60" y="843">kept</text>
  </g>
</svg>
<figcaption>Three inputs, one brief. The step is the same; what has happened is not, so the brief is another.</figcaption>
</figure>
{% endraw %}

{% raw %}
<div data-fact="F-203 F-204 F-205 F-206">

A slot, such as `{{item_body}}` or `{{checks}}`, is a name in double braces that Hobsmith fills in. Slots are filled in templates, and not in skills: a skill is written in words. The one exception is what your project says of itself, so that a skill can say "run `{{facts.test}}`" and go to the next project as it is. A slot that Hobsmith has no value for is an error, and never left in the text.

A condition, such as `{{#when visit>=3}}` up to `{{/when}}`, keeps a section only in that situation, here from the third try on. Conditions work in templates and in skills alike.

</div>
{% endraw %}

{% <fact id="F-216 F-213"> %}
A step can change more than sections: from its third visit on it can take another template or a stronger model. A skill that does not fit into the room of the brief is listed by name, for the agent to read when it needs it.
{% </fact> %}

{% <fact id="F-208 F-209"> %}
You can read a brief before anything runs. `hobsmith brief` prints the brief that a step would get now, and above it why each skill is in it. Nothing runs and nothing is changed. Here is real output for this very page, shortened:
{% </fact> %}

```
hobsmith brief PI-HS-024 writer
```

```
PI-HS-024: the brief of `writer` (role writer, profile writer), as it would be now
  situation   visit 1, came from nowhere yet, verdict start
  template    templates/write.md (no variant applies)
  skill       facts, in full: for the role `writer`
  skill       page-copy, in full: for the role `writer`; without `## Judge by`, which is for who judges
  skill       result-file, in full: for every kind of work
```

## It learns, and only what a reviewer kept

{% <fact id="F-007 F-197 F-198"> %}
No agent can change these files: the `hobsmith/` folder is protected, so an agent cannot change its own rules, checks or skills. A lesson gets in all the same, by way of the review. An agent that learned something proposes it with its result, the reviewer marks it keep or drop, and when the result is merged Hobsmith writes each kept lesson into its skill, with the item it came from, in the commit of record.
{% </fact> %}

{% <fact id="F-210"> %}
This site has 20 skills. Some of the lessons kept in them, word for word:
{% </fact> %}

```
positioning.md:- (PI-HS-010) An objection answer opens with what the reader gains; 'That is so' and 'Half so' are not openings, even when the answer is honest.
result-file.md:- (PI-HS-013) When continuing a sent-back attempt, grep the current files for the quoted text before editing: findings can quote pre-fix text that a provisional commit has already mended, and the right move is then to verify with the reviewer's own check command rather than edit again.
zola.md:- (PI-HS-015) A <picture> with a prefers-color-scheme <source> works in Zola content and templates; the dark copy must exist under site/static/img/ because Zola serves static files as they are.
```

{% <fact id="F-215 F-220"> %}
A person can sharpen a skill too, with a commit like any other. In the night to 24 December 2026 a page passed that said its own heading again, and had a paragraph that one had to read twice. Three lines went into `editing.md`, the skill of the chief editor, and every page since then is judged by them.
{% </fact> %}

## You begin with three skills

{% <fact id="F-211 F-212"> %}
`hobsmith init` writes `syscribe-model.md`, `result-file.md` and `small-steps.md` to start from. Add two or three of your own, from mistakes you have already seen; `hobsmith guide setup` lets your coding agent write the first of them with you.
{% </fact> %}

{% <fact id="F-218 F-064"> %}
Every rule of templates and skills is in the manual, which `hobsmith guide content` and `hobsmith guide skills` print. All the skills and templates of this site are in [its repository](https://github.com/Hobsmith/hobsmith.github.io/tree/main/hobsmith), for you to read and take from.
{% </fact> %}

Skills tell an agent how to work. To join a test, a script or a chat of your own to the work, see [Connect your own tools](@/extending.md).
