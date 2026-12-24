# The system — the look of the Hobsmith site

One page, so that another designer can work from it without asking. The reason for the idea is in
`design/notes.md`; this page is the rule book.

## The idea

One line runs down the left margin of every page, along the text. It is the way through the page:
each section is a station on it, a hollow point sitting on the line at the baseline of the
section's heading; where the text tells that work was sent back, the line goes back in a loop and
then goes on; the line starts at the top and ends in a filled point where the page is done. The
line means on the page what it means in the program, and it helps a reader find their place. That
is the one memorable thing: "the one with the line that goes back once and then carries on".
Everything else is quiet, exact and does what one expects.

The order of the measure, from the owner: it is a pleasure to read; it is simple; a visitor would
know it again a week later. The hob tale explains the name once, on About, and is no costume for
the pages.

## The colours

Blue ink, corrected in red. Everything that is written is ink blue — text, headings, the line,
links and buttons — and what was sent back is red, as a teacher or an editor corrects. So the
colours mean what the program does: one writes, another corrects. The dark setting is designed,
not the light one turned round: surfaces get lighter as they come nearer. No pure black, no pure
white on large areas; the greys carry a little of the blue hue.

| | light | dark | means |
|---|---|---|---|
| paper | `oklch(98.6% 0.002 250)` | `oklch(21% 0.045 266)` | the ground |
| surface | `oklch(95.3% 0.010 262)` | `oklch(26% 0.055 266)` | log, note, pre |
| ink | `oklch(33% 0.11 264)` | `oklch(89% 0.035 262)` | text, headings, links, buttons, the line |
| quiet | `oklch(43% 0.06 262)` | `oklch(76% 0.05 262)` | captions, times, labels, footer — never below 16 pixels and never paler than 7:1 |
| edge | `oklch(87% 0.02 262)` | `oklch(36% 0.055 265)` | hairlines: table rules, and the foot's rule, which begins where the text begins |
| back | `oklch(55% 0.21 27)` | `oklch(72% 0.17 27)` | **sent back, and nothing else** |

The red stands for nothing else: not for errors, warnings or links. The one exception is the logo's
own loop; the section on the logo, below, says where it comes from. It means "sent back" wherever
that is told: the loop on the line, the words in a log, the loop and its label in a figure. It is
never a decoration. The green of an earlier round is gone with the rest of the warm paper.

Contrast, worked out for both settings (text 4.5:1, the small text 7:1, lines and large type 3:1):
light — ink on paper 11.96, quiet on paper 7.81, quiet on surface 7.09, back on paper 5.19, back on
surface 4.71; dark — ink on paper 12.78, quiet on paper 8.27, quiet on surface 7.27, back on paper
6.66, back on surface 5.85. The numbers stand as a comment at the head of `site/static/style.css`.

## The type

Three faces, and no others. All are in `site/static/fonts/` with their licences, loaded with
`@font-face`, `font-display: swap`, and preloaded where they are seen first.

- **Alegreya** (serif, variable weight) for headings and the brand. It has the voice.
- **Alegreya Sans** for running text, and bold for emphasis and buttons. It disappears while you
  read; the serif and the sans of one family keep the page in one voice.
- **Commit Mono** for commands, logs, times, table numbers and the step numbers of a procedure.

Sizes, from one ratio, six at most: body 19 px (18 on a phone); the lede 1.2×; h2 1.45 rem; h1
`clamp(2.75rem, 1.1rem + 3.6vw, 3.6rem)`; h3 1.19 rem; small 1 rem — the floor of the foot and the
captions, and never paler than 7:1; log 0.85 rem. Line height 1.6 for text, 1.08 to 1.2 for
headings — the larger the type, the tighter; the lines of a log stand at 1.5 times the size of the
type. Large type carries `letter-spacing: -0.015em`;
running text never. Headings `text-wrap: balance`, paragraphs `text-wrap: pretty`. Code in running
text is 0.9 of the size, because monospace faces look larger. Left-aligned, never justified.
Real quotation marks, en dashes for ranges, a non-breaking space between a number and its unit;
`tabular-nums` in logs, tables and times.

