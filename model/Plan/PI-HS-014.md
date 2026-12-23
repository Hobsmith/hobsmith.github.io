---
type: PlanningItem
id: PI-HS-014
name: "The pages say where the code is"
status: done
itemType: task
parent: PI-HS-001
priority: high
blockedBy: [PI-HS-013]
metadata:
- type: Hobsmith::WorkItem
  kind: page
  writes: ["site/content/**", "site/templates/**", "site/static/**", "facts/**"]
acceptance:
- id: A1
  text: "No page and no fact says that the code comes later; the start page links to https://github.com/Hobsmith/hobsmith and says in a sentence or two how to install it"
- id: A2
  text: "How to take part, on the page About, names the repository of the code too"
- id: A3
  text: "The look, the order and everything else are as they were"
- id: A4
  text: "A stranger no longer stops at the five places that the newcomer named, listed below"
evidence:
- commit: 2725585927db
- criterion:
  - A1
  - A4
  path: repo:site/content/_index.md
- criterion: A1
  path: repo:facts/facts.toml
- criterion: A2
  path: repo:site/content/about.md
- criterion: A3
  path: repo:site/static/style.css
---

The code of Hobsmith is public since the evening of 23 December 2026 (`material/brief.md`, near its top). The start page still says that it comes later, under "What you can do now", with the facts F-116 and F-119. Replace those facts by ones that are true now, with their quotes from the brief, and mend that section and what else depends on it. It is a small change: the figure of the two loops and all that is not named here stay word for word. The page for getting started is an item of its own and is not linked to yet.

The newcomer passed the start page in PI-HS-013 and named five places where a stranger stops. Mend each with a few words, or by leaving words out, so that the page gets no longer:

1. "a tool is joined by an adapter, and more can be added": say plainly which tools it starts today, by the facts, and that others can be joined; the word "adapter" is not needed.
2. "What the tool learns to do better, the outer loop gets as well": say what is meant (a better tool or model makes the whole better), or leave it out.
3. The first screen says "with your own tests": what if there are none? One sentence where the checks are told, by the facts.
4. "Syscribe writes it down." stands before anybody knows Syscribe. A gloss of two or three words, or leave it if the section after it is enough.
5. "drive log": say "the log of the run".

And on `how-it-works.md` the button says "Watch the run" where the start page says "Read the run": it is read.

After the first attempt, of 21:20. The link, the licence, the page About and the points 2 and 5 are good and stay. Four things are to be mended:

- The line of the name stays word for word as the owner chose it: "Syscribe writes it down. Hobsmith builds it while you sleep." No gloss inside it; the section after it explains Syscribe (point 4 is settled so).
- The lede on the first screen is as it was, two sentences. The third, on the checks and the project's files, does not answer the newcomer's question. Point 3 belongs under "No result counts because an agent says so": one sentence on what checks a result when a project has no tests, by the facts. If no fact says it, leave it out.
- The command to install stands alone in a block that can be copied, not inside a sentence. Before it, in a few words, what is needed: the README (`material/readme.md`) has it, Syscribe first of all.
- "What you can do now" has three things to do, the most important first: read the run; get the code; look into the repository of this site. Syscribe is no thing of its own to try there, it is needed for the second. No "which is there", no "can be installed and used by everybody".

