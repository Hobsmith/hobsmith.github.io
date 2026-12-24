# Not only code

The owner, 24 December 2026: "But wait we may not only use this for coding how does that work then?", and "Yes" to the question whether the pages should speak to other work as well.

**The thought.** Hobsmith knows work items, authors, judges and checks. That something is code is said by the project and by nobody else: a kind of work names the files that may change, who does it, and what is looked at. A check is any command. What no program can decide is judged by an agent or a person, and a kind of work may do without any program check: then its judges decide alone, and they see the whole result.

## The proof: this site

No page of this site is code in the usual sense, and Hobsmith makes them. Its `hobsmith/kinds.toml` has kinds for a strategy, a design, a page and the texts for the press; there is no kind for code in it. What is checked, and by whom, for a page:

- **A program** (`pages`): does each claim name its fact, and is the fact quoted word for word from a source; do the links lead somewhere; does nothing load from elsewhere.
- **A program with a model that sees** (`look`): is a text cut off, does something overlap, on a computer and a phone, light and dark.
- **Four judges, one after the other**: the art director, a fact checker, a newcomer who reads it for the first time, and the chief editor. Each has a question of its own, and each can send it back.

## Other work it can be set up for (examples, not cases that we ran)

| Work | A program can check | Judges decide |
|---|---|---|
| Requirements and models | is it valid, is everything linked | is it right, does it contradict itself |
| A translation | are all sections there, do the terms follow the glossary | tone and meaning |
| A report | do the sums add up, are the parts there that have to be | argument, what is missing |
| Answers to mail | nothing | an agent proposes, a person allows it |

**Say plainly which is which**: the site is a case, the table is what one can set up. Do not claim that anybody made a translation or a report with it.

In the release after 0.2.2, `hobsmith init` brings a template for a writer (`templates/text.md`), and the manual has a complete kind for texts.
