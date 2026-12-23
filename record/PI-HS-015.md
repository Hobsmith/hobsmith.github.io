# PI-HS-015: The hob comes to the site

## 24 December, 00:27: `writer` said `done`, after 18 min

## 24 December, 00:43: `designer` said `breach`, after 15 min

scope:design/system.md

## 24 December, 00:43: `restart` said `done`

## 24 December, 01:04: `writer` said `done`, after 16 min

## 24 December, 01:42: `writer` said `done`, after 27 min

## 24 December, 02:25: `writer` said `done`, after 34 min

## 24 December, 02:28: `designer` said `unchanged`, after 2 min

the author made no change to the result it continued from


## 24 December, 02:28: `gate` said `pass`

```
6 page(s), 121 fact(s): nothing wrong
```

## 24 December, 02:35: `look` said `pass`, after 7 min

6 page(s) looked at

```
/ (390): no readable answer
/demo (390): no readable answer
{"verdict": "pass", "reason": "6 page(s) looked at"}
```

## 24 December, 02:41: `art-director` said `pass`, after 6 min

The last mending is right and nothing else moved. The 404 page now shows the sleeping hob in the version its ground asks for: hob-idle.svg on light, hob-idle-dark.svg on dark, in a <picture> as on About; I looked at all four variants (1280 and 390, light and dark) and the hob is legible on both grounds, its left edge where the text begins, with the room above and below as on About. The site-wide pieces hold: mark.svg is byte-identical to material/logo/hob-small.svg and is the tab icon and the brand hob (alt="", one link with the name, 0.8em, under 40 pixels as the README names); touch-icon.png is the material copy, linked as apple-touch-icon; share.svg carries the light-ground hob large at the left with the words, and share.png matches it; About shows the logo once, large, directly on the page above the tale, light and dark versions by prefers-color-scheme, no box; the start page carries no large hob and its log with the red loop is still what one sees first. A pixel probe of the margin line and the heading against the previous commit puts them at the same pixels (line top 121 and 172, heading top 135 and 181 at 1280 and 390), so the brand hob added no height and the first screen of the start page is no longer than before. I looked at every page (start, how it works, the run, specimen, about, 404) in both widths and both schemes; all read as before. design/system.md names each version for its size and ground, the crop rule, the one-hob rule, and the one exception to the red (the logo's own loop). What must stay: the hob small and quiet before the name on every page; the large hob once on About and asleep once on the 404, cropped so heading, hob and text belong together; the light-ground hob in the shared picture; the start page without a large hob.


## 24 December, 02:53: `facts` said `pass`, after 11 min

Every acceptance criterion holds, checked independently against material/logo/README.md and the brief, not only against the author's report. A1: mark.svg is byte-identical to material/logo/hob-small.svg and touch-icon.png byte-identical to the material copy (180x180, the size the README names); both are linked in the head (icon, apple-touch-icon) and the brand hob (mark.svg, alt="") stands with the name as one link to the start page on every built page, at 0.8em (~16.6px, under the 40px the README gives hob-small for); the group embedded in share.svg is byte-identical to the inner content of material/logo/hob.svg (light ground) large at the left with the words kept, and the committed share.png is pixel-identical to a fresh render of the new share.svg by publish/share.py (and plainly different from the old share.png at 7554198). A2: About shows the logo exactly once, 180px, in a <picture> with hob.svg on light and hob-dark.svg on dark, directly above the tale; 'How this site was made' is untouched. A3: the four copies in site/static/img/ are byte-identical to their material sources apart from the viewBox; the built start page renders with identical ink-band positions at 1280 and 390 against the base commit (0px shift, header not grown, first screen unchanged); the red loop is not clipped at 390 (leftmost red pixel x=21 on a 390px screen), confirming the author's disproof of the look.py flag, and the loop's layout is untouched by the diff; 404 pairs hob-idle.svg with hob-idle-dark.svg (light strokes, legible on dark) as the 01:55 note asks; python3 hobsmith/checks/pages.py gives '6 page(s), 121 fact(s): nothing wrong', exactly as reported. A4: design/system.md's 'The logo' section names each version for its size and ground as the README does, and the one exception to 'red is the send-back' is stated in both 'The colours' and the logo section, word for word in line with the brief; the measured room around the About hob (~22-23px above and below what one sees) matches its 'about 24 pixels' claim. The author's proposed lesson is true and general.


## 24 December, 03:00: `newcomer` said `pass`, after 8 min

As a visitor: Hobsmith is a workshop you give work to - you write down what you want, coding agents do it on your own machine while you sleep, your own tests and a second look check every result, and only what passes is merged. It is for me if I already use an agent like OpenCode or Claude Code and am tired of watching over it; it forms the outer loop around the tool I keep, not a replacement. What I have to have: a Linux machine (the site recommends a desktop graphics card that is idle by day), installed from source with cargo, Syscribe first. What I do next: read the real run log on the start page, or get the code from GitHub; the site backs its promises with that log, the repository link and an open 'how this site was made' (written by a local model on the owner's own computer). On the change itself: the chosen logo, the hob, now stands in the browser tab and small before the name at the top of every page, in the picture for shared links, large once on About above the tale of the name, and asleep on the page for an address that does not exist; each place uses the version the logo's README names for its size and ground, and the dark pages get the dark version through a <picture> on prefers-color-scheme. I verified this myself rather than on report: mark.svg and touch-icon.png are byte-identical to the material copies and the four img/ files differ from theirs only in the cropped viewBox; on the built site the first 800 pixels of the start page differ from the pre-change build only in the brand row itself (rows 33-46), so the first screen is no longer than it was; the red loop on the 390-pixel dark page sits fully inside the screen, so the one serious flag from the earlier look run is a false positive and in any case the loop's markup and CSS are untouched by this diff; the sleeping hob is legible on the dark 404 at both widths; pages.py says '6 page(s), 121 fact(s): nothing wrong'; and design/system.md now carries a section on the logo and the one exception to 'red is the send-back'. I looked at every page in both widths and both grounds; nothing blocking, and the pages read as before.


## 24 December, 03:07: `editor` said `pass`, after 7 min

The item is done and the pages carry the hob well. A1: mark.svg is byte-identical to material/logo/hob-small.svg, touch-icon.png is the material copy (180 px, linked as apple-touch-icon in the head), the brand hob (mark.svg, ~17 px, so the under-40-pixels version) stands before the name as one link with alt="", share.svg carries the light-ground hob large at the left with the words, and share.png (1200x630) reproduces byte-for-byte from the committed share.svg with publish/share.py's own rendering steps. A2: About shows the logo once, 180 px, in a <picture> (hob.svg light, hob-dark.svg dark) directly on the page above the tale; 'How this site was made' is untouched. A3: I shot every page at 1280 and 390 in light and dark and compared the start page's first screen against the base commit 7554198: identical but for the brand hob, the head does not grow, and the red loop on the 390 px start page sits fully inside the screen (the look.py 'clipped by the left edge' flag is a false positive, as the author probed). The 404's sleeping hob is legible on both grounds in both widths, its left ear at the text's edge with the room above and below as on About. The img/ copies differ from material/logo/ in the viewBox and nothing else. pages.py says nothing wrong; no public/ in the repo. A4: design/system.md has 'The logo' mapping each version to its size and ground as the README names them, and the colours section states the one exception, the logo's own loop. One minor: the logo section's closing sentence repeats its first sentence's clause about the cap's tip; cut the first clause. The author's proposed zola lesson is true and kept.

- **minor**, `design/system.md:142`: The closing paragraph of 'The logo' opens by saying again what the first paragraph says: 'The tip of the hob's cap runs out into a red loop' repeats 'the tip of its cap runs out into a red loop' from the section's first sentence.
  *Because:* The voice rule is to say a thing once; a last line that repeats the paragraph goes. The new part of the sentence is the second half: where the red sign comes from.
  *Check:* Cut the first clause and open with the rest: 'That loop is where the site's red sign comes from: the logo is the one drawing on the pages with a red that is no send-back.'
