# PI-HS-005: How it works

## 23 December, 23:06: `writer` said `incomplete`, after 32 min

A3 is not met, and `note` does not say why: The page says how a result is judged: checks that a computer can make come first, then a session of its own, which can be another model.; A4 is not met, and `note` does not say why: Every number on the page carries its fact to a fact quoting material/ word for word.; A6 is not met, and `note` does not say why: python3 hobsmith/checks/pages.py passes.

## 23 December, 23:06: `writer` said `done`

## 23 December, 23:11: `designer` said `unchanged`, after 4 min

the author made no change to the result it continued from


## 23 December, 23:11: `gate` said `pass`

```
6 page(s), 130 fact(s): nothing wrong
```

## 23 December, 23:15: `look` said `pass`, after 4 min

3 page(s) looked at

```
minor: /how-it-works at 390 pixels, light, TOML code block near the bottom, the line `on = { done = "designer", failed = ...`: The line is clipped by the right edge of the block: the value is truncated to "wr" and the closing brace is missing, so the snippet looks broken.
/how-it-works (390): no readable answer
/specimen (390): no readable answer
{"verdict": "pass", "reason": "3 page(s) looked at"}
```

## 23 December, 23:21: `art-director` said `revise`, after 6 min

The page is ours and reads with pleasure: the one line down the margin with its stations, the figure's single line with direct labels and the filled merged point, the owner-decided loop drawn beside the red sent-back log lines, the kinds.toml excerpt quoted word for word with a caption that explains person and visits, the closing button and the line's filled end. The figure text now clears the floor the last review set: measured on the phone pictures, about 16.2 px in this page's figure and about 16.5 px in the specimen's, against the 16 px caption. python3 hobsmith/checks/pages.py run by me: 6 page(s), 130 fact(s), nothing wrong. The navigation shows "How it works" on every page and this page carries the shared nav and footer. One blocking fault, in the figure itself: the two sentences "3 reviews, then an arbiter decides" and "you are asked when the rules say so" float below the drawing with no node, branch or line to sit on — a legend for geometry the drawing does not draw, which the design system forbids and which leaves A1's "when a person is asked" stated rather than drawn. Keep, so it is not lost in the next round: the red reserved for the send-back and nothing else; the labels directly on the line; the log lines with the loop on the margin; the verbatim config figure; the four pictures' tone (dark designed, not inverted).

- **blocking**, `site/content/how-it-works.md:43`: The figure's two last lines — "3 reviews, then an arbiter decides" and "you are asked when the rules say so" — float in empty space below the drawing with nothing to point at: no node, no branch, no line. The drawing itself shows only the path and its send-back arc; these two sentences are a legend for parts of the workflow the drawing never draws, and the figure's own <title> promises "a question with no answer in the graph is asked of you" that the graph does not contain.
  *Because:* design/system.md: "labels sit directly on the drawing, no legend, each word exactly over the point it names". A1 requires the drawing to show how often an item may be tried again and when a person is asked; as drawn, only two orphaned sentences in space say it, and a visitor meets them under an otherwise finished figure asking "arbiter? where? asked? by what?". The figure explains one thing; these lines try to make it explain three without drawing them.
  *Check:* Give each sentence a point to sit on: a small hollow node with a short quiet branch off the line (person off the author node, arbiter off the review node), each label directly above its node, the red still only for the send-back arc; or move both sentences into the figcaption and let the drawing explain the path alone. Re-shoot at 1280 and 390, light and dark, and read the figure to its end.
- **minor**, `site/content/how-it-works.md:49`: The figcaption's last line is the single word "red.".
  *Because:* A one-word last line is the fault the typography skill asks to take out; the caption is the first thing read after the figure.
  *Check:* Re-wrap or shorten, e.g. "…who does each step and what judges it; the send-back alone is red."
- **minor**, `site/content/how-it-works.md:79`: On the computer the long `on = { … }` line of the kinds.toml excerpt wraps and leaves "person" } alone on a third line.
  *Because:* The block is presented word for word, but the orphaned fragment weakens the one block the reader is meant to read verbatim; the wrap is otherwise honest and the phone scrolls it, as decided.
  *Check:* Acceptable as it stands; if it is mended, wrap the excerpt at a comma boundary rather than letting a fragment stand alone, and keep the words word for word.

