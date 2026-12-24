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
- **Buttons**: a solid ink block, bold, in the flow of the text — never two solid under a headline.
  Where a second way stands beside the first (the start page: "Get your first merged result" to
  Getting started, then "Read the run", PI-HS-034), the second is the ink's outline on paper, the
  same height, drawn inside the block (`.btn + .btn`): one solid block, the first way, is still all
  the eye meets first. A plain link may follow them for a third.
- **Navigation**: in `templates/base.html`, once for all pages; entries come from each page's
  `extra.nav`, so a new page adds itself, in the order of `weight`. It is made for eight entries:
  Getting started, How it works, The graph, Configuration, The run, Sent back, Questions, About
  (the names the coming pages are meant to take; "The graph" is the owner's), with the weights
  15, 20, 30, 35, 40, 42, 45, 50. A page without `extra.nav` is in no row: the specimen
  (`specimen.md`, weight 99) is not a ninth entry. The entries are a
  list (`ul`) in a `nav` named "The site", so a screen reader says how many there are; the present
  page is the entry with `aria-current="page"`, in ink and underlined, and every entry shows a
  ring of ink when the keyboard is on it. No script.
  On a computer the head reaches from the text's left edge to the window's right edge, so the eight
  stand in one quiet row, at 17 pixels with 24 between (about 730 pixels at 1280). Where the window
  is narrower, the row never wraps: it scrolls sideways.
  On a phone the name stands on its row and the entries below it, at 16 pixels with 16 between,
  each 44 pixels high for the thumb, beginning at the text's left edge and wrapping onto as many
  rows as they need (two for six entries, three for eight). They no longer scroll sideways: an
  entry cut at the screen's edge read as a fault in the look of the page, not as "more this way"
  (PI-HS-021). So every entry, the present one too, is in sight without a swipe, at 390 and at
  360 pixels alike. Only on a computer window too narrow for the row does the present entry
  matter: if it lies past about 46 characters from the start, the row begins at its end
  (`.from-end`), so that entry is in sight; a phone ignores this.
- **Footer**: one short line, on every page: made with Hobsmith, with a link to the program and
  one to how the site is made on About. It names no model, no maker of one and no graphics card
  (the owner, 24 December 2026).
- **Commands and logs**: a command in running text is monospace inline; a command or a piece of
  output on its own lines is a `pre`. Commands to copy are a fence marked `sh`: one command to a
  line, no word of an address split. On a computer the block reaches to the right of the text
  column, up to the window's edge less 24 pixels, and no wider than its longest command needs (a short one keeps the column, PI-HS-028), in a mono a step under the log's (0.78 rem), so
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
  outlined, because it acts on the page, and the one solid block under the headline stays the first
  way, to Getting started. It copies the commands while they are still folded, then says "Copied", and a status
  line tells a reader who hears the page.
- **Output and files copied as they are** (a history, a log, a finding, a model file, code): a
  `pre` whose fence names its kind, and the kind sets how a long line goes on — it wraps in the
  column, its continuation set in so one sees where each real line begins: a history (`log`) past
  its 21 characters of time stamp, a run's log (`run`) past the item's name, `yaml` deeper than
  its own indents (8 ch), words (`text`) by 2 ch. Code (`python`) never wraps: a wrapped comment
  reads as a line of code. On a computer it takes the room it needs to the right of the column,
  as a command does. On the phone, output and words still wrap (the history by 2 ch); code and
  model files keep their shape and scroll sideways.
- **Screenshots**: real ones only, cropped to what they show (the room of the window around an app
  goes), as wide as the column; one whose words are too small there is a plain link to its own
  file, so a touch opens it whole. A `<picture>` gives the dark copy where there is one.
- **Tables**: to compare, never as a list of cards; rules only under the head and between rows;
  numbers align. A **checklist** (`<div class="checklist">` around a table of what you need,
  the command that checks it and what you see) stays a table on a computer; on a phone, where
  three columns would run into each other, each row becomes one entry: the thing in bold, then
  "Check with:" and "You should see:" before their cells, the head kept for a screen reader.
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
  The same part carries the three examples of Connect your own tools (`/extending/`, PI-HS-028):
  there one example is several files, so each piece begins with a comment line that names its
  file (`# hobsmith/kinds.toml`), as one would write it, and the pieces of one example stand
  together in one `.skill-apart`.
- **Every way to extend it** (on Connect your own tools, `.ways`): a table of three columns —
  what you want, what you write, where — in the order of the manual, from the smallest to the
  largest. What one wants takes the room (38 %, 34 %, the rest); a file name breaks only at a
  space or after a slash (`<wbr>`), never inside a name. The last row, the only one that changes
  Hobsmith's code, has a rule of the head's weight above it, so the table says what the caption
  says. On the phone each row is what one wants across the column in bold, and under it what one
  writes beside where; three columns there would cut `components.toml` in two. The page has no
  entry in the navigation; Configuration and How it works lead to it.
- **A brief put together** (on Configuration, `.brief-made`): like the graph, one upright
  figure, 340 wide, held to 380 pixels on a computer. The step's line at the left with a point for
  each visit and one for the review; between them the red loop of the margin, in the owner's form,
  with "sent back" beside it. Each brief a surface with its three inputs named in the serif's
  italic, quiet, and what each gave under it. The section that a condition leaves out is a dashed
  outline in the quiet; on the second visit it is kept and drawn solid in red, as is the digest
  that says why: red only for what the send-back changed.
- **The way of a page** (on How it works, "When the work is not code", `.path`, PI-HS-029): what
  a page of this site goes past before it is online, in order, so it is drawn as a way and not as
  a table: an ordered list on a small upright line inside the column, the points' left edge on
  the text's left edge, a filled point (the line's dot) for each stop and a larger one at
  "online". The stop's name in bold — a program check in the mono, at its one weight — who it is
  quiet beside it, its question under it; the text stands 40 pixels in (24 on the phone). The four
  judges are four points close together under the quiet words that make them one group, and the
  sentence they share follows them. No red: nothing on it was sent back; the words say each stop
  can. Plain HTML, so a screen reader hears a list of four, one of them a list of four.
