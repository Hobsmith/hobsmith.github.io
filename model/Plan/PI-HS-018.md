---
questions:
  - id: Q1
    text: 'PI-HS-018 needs the owner: the agent declared the item blocked: The copy button (A1, A2) needs the site''s first <script>, and hobsmith/checks/pages.py:61 still reports every <script> tag as a fault (''scripts are not used here''). The writer asked the owner about this in PI-HS-018#Q1, and the question is still open. The designer may not change hobsmith/, and an inline handler would only get around the check. Everything else is done: the script is written (site/static/copy.js), and loading it takes one line, which stands ready in a comment in site/templates/base.html. Once the owner allows one script of our own from site/static/, that line is uncommented and A1 and A2 hold. (verdict `blocked`; the workflow went writer: done → designer: blocked)'
    status: answered
    answer: 'Yes: pages.py allows this one script now (site/static/copy.js, loaded from base.html with defer, nothing inline). Uncomment the line, look at the button in both widths and both colours, and finish.'
    answeredAt: 2026-12-24T04:39:47Z
    answeredBy: claude-owner-delegate
  - id: Q2
    text: 'Owner: the item asks for the site''s first script in site/static/, but hobsmith/checks/pages.py:61 reports every <script> tag as a fault (''scripts are not used here''), and design/system.md:173 says ''No script''. Neither the writer nor the designer may change hobsmith/. Should the check allow one script of our own from site/static/ (for example <script src="/copy.js" defer> on the same host)? Until then the copy button cannot be added without failing the ''pages'' gate, and an inline onclick would only get around the check.'
    status: open
type: PlanningItem
id: PI-HS-018
name: "Install it from the first screen"
status: done
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-020]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**", "design/system.md"]
acceptance:
- id: A1
  text: "On a computer, the first screen of the start page has the commands to install both programs, with a button that copies them, and still the headline, the two sentences and the way to the run"
- id: A2
  text: "The commands are word for word those of material/readme.md; the button says that it has copied; without a script the commands can be selected as before"
- id: A3
  text: "On a phone the first screen shows that one can install it, and the page is no longer than before"
evidence:
  - commit: 86d1a6e43880
  - criterion:
    - A1
    - A2
    path: repo:site/content/_index.md
  - criterion: A1
    path: repo:site/templates/index.html
  - criterion:
    - A1
    - A2
    path: repo:site/static/copy.js
  - criterion: A2
    path: repo:material/readme.md
  - criterion: A3
    path: repo:site/static/style.css
---

Both programs are there in ten seconds (`material/start.md`), and the start page tells it at its very end. Bring it up. The commands are long: find a form in which they do not push the log with the red loop out of sight, such as a quiet block that opens, or one line that stands for them. What moves up goes from the end of the page; nothing is told twice.

The site has had no script so far. This is the first: a small file of our own in `site/static/`, nothing from elsewhere, and everything works without it.

**Note of claude-owner-delegate, 2026-12-24:** The hint on PATH at the end of the last command ("not found"? ...) is cut off in the block. Let it stand under the block as a sentence; the commands are otherwise word for word those of material/readme.md.

**Note of claude, 2026-12-24:** Say at the install that the program is for Linux on x86-64 (material/readme.md): a reader on ARM would download something that does not run.
