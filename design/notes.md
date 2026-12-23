# The look of the site — PI-HS-003

## What this world is made of

Not pictures. The material of this site, from `strategy/strategy.md` and `material/`:

- **A sentence of plain speech.** "You write down what you want; Hobsmith has agents do it, checks
  every result with your own tests and a second look, and merges only what passes." That is the
  voice; the design must not shout over it.
- **A log with times.** `material/demo/drive.log` is a run of 563 seconds: attempts, send-backs,
  reviewer verdicts, merges. Lines begin with an item id and a verdict word (`passed`,
  `revise`, `sent back`). Time is the spine of the product.
- **Facts with ids.** Every claim a reader may doubt carries `F-0xx`. The site shows its proof;
  the design can show that a thing has a source without making it look like footnotes.
- **A workflow you can read.** A graph written in files: who does what, what is checked, how often
  a thing may be tried again. Structure is information here, literally.
- **A command line.** `hobsmith drive`, `hobsmith history <item>`. Commands and output are part of
  the reading, in monospace.
- **A verdict.** A result is `pass` or it is `revise`; a run is `passed` or it is not. Two states,
  shown by the program, not by the page.

How the reader reads: a sceptic with a good graphics card at home, arriving from Hacker News or
Reddit, tired of AI pages that all look alike. They will not wait for an animation; they scan for
the claim, then jump to the log or the proof. They read on a computer and on a phone. So: running
text first, one column, a large clear measure, and the log given the same care as the prose.

## The owner's words, which govern

> "All the AI pages have such a predictable design. I want something simple and unique. The goal is
> readability and remembrance. Nothing gimmicky." — `material/brief.md`, under Quality

In this order: a pleasure to read; simple; known again a week later. Remembered for one quiet
decision carried through, not for an effect. The hob tale explains the name once, on About; it is
no costume: no fireplaces, no fairy-tale look, no night scenery. None of the three directions below
uses the tale as imagery.

## Three directions

### A — The record

- **Idea, in a sentence.** The site reads like a record kept well: a narrow column of text with a
  quiet rail on the left that labels what follows — the section, the time, the source.
- **Why it is this world.** The product's own claim is that every step is recorded. If the page is
  set like a record, the design says the same thing the text does. The rail helps: you find a
  section by its label instead of scrolling past three headings.
- **Colour.** Cool paper ground, not cream. Ink text. One accent — a deep, calm green — used only
  where the program says a thing passed or where you can touch: links, buttons, the mark.
  - ground light: `oklch(97.5% 0.004 106)`; ground dark: `oklch(22% 0.008 106)`
  - text: `oklch(30% 0.01 106)` light / `oklch(88% 0.01 106)` dark
  - quiet text (labels, times): `oklch(52% 0.01 106)` light / `oklch(65% 0.01 106)` dark
  - surface (log, table): `oklch(94.5% 0.006 106)` light / `oklch(26% 0.008 106)` dark
  - accent: `oklch(48% 0.11 155)` light / `oklch(72% 0.10 155)` dark
- **Faces.** Atkinson Hyperlegible Next for all running text — drawn for readers with low vision,
  it is the most readable face we have, and the brief puts readability first. Commit Mono for the
  rail, commands, logs and times. Two faces, clearly different: one disappears, one is exact.
- **Layout, in characters** (the top of the start page):

```
  ┌──────────────────────────────────────────────────────────────┐
  │ mark  Hobsmith            How it works · Get started · ...   │
  ├──────────────────────────────────────────────────────────────┤
  │            │                                                  │
  │  the idea  │  A workshop, not a chat                          │
  │            │                                                  │
  │            │  You write down what you want; Hobsmith has      │
  │            │  agents do it, checks every result with your     │
  │            │  own tests and a second look, and merges only    │
  │            │  what passes.                                    │
  │            │                                                  │
  │  the log   │  ┌ one piece of the real drive log ──────────┐   │
  │            │  │ PI-DM-002: the review sent the result ... │   │
  │            │  └───────────────────────────────────────────┘   │
  │            │                                                  │
  │  the proof │  a figure: the path of one work item             │
  │            │  [How it works]  [Watch the run]                 │
  └──────────────────────────────────────────────────────────────┘
```

- **The one memorable thing.** The left rail: every section labelled in small mono type, like the
  spine of a ledger. A visitor could say "the one with the labels on the left", and mean it.
