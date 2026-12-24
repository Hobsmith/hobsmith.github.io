---
type: PlanningItem
id: PI-HS-037
name: "Questions: four answers that are not so any more"
status: done
itemType: task
parent: PI-HS-001
priority: urgent
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "facts/**"]
acceptance:
- id: A1
  text: "The answer on decisions says what init sets from the start: plans and decisions are delegated to the workflow, how one takes them back, and that approving requirements and answering questions put to a person are never delegated"
- id: A2
  text: "The answer on the repository says that a passed result is merged as init sets it up, and how one keeps the merge for oneself; hobsmith run is not named as the way to do so"
- id: A3
  text: "The answer on running commands says that checks run as you unless they are confined, and names confined = true"
- id: A4
  text: "The link to the run does not promise the starts that failed"
- id: A5
  text: "Every other answer is compared with the end of material/state.md and changed only where it says something else"
evidence:
- commit: 226262a16e94
- criterion:
  - A1
  - A2
  - A3
  - A4
  - A5
  path: repo:site/content/faq.md
- criterion:
  - A1
  - A2
  - A3
  path: repo:facts/facts.toml
- criterion: A3
  path: repo:site/content/extending.md
- criterion: A4
  path: repo:site/content/demo.md
- criterion: A5
  path: repo:material/state.md
---

`site/content/faq.md` was written from material that the program has overtaken. The end of `material/state.md`, "What was so before and is not so now", has how it is. Two of these concern what happens without the reader's word, so they have to be exact.

Look with the same eyes at the other pages: `grep` for `hobsmith run`, "accepts a decision", "outside any sandbox" and "as you". Mend what says otherwise, and nothing else.

**Note of sjames, 2026-12-24:** The facts F-016 and F-028 and material/manual.md are already corrected on main: hobsmith run merges when its workflow ends in hobsmith:merge, as init sets it up. The answer on the repository that cites F-028 still says the opposite; that is yours to mend.