## The distances

One scale, in multiples of the line height's quarter: 4, 8, 16, 24, 40, 64, 104 pixels
(`--s1` to `--s7`). What belongs together is close; between groups at least double. Space above a
heading is about twice the space below it, so that it belongs to what follows. The space between
blocks is set by the parent, so margins do not fight. The text measure is 64 ch, never more.

The page is one grid: a gutter on the left for the line (`--gutter`: 5 rem, 2.75 rem on a phone),
the text column beside it, and the line at `--line-x` inside the gutter (1.5 rem, 1.25 rem on a
phone — far enough in that the whole of the loop is seen on the phone). On a phone the line stays,
narrow, at the left edge, and takes no room from the text.
Few edges for things to align to: the gutter, the line, the left edge of the text.

## The parts, and when each is used

All of them are in `site/static/style.css`; `site/content/specimen.md` shows every one with real
words.

- **Text**: one column, 64 ch, left-aligned. The lede is the first paragraph, a little larger.
- **Headings**: h1 once, from the page title; h2 for the sections — each carries a station on the
  line; h3 for a subdivision, no station.
- **Links**: ink with an underline, known by the underline. A link that acts is a button.
- **Buttons**: a solid ink block, bold, in the flow of the text — never two under a headline.
- **Navigation**: in `templates/base.html`, once for all pages; entries come from each page's
  `extra.nav`, so a new page adds itself, in the order of `weight`. It is made for eight entries:
  Getting started, How it works, The graph, Configuration, The run, Sent back, Questions, About
  (the names the coming pages are meant to take; "The graph" is the owner's), with the weights
  15, 20, 30, 35, 40, 42, 45, 50. The entries are a
  list (`ul`) in a `nav` named "The site", so a screen reader says how many there are; the present
  page is the entry with `aria-current="page"`, in ink and underlined, and every entry shows a
  ring of ink when the keyboard is on it. No script.
  On a computer the head reaches from the text's left edge to the window's right edge, so the eight
  stand in one quiet row, at 17 pixels with 24 between (about 730 pixels at 1280). Where the window
  is narrower, the row never wraps: it scrolls sideways.
  On a phone the name stands on its row and the entries on the next, as with four: two rows, never
  three. The entries are at 16 pixels with 16 between, each 44 pixels high for the thumb, about 640 pixels long, and the row runs from
  the screen's left edge to its right and fades at both edges, so a cut entry says "more this way".
  The row begins at its start, or at its end when the present entry reaches more than 46 characters
  from the start (each gap counts 3) — the template counts this, and `direction: rtl` on the `nav`
  starts it at the end. So the present entry is always wholly in sight, without a script, and every
  other one is a swipe away. With other names or a ninth entry, count again: each entry must stand
  wholly in the first 346 pixels of the row or in its last 366. The footer carries one short line, on every page: made with
  Hobsmith, with a link to the program and one to how the site is made on About. It names no
  model, no maker of one and no graphics card (the owner, 24 December 2026).
- **Commands and logs**: a command in running text is monospace inline; a command or a piece of
  output on its own lines is a `pre`. Commands to copy are a fence marked `sh`: one command to a
  line, no word of an address split. On a computer the block reaches to the right of the text
  column, up to the window's edge less 24 pixels, in a mono a step under the log's (0.78 rem), so
  `curl -fL` and its whole address stand on one line at 1280; a longer command goes on below, only
  at a space, set in by two characters (`text-indent: 2ch each-line hanging`), and is copied as the
  one line it is. One of two places where something leaves the column, because an address cut off or
  split cannot be checked; the other is the remarks beside a file taken apart, below. On the phone the block keeps the column and scrolls sideways. A run is a sequence in time, so a log is shown as lines
  (`.logline`), numbers aligned. A line where work was sent back is `.logline.back`: the words in
  red of the correction, and the loop drawn on the line beside it.
- **The install** (start page, `.install`): one line under the way to the run stands for the
  commands — a `details` that opens, so the log with the red loop stays on the first screen. Its
  words in bold, with their own small ink triangle (pointing down when open), and under them, quiet,
  for which machine it is. The sentences inside stand in under the words; the commands keep the
  column's edge, as every block of commands does. Beside the line, at the right edge of the column,
  a copy button: the ink's outline on paper, 44 pixels high, as wide as "Copied" so it does not jump —
  outlined, because it acts on the page, and the one solid block under the headline stays the way to
  the run. It copies the commands while they are still folded, then says "Copied", and a status
  line tells a reader who hears the page.
- **Tables**: to compare, never as a list of cards; rules only under the head and between rows;
  numbers align.
- **Figures with captions**: a figure explains one thing and says so in its caption; labels sit
  directly on the drawing, no legend, each word exactly over the point it names; no text in a
  figure is smaller than the caption, which is 16 pixels.
- **A piece of the graph** (on The graph, `.graph`): the page's line drawn upright, one point to a
  file of the model, so it is one figure for the computer and the phone alike. Its viewBox is 340
  wide, so on a 390 phone a unit is about a pixel; on a computer it is held to 380 pixels. The id
  in the mono with its state beside it, quiet; the name under it in the sans; ink points for what
  is done, a larger one for the commit, a hollow one where the next session begins, the line to it
  quiet. What the figure shows about the files — guidelines, path, handoff, trace — is written in
  the serif's italic, quiet, at the left, and a bracket of the hairline's weight where it covers
  more than one point. No red: nothing on it was sent back.
- **Where the items come from** (on The graph, `.springs`): the same hand, the line turned into
  springs, short curves of the line's weight that run into it. The two that need an agent (planner,
  scout) join above three checks, each a bar across the line of the same weight (Hobsmith reads
  the list, another agent judges it, you or the workflow approve); the three that need none join
  after the checks. Which group is which is said in the serif's italic, upright beside it, as on the
  piece of the graph. At the end, a point for each item the plan made. The case of this site stands
  in it instead of made-up names: the owner's loop at 0.4 on the line, in red, with "here: …"
  beside it, for each check that sent the plan back. Two forms, as the loops of the start page: on
  a computer, 620 wide with the three springs in a second column whose line joins the path after
  the checks, so the figure is no taller than it must be; under 680 pixels one upright column, 340
  wide. Labels for springs and checks share one left edge, 16 units right of the line; a red label
  stands 16 further in, clear of its loop.