- **Habits of generated pages found in it, and changed.** The first sketch had a centred headline
  with two buttons under it — the hero habit; changed to a left-aligned headline in the text
  column with the buttons in the text's own flow. It also had a soft shadow on the log box;
  removed — the log is a surface, not a card. The spaced-capital labels ("THE LOG") became plain
  small words; the rail says the same with case and weight, not capitals.

### B — The book

- **Idea, in a sentence.** One type family does everything; hierarchy comes from size and weight
  alone — no rail, no boxes, no lines except one under the navigation.
- **Why it is this world.** The site is mostly prose; set like a well-made book it is the most
  comfortable to read for a long sitting, and a book is the opposite of the AI-page look.
- **Colour.** Warm but not cream-and-terracotta: a white ground with a grey that keeps a little
  of the main hue, ink text, and no accent at all — links are shown by weight and a 2px underline.
  - ground light: `oklch(98.5% 0.003 85)`; ground dark: `oklch(21% 0.006 85)`
  - text: `oklch(28% 0.012 85)` light / `oklch(90% 0.008 85)` dark
  - quiet text: `oklch(50% 0.01 85)` / `oklch(64% 0.008 85)`
  - surface: `oklch(95% 0.005 85)` / `oklch(25% 0.006 85)`
  - links: the text colour itself, with an underline; buttons a solid ink block
- **Faces.** Alegreya (a serif with a voice, variable weight) for headings; Alegreya Sans for
  running text; Commit Mono for commands. The serif and the sans of one family are clearly
  related, so the page has one voice.
- **Layout, in characters**:

```
  ┌──────────────────────────────────────────────────────────────┐
  │ Hobsmith          How it works · Get started · About          │
  │ ──────────────────────────────────────────────────────────── │
  │                                                              │
  │  A workshop, not a chat                                      │
  │                                                              │
  │  You write down what you want; Hobsmith has agents do it,    │
  │  checks every result with your own tests and a second look,  │
  │  and merges only what passes.                                │
  │                                                              │
  │  PI-DM-002: the review sent the result back (round 1)        │
  │  PI-DM-002: attempt 2 with author (llamacpp/qwen4-35b)       │
  │                                                              │
  │        (the path of one work item, one line drawing)         │
  │                                                              │
  │  How it works →          Watch the run →                     │
  └──────────────────────────────────────────────────────────────┘
```

- **The one memorable thing.** The type scale: one very large headline (about 3× the body) and
  everything else small and calm. The page is remembered as "the one that reads like a book".
- **Habits of generated pages found in it, and changed.** The first sketch put arrows on the two
  links at the bottom — removed; a link needs no arrow. The log piece was first set in a boxed
  card with a border; changed to plain mono text indented under the column, because a box around
  every excerpt is the card habit. The headline was first given one word in the accent colour —
  removed; the whole headline is one colour.

### C — The drawing

- **Idea, in a sentence.** Structure is the picture: the workflow and the run are drawn as flat
  line figures near the top, and the prose explains what the drawing shows.
- **Why it is this world.** The product is a graph you can read; showing it as a drawing at once
  answers "what actually happens" before any paragraph does.
- **Colour.** A cool white ground, ink text, one strong blue used only for the lines of a drawing
  and for links — the "path" colour.
  - ground light: `oklch(98% 0.005 240)`; ground dark: `oklch(21% 0.01 240)`
  - text: `oklch(30% 0.015 240)` / `oklch(89% 0.01 240)`
  - quiet text: `oklch(52% 0.012 240)` / `oklch(64% 0.01 240)`
  - surface: `oklch(95% 0.008 240)` / `oklch(25% 0.01 240)`
  - accent: `oklch(50% 0.15 250)` light / `oklch(70% 0.13 250)` dark
- **Faces.** Piazzolla (a display serif with a firm voice) for headings; Source Sans 3 for running
  text — it disappears while you read; Commit Mono for commands and logs.
- **Layout, in characters**:

```
  ┌──────────────────────────────────────────────────────────────┐
  │ Hobsmith            How it works · Get started · About        │
  ├──────────────────────────────────────────────────────────────┤
  │  A workshop, not a chat                                      │
  │                                                              │
  │  ┌────────────────────────────────────────────────────────┐  │
  │  │  you ──▶ work item ──▶ gate ──▶ review ──▶ merged      │  │
  │  │                    (one flat line drawing, full width) │  │
  │  └────────────────────────────────────────────────────────┘  │
  │                                                              │
  │  You write down what you want; Hobsmith has agents do it,    │
  │  checks every result with your own tests and a second look…  │
  │                                                              │
  │  [How it works]   [Watch the run]                            │
  └──────────────────────────────────────────────────────────────┘
```

