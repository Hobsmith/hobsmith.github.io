---
type: PlanningItem
acceptance:
- id: A1
  text: press/reddit.md is one post for r/LocalLLaMA that names the model, the computer and the duration of the demonstration run once, each of them a fact of that run from material/demo/.
- id: A2
  text: 'press/linkedin.md is one post for LinkedIn that names no model that made the site, keeps what only the owner can say as [owner: …], and tells the sandbox fact a reader needs for safety.'
id: PI-HS-041
itemType: task
metadata:
- kind: press
  makes:
  - press/reddit.md
  - press/linkedin.md
  type: Hobsmith::WorkItem
  writes:
  - press/reddit.md
  - press/linkedin.md
  - facts/**
name: The posts for Reddit and LinkedIn
parent: PI-HS-001
status: done
evidence:
- commit: c5a3eafa767d
- criterion: A1
  path: repo:press/reddit.md
- criterion: A1
  path: repo:facts/facts.toml
- criterion: A2
  path: repo:press/linkedin.md
---

Write one post each. press/reddit.md is for r/LocalLLaMA: it says what Hobsmith is in the voice of that community, and because whoever reads r/LocalLLaMA wants to know, it names the model of the demonstration run, the computer it ran on and how long it took, once, taken as facts of that run from material/demo/ (as the site's own run page states them). The others need not name any model, so press/linkedin.md says nothing of models that made the site. Both are drafts for the owner, who changes, signs and posts them, or does not; what only the owner can say stays open as [owner: …]. Neither post tells a weakness unasked, but what a reader needs for safety is always told (an agent run without a sandbox can do what the reader can do on that machine). Each claim a reader may doubt carries a fact id from facts/facts.toml (existing where it covers the claim; a new fact follows the register rules). Checked by hobsmith/checks/pages.py over press/ and facts/.

Proposed by Hobsmith's planning step for PI-HS-001 (attempt 6).
Waits on the owner's approval of the plan: PI-HS-001#Q2.

