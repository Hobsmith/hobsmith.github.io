---
type: PlanningItem
acceptance:
- id: A1
  text: design/notes.md collects what this world is made of and holds three directions that really differ - idea, type, colour, layout - each with the idea in a sentence, the colours with values, the faces, a sketch of the start page in characters, the one memorable thing, and the habit of generated pages found in it and changed.
- id: A2
  text: design/a.html, design/b.html and design/c.html exist as three real sheets, each complete in itself with its styles inside, each showing a real headline and text from the strategy, a piece of the real log, a figure or drawing, a link and a button; design/notes.md says what was mended after looking.
- id: A3
  text: "The direction is the one the owner decided on, below: the lettering of B, the line of C carried through every page, one colour that means only sent back. design/d.html shows it, and design/notes.md says how it was arrived at."
- id: A4
  text: 'The three directions and the chosen one follow the owner''s words on the design from material/brief.md under Quality, quoted in design/notes.md - simple and unique, for readability and remembrance, nothing gimmicky - and no direction takes the hob tale as a costume: no fireplaces, no fairy-tale look, no night scenery.'
- id: A5
  text: site/static/style.css holds every part the pages need - text, headings, links, buttons, navigation, footer, commands and logs, tables, figures with captions, notes, a step of a procedure - and loads nothing from elsewhere.
- id: A6
  text: site/static/fonts/ holds every face used from material/fonts/, each with its licence.
- id: A7
  text: site/static/mark.svg is the mark for the browser tab and site/static/share.svg is the picture for shared links at 1200 by 630; both are under 600 kB.
- id: A8
  text: site/content/specimen.md shows every part with real words and passes every rule of the pages.
- id: A9
  text: design/system.md is one page - idea, colours, type, distances, parts and when each is used, how we draw, what we never do - that another designer can work from without asking.
- id: A10
  text: python3 hobsmith/checks/pages.py passes.
