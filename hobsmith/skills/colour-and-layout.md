---
name: colour-and-layout
description: "How to place things and choose colours"
for:
  roles: ["designer", "art-director"]
---

## Use when

You lay out a page or set its colours.

## Steps

**Layout**
- Draw three different layouts in characters before you build one, and choose for a reason. The content decides: a run is a sequence in time, so show time; a comparison is a table; a file looks like a file.
- One grid for the whole site. Few edges on which things align, and everything on one of them. A deliberate break of the grid is strong once, and noise the second time.
- Distances from one scale (for example 4, 8, 16, 24, 40, 64, 104). What belongs together is close; between groups at least double. When something looks unrelated or crowded, change the distance before you add a line or a box.
- Sections differ in width, density and rhythm. If four sections in a row have the same shape, change one.
- Empty space is used on purpose: around the one thing that matters. An empty place where nothing is meant looks unfinished.
- On a phone it is a page of its own: the order is right, nothing is merely shrunk, everything that is touched is at least 44 pixels high.

**Colour**
- Use `oklch()` with steps in lightness, so that shades are even. One ground, one or two surfaces, two shades of text, one accent. The accent marks what matters or what can be touched, and covers less than a tenth of the page.
- Greys carry a little of the main hue. No pure black, no pure white, on large areas.
- Dark and light are both designed; the dark one is not the light one turned round: surfaces get lighter as they come nearer, colours lose some strength.
- Contrast at least 4.5 to 1 for text and 3 to 1 for large type and for lines that carry meaning. Work it out for both, with a few lines of Python, and write the numbers as a comment into the style sheet.
- Never colour alone: a result that was sent back also has a word or a sign.

**The style sheet**
- Order: variables, elements, layout, parts, helpers. Variables for every colour, size and distance; no value twice. Low specificity: classes, no ids, no `!important`. Space between blocks is set by the parent (`> * + *`), so that margins do not fight.
- Use what the browser can do: grid, `clamp()`, container queries, `:has()`, `details`. No script.
- `prefers-reduced-motion` and `:focus-visible` are there; the skip link too.

## Check before finishing

- Look at the pictures at 1280 and at 390 pixels, light and dark: four pictures, each one good.
- Point at each edge in the picture. Does it align with something?

## Lessons
- (PI-HS-023) Do not rely on scroll-initial-target to bring the present entry of a sideways-scrolling row into sight: in shoot.py's browser it scrolled the first entry off its left padding; a server-side from-end class (direction:rtl on the scroller, ltr on the list) is dependable.
- (PI-HS-027) In SVG figures, give stacked labels of different kinds (spring, check, case) one shared left edge or a full scale step apart; an 8-unit offset reads as a mistake in the picture.
- (PI-HS-028) A three-column table of prose plus file names cannot fit a 390 phone without splitting names mid-word; restack each tr as a grid (first cell across, the other two side by side) with table/thead/tbody set to block, and scope any row-rule on td to the computer so it does not double the tr's rule.
- (PI-HS-034) When a second button joins the one solid block, outline it with an inset box-shadow (.btn + .btn) instead of a border, so both stay one height and the content needs no new class.