- **The one memorable thing.** The line drawing of the workflow at the top: one continuous line
  from "you" to "merged", with the send-back looping under. You remember the drawing.
- **Habits of generated pages found in it, and changed.** The first sketch drew the figure inside
  a browser-frame rectangle — the "picture in a frame" habit; removed, the drawing sits on the
  page ground. The three steps under the drawing were first three equal rounded cards with icons —
  the three-card habit; changed to one sentence. The drawing was first given a gradient; removed —
  flat ink lines, one weight.

## The choice

**A — The record.** Reasons, for the reader and not for safety:

1. **It is read best.** Atkinson Hyperlegible Next is the most readable face we have, and the
   narrow text column with the rail beside it keeps the measure short — this reader scans before
   they read, and the rail lets them jump to the log or the proof by label. B reads comfortably
   too, but its single voice has nothing to steer by; C's drawing delays the prose, and this
   reader came for the claim, not the picture.
2. **It is known again.** A visitor can describe A in one sentence — "the one with the labels on
   the left" — and the labels carry real information (what the section is, when it happened). The
   memorable thing does its work while reading; that is the test from the brief.
3. **It is this world, not a costume.** The record layout is the product's own claim made visible:
   every step recorded, every claim sourced. It would look wrong on any other site, which is what
   "unique" has to mean here — not odder than B and C, but wrong somewhere else.
4. It follows the owner's order: readability first (the face and the measure), then simplicity
   (two faces, one accent, one grid), then remembrance (the rail, a quiet decision carried
   through every page).

Taken over from B: the large quiet headline with no accent word in it, and no box around the log
excerpt — the log is a surface with one edge, not a card. Taken over from C: the small line
drawing of one work item's path, used once as a figure, because structure here is information; it
stays inside one idea (the record) and is drawn flat, in the page's own colours.

## What was mended after looking

Looked at all three sheets at 1280 and 390 pixels, light and dark, twice.

- **A.** The first phone picture was 516 pixels wide: the log box forced the grid wider than the
  screen. The mobile column became `minmax(0,1fr)` and the navigation was allowed to wrap. The
  rail label read "the run · 563 s" — the middle dot is a habit of generated pages; the label is
  now "the run" and the time moved to a line under the log. The accent colour was on "the review
  sent the result back" — wrong meaning: the accent says a thing passed or can be touched, so only
  `passed` keeps it, and the send-back stays in the ink. The dashed send-back loop passed through
  the labels; the line moved up and the loop down so nothing touches. The figure labels were under
  14 pixels on a phone, so the figure scrolls sideways at its real size instead.
- **B.** The first figure was broken: the arrowheads pointed the wrong way and the dots were
  missing. It is now the same one-line drawing as A's, in B's own face and weight. The log had no
  way to scroll on a phone; it got one. The navigation wraps.
- **C.** The drawing's words were too small on a phone (about 8 pixels); the drawing now keeps its
  size and scrolls sideways. The accent was again on the send-back line; only `passed` keeps it.
  The drawing stays where C wants it — between the headline and the first paragraph — because that
  is C's idea, and on the computer the prose is still the first thing the eye reaches after the
  headline.

What the looking confirmed: A's rail keeps its promise on the phone — the label sits above its
section and the measure stays short; the dark ground needs no second design, only the lighter
accent and the softer line.

## The owner's decision, and the direction made of the three (23 December 2026, 13:10)

The owner looked at a, b and c. They are calm and good to read, and all three share one skeleton —
a menu at the right, a headline, two buttons, a log — and none would be known again a week later.
So the choice is none of the three as it stands, but one direction made of them:

- **The lettering of B**: Alegreya for the headings, Alegreya Sans for the text, Commit Mono for
  commands and logs. It has the most character and is the most pleasant to read.
- **The line of C is the one idea, and it is carried through.** It is no picture at the top. It runs
  down the left margin of every page, along the text, and is the way through the page: each section
  is a station on it, with its name where that helps, and a link to it. It starts at the top and
  ends in a filled point where the page is done. Where the text tells that work was sent back, the
  line goes back in a loop and then goes on — so it means on the page what it means in the program,
  and it helps to find one's place. A visitor remembers "the one with the line that goes back once
  and then carries on".
