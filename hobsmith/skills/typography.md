---
name: typography
description: "How to set type so that it is read with pleasure"
for:
  roles: ["designer", "art-director"]
---

## Use when

You choose faces, sizes or spaces, or judge them.

## Steps

**Faces.** `material/fonts/` holds free ones (SIL Open Font License) that may be on our pages. Take two, at most three: one with a voice for headings, one that disappears while you read, one for commands. They must be clearly different or
one family. Look at them with our own words before you choose, in the size they will have: `hobsmith/checks/shoot.py` makes the picture. Copy what you use to `site/static/fonts/` with its LICENSE, load it with `@font-face`, `font-display: swap`,
only the files needed (together at most 250 kB), `preload` for the one that is seen first, and a fallback of a similar width.

**Scale.** Body 18 to 20 pixels on a computer, 17 to 18 on a phone. Every other size from one ratio (1.2 to 1.333), at most six sizes in all. Headlines with `clamp()`. A large difference looks decided; a small one looks like a mistake.

**Line.** 55 to 70 characters for running text: `max-width: 34em` or about `62ch`. Line height 1.5 to 1.6 for text, 1.0 to 1.2 for large headings: the larger the type, the tighter. A longer line needs more height.

**Space belongs to the type.** Distances are multiples of the line height. More space above a heading than below it, about two to one, so that it belongs to what follows. Space between paragraphs **or** an indent, not both.

**Weight and colour.** Two or three weights. On a dark ground take a little less weight and a little more line height, and text that is not pure white. Large type a little closer (`letter-spacing: -0.01em` to `-0.02em`), running text never.

**The fine things**, which people do not notice and yet feel:
- real quotation marks and apostrophes “ ” ’, an en dash – for ranges, a multiplication sign ×; a non-breaking space between a number and its unit;
- `text-wrap: balance` for headings and `text-wrap: pretty` for paragraphs; no single word alone in the last line of a heading;
- `font-variant-numeric: tabular-nums` in tables, logs and times; `oldstyle-nums` in running text if the face has them;
- `hanging-punctuation: first` ; `font-kerning: normal`; `hyphens: manual` in headings;
- code in running text about 0.9 of the size, as monospaced faces look larger;
- left-aligned, never justified. Centred only for three short lines at most.

**Capitals** in spaced small labels are a habit; use the weight or the size instead.

## Check before finishing

- Squint at the picture: three levels can be told apart at once, and the eye goes where it should first.
- Read a whole paragraph on the picture of the phone. Is it comfortable?
- Count sizes, weights and faces in the style sheet. More than six, three and three: put something back.

## Lessons
- (PI-HS-014) A copyable command in a pre block is longer than a 390 px phone's code column, so pre-wrap with overflow-wrap:break-word splits the URL mid-word; on the phone let pre scroll sideways (white-space:pre; overflow-x:auto) instead of splitting words.
- (PI-HS-017) A copyable shell command longer than the column on a computer: widen its pre to the right of the column and use pre-wrap with overflow-wrap:normal and text-indent:2ch each-line hanging, so it breaks only at spaces with a visible continuation indent; size the font so the longest 'command + address' run fits at 1280, or Chrome will break the address after a hyphen.
- (PI-HS-018) text-wrap:balance does nothing on an inline span; give the span display:block when a summary line must not end on one word.
- (PI-HS-028) The `sh` command block took width max(100%, cap), so even a one-word command stretched to the window edge at 1280; width:max-content with min-width:100% and the cap as max-width keeps short commands in the column.
- (PI-HS-037) A TOML setting the reader must write into a file (here reserved = [...] under [owner]) breaks after '=' as inline code at 1280; set it as a plain fenced block with its table header, as the site's other file pieces are.
- (PI-HS-031) An inline setting with spaces such as `confined = true` breaks after its name on a 390 px phone; mark it <code class="keep"> in the content instead of making all inline code nowrap.
- (PI-HS-043) Inline `hobsmith check` and other two-word commands break between their words at 1280 as well as on the phone; after a content edit, shoot the edited part at 1280 and mark any split command <code class="keep">.