- **A file taken apart** (on Configuration, `.skill-apart`): a real file set as it is, cut
  into its parts, each part a piece of the surface in the mono, the pieces 8 pixels apart; the
  remark on each part beside it. On a window of 78 rem (1248 pixels) and more the remarks stand in
  the room right of the column, 15 rem wide, 24 pixels from the file, their first line on the
  part's first line, at the small size in ink; where a remark is longer than its part, the pieces
  move apart for it, and no blank lines are put into the file. Narrower, and on the phone, each
  remark stands under its part, before the next. The file wraps rather than scrolls, because it is
  read and not copied, and a wrapped line goes on two characters in. One reads the file from top
  to bottom, and not a text about it.
- **A brief put together** (on Configuration, `.brief-made`): like the graph, one upright
  figure, 340 wide, held to 380 pixels on a computer. The step's line at the left with a point for
  each visit and one for the review; between them the red loop of the margin, in the owner's form,
  with "sent back" beside it. Each brief a surface with its three inputs named in the serif's
  italic, quiet, and what each gave under it. The section that a condition leaves out is a dashed
  outline in the quiet; on the second visit it is kept and drawn solid in red, as is the digest
  that says why: red only for what the send-back changed.
- **Notes**: something true that stands beside the text, not in it; a surface, no border, no icon.
- **A step of a procedure**: an ordered list with the step numbers in the monospace face at the
  left; each step a short instruction.
