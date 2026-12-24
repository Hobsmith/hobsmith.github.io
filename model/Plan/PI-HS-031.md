---
type: PlanningItem
id: PI-HS-031
name: "Checks can run confined"
status: done
itemType: task
parent: PI-HS-001
priority: low
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "facts/**"]
acceptance:
- id: A2
  text: "The listing of the check shows only what counts: its name and its command"
- id: A1
  text: "The page on connecting tools says that a check runs as you unless its environment has confined = true, and what that does, in one or two sentences"
evidence:
- commit: f40b7f1e57d7
- criterion:
  - A2
  - A1
  path: repo:site/content/extending.md
- criterion: A1
  path: repo:facts/facts.toml
---

In `site/content/extending.md`: "A check runs as you, outside of an agent's sandbox." Since 0.3.0 that is only so as long as one does not ask for more. `material/manual.md` has it under "Checks that run confined": with `confined = true` for the environment, the kernel gives a check its workspace and what one names, and none of your other files, keys or network (Linux 6.7 or newer). It is off by default.

And in the listing of the check `pages` on the same page, take out the lines `environment = "host"` and `agent_may_run = true`: the second does nothing, and the first says nothing to a reader here. Say in half a sentence that a check has an hour, or as long as its `timeout` says.
