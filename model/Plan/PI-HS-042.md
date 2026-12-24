---
type: PlanningItem
acceptance:
- id: A1
  text: press/demo-script.md is shot by shot, its shots add up to no more than 90 seconds, and every shot matches a moment of the real run in material/demo/ (the writing of the two files, the send-back, the review, the merge), with the run's facts carried by fact ids.
id: PI-HS-042
itemType: task
metadata:
- kind: press
  makes:
  - press/demo-script.md
  type: Hobsmith::WorkItem
  writes:
  - press/demo-script.md
  - facts/**
name: The script of the demonstration
parent: PI-HS-001
status: done
questions:
  - id: Q1
    text: 'Owner: who voices the film (you, or captions alone)? If you were the person who wrote REQ-DM-001 and PI-DM-001, should shots 1 to 3 say ''I wrote''?'
    status: open
  - id: Q2
    text: 'Owner: does the film go on https://hobsmith.work/demo/ itself, and where else will you post it?'
    status: open
evidence:
- commit: 4cc22d1833ea
- criterion: A1
  path: repo:press/demo-script.md
- criterion: A1
  path: repo:facts/facts.toml
- criterion: A1
  path: repo:material/demo/drive.log
- criterion: A1
  path: repo:material/demo/history-1.txt
- criterion: A1
  path: repo:material/demo/history-2.txt
---

Write press/demo-script.md: the script of a demonstration of 90 seconds, shot by shot. Each shot names what is on screen and what is said or typed, and the whole adds to no more than 90 seconds. It follows the real run of material/demo/ so every image it names is one the log or the screenshots back: a person writes the requirement and the work item, the run goes, a result is sent back before anyone reads it, the review judges, and the two results merge. Where the run's facts stand (what ran, on what computer, how long it took) they are taken from material/demo/ and carry fact ids; new facts follow the register rules at the head of facts/facts.toml. The script is a draft for the owner: what only the owner can say or do on camera stays open as [owner: …]. Checked by hobsmith/checks/pages.py over press/ and facts/.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 6).
Waits on the owner's approval of the plan: PI-HS-001#Q2.

