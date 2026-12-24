---
name: page-copy
description: "How a page is built that people read"
for:
  authors: ["writer"]
  judges: ["chief-editor"]
---

## Use when

You write or judge a page of the site.

## Steps

- **Before the first word**, answer in your notes: who arrives, from where, what they believe now, what they should believe after, what they do next. One answer to each.
- Try at least eight headlines in your notes, of different kinds: what it does; what you no longer do; the moment when you come back in the morning; what is odd about it. Throw away the first three; everyone has those.
- Leave `hobsmith/checks/look.py` alone: it takes minutes, and it runs by itself after the designer. `pages.py` is yours.
- Evidence in your result file is a file or an element of this repository. For something in the model of Hobsmith itself, name the entry in `facts/facts.toml` that holds it, and not its id.
- When the page is written, go through "What sends a page back" with it, section by section, and mend what you find.

## Judge by

- Read only the headings, from the top. If they do not tell the story, that is a finding.
- Go through "What sends a page back", section by section. Quote the passage and give the better version in the finding.
- Point at each section and say which question it answers. One for which you cannot goes.

## How a page is built

**The first screen** answers three questions in ten seconds: what is it, is it for me, what do I get.
- The headline says what happens, in at most ten words, and could not stand above another product. A line below says what it is, in words the reader has already. Then the one thing to do next, and a proof: real output or a real picture.

**Further down**, each section answers the question that the one before has raised. Usually: show me → how does it do that → why should I trust it → how do I start. Do not put "Features" there: a list of properties answers no question.
- A heading says the point, so that someone who reads only the headings gets the story. "A second agent looks for faults", not "Quality assurance".
- A paragraph has at most four sentences. Between two pieces of text stands something to look at: a log, a file, a picture, a table.
- Put real things close to the claim they prove, and say in a caption what to look at in them.
- **What makes it believable is proof**: the real log, the command, the file. We list no weaknesses and beg no pardon (`material/brief.md`, "Confident and true"). What the reader needs in order to succeed, and what could do them harm, stands at the step where it matters.

**Links and buttons** say what happens: "Read the log of this run", not "Learn more". One main thing to do on a page.

**Length** follows from the questions. A start page is read in two minutes. If something interests one reader in ten, it goes to another page with a good link.

**For search engines and for sharing**: a `<title>` of at most 60 characters with the point first, and a description of at most 155 that a person would click on. `og:title`, `og:description`, `og:image`.

## What sends a page back

These slip through because every single sentence is true. The writer looks for them before the end, and the chief editor blocks for each of them.

- A section that opens by saying its own heading again. The first sentence has to bring something new.
- A paragraph that has to be read twice: more than two names or things to hold in mind at once, or "it" that could be two of them. Split it, name them, or tell it in the order in which it happened.
- A page that says everything it knows. Take each paragraph away in your mind; if the reader misses nothing for the job of this page, it goes, or moves to where it is needed.
- A sentence that makes ourselves small without need: how much of our own model is still open, what we have not tried, what others do better. "What is not claimed" is for what could mislead a reader about safety, and for nothing else. Numbers about our own state are old within hours.
- A section that answers no question that the one before has raised, and a sentence that is there because pages like this have it.

## Check before finishing

- The headings alone, read from the top, tell the story.

## Lessons