## 23 December, 23:46: `designer` said `done`, after 25 min


## 23 December, 23:46: `gate` said `pass`

```
6 page(s), 130 fact(s): nothing wrong
```

## 23 December, 23:50: `look` said `ugly`, after 4 min

serious: /how-it-works at 390 pixels, dark, TOML code block near the bottom (the [kind.page.workflow.node.writer] sample): The line `on = { done = "designer", failed = "wr` is cut off mid-word at the right edge of the screen; the code block is wider than the viewport so its text runs off the edge.

```
minor: /how-it-works at 390 pixels, light, the TOML code block near the bottom (the writer node sample): the line `on = { done = "designer", failed = "wr` is clipped at the right edge of the code block, cutting the value off mid-word; the code is wider than its container so text is lost.
serious: /how-it-works at 390 pixels, dark, TOML code block near the bottom (the [kind.page.workflow.node.writer] sample): The line `on = { done = "designer", failed = "wr` is cut off mid-word at the right edge of the screen; the code block is wider than the viewport so its text runs off the edge.
{"verdict": "ugly", "reason": "serious: /how-it-works at 390 pixels, dark, TOML code block near the bottom (the [kind.page.workflow.node.writer] sample): The line `on = { done = \"designer\", failed = \"wr` is cut off mid-word at the right edge of the screen; the code block is wider than the viewport so its text runs off the edge."}
```

## 23 December, 23:58: `designer` said `unchanged`, after 8 min

the author made no change to the result it continued from


## 23 December, 23:58: `gate` said `pass`

```
6 page(s), 130 fact(s): nothing wrong
```

## 24 December, 00:04: `look` said `ugly`, after 6 min

serious: /how-it-works at 390 pixels, dark, TOML code block in the 'The workflow is a drawing you can read and change' section: The line 'on = { done = "designer", failed = "wr' is clipped mid-word at the right edge of the block (and the 'limit = ...' line runs to the same edge), so the code text is wider than its container and the visitor sees truncated lines with no scroll hint.

```
/how-it-works (1280): no readable answer
/how-it-works (390): no readable answer
serious: /how-it-works at 390 pixels, dark, TOML code block in the 'The workflow is a drawing you can read and change' section: The line 'on = { done = "designer", failed = "wr' is clipped mid-word at the right edge of the block (and the 'limit = ...' line runs to the same edge), so the code text is wider than its container and the visitor sees truncated lines with no scroll hint.
{"verdict": "ugly", "reason": "serious: /how-it-works at 390 pixels, dark, TOML code block in the 'The workflow is a drawing you can read and change' section: The line 'on = { done = \"designer\", failed = \"wr' is clipped mid-word at the right edge of the block (and the 'limit = ...' line runs to the same edge), so the code text is wider than its container and the visitor sees truncated lines with no scroll hint."}
```

## 24 December, 04:10: `writer` said `unfinished`, after 40 min

time limit reached

## 24 December, 04:19: `writer` said `done`, after 9 min

## 24 December, 04:23: `designer` said `unchanged`, after 4 min

the author made no change to the result it continued from


## 24 December, 04:23: `gate` said `pass`

```
6 page(s), 133 fact(s): nothing wrong
```

## 24 December, 04:27: `look` said `pass`, after 4 min

3 page(s) looked at

```
/how-it-works (1280): no readable answer
/how-it-works (1280): no readable answer
{"verdict": "pass", "reason": "3 page(s) looked at"}
```

## 24 December, 04:37: `art-director` said `pass`, after 10 min

Round after the first review's blocking finding, and it is dealt with. The two sentences that once floated below the drawing now sit on hollow points at the ends of two quiet branches that run straight down from the author and review points, each label centred under its own point, and the figure's <title> promises only what the graph draws. The figure is now the drawing the art director asked for: one ink line at the full width of the text (viewBox 608 by 250, every stroke 3), author, gate, review and merged named and described, each centred over its point, the merged point larger; the owner's red send-back arc verbatim with "sent back" under it; and an upright version for the phone on the start page's own mechanism. Measured on the pictures: the figure's words come out at about 16.5 pixels on a 390-pixel phone against the 16-pixel caption, and the specimen's figure (16 to 18) at about 16.6 there, so the 14.7-pixel remark is answered on both. The four text mends stand: "No result counts because an agent says so" begins with the gate and keeps the demonstration's crashing-program example and the drive.log lines word for word close to the claim; "The memory and the process" tells PI-DM-001 and PI-DM-002 in the order it happened, one name at a time, and ends on the one sentence, Syscribe the memory, Hobsmith the process; the bounded loop is said once. The kinds.toml excerpt stands word for word in hobsmith/kinds.toml, and every number carries its fact whose quote stands in material/ (3 rounds via F-131, visits = 5 via F-134); the log lines stand word for word in material/demo/drive.log behind fact-carrying prose, as the log excerpts on every other page do. The link "How it works" stands in the navigation of every built page, checked in the built HTML of /, /about/, /demo/, /specimen/ and /404, with aria-current on this page, and the page carries the shared navigation and footer from base.html. I ran python3 hobsmith/checks/pages.py myself: exit 0, "6 page(s), 133 fact(s): nothing wrong". I looked at all four pictures of /how-it-works/ and at the specimen's figure, 1280 and 390, light and dark: each good for itself, the dark one designed and not inverted, the red the send-back and nothing else, nothing clipped, no word touching another. Keep, so it is not lost in the next round: the red reserved for the send-back and nothing else (the arc, its label, the one log line and its loop on the margin); the labels directly on the drawing, no legend, each word over the point it names; the hollow points for the ways off the path; the verbatim config excerpt with its caption explaining person and visits; the upright phone figure on the start page's mechanism; the log lines with the loop on the margin line; the four pictures' tone. The pre excerpt's wrapped fragment ("person" }) stays as the first round settled: acceptable as it stands.


## 24 December, 04:47: `facts` said `pass`, after 10 min

Every statement on the how-it-works page was checked against material/ and stands. The opening (F-012/F-002), the claim/workspace/branch/no-push sentence (F-135/F-006/F-008, manual.md:46-47,81-82,93-94), the two loops (F-112/F-113, brief.md:34-35), the bounded loop and arbiter (F-005/F-136, manual.md:52,840-843), the kinds.toml graph sentence (F-089/F-137, manual.md:710-711), the hobsmith graph/check commands (F-098, manual.md:712), the repository link (brief.md:72 word for word), the profile/local-model sentence (F-030/F-033, state.md), the gate-first and checks-over-review order (F-126/F-070, manual.md:837, state.md:45), the review-by-another-model recommendation (F-004/F-129/F-130, manual.md:91-92,676-677,761), the record/history/protected-folder sentence (F-010/F-011/F-007, manual.md:1382,1373,82-83), and the memory/process story (F-133/F-050/F-139/F-140/F-118, manual.md:54-55, README.md:13, PI-DM-002.md:28,6-7, brief.md:60-61) all match their sources. The kinds.toml excerpt (F-134) is word for word with hobsmith/kinds.toml:239-244 and its caption matches manual.md:732. The demo example (F-138) is backed by results.txt:9 and the three log lines plus the PI-DM-001 line are verbatim from drive.log:11-12,15,7. Every number carries a fact: '3 rounds' via F-131 (manual.md:272 'after 3 reviews an arbiter decides'), 'visits = 5' via F-134; the log-line numbers are verbatim quotes in the pattern the start page and demo page established and round 1 kept. The figure is a real drawing matching manual.md's typical graph (author/gate/review/merged, red send-back arc review to author, person off the author node, arbiter after 3 rounds off the review node), at the mend's 608x250 viewBox with the exact arc path, stroke 3, font 16, and an upright phone copy. The four text mends stand and the earlier blocking finding (the orphaned 'arbiter'/'you' sentences) is resolved: both now sit on hollow nodes with branches off the line. python3 hobsmith/checks/pages.py run by me: exit 0, '6 page(s), 133 fact(s): nothing wrong'. The built pages all carry the 'How it works' navigation link and this page carries the shared nav and footer (aria-current set); _index.md and demo.md also link in the body. No blocking finding.


## 24 December, 04:58: `newcomer` said `pass`, after 11 min

What it is, in my own words: a public page that shows the machine of Hobsmith - a supervisor that hands a 'work item' to a coding agent I already use (OpenCode or Claude Code), checks the result with my own commands at a gate, hands it to a separate session to review (which can be another model), sends it back within a limit, asks me only when the rules say so, records every step and merges what holds; Syscribe is the memory (a git repository of requirements, decisions and work), Hobsmith the process around it. The page draws that path as a real figure - author, gate, review, merged on one line, a red send-back arc, and two branches off the line to hollow points: 'you, when it asks' and 'an arbiter, after 3 rounds' - quotes this site's own workflow config word for word, and shows a real demo run in which the review caught tests that would have passed with a crashing program. Is it for me: if I want agents doing real unattended work with somebody checking; not for quick watched edits. What do I have to have: nothing on this page - it is the deep-dive page, and the start page and the demo link carry the rest. What do I do next: press 'Read the run' and watch a real run. As a newcomer I found no word left unexplained where it first stands ('gate', 'arbiter' and 'profile' are each said in plain words at their first stand), no point before I knew what the thing is where I would have closed the page, and no step where I am stuck. The promise I would most like to see proven - 'Hobsmith never pushes to a shared remote on its own' - is stated plainly and the site's own repository is linked, which is what a visitor can check; the verbatim log lines and the crashing-tests example are what make the review claim believable rather than asserted. The earlier blocking finding is dealt with: the two sentences that once floated below the figure now sit on hollow nodes with quiet branches off the line, exactly as the mends prescribed, and I measured the figure's words at about 16.3 px on a computer and about 17 px on a 390 pixel phone (the specimen's about 17 px), against the 16 px caption; python3 hobsmith/checks/pages.py run by me: 6 page(s), 133 fact(s), nothing wrong; the navigation carries 'How it works' on every built page with aria-current here. I have no findings, blocking or minor.


## 24 December, 05:07: `editor` said `pass`, after 9 min

The mends of 24 December are all in, and the page is mine to sign. The figure is now the drawing the art director specified, to the point: one line at y=90 with filled author/gate/review points and a larger merged one, names bold over their points, the red arc exactly as given with "sent back" under it, and the two ways off the path drawn as quiet branches to hollow points at y=194 with "you, when it asks" and "an arbiter, after 3 rounds" centred at y=226 - so the retry count and the person are geometry, not legend, and the round-1 blocking finding (two orphaned sentences) is resolved. I re-shot the page at 1280 and 390, light and dark, and measured: strokes 3, no figure text under 15 units, and on the phone the upright figure puts its words at about 16.5 px against the 16 px caption; red stays on the send-back alone; the dark copy is designed, not clipped. The caption is one sentence and names no colour. The four text mends stand: the section opens with the gate and does not repeat its heading; "The memory and the process" tells the PI-DM-001/PI-DM-002 story in the order it happened, one name at a time, and closes on Syscribe the memory, Hobsmith the process; the demo reviewer keeps the one point worth keeping (the first result's tests would have passed with a crashing program, and the review saw that, with the log lines verbatim from drive.log); the bounded loop is said once. Every number carries its fact: "3 rounds" sits in the F-005/F-009/F-131 block (F-131 quotes "after 3 reviews an arbiter decides"), the visits in the kinds.toml excerpt via F-134 word for word against hobsmith/kinds.toml, and the demo counts quote material/demo/ word for word, as the demo page's own log lines do. I ran python3 hobsmith/checks/pages.py myself: 6 page(s), 133 fact(s), nothing wrong; the built pages carry the shared nav and footer, with "How it works" in the navigation of the start page and every page, aria-current here. One judgment I made and hold: the brief now says the code is public and pages may link to it, but this page follows the item's rule of no link to it - the prohibition was lifted, not replaced by a duty, the start page and About carry the code link, and this page's job ends at the run, so nothing blocks on it. The kinds.toml wrap on the computer stays as the round-1 reviewer judged, acceptable as it stands.
