---
type: PlanningItem
id: PI-HS-001
name: "The public pages and texts of Hobsmith"
status: todo
itemType: feature
achieves: [REQ-HS-001]
acceptance:
  - id: A1
    text: "The site has every page that material/brief.md asks for, and they are one site"
  - id: A2
    text: "Every number and every claim that a reader may doubt has a fact with its source"
  - id: A3
    text: "A stranger understands from the start page what it is, whom it is for and what to do next"
  - id: A4
    text: "press/ has every text that material/brief.md asks for"
metadata:
- type: Hobsmith::WorkItem
  kind: goal
questions:
  - answer: approve. The workflow approved the plan (it went plan proposed → review pass); the owner does not reserve the approval of plans (ADR-SMT-028 §7).
    answerBy: any
    answeredAt: 2026-12-23T05:38:55Z
    answeredBy: hobsmith
    id: Q1
    recommended: approve
    status: answered
    text: 'Approve the plan proposed by Hobsmith: PI-HS-002 Strategy and the register of facts (strategy); PI-HS-003 The look of the whole site (design); PI-HS-004 The start page (page); PI-HS-005 How it works (page); PI-HS-006 Getting started (page); PI-HS-007 The demonstration page (page); PI-HS-008 Questions and answers (page); PI-HS-009 About (page)? Answer `approve` to let these items start, or say what to change. review by editor: pass. The proposal is material/first-plan.json proposed again with exactly the two changes the goal asks for, and nothing else: a diff against the first plan shows item a gains one acceptance criterion (the strategy says where the line that goes with the name and where the owner''s name as creator and maintainer stand, and places each exactly once on the whole site, on the page the strategy names) and item b gains the owner''s design words from material/brief.md under Quality - quoted word for word - in its body and in one new acceptance criterion, with the hob tale kept out of the costume. Everything else is identical, including the chain a -> b -> c -> d -> e -> f -> g -> h, the kinds, and the after/needs/makes/writes of every item. The order matches the goal: strategy and register first, then the look with nothing visual before it, then the start page, then five other pages one item each; the 404 page, the press texts and the closing read-the-whole-site item are deferred to the next plan as the goal says, and item a already writes the one job of the 404 page so the next plan can build on it. I checked what the items build on: every path in every needs exists in the repository; hobsmith/checks/pages.py exists and passes on the current state (it walks facts/, strategy/, site/ and press/ tolerantly, so each item can meet its ''passes'' criterion at its own stage); state.md backs every limit items e, f and g name; manual.md holds the hobsmith commands the check enforces; the model validates with only the pre-existing W005 warning, as the proposal''s summary claims. No body names a new model element id: F-NNN is the facts.toml pattern the check validates, and PI-DM-001, PI-DM-002 and REQ-DM-001 appear only as file names of material/demo/, not as elements of this model. The high priority of a and b has body reasons that hold - the goal puts the strategy first and allows nothing visual before the design. Two minor wording findings are recorded; nothing blocks. - [minor] f (The demonstration page): The body attributes ''563 seconds, two merged results'' to material/demo/drive.log, but drive.log (19 lines) holds no total or timestamps; the number stands in material/README.md line 10. Because: The acceptance rules already force correct sourcing - the number must carry data-fact to a fact whose quote stands word for word in a file of material/, and material/README.md is in item f''s needs - so only the body''s parenthetical attribution is loose; nothing the page may claim is unsupported. Check: When item f is done, the fact behind 563 has source material/README.md and the quote stands there word for word; python3 hobsmith/checks/pages.py enforces this. - [minor] h (About) against a (Strategy and the register of facts): Item h''s acceptance puts the owner''s name on the about page unconditionally, while a''s new criterion leaves the place to the strategy (''on the page the strategy names ... exactly once on the whole site''). Because: The brief puts the author on the about page (''about, with the name, the author''), so the strategy will name about and the two agree; only if the strategy named another page would h''s criterion force a second appearance and break the brief''s ''once''. The planner was told to keep h as it is, so this is a wording note, not a demand to change. Check: When strategy/strategy.md is reviewed, it names site/about.html for the owner''s name; if it names another page, the h criterion is reconciled before item h runs.'
claimedBy: hobsmith
claimedAt: 2026-12-24T10:45:24Z
---

Make what `material/brief.md` asks for. This office puts nothing online by itself: a publication of the site waits to be allowed, and posts and announcements are published by the owner alone.

In this order: first the strategy with the register of facts (kind `strategy`, one item: audience, message, voice, the pages with the one job of each, and what we never say); then the look of the whole
site (kind `design`, one item, nothing visual before it); then the start page; then the other pages, one item each, because each goes through a writer, a designer, a fact checker, a newcomer and the chief
editor; then the press texts, two or three in an item. Last of all one item that reads the whole site as one, and mends what does not fit together.

The page for an address that does not exist, the press texts and the item that reads everything as one come with the next plan.

**The second plan (24 December 2026).** The pages are made and online. What is left, and nothing else:

1. `press/`, kind `press`, two or three texts in an item, as the last part of the brief lists them and with what it says "For the texts in `press/`". The ten hard questions and the sheet for Hacker News belong together, and so do the announcement and the start page of the organisation, and the posts for Reddit and LinkedIn. The script of the demonstration is an item of its own.
2. Last, waiting for the others: one item of kind `page` that reads the whole site as one, and mends what does not fit together: the same thing said twice or in two ways, a page that nobody is led to, a statement that `material/state.md` has overtaken.
