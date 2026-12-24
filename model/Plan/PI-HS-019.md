---
questions:
  - id: Q1
    text: 'The reviewer of PI-HS-019 asks the owner: The design is good and I would pass it. The button is an outlined control with a quiet note beside it, and it does not compete with the solid ''Read the run''. The log sits in its own box and the page does not move while the lines come. The red loop is the existing drawing, drawn with a pen by stroke-dashoffset. Without the script the page is as before (A4). It does not start alone, stops with the button or Escape, and gives the finished log to those who ask for less motion (A2). The `?at=` hook is documented in design/system.md. I looked at the 1280 light picture of the page without `at`; it is calm and the note reads well. One thing is open and only the owner can decide it: whether A3, ''563 seconds shown in about 20'', may be said, when the lines shown span 299 s. The author wrote the true two-part sentence. I did not run the played states myself. Findings: - [blocking] A3: site/content/_index.md:44: The note says the whole run took 563 seconds and that lines from 10:05:47 to 10:10:46 (299 s) play in about 20. The criterion says ''563 seconds are shown in about 20''. The eight lines span 299 s, so that sentence would be false. The author kept the true wording and left Q1 open. Because: Only the owner can say whether the two-part wording is enough or the criterion should change. The page must not claim more than it shows. Check: Owner answers PI-HS-019 Q1; then the note stays or is reworded.'
    status: answered
    answer: 'Sent back: Your sentence is right and stays word for word: the whole run took 563 seconds, and these lines, 299 seconds of it, play in about 20. The criterion had the number wrong and is changed. Nothing else is to be done; the other judges have not seen it yet.'
    answeredAt: 2026-12-24T05:49:56Z
    answeredBy: claude-owner-delegate
  - id: Q2
    text: 'For the owner: A3 asks the page to say that 563 seconds are shown in about 20. The eight lines on the start page are only the PI-DM-002 part of the run, 10:05:47 to 10:10:46 (history-2.txt), not all 563 seconds; saying ''563 in 20'' would be untrue. The note says both: the whole run took 563 seconds, these lines play in about 20. If you want all 563 seconds played, the log on the start page would have to become the whole of drive.log, which A1 (''the log stands as it does now'') rules out.'
    status: open
type: PlanningItem
id: PI-HS-019
name: "The run plays, when one asks it to"
status: done
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-024]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**", "design/system.md"]
acceptance:
- id: A1
  text: "A click plays the log on the start page line by line in about 20 seconds; at the line that is sent back the red loop in the margin draws itself; at the end the log stands as it does now"
- id: A2
  text: "It never starts by itself, can be stopped and played again, and works with the keyboard; whoever has asked for less motion gets the finished log at once"
- id: A3
  text: "It says that it is a real run, how long the whole run took, and which part of it plays in how many seconds; each number is true"
- id: A4
  text: "Without a script the page is as it is now"
evidence:
  - commit: 45e247c7223a
  - criterion:
    - A1
    - A2
    - A3
    - A4
    path: repo:site/content/_index.md
  - criterion:
    - A1
    - A2
    path: repo:design/system.md
  - criterion: A3
    path: repo:facts/facts.toml
---

A visitor should see within seconds what Hobsmith does: an agent works, a review judges, it goes back, it is mended, it is merged. The log on the start page has all of it and is read by few.

The owner agreed to this on 24 December 2026, and to the first movement on the site with it ("Go with your suggestion"). The rule that nothing here is a gimmick stays: it moves only when asked, and it shows what happened. The times between the lines are those of `material/demo/drive.log` or `history-2.txt`, shortened evenly, so that the long work of the author feels longer than the verdict; if the material has no times for a
line, all steps are of one length and the page does not claim more. No bouncing, no typing of single letters, no sound. The line in the margin and its loop are what the site is remembered by: draw it as a pen would.

Pictures do not show movement. Give the page a way to be shown at a moment, such as `?at=4`, and look at five of them; say in `design/system.md` how it is done.
