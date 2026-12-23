---
name: zola
description: "How the site is built with Zola 0.23, whose templates differ from what you may have learned"
for:
  roles: ["writer", "designer", "fact-checker", "art-director", "chief-editor"]
---

## Use when

You write, change or read anything under `site/`.

## Steps

**Where things are.** The words are Markdown in `site/content/`, the form is in `site/templates/` and `site/static/`. Zola makes the pages of both.

| File | Becomes |
|---|---|
| `site/content/_index.md` | `/`, with `templates/index.html` |
| `site/content/about.md` | `/about/`, with `templates/page.html` |
| `site/templates/404.html` | `/404.html` |
| `site/static/style.css`, `static/img/x.png` | `/style.css`, `/img/x.png` |

The writer writes `content/` and touches no template. The designer writes `templates/` and `static/` and changes in `content/` only what the design needs. **Navigation, head and footer stand once**, in `templates/base.html`; no page repeats them.
The entries of the navigation come from `[extra] nav` of each page, so that a new page adds itself.

A page of the content:

```markdown
+++
title = "How it works"
description = "What becomes of a work item, step by step."
weight = 1
[extra]
nav = "How it works"
+++

The run took {{ <fact id="F-049" text="563 seconds" /> }}. Then [begin](@/getting-started.md#first-item).

{% <fact id="F-004 F-011"> %}
A whole paragraph, or several, that a fact proves.
{% </fact> %}
```

- The template sets the `<h1>` from `title`; the text begins with a paragraph or with `##`.
- Links to our pages are `@/name.md`, with `#id` of a heading; Zola refuses one that leads nowhere. Pictures: `![what it shows](/img/x.png)`, or a component with a caption.
- Quotation marks and dashes are made typographic by Zola: write `"` and `--` plainly.
- Text that has `{{` or `{%` in it stands between `{% raw %}` and `{% endraw %}`.

**This is Zola 0.23 with Tera 2. What you remember is mostly older:**
- **There are no shortcodes and no macros.** Both are components, defined in any file of `templates/` and known everywhere without an import:

```html
{% component shot(src, alt, width, height, caption="") %}
<figure><img src="{{ get_url(path=src) }}" alt="{{ alt }}" width="{{ width }}" height="{{ height }}">{% if caption %}<figcaption>{{ caption }}</figcaption>{% endif %}</figure>
{% endcomponent shot %}
```

  called in a text or a template as `{{ <shot src="img/x.png" alt="..." width={1200} height={800} /> }}`: what is no string stands in `{}`. With a body: `{% <note> %} ... {% </note> %}`, which arrives as `body`; print it with `{{ body | markdown | safe }}`.
- A component sees only what it is given, not `page` or `section`.
- `{{ x }}` of something that is not there is an error: `{{ x or "" }}`. `{% if page.extra.nav %}` is right one level deep.
- `items[0]` and not `items.0`; `a ~ b` joins text; `[...a, ...b]` joins lists; `is starting_with(pat="x")`: tests take named arguments. The filters `concat`, `slice`, `map` and `filter` are gone.
- Addresses with `get_url(path="style.css")` or `get_url(path="@/about.md")`. All pages: `get_section(path="_index.md").pages`, in the order of `weight` when the section has `sort_by = "weight"`.
- A drawing inline, so that it takes the colours of the page: `{% set m = load_data(path="static/mark.svg", format="plain") %}{{ m | safe }}`.
- `{% extends "base.html" %}`, `{% block content %}` and `{% include "x.html" %}` are as you know them. Print a page with `{{ page.content | safe }}`, the start page with `{{ section.content | safe }}`.
- No code highlighting is set up. If a page needs it, `[markdown.highlighting]` in `site/zola.toml` wants a `theme`; the older `highlight_code` is gone.

**To see it**: `zola --root site build --output-dir /tmp/x --force` tells what is wrong; `python3 hobsmith/checks/pages.py` builds and checks everything; `python3 hobsmith/checks/shoot.py /about/` makes the pictures.
No theme of somebody else is used, and no script.

## Check before finishing

- `python3 hobsmith/checks/pages.py` says nothing is wrong. It reads the pages that Zola made: `the built page /about/:12` is a line of the result, not of your file.
- Nothing that Zola made (`public/`) is in the repository.

## Lessons
- (PI-HS-015) A <picture> with a prefers-color-scheme <source> works in Zola content and templates; the dark copy must exist under site/static/img/ because Zola serves static files as they are.
