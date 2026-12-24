# The configuration, and the skills in it

The owner, 24 December 2026: "We should have another page that talks about the config system, especially how the skills can be templates and also structured". The rules in full are in `material/manual.md`, in its topics `files`, `workflows`, `content` and `skills`; this says what matters and gives the examples. All examples are real: they are from this site's own repository, https://github.com/Hobsmith/hobsmith.github.io/tree/main/hobsmith.

**The thought.** How a team works is mostly in people's heads. Here it is in a folder of text files in the repository: who does what, in which order, what is checked, what each one has to know. It can be read, changed, reviewed and taken back like code. And an agent cannot change it: the folder is protected.

## The files in `hobsmith/`

| File | Says |
|---|---|
| `kinds.toml` | the workflows: for each kind of work the steps, who does them, and where each verdict leads |
| `profiles.toml` | which agent and which model does a step, and what it may reach |
| `components.toml` | the checks: your own commands |
| `templates/` | what an agent is told at a step |
| `skills/` | what it has to know to do it well |

`hobsmith check` reads all of it and says what does not fit together: a step that leads nowhere, a loop without an end, a skill that nobody would ever get.

## A brief is put together, and not written

An agent knows only its brief. Hobsmith puts it together for each step from three things: a **template** (the frame), the **skills** that fit, and **what has happened so far**. There are only matches and substitutions in it, and no code. The same inputs give the same bytes, and the version of the brief is recorded with each attempt.

- **Templates have placeholders**: `{{item_body}}`, `{{checks}}`, `{{digest}}`, `{{skills}}`. A placeholder without a value is an error and never left in the text.
- **Templates and skills have parts that depend on the situation**: a section between `{{#when verdict=revise}}` and `{{/when}}` is there only when a result was sent back; `{{#when visit>=3}}` only from the third try on.
- **Steps have variants**: from the third visit on another model, or another template for a small model. Two variants can take turns, so that one can compare them.
- Placeholders are filled in templates only, and not in skills. Say it so; do not write that a skill is a template with blanks.

**One can look at it before it runs**: `hobsmith brief <item> <step>` prints the brief that the step would get now, and above it why each skill is in it. (Also in the first release after 0.2.2.) Real output, for this very page, shortened:

```
PI-HS-024: the brief of `writer` (role writer, profile writer), as it would be now
  situation   visit 1, came from nowhere yet, verdict start
  template    templates/write.md (no variant applies)
  skill       facts, in full: for the role `writer`
  skill       page-copy, in full: for the role `writer`; without `## Judge by`, which is for who judges
  skill       result-file, in full: for every kind of work
```

## A skill has a form

A Markdown file with a head that a program reads and a body that an agent reads.

- **The head says who gets it and when**: `for` names kinds of work, roles or paths, `when` a situation. Nobody has to remember to hand it out, and nobody gets all of them.
- **The body has the same parts each time**: Use when, Steps, Check before finishing, Lessons; and Judge by, where a judge needs other words than an author.
- **One skill, two readers.** `Steps` goes only to who writes, `Judge by` only to who judges, and what stands under any other heading to both. So the rule by which a page is sent back is known to the one who writes it. Example: `hobsmith/skills/page-copy.md`, with the heading "What sends a page back". (In the main branch since 24 December 2026, and in the first release after 0.2.2. Say it as something one has only once that release is out.)
- **It fits the room there is**: what does not fit into the brief is listed by name, and the agent can read it when it needs it.
- **It names its sources** in the model. When a decision changes after the skill that rests on it, `hobsmith check` says so.
- **It learns.** An author proposes a lesson, the reviewer keeps or drops it, and with the merge Hobsmith writes the kept one into the skill, with the item that it came from. No agent can write into it by itself.

A real head, from `hobsmith/skills/voice.md`:

```
---
name: voice
description: "How we write: plain, exact, a little dry"
for:
  roles: ["strategist", "writer", "press-officer", "chief-editor"]
---
```

This site has 20 skills. Lessons that were kept in them, word for word:

```
drawing.md:- (PI-HS-003) When the owner quotes an exact SVG path as decided, restore it verbatim in its own viewBox; rescaling its control points to a taller box distorts the curve and reads as a redraw.
looking.md:- (PI-HS-003) shoot.py's phone pictures are a 390 px iframe inside a 520 px window, so image pixels equal CSS pixels and the tone change at x=390 is the iframe's edge, not a fault of the page.
positioning.md:- (PI-HS-010) An objection answer opens with what the reader gains; 'That is so' and 'Half so' are not openings, even when the answer is honest.
result-file.md:- (PI-HS-013) When continuing a sent-back attempt, grep the current files for the quoted text before editing: findings can quote pre-fix text that a provisional commit has already mended, and the right move is then to verify with the reviewer's own check command rather than edit again.
small-steps.md:- (PI-HS-010) Edit the large strategy file in one targeted edit per change, then re-read the edited sections and run pages.py before writing the result.
typography.md:- (PI-HS-014) A copyable command in a pre block is longer than a 390 px phone's code column, so pre-wrap with overflow-wrap:break-word splits the URL mid-word; on the phone let pre scroll sideways (white-space:pre; overflow-x:auto) instead of splitting words.
typography.md:- (PI-HS-017) A copyable shell command longer than the column on a computer: widen its pre to the right of the column and use pre-wrap with overflow-wrap:normal and text-indent:2ch each-line hanging, so it breaks only at spaces with a visible continuation indent; size the font so the longest 'command + address' run fits at 1280, or Chrome will break the address after a hyphen.
zola.md:- (PI-HS-015) A <picture> with a prefers-color-scheme <source> works in Zola content and templates; the dark copy must exist under site/static/img/ because Zola serves static files as they are.
```

**A skill that the owner's side sharpened.** In the night to 24 December 2026 a page passed that said its own heading again, and had a paragraph that one had to read twice. Three lines went into `editing.md`, the skill of the chief editor. Every page since then is judged by them.

**Do not claim** that skills make a model better by a number: nothing was measured. It is a folder of many text files, and writing good ones takes time; `hobsmith init` gives a working set to begin with, and `hobsmith guide setup` lets a coding agent write the first of your own.
