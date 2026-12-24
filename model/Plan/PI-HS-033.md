---
type: PlanningItem
id: PI-HS-033
name: "Getting started: how the agent is confined"
status: done
itemType: task
parent: PI-HS-001
priority: urgent
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/getting-started.md", "facts/**"]
acceptance:
- id: A1
  text: "The step with `hobsmith check` says nothing of bubblewrap, AppArmor or Ubuntu"
- id: A2
  text: "At `hobsmith init`, before anything runs, the page says in two or three sentences which agents are confined and how, and which can do whatever the reader can do on the machine"
- id: A3
  text: "Nothing else on the page is changed"
evidence:
- commit: 2ae781bf4f83
- criterion:
  - A1
  - A2
  - A3
  path: repo:site/content/getting-started.md
- criterion: A2
  path: repo:facts/facts.toml
---

The paragraph that begins "On Ubuntu it may name the sandbox" is not so any more: since 0.3.0 `hobsmith init` sets no such sandbox. It goes, with its facts if no other page uses them. `material/state.md`, "How the agent is confined after `hobsmith init`", says how it is.

What the reader has to know instead stands at the step with `hobsmith init`: Claude Code and Copilot CLI are confined to their workspace and have no shell; OpenCode, Pi, Antigravity and Muse Code can do whatever the reader can do on this machine, and so belong on a computer or into an account that holds nothing of value besides. Plain words, no alarm.