- **Examples, not cases** (`.examples`, the table after the way): what one could set up is a
  comparison, so a table, and the sentence above it says that none of it was run. The case is a
  way and the examples are a table, so the form tells them apart too. Columns 26 %, 40 %, the
  rest; on the phone each row restacks as `.ways` does: the work across in bold, what a program
  checks beside what the judges decide.
- **The folders of a repository** (on About, `.folders`, PI-HS-009): folders the reader is asked
  to open are a listing, as `ls` shows them, and not a bulleted list: a `dl`, each folder's name
  in the mono, a link, down the text's left edge, and what it holds beside it on one shared edge
  (a grid of `max-content` and the rest, 24 between, on the baseline). On the phone the name
  stands above what it holds, its link 44 pixels high for the thumb. About does not draw the way
  of a page again: How it works has it, and About links there.
- The start page says it once, high up: one plain sentence under the name line, before "Read the
  run", with its link to the section — no box, no second idea on the first screen.
- **A case sent back** (on Sent back): each case is an h2 that says in plain words what was
  wrong, with its station; what stood there in a paragraph; the reviewer's log line as a
  `.logline.back`, so the margin's red loop stands at every case; the finding as a `blockquote`,
  shortened with "…" but not changed; then the outcome and the link to its record. Code that the
  finding quotes is never split where the split would change what it shows: an address breaks only
  after a slash (`<wbr>`), and `code.keep` stays whole. The same `code.keep` holds a setting in running text whose parts
  belong together, such as `confined = true` on Connect your tools: split after the name it reads as two.
- **A picture of one of our pages as it was** (`.sent-back-shot`): the PNG set as it is, light in
  both settings, never wider than the column, on a mat of the surface (16 pixels, 8 on a phone)
  with a hairline of the edge, so it reads as a picture and not as the page; on the dark page the
  mat is the step between the dark paper and the light picture. Its `alt` says what the picture
  shows, the caption what to see in it.
- **The questions of a page** (on Questions, `.contents`, PI-HS-008): a stranger comes with one
  question, so every question stands under the lede, before the first answer, grouped as the page
  is, each a link to its answer. The group's name in the serif's italic, quiet, as the words about a
  figure; the questions in the sans at the body size, in ink, with a hairline underline (seventeen
  links of the usual weight read as rules), 4 pixels apart, 24 between groups; on the phone each is
  44 pixels high for the thumb. The page asks for it with `contents = true` in `[extra]` and ends its
  lede with `<!-- more -->`; `templates/page.html` builds the list from the page's own headings
  (h2 the groups, h3 the questions), so a new question adds itself. A `nav` named "The questions on
  this page", lists in lists, no numbers: the questions are no sequence. A command to copy in an
  answer is a block of its own, as everywhere, not code in the sentence.
