---
type: PlanningItem
id: PI-HS-031
name: "Checks can run confined"
status: todo
itemType: task
parent: PI-HS-001
priority: low
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "facts/**"]
acceptance:
- id: A1
  text: "The page on connecting tools says that a check runs as you unless its environment has confined = true, and what that does, in one or two sentences"
---

In `site/content/extending.md`: "A check runs as you, outside of an agent's sandbox." Since 0.3.0 that is only so as long as one does not ask for more. `material/manual.md` has it under "Checks that run confined": with `confined = true` for the environment, the kernel gives a check its workspace and what one names, and none of your other files, keys or network (Linux 6.7 or newer). It is off by default.
