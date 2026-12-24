---
name: looking
description: "How to see your own page and mend it"
for:
  roles: ["designer", "art-director"]
---

## Use when

Always when you design. You can see pictures: open one with your tool for reading files.

## Steps

1. `python3 hobsmith/checks/shoot.py /` (or `/about/`, or a file such as `design/a.html`) writes pictures into `.hobsmith/shots/`: a computer (1280) and a phone (390), light and dark. `--part 0 900` gives only that part from the top, in full size: small faults are only seen so. It takes any HTML file, also a sheet with faces or
   drawings that you make for yourself under `.hobsmith/`.
2. **Look at each picture**, and first say to yourself what you see, not what you have written: where does the eye go first, second, third? What is the mood? What looks like a mistake?
3. Then go through: edges and alignment · distances, above all above and below headings · last lines with one word · line length · text that touches an edge · contrast of the weakest text · the phone: overflow, order, size to touch · dark: a surface or a picture that was forgotten.
4. Write down the three worst things. Mend those. Take the pictures again.
5. At least three rounds for a new page, and at least one after the last change. Stop when what is left is taste.

Keep `.hobsmith/shots/` out of the site; it is not part of the result.

## Check before finishing

- You have looked at all four pictures of each page you changed, after the last change, and say in your summary what you mended because of them.

## Lessons
- (PI-HS-003) shoot.py's phone pictures are a 390 px iframe inside a 520 px window, so image pixels equal CSS pixels and the tone change at x=390 is the iframe's edge, not a fault of the page.
- (PI-HS-023) To try a navigation with entries that do not exist yet, add throwaway pages under site/content/ with the planned extra.nav and weight, shoot the first, a middle and the last as the present page, then delete them before finishing.
- (PI-HS-019) shoot.py takes no query string; to shoot a state like /?at=4, write a throwaway .hobsmith/x.html holding location.replace('/?at=4') and shoot it with --part, because the full height is measured before the redirect.
- (PI-HS-021) When copying a screenshot from material/ into the site, scan its rows for ink below the caption (PIL: rows that differ from the ground) and crop off any stray text of the page around it; 'as they are' means the figure, not the page it was cut from.