- **The line itself**: `.page` draws it and its filled end point; `h2::before` draws the stations;
  `.logline.back .loop` draws the loop: one stroke of the line's weight — 3 pixels, the line and
  the loop together, so both carry at the size a whole page is looked at in — in the form the owner
  decided on and which is not redrawn: as drawn it is 112 units high and 42 wide, 48 pixels wide on
  a computer and 18 on a phone, centred on the sent-back line, its x=0 sitting on the margin line
  so its stroke covers the line's, and a paper stroke of the line's width opening the ink line for
  just its height. The foot's rule begins where the text begins, on the phone too. If on some page
  the line helps nobody, it is only a straight line there.

## The logo

The hob is the logo of the site: a household spirit with a smith's hammer behind its head, and the
tip of its cap runs out into a red loop. The files are in `material/logo/` and `make.py` there draws
them all; they are used as they are. Nothing is redrawn, nothing is written into them, and the room
around a drawing is the file's own: it is cropped away only where a hob sits on a page, as below.

Each version goes where its size and its ground ask, as `material/logo/README.md` names them:

- the browser tab, and everything below 40 pixels, the hob before the name at the top of every page
  among them: `hob-small.svg`, whose colours follow the browser's setting; the site's copy is
  `site/static/mark.svg`, and `touch-icon.png` stands beside it as the apple-touch-icon;
- the logo on a page, large, about 180 pixels: on About, above the tale of the name, a `<picture>` —
  `hob.svg` on the light page, `hob-dark.svg` on the dark one, chosen by `prefers-color-scheme` —
  each directly on the page, with no box and no ground of its own;
- the picture for shared links, 1200 by 630: the light-ground version, `hob.svg`, large at the left,
  with the words beside it;
- the page for an address that does not exist: the sleeping hob, about 140 pixels, and as on
  About a `<picture>` — `hob-idle.svg` on the light page, `hob-idle-dark.svg` on the dark one.

The room the files keep around the drawing is for a file that stands alone. Where a hob sits on a
page, the copy in `site/static/img/` crops that room away — the viewBox and nothing else — so the
drawing's left edge begins where the text begins and about 24 pixels of room stand above and below
what one sees; heading, hob and text then belong together.

One hob on a page is enough, and the start page carries no large hob: its log with the red loop is
what one sees first.

The loop at the cap's tip is where the site's red sign comes from: the logo is the one drawing on
the pages with a red that is no send-back.

## How we draw

Flat, one weight, one kind of end and corner. The mark and the figures are built on a grid with
whole or half numbers; curves go on without a kink, control points in line; points sit exactly on
the line they belong to and meet the baseline of their heading. The mark is the hob, in the version
the logo names for its size; below 40 pixels it is `hob-small.svg` — thick lines, two dots, and the
loop as a ring — and it reads at 16 pixels. The shared picture is 1200 by 630 and is turned
into PNG by a person. Drawings use the page's own variables, so they work in light and dark; where
a drawing is a file, it carries its own colours. `role="img"` with a `<title>` when a drawing says
something, `aria-hidden` when it does not. Colour is never alone: a send-back also has its words.

## What we never do

- No script, but one: `site/static/copy.js`, our own, which adds the copy button of the install and
  nothing else; everything works without it (the commands open and are selected by hand). No
  animation, no fade-in, nothing that rises on touch; `prefers-reduced-motion` is honoured by having
  no motion at all.
- No shadow, no gradient, no glass, no glow.
- The red is for "sent back" only — never for errors, warnings, links or effect; no green, no
  second accent. Blue is the ink of everything written, not an accent.
- No arrows on links, no pictures in browser frames, no equal rounded cards in a row, no icon on
  top of a card, no spaced capitals as labels, no middle dots joining texts, no 01 02 03 on what is
  no sequence, no headline word in another colour or in italics for effect.
- No costume of the hob tale: no fireplaces, no embers, no moons, no parchment, no night scenery.
- No centred headline with two buttons under it; no menu at the right as the skeleton of a page.
- No number without a fact, no claim without its source, no invented user, quotation or output.
- No value written twice: every colour, size and distance is a variable, and `style.css` loads
  nothing from elsewhere.