- **Notes**: something true that stands beside the text, not in it; a surface, no border, no icon.
- **A step of a procedure**: an ordered list (`ol.steps`) with the step numbers in the monospace
  face at the left, quiet, at the small size (16 px) and on the baseline of the step's first line;
  each step a short instruction that begins with its verb. The words of a step stand right of its
  number (`--step-in`: 64 px, 32 on a phone); the command to copy, or the output one should see,
  stands under it on the step's own left edge (the words' edge, not the column's), 8 px below the
  instruction, and every block of the steps has one width, the step's: one step has one left edge
  and one right edge, and only the number stands out (PI-HS-006). A line longer than the step wraps
  at a space on a computer, set in by two characters; on the phone it scrolls sideways, since
  Chrome would break `--prefix` after its hyphens. A command with a long address belongs outside
  the steps, where it may take the room to the right of the column. What one should see after it
  follows in the step's words, 16 px under the block; a line of output the program prints is a `.logline`. Between steps 40 px (24 on a phone,
  where sections also stand 40 px apart and not 64: a procedure is read while one types, and must
  not be longer than it is). Words the reader pastes into a coding agent are a block of `text`: on
  the phone it wraps between words like the sentence it is, while a command scrolls sideways.
  A command, a file or a path in running text is code, also inside a fact's sentence (the `fact`
  component reads its `text` as inline Markdown). One procedure
  that headings cut into parts keeps one count: the later lists are `ol.steps.cont` with `start=`,
  so the reader sees 1 to 7 and not 1, 1, 1. A step only some readers need (a way out of a
  trouble) is no numbered step: it stands under its own "If ..." heading as text and a command.
- **Commands to copy are short where they are short**: the block is as wide as its longest line,
  at least the column, and at most the room described under commands; inside a note it stays on the
  note (and breaks only at spaces), on the paper colour, so it is seen as a block.
- **The line itself**: `.page` draws it and its filled end point; `h2::before` draws the stations;
  `.logline.back .loop` draws the loop: one stroke of the line's weight — 3 pixels, the line and
  the loop together, so both carry at the size a whole page is looked at in — in the form the owner
  decided on and which is not redrawn: as drawn it is 112 units high and 42 wide, 48 pixels wide on
  a computer and 18 on a phone, centred on the sent-back line, its x=0 sitting on the margin line
  so its stroke covers the line's, and a paper stroke of the line's width opening the ink line for
  just its height. The foot's rule begins where the text begins, on the phone too. If on some page
  the line helps nobody, it is only a straight line there.

## The run, played (start page, PI-HS-019)

The one movement on the site, agreed by the owner on 24 December 2026: the log of the start page
plays line by line when the reader asks, and the red loop in the margin draws itself at the line
that is sent back. It shows what happened and nothing else; it never starts by itself.

**What is there without a script.** The figure is `figure.run`. Its first child is
`div.play[hidden]`, written in `site/content/_index.md`: the button, the note that says in one
short sentence that it is a real run, how long it was and how long it plays (PI-HS-030: how the
pauses are shortened is the script's business, not the reader's; it stands in the comment of
`copy.js`), and an empty `span.play-said[role=status]`. The `hidden` keeps it
all out of the page, so without a script the start page is exactly as before: the whole log, the
loop drawn, no button. The script takes `hidden` away, and only when the reader has not asked for
less motion (`matchMedia("(prefers-reduced-motion: reduce)")`): for them nothing plays, the button
is not shown, and the finished log stands at once. The words of the button and of the status line
stand in the `data-` attributes of the content, so that they are the writer's: `data-play`,
`data-stop`, `data-again` on the button, `data-playing`, `data-stopped`, `data-ended` on the div.

**The script.** `hobsmith/checks/pages.py` allows one script, `site/static/copy.js`, loaded with
`defer`; the player goes into that file, as a second part beside the copy button, and does nothing
where there is no `.play`. No library, nothing loaded from elsewhere.

