# PI-HS-014: The pages say where the code is

## 23 December, 21:19: `writer` said `done`, after 23 min

## 23 December, 21:38: `writer` said `done`, after 11 min

## 23 December, 21:45: `designer` said `unchanged`, after 7 min

the author made no change to the result it continued from


## 23 December, 21:45: `gate` said `pass`

```
6 page(s), 121 fact(s): nothing wrong
```

## 23 December, 21:48: `look` said `pass`, after 3 min

3 page(s) looked at

```
{"verdict": "pass", "reason": "3 page(s) looked at"}
```

## 23 December, 21:53: `art-director` said `revise`, after 6 min

The second attempt keeps the page as it was: the lede's two sentences, the owner's name line word for word, the figure of the two loops, the sections and their order, the margin line and the foot are untouched, and the new paragraph under "No result counts because an agent says so" sits in the section's rhythm with the same distances as its neighbours. "What you can do now" reads in the owner's order — read the run, get the code, look into the repository of this site — the install command stands alone in its own surface block like the workflow block above it, and the three items keep one paragraph's distance between them on computer and phone. The About page's new link wraps at its break point cleanly on the phone, light and dark. What blocks: on the phone pictures the second install command breaks mid-word (`…/Hobsmith/hobsmit` then a line beginning with a lone `h` before `hobsmith`), so the one block the owner asked to be copyable shows a broken URL and a one-character orphan line that reads as a typo. Fix the wrap so no URL splits on the phone; everything else stays.

- **blocking**, `site/content/_index.md:118 (rendered on the phone; cause also in site/static/style.css:135)`: On the phone pictures (390 px, light and dark) the second install command breaks mid-word: the line ends `https://github.com/Hobsmith/hobsmit` and the next line begins with a lone `h` before `hobsmith` (`h hobsmith`). The URL reads as broken and a one-character orphan line reads as a typo, in the one block this attempt added and the owner asked to stand alone in a copyable block.
  *Because:* The commands are longer than the phone's code column, and `pre{white-space:pre-wrap;overflow-wrap:break-word}` splits the 36-character URL; the desktop wraps at spaces and is fine, and the first command wraps cleanly on the phone too, so only the install block shows this. A visitor on the phone, judging the program by its pages under the owner's quality bar, sees a corrupted command; the stray character is what a visitor notices.
  *Check:* python3 hobsmith/checks/shoot.py / --part 5150 1364 and open start-390-light/dark: no URL may split mid-word and no one-character line may stand in the block. Direction: let the code pre scroll sideways on the phone instead of splitting words (leave .logline lines wrapping as they are), or another fix that keeps the URL whole; the stray h must not go out.

## 23 December, 21:56: `designer` said `done`, after 3 min


## 23 December, 21:56: `gate` said `pass`

```
6 page(s), 121 fact(s): nothing wrong
```

## 23 December, 22:04: `look` said `pass`, after 7 min

6 page(s) looked at

```
/ (1280): no readable answer
/specimen (1280): no readable answer
{"verdict": "pass", "reason": "6 page(s) looked at"}
```

## 23 December, 22:07: `art-director` said `pass`, after 4 min

The one blocking finding of the last round is dealt with: on the 390 px pictures, light and dark, both install commands now stand as whole one-line blocks, clipped at the block's edge and scrolled sideways, with no URL split mid-word and no one-character orphan line; the rule is phone-only and the 1280 px pictures are untouched. All four pictures of the start page and of About are each good: the lede is two sentences, the owner's name line word for word, the checks sentence sits under "No result counts because an agent says so", the install command stands alone in its own block after a few words on what is needed, and "What you can do now" reads in the owner's order — read the run, get the code, look into the repository of this site. About names the code repository beside the site repository and the new link wraps cleanly at its break point on the phone, light and dark. No page or fact says the code comes later; the only "not yet" is about a Syscribe release. The phone pre rule also reaches the workflow TOML block and the specimen's pre blocks: the specimen's lines fit whole, and the TOML's lines read whole and scroll like the install block — the same direction the reviewer's fix asked for, disclosed by the author, and acceptable. A1 to A4 all hold.


## 23 December, 22:12: `facts` said `pass`, after 4 min