id: PI-HS-003
itemType: task
metadata:
- kind: design
  makes:
  - design/notes.md
  - design/a.html
  - design/b.html
  - design/c.html
  - design/d.html
  - design/system.md
  - site/static/style.css
  - site/templates/base.html
  - site/templates/index.html
  - site/templates/page.html
  - site/static/fonts/**
  - site/static/mark.svg
  - site/static/share.svg
  - site/content/specimen.md
  type: Hobsmith::WorkItem
  writes:
  - design/**
  - site/**
name: The look of the whole site
parent: PI-HS-001
priority: high
status: done
evidence:
- commit: 329351b69fbf
- criterion:
  - A1
  - A2
  - A3
  - A4
  path: repo:design/notes.md
- criterion: A2
  path: repo:design/a.html
- criterion: A2
  path: repo:design/b.html
- criterion: A2
  path: repo:design/c.html
- criterion: A3
  path: repo:design/d.html
- criterion: A5
  path: repo:site/static/style.css
- criterion: A6
  path: repo:site/static/fonts/
- criterion: A7
  path: repo:site/static/mark.svg
- criterion: A7
  path: repo:site/static/share.svg
- criterion: A8
  path: repo:site/content/specimen.md
- criterion: A9
  path: repo:design/system.md
- criterion: A10
  path: repo:hobsmith/checks/pages.py
---

Find the look of the whole site before any page is made. High priority: nothing visual is made before this; every page item waits for site/static/style.css and design/system.md, which item a's strategy and this item itself produce. Work from strategy/strategy.md and the register in facts/ (made by the item before this one), and from material/brief.md (the quality section, the fonts) and material/demo/drive.log (the real log). Collect in design/notes.md what this world is made of and draw three directions that really differ - in the idea, the type, the colour and the layout, not three shades of one. The owner's words on the design, which came later, govern (material/brief.md, under Quality): "All the AI pages have such a predictable design. I want something simple and unique. The goal is readability and remembrance. Nothing gimmicky." So in this order: it is a pleasure to read; it is simple; a visitor would know it again a week later. The design is remembered for how well it is made and for one quiet decision that is carried through, and not for an effect, a theme or a joke. The tale of the hob explains the name; it is no costume for the pages: no fireplaces, no fairy-tale look, no night scenery. Build each as a real sheet, design/a.html, design/b.html, design/c.html: the top of a start page with a real headline and text from the strategy, a piece of the real log, a figure or drawing, a link and a button; complete in itself, with its styles inside. Look at all of them with your eyes, mend them, look again, and say in the notes what you mended. Choose one with reasons that have to do with the reader, not because it is safest, and take over what is better in the others. Work it out: site/static/style.css with all the variables and parts the pages need (text, headings, links, buttons, navigation, footer, commands and logs, tables, figures with captions, notes, a step of a procedure) and loading nothing from elsewhere; site/static/fonts/ with every face used, taken from material/fonts/ with its licence; the mark site/static/mark.svg for the browser tab; the picture for shared links site/static/share.svg at 1200 by 630 (a person turns it into PNG); and site/content/specimen.md showing every part with real words - it is a page of the site and follows every rule of the pages, so its links must resolve to things that exist. Write the rules in design/system.md, one page: the idea, the colours, the type, the distances, the parts and when each is used, how we draw, and what we never do - another designer works from it without asking you. Run python3 hobsmith/checks/pages.py yourself before you finish.

**The owner has seen a.html, b.html and c.html and decided (23 December 2026, 13:10).** They are calm and good to read, and all three have the same skeleton: a menu at the right, a headline, two buttons, a log. None would be known again a week later. So it is none of the three as it stands, but one direction made of them:

- **The lettering of B**: Alegreya for the headings, Alegreya Sans for the text, Commit Mono for commands and logs. It has the most character and is the most pleasant to read.
- **The line of C is the one idea, and it is carried through.** It is no picture at the top. It runs down the left margin of every page, along the text, and is the way through the page: each section is a station on it, with its name where that helps, and a link to it. It starts at the top and ends in a filled point where the page is done.
  Where the text tells that work was sent back, the line goes back in a loop and then goes on. So it means on the page what it means in the program, and it helps to find one's place. A visitor remembers "the one with the line that goes back once and then carries on".
- **No blue and no green.** Ink on paper, in a light and a dark setting, and one calm colour that means "sent back" and nothing else, wherever that is told: in the line, in a log, in a figure. Links and buttons are ink, known by their underline or their form.
- On a phone the line stays, narrow, at the left edge, and takes no room from the text.
- It is drawn with care: one weight, true curves, points that sit exactly on the line, and it meets the baseline of the headings it belongs to. No arrows, no movement, no shadow. If on some page it helps nobody, it is only a straight line there.

Build this as `design/d.html`, a whole start page and long enough that the line has something to do: a headline, why it is needed, how it works, the log of the run with the send-back, how to begin. Try the skeleton anew; it need not have the menu at the right nor two buttons under the headline. Look at it, mend it, at least three times.
Then work it out as the site, as described above. a.html, b.html and c.html stay as they are; do not mend them.

**What was seen on the first site (13:25), for the next round.** The direction holds and the system is good: keep the lettering, the calm, the stations, the order of the page, the parts of the specimen. Mend these:

1. **The loop is the one thing that is remembered, and it is a kink.** It stands open at both ends and is thinner than the line. Make it a true loop, as a rope or a railway makes one: the line comes down, turns out and up again beside itself, crosses itself and goes on down, one stroke of the same weight without a gap. It is as high as about four lines of the log
   and as wide as the margin allows, 40 pixels or more on a computer and 14 to 18 on a phone. Look at it in full size with `--part`.
2. **The colours are the commonest of generated pages**: a warm off-white, a serif and a rust red. Five others were tried on the start page, light and dark. Take **blue ink, corrected in red**: everything that is written is ink blue, text, headings, line, links and buttons, and what was sent back is red, as a teacher or an editor corrects. So the colours mean what the program does:
   one writes, another corrects. The red stands for nothing else, not for errors, warnings or links. These values were tried and their contrast is worked out (ink 12.0, quiet 5.8, back 5.2 on the paper and 4.7 on the log; back in dark 6.7):
   - light: paper `oklch(98.6% 0.002 250)`, surface `oklch(95.3% 0.010 262)`, ink `oklch(33% 0.11 264)`, quiet `oklch(50% 0.06 262)`, edge `oklch(87% 0.02 262)`, back `oklch(55% 0.21 27)`
   - dark: paper `oklch(21% 0.045 266)`, surface `oklch(26% 0.055 266)`, ink `oklch(89% 0.035 262)`, quiet `oklch(70% 0.05 262)`, edge `oklch(36% 0.055 265)`, back `oklch(72% 0.17 27)`

   This replaces "no blue" above. `mark.svg`, `share.svg`, `design/system.md` and the words of the specimen change with it.
3. **The figure under "How it works" tells the same as the line in the margin.** It may stay on the page "How it works" if it shows more there: who does each step, what is checked, how often it may be tried. On the start page it goes. No text in a figure is smaller than the caption, and the caption is not smaller than 15 pixels.
4. **The log**: its text begins 22 pixels in, like the other blocks, and not 40; it has the same space inside above and below, and a whole paragraph's distance to the text that follows. The sent-back line of the log and the loop beside it are at the same height.
5. **The head and the foot do not stand on the grid of the text.** The name stands over the line or over the text column, and the foot begins where the text begins.
6. The small texts are too small: navigation 17, foot and captions 15 pixels at least.
7. On the start page the first screen could carry a larger headline (three times the text or more), as the draft B had it.

`design/d.html` need not be mended any more: from here the site itself is the design.

**The owner has seen the site of 14:45 and likes it (15:40). It is decided, and this round only mends small things.** The loop stands as it was drawn then: the line turns red, swings out to the right and up, crosses itself and goes on down, `M0 0 C0 50 6 82 23 82 C35 82 42 71 42 56 C42 41 35 30 23 30 C6 30 0 62 0 112`.
Do not redraw it, also not if somebody calls it a stray mark: it is meant so, and a later version, a mere bulge, was put back. Mend only:

- On a phone the left part of the loop was cut off by the edge of the screen. Move the line, or the loop on it, so far in that all of it is seen; its form stays.
- The small texts (foot, captions) are too pale: take a darker shade in light and a lighter one in dark, at least 7 to 1, and 16 pixels.
- In the figure of "How it works" the word "merged" stands exactly over its point, as the others do.
- The rule above the foot begins where the text begins, and not at the edge, on the phone too.
- The lines of a log stand closer: 1.5 times the size of the type.

Then look at the four pictures of the start page once, and finish. You need not run `hobsmith/checks/look.py` yourself; it runs after you.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 5).
Waits on the owner's approval of the plan: PI-HS-001#Q1.

