---
name: facts
description: "How a claim gets its proof"
for:
  roles: ["strategist", "writer", "press-officer", "fact-checker"]
---

## Use when

You state, or check, anything about Hobsmith that a reader may doubt, or any number.

## Steps

- A fact is an entry in a file of `facts/`:

```toml
[[fact]]
id = "F-012"
claim = "One sentence, in our words, that says no more than the quote."
source = "material/manual.md"
quote = "Words that stand in that file exactly so."
```

- Take the next free number over all files of `facts/`; never use one again. Do not change a claim that pages use; add another.
- A source is a file of `material/`; for the office itself and its reviews also of `hobsmith/` or `record/`.
- The quote carries the claim alone, without what you know besides. Two sources: two facts.
- On a page (`site/content/`): `{{ <fact id="F-012" text="563 seconds" /> }}` in a sentence, or `{% <fact id="F-012 F-013"> %}` ... `{% </fact> %}` around paragraphs. In a template or a sheet: `data-fact="F-012"`. In `press/` and `strategy/`: `<!-- F-012 -->` in the paragraph.
- A result from one run is told as that: "in this run, on this computer". It is not what a reader will get.

## Check before finishing

- `python3 hobsmith/checks/pages.py` says nothing is wrong.

## Lessons
- (PI-HS-025) When you take a number out of a page, also look for older unused facts with the same number (here F-184 beside F-186) and remove them too, so that the next writer cannot use them.
- (PI-HS-022) When a fact is marked retired 'only while strategy/ names it', remove the entry and note its number in the header comment in the same change that removes the last mention from strategy/.
- (PI-HS-022) When a merge reports a fact 'there twice', renumber your own new facts to the next free ids and update their uses in strategy/ and site/, leaving the already-merged work's ids alone.
- (PI-HS-039) When a sentence covers two programs ('both programs ... under licence X'), check that each fact cited covers both. If a fact only names one, narrow the sentence to that one.
- (PI-HS-040) Quote log lines that do not name the model in brackets (the verdict and merge lines of drive.log) in texts outside r/LocalLLaMA, so that the excerpt does not bring back the models the site keeps out.
