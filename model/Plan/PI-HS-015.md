---
type: PlanningItem
id: PI-HS-015
name: "The hob comes to the site"
status: todo
itemType: task
parent: PI-HS-001
priority: high
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**", "design/**"]
acceptance:
- id: A1
  text: "The browser tab, the name at the top of every page and the picture for shared links show the hob, each in the version that material/logo/README.md names for its size and ground"
- id: A2
  text: "The page About shows it large once, beside the tale of the hob, and says who drew it"
- id: A3
  text: "In light and dark, on a phone and on a computer, the pages read as well as before, and the first screen of the start page is no longer than it was"
- id: A4
  text: "design/system.md says how the logo is used"
---

The owner has chosen a logo: the hob, in `material/logo/`; read its README and the paragraph on the logo in `material/brief.md` first. The files are used as they are; do not redraw them.

1. **The tab:** `hob-small.svg` becomes `site/static/mark.svg`, and `touch-icon.png` goes beside it, with `<link rel="apple-touch-icon">` in the head.
2. **The top of every page:** a hob stands before the name "Hobsmith", as high as the capital letter and a little more, so small that it is `hob-small.svg`. The name stays text, and both are one link to the start page. The picture is for the eye only (`alt=""`).
3. **The picture for shared links:** `site/static/share.svg` gets the logo in the place of the line with its loop, large, at the left; the words stay. Then run `python3 publish/share.py`, which makes `share.png`, and look at that.
4. **About, "The name":** the logo once, large (about 180 pixels), beside or above the tale; dark ground, dark version. Under "How this site was made" one sentence: the logo was drawn by Claude on the owner's instructions. It needs a fact, with its quote from `material/logo/README.md`.
5. **The page for an address that does not exist:** `hob-idle.svg`, asleep, about 140 pixels.
6. `design/system.md`: a short section on the logo, and the one exception to "red is the send-back".

The start page gets no large hob: its log with the red loop is what one sees first. Look at every page in both widths, light and dark.