- **No blue and no green.** Ink on paper, in a light and a dark setting, and one calm colour that
  means "sent back" and nothing else, wherever that is told: in the line, in a log, in a figure.
  Links and buttons are ink, known by their underline or their form.
- On a phone the line stays, narrow, at the left edge, and takes no room from the text.
- It is drawn with care: one weight, true curves, points that sit exactly on the line, and it meets
  the baseline of the headings it belongs to. No arrows, no movement, no shadow. If on some page it
  helps nobody, it is only a straight line there.

The owner's words on the design still govern, above: simple and unique, for readability and
remembrance, nothing gimmicky; and the hob tale is no costume — no fireplaces, no fairy-tale look,
no night scenery. The direction below uses none of it: the line is a way through the page, not a
picture of a hearth.

### D — The line (`design/d.html`)

Built as a whole start page with the skeleton tried anew: no menu at the right, no two buttons
under the headline — a headline, why it is needed, how it works, the log of the run with the
send-back, and how to begin. The line is the margin rule beside the text column; each section's
heading is a station, a hollow point sitting on the rule at the heading's baseline; the send-back
line of the log carries a loop drawn in the margin, a small curve that leaves the rule, goes back
and rejoins it, so the rule appears to loop and carry on; the rule ends in a filled point where the
page is done. The rust colour — `oklch(48% 0.11 35)` in light, `oklch(68% 0.10 35)` in dark —
appears only where work was sent back: that log line, the loop beside it, and the loop and its
label in the figure of one work item's path.

How it was arrived at, by looking and mending, three rounds and more:

1. **First look.** The loop was clipped and misplaced: its offset had been measured against the
   wrong box, so it floated over the log text instead of sitting on the rule in the margin; the log
   had `overflow-x` for phones, which clips anything outside the box. The stations sat about 3
   pixels above the heading baselines. The name line was a faux italic: Alegreya's italic face was
   never loaded. The figure's labels were about 9 pixels on a phone. Mended: the log's overflow
   removed and its lines allowed to wrap; the loop's offset recomputed against the page's gutter;
   the station's top tuned to the baseline; the italic face loaded; the loop widened and deepened
   so it reads at a glance.
2. **Second look.** The figure still did not work on a phone: with a scroll it cut mid-word, and
   scaled down its labels went below 14 pixels. Mended by redrawing the figure compact — a
   viewBox of 340 instead of 560, four stations instead of five, the caption carrying the words
   the drawing drops — so that at 390 pixels it renders at full size with labels at 14 pixels and
   nothing scrolls.
3. **Third look.** All four pictures (computer and phone, light and dark) read well: the line runs
   the whole page, the stations sit on the headings, the loop sits on the send-back line, the
   filled point ends the page; on the phone the line is narrow at the left edge and takes no room
   from the text. One weight throughout, no arrows, no shadow, no movement.

Taken over from B: the lettering, and the log as a plain surface with no box around it. Taken over
from C: the line and the send-back loop — but moved out of the top of the page and into the margin,
where they do work while one reads, instead of being a picture to admire. What stayed out of all
three: the hero skeleton, the equal cards, the arrows on links, the accent colour on more than one
meaning.

The rules that came out of this are in `design/system.md`, and the site itself is in `site/`:
`site/static/style.css` carries the line, the stations, the loop and every part; `site/content/`
holds the pages, and `site/content/specimen.md` shows every part with real words.

## After the first site: the owner's second round (23 December, 13:25)

The owner kept the direction — the lettering, the calm, the stations, the order of the page, the
parts of the specimen — and sent back seven things. What each became in the site:

1. **The loop.** It was the one thing remembered and it was a kink: open at both ends, thinner
   than the line, standing beside the margin with the ink line showing through it. It is now one
   stroke of the same weight as the line, drawn as a rope makes a loop: the line comes down, turns
   out and up again beside itself, crosses itself and goes on down. A paper-coloured stroke of the
   line's width opens the ink line for just the loop's height, so the red reads as the line itself
   with no gap; the ink resumes exactly where the red ends. The loop is as high as four lines of
   the log (150 pixels at the log's line pitch) and as wide as the margin allows (48 pixels on a
   computer, 18 on a phone, where it stays at the left edge and takes no room from the text). It
   is centred on the sent-back line of the log, so the word and the loop are at the same height.
