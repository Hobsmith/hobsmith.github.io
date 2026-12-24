---
type: PlanningItem
acceptance:
- id: A1
  text: The finding at press/organisation.md:12 is closed, or the note says why it stays
- id: A2
  text: The finding at press/announcement.md:57 is closed, or the note says why it stays
- id: A3
  text: The finding at press/organisation.md:18 is closed, or the note says why it stays
- id: A4
  text: The finding at press/announcement.md:51 is closed, or the note says why it stays
id: PI-HS-044
itemType: task
metadata:
- kind: press
  makes:
  - press/announcement.md
  - press/organisation.md
  type: Hobsmith::WorkItem
  writes:
  - press/announcement.md
  - press/organisation.md
  - facts/**
name: Close the open findings of the review of PI-HS-040
parent: PI-HS-001
status: todo
---

The review of PI-HS-040 passed and its result is merged, with these findings open. Close each one, or say in the result why it should stay as it is:

- [minor] press/organisation.md:12: The line "Syscribe writes it down. Hobsmith builds it while you sleep." stands on the organisation page without a fact comment, while every other line carries one; and the start page of the site already carries the same line (site/content/_index.md:13). F-079 says "use it once, where it counts", and strategy §6 reserves the line for the start page, though its scope is the site. Because: The owner's order is scarcity ("Use it once, where it counts"). The organisation page is a different surface, read in fifteen seconds, where the line may well be "where it counts" — but that is a decision for the owner, who already has an open question (plan Q1), and the line should at least carry F-079 like the rest. Check: Cut the line, or put <!-- F-079 --> under it and ask the owner with plan Q1 whether the organisation page is where the line counts a second time.
- [minor] press/announcement.md:57: "Where to begin" leads to https://github.com/Hobsmith/hobsmith, the repository, but never to the start page of the organisation, https://github.com/Hobsmith — the page the companion text (press/organisation.md) is written for. A1 names it: the announcement leads the reader to the start page of Hobsmith on GitHub and to hobsmith.work. Because: The two texts belong together; the announcement should point the reader at the organisation page as well as at the site. The repository link sits inside the organisation, so the reader is led in substance, but the letter of A1 asks for the start page itself. Check: Add the organisation link to the last paragraph, for example: the code is at https://github.com/Hobsmith/hobsmith under the Apache License 2.0, and the organisation at https://github.com/Hobsmith holds it and the repository of the site.
- [minor] press/organisation.md:18: The hobsmith bullet retells what the opening paragraph four lines above already said: "has agents do them, checks and reviews every result, and merges what passes" repeats "has coding agents do it, runs your checks and a second review on every result, and merges what passes". Because: A page read in fifteen seconds should not say the same thing twice in thirty lines. The bullet's job is the inventory — name, licence, download — and the pitch above it already says what the program does. Check: Cut the second telling from the bullet, leaving something like: "the program. Apache License 2.0. Download the newest from its releases.".
- [minor] press/announcement.md:51: Two near-synonymous headings stand in a row: "Before you start" (the sandbox warning) and then "Where to begin". Because: Read from the top, the headings should tell the story without repeating themselves; two start-headings in a row make the reader stop. This is taste, not a fault of truth. Check: Fold the warning into the top of "Where to begin", or rename the first heading to its point, for example "What runs unconfined on your machine".

Follow-up of the review of PI-HS-040, by Hobsmith's workflow.

