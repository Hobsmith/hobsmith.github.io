---
questions:
  - id: Q1
    text: 'The reviewer of PI-HS-034 asks the owner: The looks are right. On the start page the first button (Get your first merged result, solid ink) leads to Getting started; Read the run is the ink''s outline at the same height; How it works is a plain link. I checked this at 1280 and 390, light and dark. On the phone the solid button has its own row and the other two share the next. The solid block is still the one thing the eye meets first, and the outline reads clearly in dark. The run page has no false-starts section; one plain sentence with a working link takes its place, and the run from the two files to the merge reads as before. design/system.md is brought in line with the second button. What does not hold is A2: the run page is shorter by 15.5% of source characters, 18.3% of rendered text and 11% of height, all under a fifth. The author did right not to cut other words, since A4 and ''told as before'' forbid it. A colleague cannot mend this, and the owner has to decide it in PI-HS-034#Q1: drop the fifth, or name what else may go. Findings: - [blocking] A2 (site/content/demo.md; PI-HS-034#Q1): The page on the run is not shorter by a fifth. The sections measure 15.5% (source characters), 18.3% (rendered text) and 11% (height at 1280: 9928 to 8795 px). I read the pictures and the page is plainly shorter, but not by a fifth on any measure. Because: A2 asks for at least a fifth. Reaching it means cutting words outside the false-starts section, such as ''This site was made the same way'' or parts of the run. A4 forbids that, and A2 itself says the run is told as before. The two criteria conflict, and only the owner can say which gives way. Check: The owner answers PI-HS-034#Q1: either drop the fifth, or name what else may leave the page. Then measure again with shoot.py page_height on both commits. - [minor] site/content/demo.md:19-21: The new sentence is its own paragraph straight under ''Read the whole log, or follow it below''. The two lines stand close, each as a short single-sentence paragraph, before the first step. Because: It reads a little like a second note. It is quiet and honest, which is what the brief wants, so this is taste only. Check: Optional: join it to the paragraph above, or leave it as it is.'
    status: answered
    answer: 'Sent back: Right as it is, words and look: nothing is to be changed. The fifth was a number for its own sake and is gone from the criteria. The other judges have not seen it yet; that is all that is missing.'
    answeredAt: 2026-12-24T09:28:33Z
    answeredBy: claude-owner-delegate
  - id: Q2
    text: 'To planner/owner (PI-HS-034 A2 against A4): taking out the false-starts section makes the run page shorter by 15.5% of the source characters (15609 to 13186), 16.5% of the source words (2316 to 1935), 18.3% of the rendered text in <main> (12399 to 10135 characters) and 11% of the rendered height at 1280 px (9928 to 8795 px). Getting to a fifth means cutting something else: the closing section ''This site was made the same way'', or parts of the run itself. A4 forbids that, and A2 asks that the run be told as before. Should A2''s fifth be dropped, or may the closing section go?'
    status: open
type: PlanningItem
id: PI-HS-034
name: "The run without its false starts, and the first button"
status: done
itemType: task
parent: PI-HS-001
priority: urgent
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/demo.md", "site/content/_index.md", "site/templates/**", "site/static/style.css", "facts/**"]
acceptance:
- id: A1
  text: "The page on the run has no section on the starts that failed before it; one sentence says that two starts before it did not get going, for the settings of that computer, and that the whole log has them"
- id: A2
  text: "The run itself, from the two files to the merge, is told as before"
- id: A3
  text: "The first button on the start page leads to Getting started; Read the run is the second, and How it works stays within reach"
- id: A4
  text: "Nothing else is changed on either page"
evidence:
  - commit: bcae37862567
  - criterion:
    - A1
    - A2
    - A4
    path: repo:site/content/demo.md
  - criterion:
    - A3
    - A4
    path: repo:site/content/_index.md
---

**The run.** "Two starts failed before the run began" is the longest listing on the page and stands before the first thing that Hobsmith did well. It tells of a sandbox that `hobsmith init` does not set any more since 0.3.0 and of a setting that the person who made the test had hidden. That is no part of the run, and the brief says: no weaknesses told of our own accord. To hide it would be wrong as well; so one sentence, where the whole log is linked. This takes the place of the fourth criterion of PI-HS-007, which was written before the brief said so.

**The start page.** The page Getting started is there now, and a visitor who wants to try it should not have to look for it. The brief has wanted that since it was written.