The earlier blocking finding is dealt with: pre{white-space:pre;overflow-x:auto} sits inside the existing max-width:640px query (style.css:218) and the desktop base rule is untouched; my own 390 px light and dark pictures (shoot.py / --part 5150 1364) show both install commands whole on one scrollable line each, no URL split mid-word and no one-character line, while the log lines (divs, components.html:17) still wrap. A1 holds: no page or fact says the code comes later (F-116/F-119 retired and not reused; no 'later' in site/content or facts), the start page links to github.com/Hobsmith/hobsmith and gives the install in a sentence plus a copyable block whose commands match material/readme.md:25-26 and F-128 word for word; 'needs Syscribe first, also from its source' is backed by brief.md:27 and readme.md:21-22. A2 holds: the About participation paragraph names the code repository beside the site repository. A3 holds: the only change this round is the phone-only CSS rule, pages.py passes (6 pages, 121 facts, nothing wrong). A4 holds: the five newcomer places stay mended, and the new facts F-123 to F-128 quote material/ verbatim (brief.md:12,13,15; manual.md:837-838 and :227; readme.md:25-26), with F-049 and F-064 supporting the list items. No blocking finding.


## 23 December, 22:17: `newcomer` said `pass`, after 5 min

Read as a stranger with one minute, from the top. What it is: a foreman for the coding agent you already use — you write down work, it hands each item to an agent (OpenCode, Claude Code among them), then a computer and a second session check the result and only what passes is merged; it is the 'outer loop' around your agent, not a replacement for it. Is it for me: yes, if I already run an agent and want it to carry real, ongoing work overnight instead of one-shot chat. What I must have: a coding agent, a model, and Syscribe (the plain-text memory) installed first, both built from source with cargo. What I do next: read the logged run, get the code, or browse this site's own repository — the three things 'What you can do now' lists, in that order. On the round-1 blocking finding, verified fixed: at 390 px, light and dark, both install commands now stand as whole single lines that scroll sideways, so the 36-character URL no longer splits mid-word and the one-character orphan line is gone — exactly the direction the earlier review directed (let pre scroll, leave .logline wrapping). Desktop at 1280 px is untouched and still wraps at spaces. I ran hobsmith/checks/pages.py myself: 6 pages, 121 facts, nothing wrong, which also machine-checks that each new fact (F-123..F-128) quotes its source word for word; F-116 and F-119 are gone and no page or fact says the code comes later (the only 'not yet' left is about a Syscribe release). The About page names the code repository beside the site repository. No new blocking place: the name line and two-sentence lede are the owner's settled text, 'gate' and the two loops are explained by their figures before they are used, and the install step rightly defers its prerequisites to the README. The phone pre-scroll also reaches the workflow TOML and specimen blocks, a sanctioned side effect in the same direction, checked on the pictures. Nothing blocking; this is good to publish.


## 23 December, 22:21: `editor` said `pass`, after 4 min

The round-1 blocking finding is dealt with. The reviewer's own check (shoot.py / --part 5150 1364, open start-390-light/dark) now shows each install command whole on one line, cut only by the scroll edge: no URL splits mid-word and no one-character line stands in the block, in light and dark. The fix is one rule inside the existing max-width:640px media query (pre{white-space:pre;overflow-x:auto}), the direction the finding named; desktop is untouched (1280 px pictures confirm), .logline lines still wrap, and the workflow and specimen pre blocks on the phone now scroll instead of wrapping, which the author disclosed and which is the same approved direction. Acceptance holds: A1 — no page or fact says the code comes later (the only 'not yet' facts, F-067 and F-108, are about a Syscribe release and appear on no page); the start page links to github.com/Hobsmith/hobsmith and gives the install in a sentence plus the copyable block, with Syscribe first and the README pointed to before it; A2 — the About page names the code repository beside the site's; A3 — look and order as they were, the phone-only rule being the sanctioned change; A4 — the five newcomer places stay mended as settled: plain tool names without 'adapter', the outer-loop sentence left out, one gate sentence under 'No result counts because an agent says so' backed by F-126/F-127, the owner's name line word for word with the gloss after it, and 'the log of the run'. Both buttons read 'Read the run'. New facts F-123 to F-128 quote brief.md, manual.md and readme.md verbatim; F-116 and F-119 are retired with their numbers never reused. pages.py passes (6 pages, 121 facts), known-mistakes exits clean.