**The button.** A `button`, so Enter and Space work and the keyboard ring shows. It is outlined
like the copy button, not solid: the one solid block on the first screen stays the first way, to
Getting started (since PI-HS-034; "Read the run" beside it is outlined too). It
stands above the log, the note beside it at the small size in the quiet. One button does all:
"Play the run" starts; while playing it says "Stop"; at the end or after Stop it says "Play again".
Stop, or Escape while the focus is in the figure, ends the playing and shows the whole log at once,
so the page is never left half played. The status line says the matching `data-` words once at
each change; the lines themselves are not read out one by one.

**While it plays.** The log's surface stands whole from the first moment, and the lines not yet
come keep their place in it, empty (`.later > * { visibility: hidden }`), so nothing below moves and the log ends at exactly the height it has now. A line comes whole, at once: no
typing of letters, no fade, no slide, no bounce, no sound. The margin line beside the log stays as
it is; at line 4, "the review sent the result back", the red loop draws itself as a pen would:
from the top of its path to the end, at a steady speed, in 1.2 seconds, by `stroke-dashoffset` on
its red path (`path.pen`, whose `pathLength="1"` makes the numbers plain). The paper stroke that
opens the ink line (`path.gap`) comes with the first moment of the red, not before: until then the
whole `svg.loop` is hidden and the margin line is straight; the class `drawn` on the figure lets it
in. At the end the log and the loop stand as they
do now, to the pixel.

**The times.** From `material/demo/history-2.txt`: every pause between two printed times is
shortened alike, one second on the page for 16 of the run (facts F-233 to F-238). Lines stamped
with the same second were 0 seconds apart in the run; on the page they follow after 0.3 seconds,
and line 5 waits 1.2 seconds for the loop to be drawn. These 1.8 seconds are added, not shortened,
and the note on the page says so ("lines printed in the same second follow each other a moment
apart, the line after the one sent back only once the loop is drawn"); it does not say "as it
happened". The facts F-233 to F-238 claim only what their quotes say (times in history-2.txt) and
name no item. 299 / 16 = 18.7 seconds, plus 1.8, is 20.5: "about 20
seconds".

| line | words | in the run | on the page |
|---|---|---|---|
| 1 | attempt 1 with author | 10:05:47 | 0.0 s |
| 2 | reviewer 1 | 10:06:23 (author ended, 36 s) | 2.25 s |
| 3 | verdict `revise` | 10:08:33 (130 s) | 10.4 s |
| 4 | sent back (round 1) | 10:08:33 | 10.7 s, the loop until 11.9 s |
| 5 | attempt 2 with author | 10:08:33 | 11.9 s |
| 6 | reviewer 2 | 10:09:27 (54 s) | 15.3 s |
| 7 | verdict `pass` | 10:10:46 (79 s) | 20.2 s |
| 8 | passed; merged | 10:10:46 | 20.5 s |

So the long work of the author and the reviewer feel long, and the verdict and the send-back come
together, as they did. The note says "about 20 seconds"; if the table changes, the note is checked.

**Showing a moment.** A picture shows no movement, so the page can be stopped at a moment:
`/?at=N`, N from 0 to 8, shows the log as it stands just after line N has come, with the button
saying "Stop" as while playing; `?at=4` shows the loop wholly drawn, `?at=3.5` half drawn. Nothing
moves on such a page. The five to look at, each light and dark, at 1280 and on the phone:
`?at=0` (pressed, empty log), `?at=2`, `?at=3.5`, `?at=6`, `?at=8`; and the page without `at`,
which must look as before this item.

`hobsmith/checks/shoot.py` takes a page or a file and no query, so a moment is shot through a
throwaway file that only sends the browser on, kept out of the site under `.hobsmith/`:
`.hobsmith/at/at3.5.html` holding `<script>location.replace('/?at=3.5')</script>`, then
`python3 hobsmith/checks/shoot.py .hobsmith/at/at3.5.html --part 600 900` (the part, because the
page's height is measured before the browser is sent on). `?at` is read only by the script and
only where no less motion is asked for; it changes nothing that a search engine or a reader
without the script sees.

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
  the player of the start page's run, and nothing else; everything works without it (the commands
  open and are selected by hand, the log stands whole). No animation but the run played when the
  reader asks (above), no fade-in, nothing that rises on touch; whoever asks for less motion gets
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
