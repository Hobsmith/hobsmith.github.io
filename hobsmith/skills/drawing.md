---
name: drawing
description: "How to draw in SVG so that it does not look like clip art"
for:
  roles: ["designer", "art-director"]
---

## Use when

You draw the mark, a picture or a figure.

## Steps

- **An idea first, in a sentence.** The mark: what one sees at 16 pixels, in one colour. Think of ten; choose the one that could be cut into wood or struck into iron with few strokes. No letter in a rounded square, no gear, no brain, no sparkle.
- **Few shapes, with decision.** Good drawings by code are simple: silhouettes, light and shadow as two or three flat areas, one kind of line. Do not try faces, hands or perspective that you cannot control: draw a thing and not a scene.
- Build on a grid (`viewBox="0 0 64 64"` for the mark), with whole or half numbers. Even stroke widths, one kind of ends and corners. Curves that go on without a kink: control points in line.
- Most pages need no picture. Draw where it explains something, and the mark. Never to fill a place or to set a mood.
- **Optical, not measured**: a circle has to be a little larger than a square to look as large; a triangle sits off centre.
- **A curve is smooth when the two handles at a point lie on one straight line through it.** So plan a curve by its directions and not by its points: note for each point where the pen is going (down, right, up, left), and put the handle before it and the one after it in just that direction. Set points only at the outermost places (top, bottom,
  left, right), where the direction is level or upright. A bump always comes from two handles that do not agree.
  The loop of our line, as it was tried and looks right, 112 high and 42 wide, from a line that comes down at x = 0 and goes on down there:
  `M0 0 C0 50 6 82 23 82 C35 82 42 71 42 56 C42 41 35 30 23 30 C6 30 0 62 0 112` (down, right at the bottom, up at the right, left at the top, down). It is one path with `fill="none"`, as thick as the line, and the line has a gap of just that height. Scale it with its `viewBox` and never with `preserveAspectRatio="none"`, which bends it and makes its stroke uneven;
  `vector-effect: non-scaling-stroke` keeps the stroke when it is small on a phone.
- A **figure** explains one thing. Label the parts directly, no legend. The words are real text in the page's face, at least 14 pixels when shown on a phone: make a second, upright version for the phone if it would get too small.
- `currentColor` and the variables of the page, so that it works in light and dark. `role="img"` with a `<title>` if it says something, `aria-hidden="true"` if not.
- Draw it, look at the picture (`hobsmith/checks/shoot.py`), mend it, at least three times. The first is never the one. Look at the mark at 16, 32 and 180 pixels.

## Check before finishing

- Would somebody say in one word what it shows?
- Take away one shape after the other. Stop when it no longer says it.

## Lessons
- (PI-HS-003) When the owner quotes an exact SVG path as decided, restore it verbatim in its own viewBox; rescaling its control points to a taller box distorts the curve and reads as a redraw.
- (PI-HS-020) For a figure that has to serve both a 390 phone and a computer, make the viewBox about as wide as the phone's text column (around 340 units) and cap the SVG's max-width on the computer; then one upright drawing keeps its words at 16 px or more on both, and you need no second version.
- (PI-HS-027) When a figure replaces a table and the page has a length limit, measure page_height from shoot.py before and after (a git worktree of the base commit works); an upright 340-unit figure was taller than the table it replaced, and a 620-wide two-column form for the computer with the upright one under 680 px (the .loops wide/tall switch) won back about 450 px.
- (PI-HS-019) To draw a line as a pen would, put pathLength="1" on the path and animate stroke-dashoffset from 1 to 0; it works with vector-effect non-scaling-stroke in Chrome.