2. **The colours.** "No blue and no green" of the first round is replaced: blue ink, corrected in
   red. Everything written is ink blue — text, headings, the line, links, buttons — and what was
   sent back is red, as a teacher or an editor corrects, so the colours mean what the program
   does: one writes, another corrects. The values the owner tried, with their contrast worked out
   (ink 12.0, quiet 5.8, back 5.2 on the paper and 4.7 on the log; back in dark 6.7), stand in
   `style.css` as a comment and in `system.md`. `mark.svg`, `share.svg` and the words of the
   specimen changed with it. The red stands for nothing else: not errors, warnings or links.
3. **The figure.** The drawing of one work item's path told the same as the line in the margin, so
   it is gone from the start page. It stays on "How it works", where it shows more: who does each
   step, what is checked, how often it may be tried. No text in a figure is smaller than the
   caption, and the caption is 15 pixels.
4. **The log.** Its text begins 22 pixels in, like the other blocks, with the same space inside
   above and below, and a whole paragraph's distance to the text that follows.
5. **The head and the foot** stand on the grid of the text: the name over the text column, the foot
   beginning where the text begins.
6. **The small texts**: navigation 17 pixels, foot and captions 15 pixels.
7. **The headline** on the first screen is three times the text or more.

### What was mended after looking, in the last round

The loop, looked at in full size with `--part`, was still the kink of the first attempt: two open
arcs, thinner than the line, with the ink line running through them. Mended as item 1 above — the
rope's loop, one stroke, the ink line opened for its height — and then raised from 112 to 150
pixels so that it is as high as four lines of the log, not three. Looked again at full size in
light and dark and on the phone: the loop sits on the line, crosses itself once, the sent-back
word and the loop are at the same height, and on the phone it is 18 pixels wide at the left edge.
The line and the loop are one weight of 3 pixels: at the size a whole page is looked at in, a 2-pixel
line and loop faded to a smudge, and the loop read as an annotation rather than as the line itself.
`design/system.md` also carried two sentences of the first round ("no blue", "the rust"); they are
mended to say what the owner decided: the red is the correction and nothing else, and the blue is
the ink of everything written. `design/d.html`, `a.html`, `b.html` and `c.html` stay as they are.

## After the site of 14:45: the owner's third round (23 December, 15:40)

The owner saw the site and likes it: the direction is decided, and this round mends small things.
The loop stands as it was drawn then — the exact path the owner quotes, `M0 0 C0 50 6 82 23 82
C35 82 42 71 42 56 C42 41 35 30 23 30 C6 30 0 62 0 112`, 112 high and 42 wide — and is not
redrawn; the later version, a mere bulge (the same curve stretched to 150 high), was put back and
is gone from the site. What the round mended, and what the looking showed:

1. **The loop on the phone.** At full size the left of the loop stood close to the edge of the
   screen, and the owner saw it cut off. The line stands further in on the phone (`--line-x`
   1.25 rem), so the whole loop — its stroke and the paper gap that opens the ink line — is seen
   with some room to spare; its form stays as drawn.
2. **The small texts were too pale.** The quiet shade is darker in light, `oklch(43% 0.06 262)`,
   and lighter in dark, `oklch(76% 0.05 262)`: 7.81 and 7.09 on the paper and the surface in
   light, 8.27 and 7.27 in dark, at least 7:1 as the owner asked, and the foot and the captions
   are 16 pixels (`--fs-small: 1rem`). The numbers are worked out with a few lines of Python and
   stand in the comment at the head of `style.css` and in `system.md`.
3. **The figure of "How it works".** The word "merged" stood at the right edge of the drawing and
   not over its point; it is centred on the point now, as author, gate and review are, and the
   drawing's box is widened to hold it.
4. **The rule above the foot** was a border on the foot's box, so it began at the edge of the
   page. It is a rule of one pixel that begins where the text begins, from the gutter, on the
   phone too.
5. **The lines of a log** stand closer: 1.5 times the size of the type, in the `pre` and in the
   `.logline`. The loop is still centred on the sent-back line, so the word and the loop stay at
   the same height.

### What was mended after looking

The four pictures of the start page were taken and looked at once more after these mends, light
and dark on the computer and the phone, and the figure on "How it works". The phone picture at
full size showed the loop whole, with its leftmost stroke about 17 pixels from the edge and the
paper gap opening the ink line cleanly above and below it; the computer pictures showed the loop
crossing itself once at the height of the red words, the log's lines tighter and the foot's rule
beginning at the text column in both settings; the figure's "merged" sits over its filled point.
Nothing else asked for mending: what is left is taste, and the taste is the owner's.

