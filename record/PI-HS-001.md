# PI-HS-001: The public pages and texts of Hobsmith

## 23 December, 10:22: `plan` said `proposed`, after 5 min

## 23 December, 10:25: `review` said `revise`, after 3 min

The proposal is sound in shape: three items in the goal's own order — strategy with the fact register (a), the look of the whole site (b, after a), the start page (c, after b) — with correct kinds, writable paths matching hobsmith/kinds.toml, no parallel writes, no new model element ids named, and v

- **blocking**, `a`: Item a's acceptance list does not cover two things its body asks for: the audience (the three groups the brief names, corrected where the material says otherwise, and for whom Hobsmith is not for) and the rules for the owner's name (once, with the link to github.com/sjames) and the Apache 2.0 licence. Acceptance item 7 covers the voice and the name line, but nothing checks the audience or the naming and licence rules.
  *Because:* The review rule is that an item's acceptance covers everything its body asks for, one thing in each, and each can be seen to hold. The goal itself names the audience as one of the four things the strategy item must decide, so a writer could omit it and still pass every listed acceptance.
  *Check:* Add one acceptance line for the audience (the three groups as corrected by the material, and for whom Hobsmith is not, in words the item's own test can see) and one for the owner's-name and Apache 2.0 licence rules (name once, link to github.com/sjames, no other private detail).
- **minor**, `c`: Item c's body asks the writer to 'try at least eight headlines of different kinds in your notes and throw away the first three', but no acceptance line covers it and 'your notes' has no place: item c's writes are site/index.html, site/style.css, site/img/** and facts/**, so a notes file is not a path the item may write.
  *Because:* The exercise leaves no trace a reviewer can see, and as written it asks for a file the item's writes do not allow. Either it is checked or it should not be in the body.
  *Check:* Either drop the eight-headlines sentence from the body, or name where the notes go (for example design/notes or a file under site/ that the writes list allows) and add an acceptance line that the discarded first three headlines are recorded there.

## 23 December, 10:36: `plan` said `proposed`, after 12 min

## 23 December, 10:41: `review` said `revise`, after 4 min

The eight items are sound in shape and both round-1 findings are genuinely fixed: item a's acceptance now covers the audience (line 1) and the owner's-name and Apache 2.0 rules (line 5), and the eight-headlines exercise is gone from item c's body, which no longer names a file its writes do not allow

- **blocking**, `proposal questions`: The single question tells the owner that material/README.md lists material/security.md but 'the folder does not hold it'. The folder does hold it: material/security.md exists (792 bytes, listing how to report a vulnerability and what to know before running Hobsmith), and material/README.md line 6 lists it beside contributing.md, which the plan does read.
  *Because:* The question goes to the owner when the plan is approved. It asks the owner to add a file that already exists, on a premise the planner could have seen with one `ls material/`. It is also unneeded: material/brief.md asks for no security text, and no item in the plan needs the file.
  *Check:* Drop the question, or correct it to say the file exists and ask only the live half — whether any page or press text should mention security — if the planner still wants an answer; then re-run `ls material/` before sending anything about the folder to the owner.
- **minor**, `plan scope`: The plan defers the 404 page (site/404.html, one of the seven pages item a fixes), the press texts (the brief's last 'What is needed' list, and goal acceptance A4: 'press/ has every text that material/brief.md asks for'), and the closing read-the-whole-site item to a later planning pass.
  *Because:* The goal names all three in its order, and deferring them was accepted in review round 1 for a three-item plan; this round's summary is transparent about it, so it does not block these eight items — but nothing in this plan completes the goal, and the read-together item could already be planned with after=[h] since dependencies order its running, not its writing.
  *Check:* In the next planning pass, plan the 404 page, the press texts (two or three per item, kind press) and the closing read-together item, so that goal acceptance A1 and A4 have items behind them; until then, treat approval of this plan as covering only items a–h.

## 23 December, 10:53: `plan` said `invalid`, after 13 min

item `b` needs `strategy/strategy.md`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`; item `b` needs `facts/facts.toml`, which is neither a path of the repository nor the id of a model element; if another item makes it, n

```
item `b` needs `strategy/strategy.md`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `b` needs `facts/facts.toml`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `c` needs `strategy/strategy.md`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `c` needs `facts/facts.toml`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `c` needs `design/system.md`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `c` needs `site/style.css`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `c` needs `site/mark.svg`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `d` needs `strategy/strategy.md`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `d` needs `facts/facts.toml`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `d` needs `site/style.css`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `d` needs `site/index.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `e` needs `strategy/strategy.md`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `e` needs `facts/facts.toml`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `e` needs `site/style.css`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `e` needs `site/index.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `e` needs `site/how-it-works.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `f` needs `strategy/strategy.md`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `f` needs `facts/facts.toml`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `f` needs `site/style.css`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `f` needs `site/index.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `f` needs `site/how-it-works.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `f` needs `site/getting-started.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `g` needs `strategy/strategy.md`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `g` needs `facts/facts.toml`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `g` needs `site/style.css`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `g` needs `site/index.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `g` needs `site/how-it-works.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `g` needs `site/getting-started.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `g` needs `site/demo.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `h` needs `strategy/strategy.md`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `h` needs `facts/facts.toml`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `h` needs `site/style.css`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `h` needs `site/index.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `h` needs `site/how-it-works.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `h` needs `site/getting-started.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `h` needs `site/demo.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
item `h` needs `site/faq.html`, which is neither a path of the repository nor the id of a model element; if another item makes it, name that item in `after`
```

## 23 December, 10:55: `plan` said `proposed`, after 2 min

## 23 December, 10:59: `review` said `revise`, after 4 min

Round 3. Round 2's blocking finding is genuinely fixed: the proposal has no questions, and the summary's re-verification is accurate (material/security.md exists, 792 bytes, listed by material/README.md line 6). I re-ran the baseline: hobsmith/checks/pages.py passes on the current tree (0 pages, 0 f

- **blocking**, `a`: Item a's acceptance list does not cover what its body asks about the name line and the owner's name: 'Say where the line that goes with the name counts and where the owner's name as creator and maintainer stands once, so no page repeats them.' No acceptance line mentions the name line or the owner's name: line 3 (voice) lists only plain, exact, a little dry, one developer to another, simple English, British spelling, and line 5 (never-say) covers only the honesty lines and the no-invention rule.
  *Because:* The acceptance list appears to have been reshuffled during the re-proposal and lost the coverage earlier rounds verified: round 1 said 'acceptance item 7 covers the voice and the name line' (item 7 is now the facts register) and round 2 said 'the owner's-name and Apache 2.0 rules (line 5)' (line 5 says nothing of the sort). The rule is that an item's acceptance covers everything its body asks for, and the consequence is concrete: items c and h accept the name line 'if and only if the strategy places it here', so a strategy that silently omits the placement passes every line of item a and the brief's rule 'use it once, where it counts' drops with nothing catching it. (The Apache 2.0 half of round 1's finding is covered elsewhere: item h's body and acceptance line 4 carry the licence and the contributing rules.)
  *Check:* Add one acceptance line to item a: the strategy states where the name line appears once, where it counts, and where the owner's name as creator and maintainer stands once with the link to https://github.com/sjames and no other private detail - in words a reviewer can see in strategy/strategy.md.
- **minor**, `plan scope`: The plan still defers the 404 page (site/404.html, one of the seven pages item a fixes), the press texts (the brief's last 'What is needed' list, and goal acceptance A4), and the closing read-the-whole-site item to a later planning pass; no item in this plan completes the goal.
  *Because:* The eight-item cap forces the deferral and the summary is transparent about it, with the next pass promised to carry the 404 page, the press texts in items of two or three, and the closing item - so this does not block items a-h, but goal acceptances A1 and A4 have no items behind them until that pass runs.
  *Check:* In the next planning pass, plan the 404 page, the press texts (two or three per item, kind press) and the closing read-together item with after=[h] and the press items, so A1 and A4 have items behind them; until then, treat approval of this plan as covering only items a-h.

## 23 December, 11:03: `plan` said `proposed`, after 3 min

## 23 December, 11:08: `review` said `pass`, after 5 min

The proposal is material/first-plan.json proposed again with exactly the two changes the goal asks for, and nothing else: a diff against the first plan shows item a gains one acceptance criterion (the strategy says where the line that goes with the name and where the owner's name as creator and main

- **minor**, `f (The demonstration page)`: The body attributes '563 seconds, two merged results' to material/demo/drive.log, but drive.log (19 lines) holds no total or timestamps; the number stands in material/README.md line 10.
  *Because:* The acceptance rules already force correct sourcing - the number must carry data-fact to a fact whose quote stands word for word in a file of material/, and material/README.md is in item f's needs - so only the body's parenthetical attribution is loose; nothing the page may claim is unsupported.
  *Check:* When item f is done, the fact behind 563 has source material/README.md and the quote stands there word for word; python3 hobsmith/checks/pages.py enforces this.
- **minor**, `h (About) against a (Strategy and the register of facts)`: Item h's acceptance puts the owner's name on the about page unconditionally, while a's new criterion leaves the place to the strategy ('on the page the strategy names ... exactly once on the whole site').
  *Because:* The brief puts the author on the about page ('about, with the name, the author'), so the strategy will name about and the two agree; only if the strategy named another page would h's criterion force a second appearance and break the brief's 'once'. The planner was told to keep h as it is, so this is a wording note, not a demand to change.
  *Check:* When strategy/strategy.md is reviewed, it names site/about.html for the owner's name; if it names another page, the h criterion is reconciled before item h runs.

## 23 December, 11:08: `approve` said `approved`
